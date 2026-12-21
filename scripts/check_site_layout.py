"""Check the passive website in offline Chrome and capture complete reading pages.

Uses only Python's standard library and the Chrome already installed on the CI
runner. DOM probes execute through DevTools against temporary copies; no script
or browser dependency is added to the published website.
"""

from __future__ import annotations

import argparse
import base64
from contextlib import contextmanager
import hashlib
from html.parser import HTMLParser
import json
import math
import os
from pathlib import Path
import shutil
import socket
import struct
import subprocess
import tempfile
import time
from urllib.parse import unquote, urlsplit


PAGES = ("index", "orbindex", "macroimpulse", "orb-setup-filters")
VIEWPORTS = ((1440, 1000), (768, 1024), (390, 844), (320, 700))
BLOCKED_URLS = ["http://*", "https://*", "ws://*", "wss://*"]


class DevTools:
    """Small, sequential WebSocket transport for a local Chrome QA session."""

    def __init__(self, port, path):
        self.sock = socket.create_connection(("127.0.0.1", port), timeout=30)
        self.sequence = 0
        key = base64.b64encode(os.urandom(16)).decode("ascii")
        request = (f"GET {path} HTTP/1.1\r\nHost: 127.0.0.1:{port}\r\n"
                   "Upgrade: websocket\r\nConnection: Upgrade\r\n"
                   f"Sec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n")
        self.sock.sendall(request.encode("ascii"))
        header = b""
        while not header.endswith(b"\r\n\r\n"):
            header += self._read(1)
            if len(header) > 16384:
                raise RuntimeError("Oversized DevTools handshake")
        accept = base64.b64encode(hashlib.sha1(
            (key + "258EAFA5-E914-47DA-95CA-C5AB0DC85B11").encode("ascii")
        ).digest()).decode("ascii")
        headers = header.decode("ascii").split("\r\n")
        fields = dict(line.split(":", 1) for line in headers[1:] if ":" in line)
        fields = {key.lower(): value.strip() for key, value in fields.items()}
        if " 101 " not in headers[0] or fields.get("sec-websocket-accept") != accept:
            raise RuntimeError("Chrome refused the local DevTools handshake")

    def _read(self, count):
        parts = bytearray()
        while len(parts) < count:
            part = self.sock.recv(count - len(parts))
            if not part:
                raise RuntimeError("Chrome closed the DevTools connection")
            parts.extend(part)
        return bytes(parts)

    def _send(self, payload, opcode=1):
        size = len(payload)
        prefix = (bytes([size | 128]) if size < 126 else
                  b"\xfe" + struct.pack("!H", size) if size < 65536 else
                  b"\xff" + struct.pack("!Q", size))
        mask = os.urandom(4)
        encoded = bytes(value ^ mask[i % 4] for i, value in enumerate(payload))
        self.sock.sendall(bytes([128 | opcode]) + prefix + mask + encoded)

    def _message(self):
        parts = bytearray()
        while True:
            first, second = self._read(2)
            size = second & 127
            if size == 126:
                size = struct.unpack("!H", self._read(2))[0]
            elif size == 127:
                size = struct.unpack("!Q", self._read(8))[0]
            if size > 32_000_000:
                raise RuntimeError("Oversized DevTools frame")
            mask = self._read(4) if second & 128 else None
            payload = self._read(size)
            if mask:
                payload = bytes(value ^ mask[i % 4] for i, value in enumerate(payload))
            opcode = first & 15
            if opcode == 8:
                raise RuntimeError("Chrome closed the DevTools session")
            if opcode == 9:
                self._send(payload, opcode=10)
                continue
            if opcode == 10:
                continue
            if opcode not in (0, 1):
                raise RuntimeError("Unexpected DevTools frame type")
            parts.extend(payload)
            if first & 128:
                return json.loads(parts)

    def call(self, method, params=None, session=None):
        self.sequence += 1
        payload = {"id": self.sequence, "method": method, "params": params or {}}
        if session:
            payload["sessionId"] = session
        self._send(json.dumps(payload).encode("utf-8"))
        while True:
            reply = self._message()
            if reply.get("id") == self.sequence:
                if "error" in reply:
                    raise RuntimeError(f"{method}: {reply['error']}")
                return reply.get("result", {})

    def evaluate(self, expression, session):
        reply = self.call("Runtime.evaluate", {
            "expression": expression, "awaitPromise": True, "returnByValue": True,
        }, session)
        if "exceptionDetails" in reply:
            raise RuntimeError(f"DOM probe failed: {reply['exceptionDetails']}")
        return reply["result"].get("value")


@contextmanager
def chrome_session(executable, working):
    profile = working / "chrome-profile"
    profile.mkdir()
    with (working / "chrome.log").open("wb") as log:
        process = subprocess.Popen([
            executable, "--headless", "--disable-gpu", "--disable-dev-shm-usage",
            "--no-first-run", "--no-default-browser-check", "--disable-background-networking",
            "--remote-debugging-address=127.0.0.1", "--remote-debugging-port=0",
            f"--user-data-dir={profile}", "about:blank",
        ], stdout=log, stderr=log)
        client = None
        try:
            active_port = profile / "DevToolsActivePort"
            deadline = time.monotonic() + 15
            while not active_port.is_file():
                if process.poll() is not None or time.monotonic() > deadline:
                    raise RuntimeError("Chrome did not start: " +
                                       (working / "chrome.log").read_text(errors="replace")[-2000:])
                time.sleep(.05)
            port, path = active_port.read_text().splitlines()[:2]
            client = DevTools(int(port), path)
            yield client
        finally:
            if client:
                # Let Chrome flush profile writes before TemporaryDirectory removes it.
                try:
                    client.sock.settimeout(3)
                    client.call("Browser.close")
                except (OSError, RuntimeError):
                    # Chrome can close the transport before replying.
                    pass
                finally:
                    client.sock.close()
            else:
                process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(timeout=5)


class Identifiers(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.ids = set()
        self.feed(text)

    def handle_starttag(self, tag, attributes):
        identifier = dict(attributes).get("id")
        if identifier:
            self.ids.add(identifier)


def navigation_errors(site, page, links):
    errors = []
    for link in links:
        parsed = urlsplit(link)
        if parsed.scheme or parsed.netloc:
            continue
        target = (site / (unquote(parsed.path) or f"{page}.html")).resolve()
        if not target.is_relative_to(site.resolve()) or not target.is_file():
            errors.append(f"Broken local navigation: {link}")
        elif parsed.fragment:
            if target.suffix != ".html" or unquote(parsed.fragment) not in Identifiers(
                    target.read_text(encoding="utf-8")).ids:
                errors.append(f"Broken local fragment: {link}")
    return errors


PROBE = r"""(async () => {
  const issues = [];
  const images = [...document.images];
  for (const image of images) image.loading = 'eager';
  await Promise.race([
    Promise.all(images.map(image => image.decode().catch(() => null))),
    new Promise(resolve => setTimeout(resolve, 5000))
  ]);
  await document.fonts.ready;
  await new Promise(requestAnimationFrame);
  await new Promise(requestAnimationFrame);
  const root = document.documentElement;
  if (root.scrollWidth > innerWidth + 1)
    issues.push(`Document overflows: ${root.scrollWidth}px > ${innerWidth}px`);
  const imageResults = images.map(image => {
    const local = new URL(image.currentSrc || image.src).protocol === 'file:';
    const loaded = image.complete && image.naturalWidth > 0;
    if (!local || !loaded) issues.push(`Figure did not load locally: ${image.getAttribute('src')}`);
    return {src: image.getAttribute('src'), local, loaded,
      renderedWidth: image.getBoundingClientRect().width, naturalWidth: image.naturalWidth};
  });
  if (document.querySelector(".mobile-contents") && innerWidth <= 768) {
    for (const chart of document.querySelectorAll(".figure-scroll")) {
      if (chart.scrollWidth > chart.clientWidth + 1) issues.push("Chart overview clipped");
      chart.querySelector("a.chart").click();
      await new Promise(requestAnimationFrame);
      if (chart.scrollWidth <= chart.clientWidth || root.scrollWidth > innerWidth + 1)
        issues.push("Zoomed chart must scroll within its frame");
      const fit = chart.nextElementSibling;
      if (!fit.matches("a.fit-chart") || !fit.getClientRects().length)
        issues.push("Missing chart reset");
      fit.click();
      await new Promise(requestAnimationFrame);
      if (chart.scrollWidth > chart.clientWidth + 1) issues.push("Chart reset failed");
    }
  }
  const disclosures = [...document.querySelectorAll("details")];
  for (const panel of disclosures) {
    if (!panel.querySelector("summary")?.textContent.trim()) issues.push("Missing disclosure label");
    panel.open = true;
  }
  if (root.scrollWidth > innerWidth + 1) issues.push("Open research details overflow the page");
  const regions = [...document.querySelectorAll('.table-scroll, .figure-scroll')].map(region => {
    const style = getComputedStyle(region);
    const overflowing = region.scrollWidth > region.clientWidth + 1;
    const label = region.getAttribute('aria-label') || region.getAttribute('aria-labelledby') || '';
    const keyboard = region.tabIndex >= 0;
    region.focus({preventScroll: true});
    const focused = document.activeElement === region;
    region.blur();
    if (overflowing && (!keyboard || !focused || !label || !['auto', 'scroll'].includes(style.overflowX)))
      issues.push(`Overflow region is not named, focusable and scrollable: ${label || region.className}`);
    if (region.matches('.figure-scroll') && (!keyboard || !focused || !label))
      issues.push('Figure region lacks keyboard access or a name');
    if (innerWidth > 768 && region.matches('.figure-scroll') && overflowing)
      issues.push(`Desktop chart must fit its column: ${label}`);
    const original = region.scrollLeft;
    if (overflowing) {
      region.scrollLeft = 10;
      if (region.scrollLeft < 1) issues.push(`Overflow region cannot scroll: ${label}`);
      region.scrollLeft = original;
    }
    return {kind: region.className, label, overflowing, keyboard, focused,
      clientWidth: region.clientWidth, scrollWidth: region.scrollWidth};
  });
  for (const image of document.querySelectorAll('.reading .chart img')) {
    if (!image.closest('.figure-scroll')) issues.push('Reading figure lacks a scroll region');
  }
  for (const panel of disclosures) panel.open = false;
  const sections = [...document.querySelectorAll('.reading > section')].map(section => ({
    id: section.id, heading: section.querySelector('h2')?.textContent || '',
    top: Math.round(section.getBoundingClientRect().top + scrollY),
    height: Math.round(section.getBoundingClientRect().height)
  }));
  window.scrollTo(0, 0);
  return {issues, viewport: [innerWidth, innerHeight], documentWidth: root.scrollWidth,
    documentHeight: root.scrollHeight, images: imageResults, regions, sections,
    links: [...document.querySelectorAll('a[href]')].map(a => a.getAttribute('href'))};
})()"""


def navigate(client, session, url):
    reply = client.call("Page.navigate", {"url": url}, session)
    if reply.get("errorText"):
        raise RuntimeError(reply["errorText"])
    deadline = time.monotonic() + 10
    expression = f"location.href === {json.dumps(url)} && document.readyState === 'complete'"
    while time.monotonic() < deadline:
        try:
            if client.evaluate(expression, session):
                return
        except RuntimeError as exc:
            if "context" not in str(exc).lower():
                raise
        time.sleep(.05)
    raise RuntimeError("Timed out waiting for the local page")


def screenshot(client, session, output, stem, y):
    actual_y = client.evaluate(
        f"(async () => {{ window.scrollTo(0, {int(y)}); "
        "await new Promise(requestAnimationFrame); await new Promise(requestAnimationFrame); "
        "return scrollY; })()", session)
    result = client.call("Page.captureScreenshot", {
        "format": "png", "fromSurface": True, "captureBeyondViewport": False,
    }, session)
    filename = stem + ".png"
    (output / filename).write_bytes(base64.b64decode(result["data"], validate=True))
    return {"file": filename, "scroll_y": actual_y}


def check(site, output, label, executable, capture):
    report = {"label": label, "status": "PASS", "network_blocked": BLOCKED_URLS,
              "viewports": [list(v) for v in VIEWPORTS], "checks": [], "source_sha256": {}}
    pages = PAGES + tuple(name for name in ("ror-retest", "noise-band-momentum", "usdjpy-london-orb", "us500-breakout-timing")
                          if label != "before" or (site / f"{name}.html").is_file())
    inputs = [site / "site.css", *(site / f"{page}.html" for page in pages),
              *sorted((site / "plots").glob("*.svg"))]
    for path in inputs:
        report["source_sha256"][path.relative_to(site).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    with tempfile.TemporaryDirectory(prefix="site-layout-") as temporary:
        working = Path(temporary)
        snapshot = working / "site"
        shutil.copytree(site, snapshot)
        with chrome_session(executable, working) as client:
            report["browser"] = client.call("Browser.getVersion")["product"]
            target = client.call("Target.createTarget", {"url": "about:blank"})["targetId"]
            session = client.call("Target.attachToTarget", {"targetId": target, "flatten": True})["sessionId"]
            for method in ("Page.enable", "Runtime.enable", "Network.enable"):
                client.call(method, session=session)
            client.call("Network.setBlockedURLs", {"urls": BLOCKED_URLS}, session)
            client.call("Network.setCacheDisabled", {"cacheDisabled": True}, session)
            for page in pages:
                for width, height in VIEWPORTS:
                    client.call("Emulation.setDeviceMetricsOverride", {
                        "width": width, "height": height, "deviceScaleFactor": 1, "mobile": False,
                    }, session)
                    navigate(client, session, (snapshot / f"{page}.html").as_uri())
                    result = client.evaluate(PROBE, session)
                    result["page"] = page
                    result["issues"].extend(navigation_errors(site, page, result.pop("links")))
                    if result["viewport"] != [width, height]:
                        result["issues"].append("Browser viewport differs from the requested CSS viewport")
                    result["screenshots"] = []
                    report["checks"].append(result)
                    if result["issues"]:
                        report["status"] = "FAIL"
                    if not capture:
                        continue
                    stem = f"{label}-{page}-{width}x{height}"
                    result["screenshots"].append(screenshot(client, session, output, stem, 0))
                    if page in ("orb-setup-filters", "us500-breakout-timing") and width in (1440, 390):
                        maximum = max(0, result["documentHeight"] - height)
                        step = height - 80
                        tile_count = math.ceil(maximum / step)
                        if tile_count > 100:
                            raise RuntimeError("Expanded article exceeds the bounded capture budget")
                        for number in range(1, tile_count + 1):
                            y = min(number * step, maximum)
                            result["screenshots"].append(screenshot(
                                client, session, output, f"{stem}-tile-{number + 1:03d}", y))
                        result["vertical_coverage_complete"] = (
                            result["screenshots"][-1]["scroll_y"] + height >= result["documentHeight"])
                        if not result["vertical_coverage_complete"]:
                            result["issues"].append("Expanded article capture did not reach the bottom")
                            report["status"] = "FAIL"
                        for section in result["sections"]:
                            if section["id"] in ("section-8", "section-15"):
                                result["screenshots"].append(screenshot(
                                    client, session, output, f"{stem}-{section['id']}", max(0, section["top"] - 20)))
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, default=Path("docs"))
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--chrome", default="google-chrome")
    parser.add_argument("--label", choices=("before", "after"), default="after")
    parser.add_argument("--capture", action="store_true")
    parser.add_argument("--observe-only", action="store_true",
                        help="Record baseline defects without applying the new layout gate to old revisions")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    try:
        executable = shutil.which(args.chrome)
        if not executable:
            raise RuntimeError(f"Chrome executable is unavailable: {args.chrome}")
        report = check(args.site.resolve(), args.output, args.label, executable, args.capture)
    except (OSError, RuntimeError, ValueError, KeyError) as exc:
        report = {"label": args.label, "status": "ERROR", "error": str(exc)}
    report["observe_only"] = args.observe_only
    (args.output / f"{args.label}-layout-review.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"label": args.label, "status": report["status"],
                      "viewports_checked": len(report.get("checks", [])),
                      "issues": [{"page": item["page"], "viewport": item["viewport"], "issues": item["issues"]}
                                 for item in report.get("checks", []) if item["issues"]],
                      "error": report.get("error")}, indent=2))
    return 0 if report["status"] == "PASS" or (args.observe_only and report["status"] == "FAIL") else 1


if __name__ == "__main__":
    raise SystemExit(main())
