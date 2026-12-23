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
from scripts.research_figures import period_chart, render as render_exhibit
from srl.claims import digest, quantitative_blocks


REPO = "https://github.com/vda93/systematic-research-lab"
FIGURE_ROOT = "figures/"
SITE_ROOT = "https://vda93.github.io/systematic-research-lab/"
LINKEDIN = "https://www.linkedin.com/in/andrew-vu-4861b9191/"
SOCIAL_PREVIEW = SITE_ROOT + "social-preview.png"
META = {
    'ror-retest': ('FX Opening Range Breakouts | Andrew Vu', 'Two long-only opening-range breakout portfolios trade USDJPY and AUDJPY. The portfolio with the higher historical return fell behind in the later comparison.'),
    'noise-band-momentum': ('Noise Band Momentum | Andrew Vu', 'The same S&P and Nasdaq momentum rules were tested on Vantage and Exness quotes. Higher trading costs left both results dependent on a handful of large wins.'),
    'usdjpy-london-orb': ('London Breakout · USDJPY | Andrew Vu', 'A USDJPY morning breakout tested across two historical samples. Ten winning trades accounted for nearly all the later profit.'),
    "index": ("Systematic Trading Research | Andrew Vu",
              "Robustness, validation and execution in systematic trading research. Selected studies by Andrew Vu."),
    "us500-breakout-timing": ("US500 Breakout Timing | Andrew Vu",
                              "I varied the start of the opening range, then tested the shortlist on later dates."),
    "orbindex": ("Global Index Breakouts | Andrew Vu",
                 "Why three German index portfolios lost money at fixed trade sizes, even though two gained in units of risk."),
    "macroimpulse": ("Trading Economic News | Andrew Vu",
                      "Why I stopped trading news releases even though the historical test made money."),
    "orb-setup-filters": ("Opening-Range Breakout | Filters and Later Performance",
                          "How trend and volatility filters performed on US index breakouts after the cash open."),
}


def source(path: str, label: str) -> str:
    return f'<a href="{REPO}/blob/main/{escape(path, quote=True)}">{escape(label)}</a>'


def display_names(text: str) -> str:
    """Retain original identifiers in the evidence records and use descriptive labels for readers."""
    return (text.replace(" (P0)", "").replace(" (P3)", "")
            .replace("in P0 and three in P3", "in the baseline and three in the alternative")
            .replace("P0 added", "the baseline added").replace("P3 added", "the alternative added")
            .replace("P3 led historically. P0 led", "The alternative led historically. The baseline led")
            .replace("P0", "Baseline").replace("P3", "Alternative")
            .replace("Three-way challenger", "Three-rule alternative")
            .replace("Two-way baseline", "Two-rule baseline")
            .replace("The challenger", "The alternative")
            .replace("experiment, D003, asks", "experiment asks")
            .replace("D003 synchronized", "Synchronized")
            .replace("C001 discovery and C002 chronological evaluation", "Discovery and chronological evaluation")
            .replace("US Index Breakout Timing", "US500 Breakout Timing"))


def public_text(template: str, facts: dict[str, str]) -> str:
    """Only verified numeric placeholders may introduce digits into website prose."""
    if re.search(r"\d", template):
        raise ValueError(f"Unbound numeric claim in public copy: {template[:75]}")
    try:
        return escape(display_names(template.format_map(facts)), quote=True)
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
        if "detail" in section:
            public_text(section["label"], values)
            for note in section["detail"]:
                public_text(note, values)
        for paragraph in section["paragraphs"]:
            public_text(paragraph, values)
        public_text(section["heading"], values)
        if "chapter" in section:
            public_text(section["chapter"], values)
        if "caption" in section:
            public_text(section["caption"], values)
        for table_key in ("table", "supplemental_table"):
            if table_key not in section:
                continue
            table = section[table_key]
            if "intro" in table:
                public_text(table["intro"], values)
            if "label" in table:
                public_text(table["label"], values)
            if "compact" in table and not isinstance(table["compact"], bool):
                raise ValueError(f"Invalid table layout in {slug}")
            for row in [section["table"]["heading"], *section["table"]["rows"]]:
                for cell in row:
                    public_text(cell, values)
    for key in ("name", "title", "subtitle", "decision", "caveat", "market", "scope", "verdict", "primary", "limits"):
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
    if not linked:
        return img
    target = "zoom-" + Path(name).stem
    return f'<a class="chart" href="#{target}">{img}</a>'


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
<title>{escape(title)} | Andrew Vu</title>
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
<footer><div class="shell foot"><span>Andrew Vu · Systematic trading research</span>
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
        if section.get("paper"):
            parts.append('<p><a href="https://concretumgroup.com/wp-content/uploads/2026/02/Beat-the-Market.pdf">'
                         'Beat the Market: An Effective Intraday Momentum Strategy for S&amp;P500 ETF (SPY) (PDF)</a>'
                         ' · <a href="https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4824172">SSRN</a></p>')
        if "detail" in section:
            parts.append(f'<details><summary>{public_text(section["label"], values)}</summary>')
            parts.extend(f'<p>{public_text(note, values)}</p>' for note in section["detail"])
            if not section.get("fold"):
                parts.append("</details>")
        for table_key in ("table", "supplemental_table"):
            if table_key not in section:
                continue
            table = section[table_key]
            table_label = public_text(table.get("label", section["heading"]), values)
            table_class = ' class="compact-table"' if table.get("compact", False) else ""
            if "intro" in table:
                parts.append(f'<h3>{table_label}</h3>')
                parts.append(f'<p>{public_text(table["intro"], values)}</p>')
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
        if section.get("fold"):
            parts.append("</details>")
        if "figure" in section:
            stem = Path(section["figure"]).stem
            parts.append('<figure class="figure-block">')
            parts.append(f'<span id="fit-{stem}"></span>')
            parts.append('<p class="figure-note">Tap to enlarge, then swipe across the chart.</p>')
            parts.append(f'<section class="figure-scroll" tabindex="0" aria-label="Figure: {heading}" id="zoom-{stem}">')
            parts.append(figure(root, section["figure"], section["alt"]))
            parts.append('</section>')
            parts.append(f'<a class="fit-chart" href="#fit-{stem}">Fit chart to screen</a>')
            parts.append(f'<figcaption>{public_text(section["caption"], values)} '
                         f'<a href="plots/{section["figure"]}">Open full-size figure</a></figcaption></figure>')
        if section.get("figure", "").endswith("-history.svg"):
            parts.append('<p><a href="index.html#evidence">How to read the chart</a></p>')
        parts.append("</section>")
        sections.append("\n".join(parts))
    technical = source(study["technical"], "Complete research record")
    data = study["data"]
    details = "".join(f'<p>{public_text(paragraph, values)}</p>'
                      for paragraph in study.get("verification", []))
    if study.get("topic"):
        details += "<p>" + source("docs/evidence.md#" + study["sections"][0]["sources"][0].lower(),
                                  "Evidence register") + "</p>"
    else:
        readable_sources = {
            "RROR": "Portfolio comparison and extension", "NBM": "Paired account replays",
            "LORB": "London breakout evaluation",
            "IX1": "Timing search", "IX2": "Portfolio simulation",
            "IX3": "Later-period results", "IX4": "Follow-up analysis",
            "B10": "Sequential reversals", "B08": "Execution rules", "B09": "Historical baseline",
            "ORBF1": "Discovery and filter comparisons", "ORBF2": "Later historical evaluation",
            "ORBN1": "MT5 report recovery",
            "US5D": "US500 timing discovery", "US5O": "Frozen later evaluation",
            "US5M": "Failure-mechanism diagnosis", "US5S": "Synthetic calibration and closure",
        }
        references = dict.fromkeys(ref for part in study["sections"] for ref in part["sources"])
        details += "<details><summary>Evidence by research step</summary><p>" + " · ".join(
            source("docs/evidence.md#" + ref.lower(), readable_sources[ref]) for ref in references
        ) + "</p><p>" + source("data/period-curves.json", "Cumulative chart data") + "</p></details>"
    appendix = (" · " + source(study["appendix"], "Technical appendix")
                if "appendix" in study else "")
    extension_data = (" · " + source(study["extension_data"], "US500 timing aggregate data")
                      if "extension_data" in study else "")
    verification = (
        '<section id="verification"><h2>Data and verification</h2>'
        '<p>You can rebuild the charts from the published data. To rerun the backtests, you’d also need the private quotes and strategy code.</p>'
        f'{details}<p>{technical}{appendix} · {source(data, "Published aggregate data")}{extension_data} · '
        f'{source("docs/security.md#reproduce-the-checks", "Reproduce the figures")}</p>'
        '</section>'
    )
    links.append('<li><a href="#verification">Data and verification</a></li>')
    related = " · ".join(
        f'<a href="{other_slug}.html">{escape(display_names(other["name"]))}</a>'
        for other_slug, other in STUDIES.items() if other_slug != slug
    )
    article_class = ' class="study-expanded"' if study.get("expanded", False) else ""
    # Link to the chart itself, even if its section starts with a long rules table.
    history, = (Path(item["figure"]).stem for item in study["sections"]
                if item.get("figure", "").endswith("-history.svg"))
    rules = 2 if slug in {"macroimpulse", "orb-setup-filters", "noise-band-momentum"} else 1
    reading_paths = (
        '<nav class="study-links" aria-label="Study shortcuts">'
        f'<a href="#section-{rules}">Trading rules</a>'
        f'<a href="#fit-{history}">Performance chart</a>'
        '<a href="#verification">Data and sources</a></nav>'
    )
    extra_links = "".join(
        f'<li><a href="#section-{route["section"]}">{public_text(route["title"], values)}'
        f' · {public_text(route["description"], values)}</a></li>'
        for route in study.get("reading_paths", [])
    )
    summary_title = public_text(study["verdict"], values)
    companion = ""
    if slug == "orb-setup-filters":
        # Preserve incoming anchors from the original combined article.
        moved = "".join(f'<span id="section-{i}"></span>' for i in range(8, 16))
        companion = (f'<section>{moved}<h2>Looking for the timing study?</h2>'
                     '<p><a href="us500-breakout-timing.html">US500 Breakout Timing</a> covers the '
                     'full trading day, the frozen shortlist and the follow-up tests.</p></section>')
    elif slug == "us500-breakout-timing":
        companion = ('<section><h2>Related experiment</h2><p>'
                     '<a href="orb-setup-filters.html">US Cash Open Breakouts</a> tests trend and '
                     'volatility filters at the opening bell.</p></section>')
    contents = "".join(links)

    summary_paragraphs = "\n".join(
        f'<p>{public_text(paragraph, values)}</p>'
        for paragraph in study.get("quick_read", [study["decision"]])
    )
    html = f"""<nav class="crumb" aria-label="Breadcrumb"><a href="index.html#research">Studies</a>
<span aria-hidden="true"> / </span><span aria-current="page">{label}</span></nav>
<article{article_class}><div class="article-head">
<p class="study-meta">{public_text(study["market"], values)} · {public_text(study["scope"], values)}</p>
<h1>{public_text(study["title"], values)}</h1>
<p class="lead">{public_text(study["subtitle"], values)}</p>
<div class="study-summary"><div class="decision-panel"><p><strong>{summary_title}</strong></p>
{summary_paragraphs}</div>
<div class="limitation-panel"><p><strong>Main limitation.</strong></p>
<p>{public_text(study["caveat"], values)}</p></div></div>
<details><summary>What I checked</summary>
<p>{public_text(study["primary"], values)}</p><p>{public_text(study["limits"], values)}</p>
{"<ul>" + extra_links + "</ul>" if extra_links else ""}</details>
{reading_paths}</div><div class="article-layout">
<nav class="contents" aria-label="Article contents"><strong>In this study</strong>
<ul>{contents}</ul></nav>
<details class="mobile-contents"><summary>In this study</summary><ul>{contents}</ul></details>
<div class="reading">{"".join(sections)}{companion}{verification}</div>
</div></article>
<nav class="related" aria-label="Study navigation">{related}</nav>"""
    return shell(display_names(study["name"]), html, page=slug)


def landing(root: Path, studies: dict[str, dict[str, str]]) -> bytes:
    summaries = {
        "ror-retest": "Buying on a schedule earned more than waiting for a breakout. The biggest drop from peak to trough on closed trades was nearly four times as deep.",
        "noise-band-momentum": "The Nasdaq rule still made money on dates I’d set aside. Across the full test, a one-second delay cost about a third of the gain.",
        "usdjpy-london-orb": "Take out the ten biggest wins and almost all the profit from the later USDJPY test disappears.",
        "orb-setup-filters": "Every buy-only setup I took forward lost money in both later tests. One rule that also sold short kept a small gain after commission.",
        "us500-breakout-timing": "I tried starting the range at different times throughout the day. After costs, none of the shortlisted rules passed the test for a positive average return.",
        "orbindex": "Two German portfolios gained in units of risk. When I kept the number of contracts fixed, all three lost money.",
        "macroimpulse": "The backtest assumed I could trade at the quoted prices. Around news releases, I often couldn’t.",
    }
    cards = []
    for slug, study in STUDIES.items():
        cards.append(
            f'<article class="card"><div><h3><a href="{slug}.html">'
            f'{public_text(study["name"], studies[slug])}</a></h3>'
            f'<p class="study-meta">{escape(study["market"])} · {escape(study["verdict"])}</p></div>'
            f'<p>{public_text(summaries[slug], {})}</p></article>'
        )
    body = f"""<section class="intro" id="about">
<h1>Systematic trading research</h1>
<p>I test short-term trading ideas in currencies and stock indices. Each study follows a rule from its first backtest to the point where I decided to keep testing or stop.</p>
<nav aria-label="Research links"><a href="#research">Browse studies</a>
<a href="#evidence">Reading the charts</a><a href="{LINKEDIN}">LinkedIn</a></nav>
</section>
<section id="method" class="method"><details><summary>Research process</summary>
<p><strong>01. Hypothesis formation</strong></p>
<p>I start with a pattern I’ve seen in prices, a paper or an existing strategy. Why might it persist, and what result would convince me I’m wrong?</p>
<p><strong>02. Experimental design</strong></p>
<p>Before I look at profits, I decide what to trade, when to enter and exit, how much to risk and what the rule has to beat. I set the test dates and costs, then check the data and make sure the code takes the trades I intended.</p>
<p><strong>03. Discovery and backtesting</strong></p>
<p>I replay trades on historical quotes, tick by tick where possible. If one setting stands out, I try nearby settings and check which market conditions account for the gains.</p>
<p><strong>04. Out-of-sample validation</strong></p>
<p>I freeze the rules before testing them on later dates. Where possible, I set those dates aside from the start. If I’ve seen them in related work, I say so. I check what’s left after costs.</p>
<p><strong>05. Robustness and post-OOS analysis</strong></p>
<p>Could a random rule have done as well? Did a few trades carry the result? I use different checks for different questions, including placebos, permutations, Monte Carlo simulations and block bootstraps. I also use the Probability of Backtest Overfitting (PBO) and Deflated Sharpe Ratio (DSR) to assess how much trying multiple settings might have influenced the result.</p>
<p><strong>06. Engineering and deployment</strong></p>
<p>If the results justify more work, I check whether the trading software and the backtest agree on individual trades. I also test how the software handles broker restrictions, rejected orders, portfolio risk limits and restarts.</p>
<p><em>Research can stop at any stage. A profitable backtest alone does not qualify a strategy for deployment.</em></p>
</details></section>
<section id="research"><h2>Studies</h2>{"".join(cards)}</section>
<section class="method" id="evidence"><h2>Reading the results</h2>
<p>The charts show simulated trades. The details below each result explain which dates counted, what the trades cost in the model and where the data fell short.</p>
<details><summary>What does the vertical line mean?</summary>
<p>The date tells you when the sample changed. The label tells you what I knew at the time. I held reserved dates back during development. I may have seen other dates in related work. In a retrospective comparison, I already knew the results when I chose the portfolios. The news chart starts from zero twice because it shows separate tests.</p>
</details>
<details><summary>What are R and drawdown?</summary>
<p>One R is the amount at risk when a trade opens. A gain of one R means the trade earned as much as it initially risked. A portfolio can gain in R and lose money if the losing trades risk more dollars. For portfolios that share a risk budget, I report results in budget-R.</p>
<p>Drawdown is the drop from an earlier peak. A chart built from closed trades misses losses while trades are open. Monthly and quarterly charts can also hide a fall and recovery between two points.</p>
</details>
<details><summary>How do I check whether a result could be luck?</summary>
<p>Try enough settings and some will look good by chance. I check how often a random rule does as well, or whether the best settings still rank well on other dates. When nearby days tend to move together, I resample them in blocks. These checks use data I’ve already seen. A revised rule still needs a fresh test.</p>
</details>
<nav aria-label="Methods and sources">{source("docs/empirical-methods.md", "Research methods")} {source("docs/evidence.md", "Evidence register")} {source("docs/security.md#reproduce-the-checks", "Reproduce figures")}</nav>
</section>"""
    return shell("Research library", body, page="index")


def comparison_chart(payload: dict) -> bytes:
    """Render two series using only the rounded values in the published table."""
    columns = payload["columns"][1:]
    rows = payload["rows"]
    series = [(label, rows[index][1:]) for label, index in payload["chart_rows"]]
    values = [float(cell.replace(",", "")) for _, cells in series for cell in cells]
    floor = min(0, min(values))
    scale = 450 / (max(values) - floor)
    origin = 218 - floor * scale
    height = 90 + len(series) * 70
    title = escape(payload["chart_title"])
    colors = ("#224fc5", "#14665d")
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 {height}" role="img">',
           f'<title>{title}</title><rect width="780" height="{height}" fill="white"/>',
           '<g font-family="sans-serif" fill="#111c31" font-size="14">',
           f'<text x="14" y="24" font-size="18">{title}</text>']
    for j, column in enumerate(columns):
        x = 16 + j * 180
        svg.append(f'<rect x="{x}" y="40" width="12" height="12" fill="{colors[j]}"/>'
                   f'<text x="{x + 18}" y="51">{escape(display_names(column))}</text>')
    svg.append(f'<path d="M{origin:.2f} 64V{height - 14}" stroke="#718098"/>')
    for i, (label, cells) in enumerate(series):
        y = 75 + i * 70
        svg.append(f'<text x="14" y="{y + 23}">{escape(label)}</text>')
        for j, cell in enumerate(cells):
            width = float(cell.replace(",", "")) * scale
            left = origin + min(0, width)
            top = y + j * 24
            svg.append(f'<rect x="{left:.2f}" y="{top}" width="{abs(width):.2f}" height="15" fill="{colors[j]}"/>'
                       f'<text x="{left + abs(width) + 7:.2f}" y="{top + 13}">{escape(cell)}</text>')
    return ("".join(svg) + "</g></svg>\n").encode()


def site_artifacts(root: Path) -> dict[str, bytes]:
    ledger = json.loads((root / "data/claim-registry.json").read_text(encoding="utf-8"))
    checked = {slug: validate_study(root, slug, study, ledger)
               for slug, study in STUDIES.items()}
    artifacts = {"docs/index.html": landing(root, checked)}
    for slug, study in STUDIES.items():
        artifacts[f"docs/{slug}.html"] = article(root, slug, study, checked[slug])
        if study.get("topic"):
            data = json.loads((root / study["data"]).read_text(encoding="utf-8"))
            table = next(s["table"] for s in study["sections"] if s.get("primary_results"))
            cells = [[cell.format_map(checked[slug]) for cell in row]
                     for row in [table["heading"], *table["rows"]]]
            if cells != [data["columns"], *data["rows"]]:
                raise ValueError(f"Aggregate mismatch for {slug}")
            artifacts[FIGURE_ROOT + study["cover"]] = comparison_chart(data)
            for filename, spec in data["exhibits"].items():
                artifacts[FIGURE_ROOT + filename] = render_exhibit(spec)
    curves = json.loads((root / "data/period-curves.json").read_text(encoding="utf-8"))
    for filename, spec in curves.items():
        artifacts[FIGURE_ROOT + filename] = period_chart(spec)
    for path in site_policy.PLOT_HASHES:
        original = FIGURE_ROOT + Path(path).name
        artifacts[path] = artifacts[original] if original in artifacts else (root / original).read_bytes()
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
