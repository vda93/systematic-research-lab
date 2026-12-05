"""Render source-checked reading editions; retain canonical research records in Markdown."""

from __future__ import annotations

from argparse import ArgumentParser
from html import escape
import json
from pathlib import Path
import re
import sys
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / 'src')]

from scripts.site_studies import STUDIES
from scripts import site_policy
from srl.claims import digest, quantitative_blocks


REPO = "https://github.com/vda93/systematic-research-lab"
FIGURE_ROOT = "figures/"
SITE_ROOT = "https://vda93.github.io/systematic-research-lab/"
LINKEDIN = "https://www.linkedin.com/in/andrew-vu-4861b9191/"
SOCIAL_PREVIEW = SITE_ROOT + "social-preview.png"
META = {
    "index": ("Systematic Trading Research | Andrew Vu",
              "Robustness, validation and execution in systematic trading research. Selected studies by Andrew Vu."),
    "orbindex": ("ORBINDEX | Robustness and Later Validation",
                 "A timing search, frozen index portfolios and later economic evaluation, with source evidence and limitations."),
    "macroimpulse": ("News-Release Trading | Execution Research",
                      "News-release backtests met the reality of spreads, poor fills and slippage. Why the research was shelved."),
    "orb-setup-filters": ("Opening-Range Breakout | Filters and Later Performance",
                          "Two US-index ORB studies: cash-open filters, a full-day timing search, failed historical evaluation and failure-mechanism research."),
}


def source(path: str, label: str) -> str:
    return f'<a href="{REPO}/blob/main/{escape(path, quote=True)}">{escape(label)}</a>'


def public_text(template: str, facts: dict[str, str]) -> str:
    """Only verified numeric placeholders may introduce digits into website prose."""
    if re.search(r"\d", template):
        raise ValueError(f"Unbound numeric claim in public copy: {template[:75]}")
    try:
        return escape(template.format_map(facts), quote=True)
    except KeyError as exc:
        raise ValueError(f"Undefined public fact: {exc}") from exc


def validate_study(root: Path, slug: str, study: dict, ledger: dict) -> dict[str, str]:
    technical = study["technical"]
    original = (root / technical).read_text(encoding="utf-8")
    blocks = quantitative_blocks(original)
    claims = ledger["documents"][technical]
    if len(blocks) != len(claims) or any(
        digest(block.encode("utf-8")) != claim["sha256"]
        for block, claim in zip(blocks, claims, strict=True)
    ):
        raise ValueError(f"Technical record changed without claim review: {technical}")

    known_sources = {source_record["id"] for source_record in ledger["sources"]}
    values: dict[str, str] = {}
    for key, fact in study["facts"].items():
        value, evidence = fact["value"], fact["source"]
        if evidence not in known_sources or not any(
            value in block and evidence in claim["source_ids"]
            for block, claim in zip(blocks, claims, strict=True)
        ):
            raise ValueError(f"Unverified website fact {slug}:{key}: {value}")
        values[key] = value

    figures = {figure["path"]: figure for figure in ledger["figures"]}
    for section in study["sections"]:
        if not section["sources"] or set(section["sources"]) - known_sources:
            raise ValueError(f"Unregistered section evidence in {slug}")
        if "figure" in section:
            file_name = "figures/" + section["figure"]
            if file_name not in figures or not (
                set(section["sources"]) & set(figures[file_name]["source_ids"])
            ):
                raise ValueError(f"Figure without matching source: {file_name}")
        for paragraph in section["paragraphs"]:
            public_text(paragraph, values)
        public_text(section["heading"], values)
        if "chapter" in section:
            public_text(section["chapter"], values)
        if "caption" in section:
            public_text(section["caption"], values)
        if "table" in section:
            table = section["table"]
            if "label" in table:
                public_text(table["label"], values)
            if "compact" in table and not isinstance(table["compact"], bool):
                raise ValueError(f"Invalid table layout in {slug}")
            for row in [section["table"]["heading"], *section["table"]["rows"]]:
                for cell in row:
                    public_text(cell, values)
    for key in ("name", "title", "subtitle", "decision", "caveat"):
        public_text(study[key], values)
    for paragraph in study.get("verification", []):
        public_text(paragraph, values)
    for paragraph in study.get("quick_read", []):
        public_text(paragraph, values)
    route_starts = set()
    for route in study.get("reading_paths", []):
        start = route["section"]
        if type(start) is not int or not 1 <= start <= len(study["sections"]) or start in route_starts:
            raise ValueError(f"Invalid reading path in {slug}")
        route_starts.add(start)
        public_text(route["title"], values)
        public_text(route["description"], values)
    if "figures/" + study["cover"] not in figures:
        raise ValueError(f"Unknown cover in {slug}")
    return values


def figure(root: Path, name: str, alt: str, *, linked: bool = True) -> str:
    original = root / FIGURE_ROOT / name
    node = ElementTree.fromstring(original.read_bytes())
    _, _, width, height = map(float, node.attrib["viewBox"].split())
    img = (f'<img src="plots/{name}" width="{round(width)}" '
           f'height="{round(height)}" alt="{escape(alt, quote=True)}" loading="lazy">')
    return f'<a class="chart" href="plots/{name}">{img}</a>' if linked else img


def shell(title: str, content: str, *, page: str) -> bytes:
    meta_title, description = META[page]
    url = SITE_ROOT if page == "index" else SITE_ROOT + page + ".html"
    meta = f"""<meta name="description" content="{escape(description, quote=True)}">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:type" content="{'website' if page == 'index' else 'article'}">
<meta property="og:title" content="{escape(meta_title, quote=True)}">
<meta property="og:description" content="{escape(description, quote=True)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SOCIAL_PREVIEW}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Systematic trading research: robustness, validation and execution">"""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} | TradingBotHQ</title>
{meta}
<link rel="stylesheet" href="site.css">
</head>
<body>
<a class="skip" href="#content">Skip to content</a>
<header><div class="shell nav">
<a class="wordmark" href="index.html">Andrew Vu <span>Research</span></a>
<nav aria-label="Main navigation"><a href="index.html#research">Studies</a>
<a href="index.html#method">Methods</a>
{source("docs/evidence.md", "Evidence")} <a href="{REPO}">GitHub</a></nav>
</div></header>
<main id="content" tabindex="-1" class="shell">
{content}
</main>
<footer><div class="shell foot"><span>TradingBotHQ · Public research</span>
<nav aria-label="Publication information"><a href="{LINKEDIN}">Andrew Vu on LinkedIn</a> {source("docs/provenance.md", "Provenance")} {source("docs/limitations.md", "Limitations")}</nav></div></footer>
</body>
</html>
""".encode("utf-8")


def article(root: Path, slug: str, study: dict, values: dict[str, str]) -> bytes:
    label = public_text(study["name"], values)
    sections = []
    links = []
    for i, section in enumerate(study["sections"], start=1):
        anchor = f"section-{i}"
        heading = public_text(section["heading"], values)
        chapter = public_text(section["chapter"], values) if "chapter" in section else ""
        if chapter:
            links.append(f'<li class="contents-group"><span>{chapter}</span></li>')
        links.append(f'<li><a href="#{anchor}">{heading}</a></li>')
        section_class = ' class="chapter-start"' if chapter else ""
        parts = [f'<section id="{anchor}"{section_class}>']
        if chapter:
            parts.append(f'<p class="chapter-label">{chapter}</p>')
        parts.append(f'<h2>{heading}</h2>')
        parts.extend(f'<p>{public_text(paragraph, values)}</p>'
                     for paragraph in section["paragraphs"])
        if "table" in section:
            table = section["table"]
            table_label = public_text(table.get("label", section["heading"]), values)
            table_class = ' class="compact-table"' if table.get("compact", False) else ""
            if study.get("expanded", False) and not table.get("compact", False):
                parts.append('<p class="table-note">On small screens, scroll sideways to see every column.</p>')
            parts.append(f'<section class="table-scroll" tabindex="0" aria-label="{table_label}">'
                         f'<table{table_class}>')
            parts.append("<thead><tr>" + "".join(
                f'<th scope="col">{public_text(h, values)}</th>'
                for h in table["heading"]) + "</tr></thead><tbody>")
            for row in table["rows"]:
                parts.append("<tr>" + "".join(
                    f"<td>{public_text(cell, values)}</td>" for cell in row) + "</tr>")
            parts.append("</tbody></table></section>")
        if "figure" in section:
            parts.append('<figure class="figure-block">')
            parts.append('<p class="figure-note">Scroll within the figure to explore it at a readable size.</p>')
            parts.append(f'<section class="figure-scroll" tabindex="0" aria-label="Figure: {heading}">')
            parts.append(figure(root, section["figure"], section["alt"]))
            parts.append('</section>')
            parts.append(f'<figcaption>{public_text(section["caption"], values)} '
                         f'<a href="plots/{section["figure"]}">Open full-size figure</a></figcaption></figure>')
        readable_sources = {
            "IX1": "Timing search", "IX2": "Portfolio simulation",
            "IX3": "Later-period results", "IX4": "Follow-up analysis",
            "B08": "Execution rules", "B09": "Historical baseline",
            "ORBF1": "Discovery and filter comparisons", "ORBF2": "Later historical evaluation",
            "US5D": "US500 timing discovery", "US5O": "Frozen later evaluation",
            "US5M": "Failure-mechanism diagnosis", "US5S": "Synthetic calibration and closure",
        }
        parts.append('<p class="citation">Research evidence: ' + " · ".join(
            source("docs/evidence.md#" + evidence.lower(), readable_sources[evidence])
            for evidence in section["sources"]) + "</p>")
        parts.append("</section>")
        sections.append("\n".join(parts))
    technical = source(study["technical"], "Complete research record")
    data = study["data"]
    details = "".join(f'<p>{public_text(paragraph, values)}</p>'
                      for paragraph in study.get("verification", []))
    appendix = (" · " + source(study["appendix"], "Technical appendix")
                if "appendix" in study else "")
    extension_data = (" · " + source(study["extension_data"], "US500 timing aggregate data")
                      if "extension_data" in study else "")
    verification = (
        '<section id="verification"><h2>Data and verification</h2>'
        '<p>The public figures can be rebuilt from released aggregates. The original '
        'market backtests require private quotes and implementations, so they cannot '
        'be independently rerun from this website.</p>'
        f'{details}<p>{technical}{appendix} · {source(data, "Published aggregate data")}{extension_data} · '
        f'{source("docs/security.md#reproduce-the-checks", "Reproduce the figures")}</p>'
        '</section>'
    )
    links.append('<li><a href="#verification">Data and verification</a></li>')
    related = " · ".join(
        f'<a href="{other_slug}.html">{escape(other["name"])}</a>'
        for other_slug, other in STUDIES.items() if other_slug != slug
    )
    article_class = ' class="study-expanded"' if study.get("expanded", False) else ""
    reading_paths = "".join(
        f'<a class="reading-path" href="#section-{route["section"]}">'
        f'<strong>{public_text(route["title"], values)}</strong>'
        f'<span>{public_text(route["description"], values)}</span></a>'
        for route in study.get("reading_paths", [])
    )
    if reading_paths:
        reading_paths = '<nav class="reading-paths" aria-label="Choose a research study">' + reading_paths + '</nav>'
    summary_title = "In 60 seconds" if study.get("quick_read") else "Decision."
    summary_paragraphs = "\n".join(
        f'<p>{public_text(paragraph, values)}</p>'
        for paragraph in study.get("quick_read", [study["decision"]])
    )
    html = f"""<nav class="crumb" aria-label="Breadcrumb"><a href="index.html#research">Studies</a>
<span aria-hidden="true"> / </span><span aria-current="page">{label}</span></nav>
<article{article_class}><div class="article-head">
<p class="kicker">Rules, results and research decisions</p>
<h1>{public_text(study["title"], values)}</h1>
<p class="lead">{public_text(study["subtitle"], values)}</p>
<div class="study-summary"><div class="decision-panel"><p><strong>{summary_title}</strong></p>
{summary_paragraphs}</div>
<div class="limitation-panel"><p><strong>Main limitation.</strong></p>
<p>{public_text(study["caveat"], values)}</p></div></div>
{reading_paths}</div><div class="article-layout">
<nav class="contents" aria-label="Article contents"><strong>In this study</strong>
<ul>{"".join(links)}</ul></nav>
<div class="reading">{"".join(sections)}{verification}</div>
</div></article>
<nav class="related" aria-label="Study navigation">{related}</nav>"""
    return shell(study["name"], html, page=slug)


CARD_EDITORIAL = {
    "orb-setup-filters": {
        "tone": "negative",
        "verdict": "Did not hold up",
        "question": "Can opening-range breakout filters survive later testing?"
    },
    "orbindex": {
        "tone": "negative",
        "verdict": "Later losses",
        "question": "Can optimized breakout timings generalize across index markets?"
    },
    "macroimpulse": {
        "tone": "negative",
        "verdict": "Execution blocked viability",
        "question": "Can news-release momentum survive real execution costs?"
    }
}

def landing(root: Path, studies: dict[str, dict[str, str]]) -> bytes:
    cards = []
    for slug, study in STUDIES.items():
        values = studies[slug]
        cover = figure(root, study["cover"], study["cover_alt"], linked=False)
        editorial = CARD_EDITORIAL[slug]
        tone = editorial["tone"]
        if tone not in {"positive", "negative", "mixed"}:
            raise ValueError("Invalid research verdict tone")
        cards.append(
            f'<article class="card"><div class="plot">{cover}</div>'
            f'<div class="card-body"><p class="verdict verdict-{tone}">'
            f'{public_text(editorial["verdict"], values)}</p>'
            f'<h3><a href="{slug}.html">'
            f'{public_text(editorial["question"], values)}</a></h3>'
            f'<p>{public_text(study["subtitle"], values)}</p>'
            f'<p>{public_text(study["decision"], values)}</p>'
            f'<p class="card-meta">{public_text(study["name"], values)}</p>'
            f'<a class="read" href="{slug}.html">Read the study '
            f'<span aria-hidden="true">→</span></a></div></article>'
        )
    body = f"""<section class="hero">
<p class="kicker">Independent systematic trading research</p>
<h1>Testing ideas against evidence</h1>
<p class="lead">Systematic trading research on robustness, validation and realistic execution. The goal is better decisions, not better-looking backtests.</p>
<p class="citation">Research by <a href="{LINKEDIN}">Andrew Vu</a></p>
</section>
<section id="research"><h2>Research library</h2><div class="cards">{"".join(cards)}</div></section>
<section class="method" id="method"><h2>How the evidence is used</h2>
<p>Historical results are not live fills. Each study distinguishes what was tested, what failed and which uncertainties remain.</p>
<nav aria-label="Methods and sources">{source("docs/empirical-methods.md", "Research methods")} {source("docs/evidence.md", "Evidence register")} {source("docs/security.md#reproduce-the-checks", "Reproduce figures")}</nav>
</section>"""
    return shell("Research library", body, page="index")


def site_artifacts(root: Path) -> dict[str, bytes]:
    ledger = json.loads((root / "data/claim-registry.json").read_text(encoding="utf-8"))
    checked = {slug: validate_study(root, slug, study, ledger)
               for slug, study in STUDIES.items()}
    artifacts = {"docs/index.html": landing(root, checked)}
    for slug, study in STUDIES.items():
        artifacts[f"docs/{slug}.html"] = article(root, slug, study, checked[slug])
    for path in site_policy.PLOT_HASHES:
        artifacts[path] = (root / FIGURE_ROOT / Path(path).name).read_bytes()
    return artifacts


if __name__ == "__main__":
    args = ArgumentParser(description=__doc__)
    args.add_argument("--write", action="store_true")
    parsed = args.parse_args()
    for name, content in site_artifacts(ROOT).items():
        output = ROOT / name
        if parsed.write:
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_bytes(content)
        elif not output.is_file() or output.read_bytes() != content:
            raise SystemExit(f"Stale site output: {name}")
