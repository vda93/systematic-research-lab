"""Public reading editions must stay focused, source-checked and reproducible."""

from copy import deepcopy
import json
from pathlib import Path
import re
import unittest

from scripts import render_site
from scripts.site_studies import STUDIES


ROOT = Path(__file__).resolve().parents[1]


class SiteRenderingTests(unittest.TestCase):
    def test_legacy_period_charts_keep_study_boundaries_and_units(self):
        curves = json.loads((ROOT / "data/period-curves.json").read_text(encoding="utf-8"))
        for name, slug, boundary, totals in [
            ("orb-cash", "orb-setup-filters", "202506", [77.46]),
            ("orb-timing", "us500-breakout-timing", "202401", [83.06, 46.16]),
            ("orbindex", "orbindex", "202401", [200.81, 269.71, 231.07]),
            ("macro", "macroimpulse", "202301", [2733.57, 4250.48]),
        ]:
            filename = name + "-history.svg"
            page = (ROOT / "docs" / (slug + ".html")).read_text(encoding="utf-8")
            self.assertIn("plots/" + filename, page)
            self.assertGreater(page.count("<details>"), 2)
            spec = curves[filename]
            self.assertEqual(spec["boundary"], boundary)
            self.assertNotIn("OUT OF SAMPLE", spec["periods"])
            self.assertEqual(spec["periods"][-1], {"macro": "BASELINE", "orb-timing": "FROZEN TEST"}.get(name, "LATER TEST"))
            for line, total in zip(spec["series"], totals, strict=True):
                segments = line["segments"]
                self.assertEqual(segments[0][0][1], 0)
                self.assertAlmostEqual(segments[-1][-1][1], total, places=2)
                for previous, following in zip(segments, segments[1:]):
                    self.assertLess(previous[-1][0], following[0][0])
                    self.assertEqual(previous[-1][1], following[0][1])
        self.assertEqual([s[0][0] for s in curves["orb-cash-history.svg"]["series"][0]["segments"]],
                         ["202003", "202506", "202604"])
        news = curves["macro-history.svg"]
        self.assertIn("USD", news["title"])
        self.assertEqual(news["series"][1]["segments"][0][0], ["202301", 0])

    def test_selection_labels_and_reader_controls(self):
        for slug, study in STUDIES.items():
            page = (ROOT / "docs" / (slug + ".html")).read_text(encoding="utf-8")
            self.assertIn("How I judged the result", page)
            self.assertIn('<details class="mobile-contents">', page)
            self.assertNotIn("TradingBotHQ", page)
            self.assertNotIn("ORBINDEX", page)
            self.assertNotRegex(page, r"\b(P0|P3|C001|C002|D003)\b")
            self.assertEqual(page.count('href="#zoom-'), page.count('class="figure-block"'))
            self.assertEqual(page.count('class="fit-chart"'), page.count('class="figure-block"'))
            self.assertIn(study["verdict"], page)
        for name, phase in (("fx", "RETROSPECTIVE"), ("nasdaq", "RESERVED TEST"),
                            ("london", "PRIOR EXPOSURE")):
            chart = (ROOT / "docs/plots" / (name + "-history.svg")).read_text(encoding="utf-8")
            self.assertIn(phase, chart)
            self.assertNotIn("OUT OF SAMPLE", chart)

    def test_reader_guide_and_direct_chart_links(self):
        home = (ROOT / "docs/index.html").read_text(encoding="utf-8")
        self.assertLess(home.index("Research process"), home.index('<article class="card">'))
        self.assertIn("What are R and drawdown?", home)
        self.assertIn("What does the vertical line mean?", home)
        self.assertNotIn("undergraduate", home)
        process = home.split('id="method"', 1)[1].split("</section>", 1)[0]
        stages = ("01. Hypothesis formation", "02. Experimental design",
                  "03. Discovery and backtesting", "04. Out-of-sample validation",
                  "05. Robustness and post-OOS analysis", "06. Engineering and deployment")
        self.assertEqual(tuple(re.findall(r"<strong>([^<]+)</strong>", process)), stages)
        self.assertIn("Research can stop at any stage.", process)
        self.assertIn("A profitable backtest alone does not qualify a strategy for deployment.", process)
        self.assertIn("<details><summary>Research process</summary>", process)
        self.assertEqual(process.count("<details"), 1)
        self.assertLess(process.index("</summary>"), process.index(stages[0]))
        self.assertLess(process.index("qualify a strategy for deployment."), process.index("</details>"))
        self.assertNotIn("ror-retest.html", process)
        for slug in STUDIES:
            page = (ROOT / "docs" / (slug + ".html")).read_text(encoding="utf-8")
            chart, = re.findall(r'href="#fit-([^"]+-history)">Performance chart', page)
            self.assertIn('id="fit-' + chart + '"', page)
            self.assertIn('src="plots/' + chart + '.svg"', page)
            self.assertIn('href="#verification">Data and sources', page)

    def test_social_metadata_and_linkedin_identity_are_present(self):
        base = 'https://vda93.github.io/systematic-research-lab/'
        linkedin = 'https://www.linkedin.com/in/andrew-vu-4861b9191/'
        for page in ('index', *STUDIES):
            with self.subTest(page=page):
                html = (ROOT / 'docs' / f'{page}.html').read_text(encoding='utf-8')
                expected_url = base if page == 'index' else base + f'{page}.html'
                self.assertIn(f'property="og:url" content="{expected_url}"', html)
                self.assertIn(f'property="og:image" content="{base}social-preview.png"', html)
                self.assertIn('property="og:description"', html)
                self.assertIn('property="og:title"', html)
                self.assertIn('property="og:image:width" content="1200"', html)
                self.assertIn('property="og:image:height" content="630"', html)
                self.assertIn(linkedin, html)
                self.assertIn('Andrew Vu', html)

    def test_numeric_facts_are_bound_to_registered_technical_source(self):
        ledger = json.loads((ROOT / "data/claim-registry.json").read_text(encoding="utf-8"))
        for slug, study in STUDIES.items():
            with self.subTest(study=slug):
                values = render_site.validate_study(ROOT, slug, study, ledger)
                self.assertEqual(set(values), set(study["facts"]))
                for value in values.values():
                    self.assertTrue(any(value in paragraph for paragraph in
                                        (ROOT / study["technical"]).read_text(encoding="utf-8").split("\n\n")))

    def test_unreviewed_numeric_public_copy_is_rejected(self):
        with self.assertRaises(ValueError):
            render_site.public_text("Backtest returned 999.9%", {})
        ledger = json.loads((ROOT / "data/claim-registry.json").read_text(encoding="utf-8"))
        original = STUDIES["orbindex"]["facts"]["a_eur"]["value"]
        try:
            STUDIES["orbindex"]["facts"]["a_eur"]["value"] = "+€999.99"
            with self.assertRaises(ValueError):
                render_site.validate_study(ROOT, "orbindex", STUDIES["orbindex"], ledger)
        finally:
            STUDIES["orbindex"]["facts"]["a_eur"]["value"] = original

    def test_reading_editions_have_explicit_lengths_and_keep_source_links(self):
        orb = (ROOT / "docs/orbindex.html").read_text(encoding="utf-8")
        news = (ROOT / "docs/macroimpulse.html").read_text(encoding="utf-8")
        filters = (ROOT / "docs/orb-setup-filters.html").read_text(encoding="utf-8")
        # The ORB setup article includes full rules and matched results at the
        # author's request. Other studies retain their concise reading editions.
        for html, word_limit in ((orb, 1000), (news, 1000), (filters, 2800)):
            self.assertNotIn("OOS_EXPLORATORY", html)
            self.assertNotIn("POSSIBLE_PRIOR_EXPOSURE", html)
            self.assertIn("Data and verification", html)
            self.assertIn("Complete research record", html)
            self.assertNotIn('class="mark"', html)
            self.assertLess(len(re.sub(r"<[^>]+>", " ", html).split()), word_limit)
        self.assertIn("cannot be treated as a completely fresh independent test", orb)
        self.assertIn("None of the frozen portfolios was promoted", orb)
        self.assertIn("Trading Economic News", news)
        self.assertIn("Why I shelved this", news)
        self.assertIn("slippage", news)
        self.assertNotIn("MacroImpulse", news)

    def test_table_labels_keep_numeric_binding_and_escape_markup(self):
        ledger = json.loads((ROOT / "data/claim-registry.json").read_text(encoding="utf-8"))
        study = deepcopy(STUDIES["orb-setup-filters"])
        table = next(section["table"] for section in study["sections"] if "table" in section)
        table["label"] = "Unverified return 999.9%"
        with self.assertRaises(ValueError):
            render_site.validate_study(ROOT, "orb-setup-filters", study, ledger)
        table["label"] = 'Rules for {us}: "quotes" & <markup>'
        values = render_site.validate_study(ROOT, "orb-setup-filters", study, ledger)
        page = render_site.article(ROOT, "orb-setup-filters", study, values).decode()
        self.assertIn('aria-label="Rules for US500: &quot;quotes&quot; &amp; &lt;markup&gt;"', page)
        table["compact"] = "unexpected-class"
        with self.assertRaises(ValueError):
            render_site.validate_study(ROOT, "orb-setup-filters", study, ledger)

    def test_full_orbindex_record_and_verified_figures_remain(self):
        article = (ROOT / "studies/orbindex.md").read_text(encoding="utf-8")
        names = ("search", "jp-uk-heatmaps", "portfolios", "curves",
                 "economics", "forensics")
        for name in names:
            with self.subTest(panel=name):
                path = f"orbindex-{name}.svg"
                self.assertIn(f"../figures/{path}", article)
                self.assertEqual(
                    (ROOT / "figures" / path).read_bytes(),
                    (ROOT / "docs/plots" / path).read_bytes(),
                )
        self.assertEqual(sum(line.startswith("| Portfolio") or line.startswith("| Market")
                             for line in article.splitlines()), 4)
        self.assertIn("OOS_EXPLORATORY / POSSIBLE_PRIOR_EXPOSURE", article)

    def test_public_orbindex_curves_precede_economic_comparison(self):
        page = (ROOT / "docs/orbindex.html").read_text(encoding="utf-8")
        curve = 'src="plots/orbindex-curves.svg"'
        economics = 'src="plots/orbindex-economics.svg"'
        self.assertEqual(page.count(curve), 1)
        self.assertLess(page.index(curve), page.index(economics))
        self.assertIn("Quarter-end cumulative gross price R snapshots", page)
        self.assertIn("not an annualized or broker-net comparison", page)
        self.assertEqual(
            (ROOT / "docs/plots/orbindex-curves.svg").read_bytes(),
            (ROOT / "figures/orbindex-curves.svg").read_bytes(),
        )

    def test_site_outputs_and_offline_figures_are_exact(self):
        outputs = render_site.site_artifacts(ROOT)
        self.assertEqual(
            {name for name in outputs if name.endswith(".html")},
            {"docs/index.html", "docs/orbindex.html", "docs/macroimpulse.html",
             "docs/orb-setup-filters.html", "docs/ror-retest.html", "docs/noise-band-momentum.html",
             "docs/usdjpy-london-orb.html", "docs/us500-breakout-timing.html"},
        )
        for path, payload in outputs.items():
            with self.subTest(path=path):
                self.assertEqual((ROOT / path).read_bytes(), payload)
                if path.startswith("docs/plots/"):
                    self.assertEqual(
                        (ROOT / "figures" / Path(path).name).read_bytes(), payload
                    )

    def test_seven_public_studies_and_plain_english_decisions(self):
        landing = (ROOT / "docs/index.html").read_text(encoding="utf-8")
        self.assertIn("Global Index Breakouts", landing)
        self.assertIn("Trading Economic News", landing)
        self.assertIn("US Cash Open Breakouts", landing)
        self.assertEqual(landing.count('<article class="card">'), 7)
        self.assertNotIn("MacroImpulse", landing)
        self.assertNotIn("NOWICK", landing)
        self.assertNotIn("Engulfing", landing)
        self.assertIn("Main limitation.", (ROOT / "docs/orbindex.html").read_text())

    def test_plain_index_and_expanded_research(self):
        index = (ROOT / "docs/index.html").read_text(encoding="utf-8")
        self.assertNotIn("<img", index)
        for slug, year in (("ror-retest", "2024"), ("noise-band-momentum", "2025"),
                           ("usdjpy-london-orb", "2024")):
            study = STUDIES[slug]
            self.assertIn(study["name"], index)
            page = (ROOT / "docs" / (slug + ".html")).read_text(encoding="utf-8")
            self.assertIn("<details><summary>", page)
            self.assertEqual(page.count("<details"), page.count("</details>"))
            self.assertIn("PBO", page)
            self.assertIn("DSR", page)
            data = json.loads((ROOT / study["data"]).read_text(encoding="utf-8"))
            history, = [(name, spec) for name, spec in data["exhibits"].items()
                        if spec["kind"] == "history"]
            name, spec = history
            self.assertIn("plots/" + name, page)
            self.assertEqual(spec["split"], year + "-01-01")
            for series, row in zip(spec["series"], spec["results"], strict=True):
                before = max(date for date in series if date < year)
                end = max(series)
                self.assertAlmostEqual(series[before], float(row[1]), places=2)
                self.assertAlmostEqual(series[end] - series[before], float(row[2]), places=2)
                self.assertAlmostEqual(series[end], float(row[3]), places=2)

    def test_each_study_links_its_own_aggregate_data(self):
        expected = {
            "ror-retest": "data/ror-retest-public.json",
            "noise-band-momentum": "data/noise-band-momentum-public.json",
            "usdjpy-london-orb": "data/usdjpy-london-orb-public.json",
            "orbindex": "data/orbindex-public.json",
            "macroimpulse": "data/macro-public.json",
            "orb-setup-filters": "data/orb-setup-filters-public.json",
        }
        for slug, data in expected.items():
            with self.subTest(study=slug):
                page = (ROOT / "docs" / f"{slug}.html").read_text(encoding="utf-8")
                self.assertIn(f'{render_site.REPO}/blob/main/{data}', page)
                for other in set(expected.values()) - {data}:
                    self.assertNotIn(f'{render_site.REPO}/blob/main/{other}', page)
        filters = (ROOT / "docs/orb-setup-filters.html").read_text(encoding="utf-8")
        self.assertIn("studies/orb-setup-filters-appendix.md", filters)
        timing = (ROOT / "docs/us500-breakout-timing.html").read_text(encoding="utf-8")
        self.assertIn("data/us500-timing-public.json", timing)
        self.assertIn('href="us500-breakout-timing.html"', filters)
        self.assertIn('href="orb-setup-filters.html"', timing)
        self.assertNotIn('src="plots/us500-timing-', filters)
        self.assertNotIn('src="plots/orb-setup-filters-', timing)
        for panel in ("surface", "transfer", "annual", "decomposition", "passage", "benchmark", "calibration"):
            self.assertEqual(timing.count(f'src="plots/us500-timing-{panel}.svg"'), 1)

    def test_reading_paths_reject_bad_targets_and_unbound_claims(self):
        ledger = json.loads((ROOT / "data/claim-registry.json").read_text(encoding="utf-8"))
        original = STUDIES["orb-setup-filters"]
        for change in ({"section": 0}, {"section": 99}, {"section": True},
                       {"title": "Unreviewed profit 100%"}):
            with self.subTest(change=change):
                study = deepcopy(original)
                study["reading_paths"][0].update(change)
                with self.assertRaises(ValueError):
                    render_site.validate_study(ROOT, "orb-setup-filters", study, ledger)

    def test_orb_quick_read_is_short_and_source_bound(self):
        ledger = json.loads((ROOT / "data/claim-registry.json").read_text(encoding="utf-8"))
        study = deepcopy(STUDIES["orb-setup-filters"])
        values = render_site.validate_study(ROOT, "orb-setup-filters", study, ledger)
        summary = " ".join(render_site.public_text(p, values) for p in study["quick_read"])
        self.assertLessEqual(len(summary.split()), 140)
        self.assertIn("R measures returns in units of a trade", summary)
        page = (ROOT / "docs/orb-setup-filters.html").read_text(encoding="utf-8")
        self.assertEqual(page.count("<strong>Rejected</strong>"), 1)
        self.assertLess(page.index("<strong>Rejected</strong>"), page.index('class="study-links"'))
        study["quick_read"].append("Unreviewed return 999.9%")
        with self.assertRaises(ValueError):
            render_site.validate_study(ROOT, "orb-setup-filters", study, ledger)

    def test_orb_attribution_remains_in_repository_provenance(self):
        page = (ROOT / "docs/orb-setup-filters.html").read_text(encoding="utf-8")
        provenance = (ROOT / "docs/provenance.md").read_text(encoding="utf-8")
        self.assertNotIn("AI-assisted", page)
        self.assertIn("Implementation, analysis and test automation were AI-assisted.", provenance)
        self.assertIn("docs/provenance.md", page)

    def test_primary_scorecards_preserve_missingness_and_reconcile(self):
        data = json.loads((ROOT / "data/orb-primary-scorecards.json").read_text(encoding="utf-8"))
        page = (ROOT / "docs/orb-setup-filters.html").read_text(encoding="utf-8")
        self.assertIn('aria-label="Cash-open primary performance by period"', page)
        timing = (ROOT / "docs/us500-breakout-timing.html").read_text(encoding="utf-8")
        self.assertIn('aria-label="Full-day timing primary performance by period"', timing)
        for slug, index in (("orb-setup-filters", 5), ("us500-breakout-timing", 3)):
            scorecard = STUDIES[slug]["sections"][index]["table"]
            self.assertEqual(len(scorecard["rows"]), 6)
            self.assertFalse(any("Sharpe" in row[0] or "Recovery" in row[0]
                                 for row in scorecard["rows"]))
        for group in ("cash_open", "timing"):
            for row in data[group]["periods"]:
                self.assertAlmostEqual(row["mean"], row["total"] / row["n"])
                self.assertAlmostEqual(row["cost_mean"], row["cost_total"] / row["n"])
                self.assertAlmostEqual(row["win_rate_pct"], 100 * row["wins"] / row["n"])
                self.assertAlmostEqual(row["recovery"], row["total"] / row["dd"])
                self.assertIsNone(row["broker_net_profit"])
                self.assertIsNone(row["account_equity_drawdown"])
                self.assertIsNone(row["account_balance_drawdown"])
                if row["cost_daily_sd"] is not None:
                    self.assertAlmostEqual(row["cost_daily_r_sharpe"],
                        data[group]["periods_per_year"] ** 0.5 *
                        row["cost_daily_mean"] / row["cost_daily_sd"])
                else:
                    self.assertIsNone(row["cost_daily_r_sharpe"])
        for row in data["timing"]["periods"]:
            self.assertAlmostEqual(row["cost_total"], row["total"] - 0.05 * row["n"])
            self.assertAlmostEqual(row["pf"],
                row["wins"] * row["avg_win"] / (row["losses"] * row["avg_loss"]))
            self.assertAlmostEqual(row["cost_recovery"], row["cost_total"] / row["cost_dd"])
            self.assertIsNone(row["quote_dd"])
        self.assertIsNone(data["cash_open"]["periods"][1]["cost_daily_r_sharpe"])
        self.assertIsNone(data["cash_open"]["periods"][2]["payoff_ratio"])

    def test_native_account_scorecard_matches_recovered_aggregates(self):
        data = json.loads((ROOT / "data/orb-primary-scorecards.json").read_text(encoding="utf-8"))
        page = (ROOT / "docs/orb-setup-filters.html").read_text(encoding="utf-8")
        native = data["native_mt5"]
        self.assertIsNone(native["historical_broker_net_usd"])
        self.assertEqual(native["timing"]["status"], "BLOCKED_NATIVE_R1_PARITY")
        self.assertEqual([row["account_metrics"] for row in native["timing"]["periods"]], [None, None])
        cohorts = native["cash_open"]["periods"]
        self.assertEqual([cohort["period"] for cohort in cohorts], ["Discovery", "OOS A", "OOS B"])
        self.assertTrue(native["cash_open"]["independent_account_initialization"])
        self.assertEqual(cohorts[1]["incomplete_confirmation_dates"], ["2025-10-16"])
        self.assertEqual((cohorts[1]["supported_days"], cohorts[1]["eligible_days"]), (186, 187))
        table_start = page.index('aria-label="Cash-open MT5 account performance"')
        table = page[table_start:page.index("</table>", table_start)]
        self.assertEqual(table.count("<tbody>"), 1)
        self.assertEqual(table.split("<tbody>")[1].count("<tr>"), 4)
        for cohort, price_r in zip(cohorts, data["cash_open"]["periods"], strict=True):
            row = cohort["account_metrics"]
            trades = row["total_trades"]
            net = row["total_net_profit_usd"]
            gross_win, gross_loss = row["gross_profit_usd"], abs(row["gross_loss_usd"])
            self.assertEqual(trades, price_r["n"])
            self.assertEqual(row["total_trading_deals"], 2 * trades)
            self.assertEqual(row["winning_trades"] + row["losing_trades"], trades)
            self.assertAlmostEqual(net, gross_win - gross_loss, places=2)
            self.assertAlmostEqual(net, sum(row[f"recorded_{key}_usd"]
                for key in ("profit", "commission", "swap", "fee")), places=2)
            self.assertAlmostEqual(row["profit_factor"], gross_win / gross_loss, places=2)
            self.assertAlmostEqual(row["expected_payoff_usd"], net / trades, places=2)
            self.assertAlmostEqual(row["mt5_recovery_factor"], net / row["equity_dd_maximal_usd"], places=2)
            self.assertAlmostEqual(row["realised_cash_reward_risk"],
                (gross_win / row["winning_trades"]) / (gross_loss / row["losing_trades"]), places=4)
        rows = table.split("<tbody>")[1].split("</tr>")[:4]
        for i, cohort in enumerate(cohorts, start=2):
            row = cohort["account_metrics"]
            expected = (
                f'${row["total_net_profit_usd"]:.2f}', f'{row["profit_factor"]:.2f}',
                f'${row["expected_payoff_usd"]:.2f}',
                f'${row["equity_dd_maximal_usd"]:.2f} ({row["equity_dd_at_maximal_pct"]:.2f}%)',
            )
            self.assertEqual(tuple(item.split("<td>")[i].split("</td>")[0] for item in rows), expected)

    def test_dense_figures_have_keyboard_accessible_scroll_regions(self):
        for slug in STUDIES:
            with self.subTest(study=slug):
                page = (ROOT / "docs" / f"{slug}.html").read_text(encoding="utf-8")
                figures = page.count('<figure class="figure-block">')
                self.assertGreater(figures, 0)
                self.assertEqual(page.count('class="figure-scroll" tabindex="0" aria-label="Figure: '), figures)
                self.assertEqual(page.count('<figcaption>'), figures)
                self.assertEqual(page.count('Open full-size figure</a>'), figures)


if __name__ == "__main__":
    unittest.main()
