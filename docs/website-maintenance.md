# Maintaining the research website

The [study index](../studies/README.md) maps each article to its technical record, data and sources. Edit the [website copy](../scripts/site_studies.py) and regenerate the pages. Keep the titles, order and links in the [repository homepage](../README.md) in sync.

## Reviewing an article

Describe the rule, the selection process and what happened on later dates. State which costs the model includes, when the rules were frozen and whether related work had used the dates before. Explain what led to the decision and what remains uncertain.

Check every quantitative paragraph against the [evidence register](evidence.md) before updating the [claim registry](../data/claim-registry.json). Bind figures and numeric statements to their sources. Keep illustrative prices separate from historical observations and distinguish public calculations from private report results.

Keep the cash open and timing results separate even though they share a [technical appendix](../studies/orb-setup-filters-appendix.md). Preserve the original denominators, including overlapping filter pairs and fixed trades in cost scenarios.

## Checking the build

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
