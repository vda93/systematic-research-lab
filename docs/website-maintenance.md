# Maintaining the research website

The site has two layers: public reading editions and canonical research records. The public copy is in [scripts/site_studies.py](../scripts/site_studies.py), while the detailed [ORBINDEX](../studies/orbindex.md), [news-release](../studies/news-research.md), and [ORB setup and filter](../studies/orb-setup-filters.md) articles remain canonical for scientific results. The ORB setup page is an expanded case study: readers can assess its rules, samples, matched results and limitations directly on the website.

## Editing a reading edition

Edit the study's presentation copy around the question, the actual decision, the evidence and the most consequential uncertainty. Numeric facts, including table labels, are bound to registered paragraphs of the complete studies. The renderer refuses unbound numeric claims or figures without matching source IDs.

The ORB setup and filter study also links to a [technical appendix](../studies/orb-setup-filters-appendix.md) for implementation details, missing-data conventions, and statistical limits. Its expanded reading edition includes the exact rule and sample tables, every later-tested setup, the complete matched EMA summary, fixed-trade cost sensitivity, and supplemental uncertainty. It retains the illustrative setup and a concise account of signal admission; the complete admission breakdown stays in the appendix. Preserve each figure's denominator and limits: the setup is schematic, EMA pairs overlap, and the cost curve holds the observed closes fixed.

The expanded article has a separate, explicit length budget in the rendering tests. Other studies keep their concise budgets. Its mobile contents remain visible, compact rule and sample tables fit the viewport, and wider numerical tables scroll within their own labeled regions. Preserve the existing source checks and exact asset hashes when revising layout or copy.

The reading edition groups its distinct studies in the contents and offers direct routes from the opening summary. Figures fit the desktop reading column and retain readable dimensions on narrow screens inside named, keyboard-focusable scrolling regions, with captions and links to the original SVGs. Keep decision summaries and limitations equally visible. Layout changes must preserve the article's research conclusions and distinguish a failed promotion criterion from evidence of negative expectancy.

The original ORBINDEX figures, tables and technical classifications remain in its complete record. The public page should explain potential prior exposure of the later period in ordinary language, not print internal status flags.

Regenerate and verify from the repository root using the pinned environment:

```sh
python scripts/render_site.py --write
python scripts/render_site.py
python -m coverage run scripts/reproduce.py --check
python -m coverage report
python scripts/audit_public.py --history
```

Review the generated HTML changes, claim bindings, exact release inventory, Git history audit, figures and source links before opening a PR. Check all pages on desktop and mobile, with network resources blocked to verify that the approved SVG figures remain usable offline. The website articles explain the study; the canonical records and appendix retain the complete audit trail.

The Linux browser check also runs tablet and narrow-phone viewports, verifies local navigation and figure loading, and tests keyboard access to overflowing tables and charts. Its review artifact includes a machine-readable report and overlapping screenshots covering the entire expanded article. To run the same check when Chrome is installed:

```sh
python scripts/check_site_layout.py --output .pytest_cache/site-review --capture
```

## Publishing

GitHub Pages serves `main` from `/docs`. A merge updates the public site. Review the draft PR and its hosted checks first, then verify the Pages deployment uses the merged commit. Confirm that all public studies, source links and figures work before announcing the live revision.

The ORB setup and filter reading edition also includes a distinct US500 timing-search extension. The separate aggregate JSON and deterministic SVG renderer are registered alongside the original cash-open exhibits. Retain both aggregate links, distinct sample roles and the negative verdict. The expanded article's explicit length budget accommodates both research arcs; other articles' budgets and the three-card landing page remain unchanged.
