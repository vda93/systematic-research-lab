"""Curated, source-bound reading editions; complete research remains in studies/*.md."""

from __future__ import annotations

import json

STUDIES = json.loads(r"""{
  "orb-setup-filters": {
    "name": "ORB Setup and Filters",
    "title": "Opening-range breakouts, tested beyond discovery",
    "technical": "studies/orb-setup-filters.md",
    "appendix": "studies/orb-setup-filters-appendix.md",
    "data": "data/orb-setup-filters-public.json",
    "cover": "orb-setup-filters-comparison.svg",
    "cover_alt": "The same four opening-range setups compared on average gross risk units per close in discovery and two later historical cohorts",
    "subtitle": "Two US index breakout studies: cash-open filters and a full-day timing search. What the historical results showed, what the follow-up could establish, and why no candidate was promoted.",
    "decision": "No candidate promoted. Cash-open tests weakened in later history. The separate timing study did not meet its promotion criterion and was closed with the cause of its deterioration still unresolved.",
    "caveat": "Both studies use retrospective historical samples with coverage or prior-exposure limitations, not live forward tests. The EMA extension has no qualified later result; the timing replay does not establish broker-net performance.",
    "facts": {
      "range": {
        "value": "15",
        "source": "ORBF1"
      },
      "open": {
        "value": "09:30",
        "source": "ORBF1"
      },
      "target": {
        "value": "1.5",
        "source": "ORBF1"
      },
      "configurations": {
        "value": "48",
        "source": "ORBF1"
      },
      "us": {
        "value": "US500",
        "source": "ORBF1"
      },
      "tech": {
        "value": "USTEC",
        "source": "ORBF1"
      },
      "discovery_mean": {
        "value": "+0.187",
        "source": "ORBF1"
      },
      "a_mean": {
        "value": "+0.063",
        "source": "ORBF2"
      },
      "b_mean": {
        "value": "+0.056",
        "source": "ORBF2"
      },
      "closes": {
        "value": "114",
        "source": "ORBF2"
      },
      "scenario_total": {
        "value": "+5.32",
        "source": "ORBF2"
      },
      "extra_cost": {
        "value": "0.025",
        "source": "ORBF2"
      },
      "stressed_total": {
        "value": "-0.38",
        "source": "ORBF2"
      },
      "contrasts": {
        "value": "27",
        "source": "ORBF1"
      },
      "ema_pairs": {
        "value": "24",
        "source": "ORBF1"
      },
      "break_even": {
        "value": "0.0233",
        "source": "ORBF2"
      },
      "timeframe": {
        "value": "M15",
        "source": "ORBF1"
      },
      "short_range": {
        "value": "5",
        "source": "ORBF1"
      },
      "long_range": {
        "value": "30",
        "source": "ORBF1"
      },
      "or_short": {
        "value": "OR5",
        "source": "ORBF1"
      },
      "or_reference": {
        "value": "OR15",
        "source": "ORBF1"
      },
      "or_long": {
        "value": "OR30",
        "source": "ORBF1"
      },
      "confirmation": {
        "value": "10:00",
        "source": "ORBF1"
      },
      "long_confirmation": {
        "value": "10:15",
        "source": "ORBF1"
      },
      "last_start": {
        "value": "11:45",
        "source": "ORBF1"
      },
      "last_close": {
        "value": "12:00",
        "source": "ORBF1"
      },
      "atr": {
        "value": "ATR(1344)",
        "source": "ORBF1"
      },
      "atr_band": {
        "value": "[1.25, 3.0]",
        "source": "ORBF1"
      },
      "ema": {
        "value": "EMA200",
        "source": "ORBF1"
      },
      "us_discovery_dates": {
        "value": "1 March 2020 through 31 March 2025",
        "source": "ORBF1"
      },
      "tech_discovery_dates": {
        "value": "1 March 2020 through 28 February 2025",
        "source": "ORBF1"
      },
      "off_grid": {
        "value": "715",
        "source": "ORBF1"
      },
      "signals": {
        "value": "1,890",
        "source": "ORBF1"
      },
      "admitted": {
        "value": "377",
        "source": "ORBF1"
      },
      "pairs_per_market": {
        "value": "12",
        "source": "ORBF1"
      },
      "us_pf_counts": {
        "value": "5 / 6 / 1",
        "source": "ORBF1"
      },
      "tech_pf_counts": {
        "value": "11 / 1 / 0",
        "source": "ORBF1"
      },
      "us_daily_counts": {
        "value": "2 / 10",
        "source": "ORBF1"
      },
      "tech_daily_counts": {
        "value": "6 / 6",
        "source": "ORBF1"
      },
      "us_drawdown_counts": {
        "value": "12 / 0 / 0",
        "source": "ORBF1"
      },
      "tech_drawdown_counts": {
        "value": "8 / 3 / 1",
        "source": "ORBF1"
      },
      "reference_is_mean": {
        "value": "+0.163",
        "source": "ORBF1"
      },
      "reference_is_count": {
        "value": "322",
        "source": "ORBF1"
      },
      "long_atr_is_mean": {
        "value": "+0.245",
        "source": "ORBF1"
      },
      "long_atr_is_count": {
        "value": "211",
        "source": "ORBF1"
      },
      "primary_is_count": {
        "value": "377",
        "source": "ORBF1"
      },
      "short_is_mean": {
        "value": "+0.238",
        "source": "ORBF1"
      },
      "short_is_count": {
        "value": "240",
        "source": "ORBF1"
      },
      "a_dates": {
        "value": "1 June 2025 through 28 February 2026",
        "source": "ORBF2"
      },
      "b_dates": {
        "value": "1 April through 31 October 2026",
        "source": "ORBF2"
      },
      "a_sessions": {
        "value": "187",
        "source": "ORBF2"
      },
      "b_sessions": {
        "value": "148",
        "source": "ORBF2"
      },
      "excluded_month": {
        "value": "March 2026",
        "source": "ORBF2"
      },
      "reference_a_mean": {
        "value": "-0.110",
        "source": "ORBF2"
      },
      "reference_a_count": {
        "value": "65",
        "source": "ORBF2"
      },
      "reference_b_mean": {
        "value": "-0.005",
        "source": "ORBF2"
      },
      "reference_b_count": {
        "value": "35",
        "source": "ORBF2"
      },
      "long_atr_a_mean": {
        "value": "-0.013",
        "source": "ORBF2"
      },
      "long_atr_a_count": {
        "value": "41",
        "source": "ORBF2"
      },
      "long_atr_b_mean": {
        "value": "-0.045",
        "source": "ORBF2"
      },
      "long_atr_b_count": {
        "value": "26",
        "source": "ORBF2"
      },
      "primary_a_count": {
        "value": "74",
        "source": "ORBF2"
      },
      "primary_b_count": {
        "value": "40",
        "source": "ORBF2"
      },
      "short_a_mean": {
        "value": "-0.234",
        "source": "ORBF2"
      },
      "short_a_count": {
        "value": "54",
        "source": "ORBF2"
      },
      "short_b_mean": {
        "value": "-0.142",
        "source": "ORBF2"
      },
      "short_b_count": {
        "value": "29",
        "source": "ORBF2"
      },
      "scenario_mean": {
        "value": "+0.047",
        "source": "ORBF2"
      },
      "daily_mean": {
        "value": "+0.0120",
        "source": "ORBF2"
      },
      "interval_level": {
        "value": "95%",
        "source": "ORBF2"
      },
      "daily_lower": {
        "value": "-0.0573",
        "source": "ORBF2"
      },
      "daily_upper": {
        "value": "+0.0870",
        "source": "ORBF2"
      },
      "timing_claim_a": {
        "value": "Part II: a separate US500 timing study",
        "source": "US5D"
      },
      "timing_claim_b": {
        "value": "I next tested whether time of day itself carried a repeatable breakout advantage. This is a different rule set from the cash-open filter tests above. It uses a Bid opening range, completed M5 breakout logic with frozen first-bar and market-versus-retest rules, a midpoint stop, and a structural target one range width beyond the broken boundary. Entry expires two hours after the range ends; open positions and pending orders can block subsequent anchors. No forced midnight exit.",
        "source": "US5D"
      },
      "timing_claim_c": {
        "value": "The fixed design was 96 New York quarter-hour anchors, opening ranges of 5, 15, 30 and 60 minutes, and LONG, SHORT or BOTH: 1,152 configurations. Discovery ran from 1 February 2020 to 30 November 2023, with December reserved for existing exposure. The Python quote-side replay consumed 32,405,629 ordered Exness observations. This is a price-space model, not qualified native execution or all-in broker economics.",
        "source": "US5D"
      },
      "timing_claim_d": {
        "value": "Bid highs and lows; 5, 15, 30 or 60 minutes",
        "source": "US5D"
      },
      "timing_claim_e": {
        "value": "Frozen first-bar and completed M5 logic; market or boundary retest",
        "source": "US5D"
      },
      "timing_claim_f": {
        "value": "All 1,152 cells reached a terminal disposition: 1,137 valid and 15 scientific-invalid. Valid means the result passed the recorded replay checks; it does not establish complete historical quotes or qualified native execution. Within the valid group, 36 had no completed trades or opening quotes. There were 171 positive raw total price-R cells and only 54 remained positive after an illustrative 0.05R extra debit per trade.",
        "source": "US5D"
      },
      "timing_claim_g": {
        "value": "I looked for neighbouring settings, not a single attractive peak. Each rectangle consisted of three consecutive clock anchors and two adjacent range lengths in the same direction. All members had to meet the trade-count, profit-factor and annual-stability screen. There were 82 individually passing cells, but none of the 846 rectangles passed in full.",
        "source": "US5D"
      },
      "timing_claim_h": {
        "value": "The union of the descriptive screen and sufficiently traded extra-cost survivors, plus a negative comparison control, produced 93 frozen identities. The sole primary was 09:45 NY OR60 LONG. The later New York origins were 1 January 2024 to 30 September 2026, with October burnoff. Related US500 strategies had already inspected some of this history, so this was historical OOS relative to discovery, not a globally untouched holdout.",
        "source": "US5O"
      },
      "timing_claim_i": {
        "value": "All 93 completed. Raw mean R/trade declined in 86; 23 retained positive raw totals and only 3 stayed positive after the 0.05R debit. Of 76 inference-eligible cells, none passed even an unadjusted positive-mean test at the five-percent level (minimum marginal p = 0.2733). None survived the frozen Holm correction. Ineligible cells remain visible.",
        "source": "US5O"
      },
      "timing_claim_j": {
        "value": "The primary fell from +70.57R on 418 discovery closes to +12.49R on 320 later closes. After the illustrative 0.05R debit, the total moved from +49.67R to -3.51R. The primary endpoint was the later mean per nominal New York origin date, not per executed trade: -0.00350R, with reported 95% block-bootstrap interval [-0.04048, +0.03384] R per origin and Holm p equal to one. The interval spans gains and losses; it does not establish negative expectancy.",
        "source": "US5O"
      },
      "timing_claim_k": {
        "value": "Both fixed-weight baskets lost after the debit (-25.82R and -45.00R). These are weighted sums of standalone ledgers, not shared-account execution. No exploratory survivor was promoted.",
        "source": "US5O"
      },
      "timing_claim_l": {
        "value": "418",
        "source": "US5O"
      },
      "timing_claim_m": {
        "value": "320",
        "source": "US5O"
      },
      "timing_claim_n": {
        "value": "+70.57R",
        "source": "US5O"
      },
      "timing_claim_o": {
        "value": "+12.49R",
        "source": "US5O"
      },
      "timing_claim_p": {
        "value": "After 0.05R per trade",
        "source": "US5O"
      },
      "timing_claim_q": {
        "value": "+49.67R",
        "source": "US5O"
      },
      "timing_claim_r": {
        "value": "-3.51R",
        "source": "US5O"
      },
      "timing_claim_s": {
        "value": "45.22%",
        "source": "US5O"
      },
      "timing_claim_t": {
        "value": "40.00%",
        "source": "US5O"
      },
      "timing_claim_u": {
        "value": "I reconciled the original ledgers rather than retune the strategy. Winning closes fell from 189/418 (45.22%) to 128/320 (40.00%), with no breakevens. Target and stop classifications matched those signs. Signal and fill rates per calendar date rose, while average winning and losing magnitudes changed little.",
        "source": "US5M"
      },
      "timing_claim_v": {
        "value": "A symmetric expectancy decomposition attributes -0.13783R per trade to sign-frequency change, offset by +0.00415R and +0.00387R from payoff sizes. The total change was -0.12981R per trade. Exploratory date-block intervals for the win-rate difference [-12.08, +1.27] percentage points and mean-return difference [-0.31179, +0.04210] R/trade both contain zero.",
        "source": "US5M"
      },
      "timing_claim_w": {
        "value": "I divided held paths by which threshold was first crossed: favourable or adverse 0.25R relative to actual entry risk. Target conversion fell within both groups. The first-state mix accounts for -0.65 percentage points of the win-rate shift and within-state conversion for -4.56 points. This is descriptive and uses post-entry information.",
        "source": "US5M"
      },
      "timing_claim_x": {
        "value": "109/189 (57.67%)",
        "source": "US5M"
      },
      "timing_claim_y": {
        "value": "70/135 (51.85%)",
        "source": "US5M"
      },
      "timing_claim_z": {
        "value": "80/229 (34.93%)",
        "source": "US5M"
      },
      "timing_claim_aa": {
        "value": "58/185 (31.35%)",
        "source": "US5M"
      },
      "timing_claim_ab": {
        "value": "I compared forward quote moves from actual fills with those from the fixed 10:45 New York clock at 30, 60 and 120 minutes. At 60 minutes on paired dates, the clock weakened by 0.09758 opening widths and the fill-relative move by 0.05297. Fill minus clock improved by 0.04461, with interval [-0.01154, +0.09857]. The broad supported-date and no-signal reference intervals also spanned zero.",
        "source": "US5M"
      },
      "timing_claim_ac": {
        "value": "The paired dates condition on fills, actual fill times differ from the clock, and some endpoints follow the original exits: they are counterfactual observations, not extra strategy profit. Past-only covariates did not establish a market-state explanation. Omitting discovery 2021 reduced the raw mean change to -0.0774R/trade. Broad market change, signal-specific change and discovery selection luck remain observationally unresolved.",
        "source": "US5M"
      },
      "timing_claim_ad": {
        "value": "A separate prospective study was proposed with unchanged rules and a frozen future calendar. The initial synthetic calibration passed its written permissive gate but did not establish its nominal error-rate target. A revised fixed-calendar studentized method was tested on 500,000 fresh synthetic paths; 9 of 10 families met both the 1% false-positive and 95% interval-coverage gates. Qualification required every family to pass both gates.",
        "source": "US5S"
      },
      "timing_claim_ae": {
        "value": "The prespecified long-regime challenge failed: 13.186% false positives and 62.718% coverage. The method therefore remained unqualified. Coverage is the share of supported paths whose intervals covered all three prespecified shifted truths. These are synthetic calibration results, not evidence of an actual US500 regime. The method also had low simulated power at modest positive means.",
        "source": "US5S"
      },
      "timing_claim_af": {
        "value": "After reviewing these results, I closed the US500 timing branch on 4 December 2026 and withdrew the proposed 2027 to 2028 programme before release. This was my subsequent research decision; the calibration archives record the preflight results, not the later withdrawal. The primary did not meet its frozen promotion criterion, the cause of its observed deterioration remained unresolved, and further acquisition and inference had low expected informational value relative to cost.",
        "source": "US5S"
      }
    },
    "sections": [
      {
        "chapter": "Cash-open filters",
        "heading": "The idea, shown in candles",
        "paragraphs": [
          "Can a confirmed move beyond the opening range capture continuation after the New York cash open? I tested that idea on historical Exness {us} and {tech} CFD Bid/Ask quotes, compared range lengths and directions, then added an exponential moving average (EMA) trend filter during discovery.",
          "The reference is long only: measure the first {range} minutes from {open}, wait for a completed breakout candle, and target {target} times initial price risk. An average true range (ATR) filter tests whether the opening range is suitably sized relative to recent movement. EMA tests whether the breakout agrees with the prevailing direction. These are hypotheses, not established explanations for the results."
        ],
        "figure": "orb-setup-filters-setup-candles.svg",
        "alt": "Synthetic M15 candles show the opening range, completed breakout confirmation, next eligible Ask entry, stop at the range low, a 1.5R target and the optional EMA200 filter",
        "caption": "Synthetic illustration of the rules. The candle after the opening range confirms at {confirmation}; entry follows on the next eligible Ask quote. Prices and EMA context are illustrative, and the trade's later outcome is unspecified.",
        "sources": [
          "ORBF1"
        ]
      },
      {
        "heading": "The exact trading rules",
        "paragraphs": [
          "Midpoint is the average of Bid and Ask. Signals use midpoint prices; fills use the executable quote side. The clock follows New York daylight saving time. Indicators use all available completed fifteen-minute ({timeframe}) CFD bars, including outside the cash session."
        ],
        "table": {
          "label": "Exact opening-range breakout trading rules",
          "compact": true,
          "heading": [
            "Component",
            "Tested rule"
          ],
          "rows": [
            [
              "Opening range",
              "Midpoint high and low over {range} minutes from {open}; discovery also compares {short_range} and {long_range} minutes."
            ],
            [
              "Signal close",
              "Completed {timeframe} midpoint close strictly outside the range. The preceding completed close must be inside, including its boundaries."
            ],
            [
              "Direction",
              "Long only in the reference; long and short in the bidirectional alternative."
            ],
            [
              "Entry and exit",
              "Next eligible quote: buy at Ask and exit at Bid; sell at Bid and exit at Ask."
            ],
            [
              "Stop and target",
              "Stop exactly at the opposite range boundary. Target {target} times initial price risk measured from the actual entry."
            ],
            [
              "Signal window",
              "First confirmation at {confirmation} for {or_short}/{or_reference}, or {long_confirmation} for {or_long}. Last signal candle starts {last_start} and closes {last_close}."
            ],
            [
              "Positions",
              "One currently open position per entry session; another entry is possible after it closes. Older sessions may overlap. No scheduled daily exit, breakeven or trailing stop."
            ],
            [
              "ATR filter",
              "Optional Wilder {atr} on {timeframe}. Range width divided by ATR must lie within {atr_band}, inclusive."
            ],
            [
              "Later EMA filter",
              "Optional {ema} on completed {timeframe} closes, including the signal candle. Long signal strictly above the average; short below. Equality or unavailable EMA rejects."
            ]
          ]
        },
        "sources": [
          "ORBF1"
        ]
      },
      {
        "heading": "The experiment and its samples",
        "paragraphs": [
          "The comparison crossed two markets, three range lengths, two directions, and ATR and EMA on/off: {configurations} configurations. EMA was added during discovery, before seven candidates were frozen for later evaluation. The matrix preceded the comparison outcomes, but the discovery history had already been inspected.",
          "Historical out-of-sample (OOS) here means later historical evaluation under frozen rules. The candidates were fixed before their nominated later outcomes were opened. This was retrospective testing; globally untouched later history was not established. {excluded_month} entries were excluded after an engineering run exposed a {us} outcome. Only {us} completed qualified later tests."
        ],
        "table": {
          "label": "Discovery and later evaluation entry-session dates",
          "compact": true,
          "heading": [
            "Sample",
            "Entry-session dates and role"
          ],
          "rows": [
            [
              "{us} discovery",
              "{us_discovery_dates}. Comparison and candidate selection."
            ],
            [
              "{tech} discovery",
              "{tech_discovery_dates}. Same discovery design."
            ],
            [
              "Later cohort A",
              "{a_dates}. Frozen evaluation; {a_sessions} eligible sessions, incomplete coverage."
            ],
            [
              "Later cohort B",
              "{b_dates}. Frozen evaluation; {b_sessions} eligible sessions."
            ]
          ]
        },
        "sources": [
          "ORBF1",
          "ORBF2"
        ]
      },
      {
        "heading": "In sample versus later history",
        "paragraphs": [
          "Every selected {us} setup weakened. The long-only alternatives turned negative in both later cohorts; the bidirectional ATR setup retained a much smaller positive result. All four later-tested setups have EMA off.",
          "R measures outcome relative to initial price risk. Gross R includes quoted spread through Bid/Ask execution but excludes commission and other account charges. A natural close reaches the stop or target; cutoff-censored positions are excluded. Each table cell shows mean gross R per natural close, with the close count in parentheses."
        ],
        "table": {
          "label": "Four fixed {us} setups: mean gross R per natural close with close counts",
          "heading": [
            "{us} setup, EMA off",
            "Discovery (IS)",
            "Later A",
            "Later B"
          ],
          "rows": [
            [
              "{or_reference}, long only, no ATR",
              "{reference_is_mean} ({reference_is_count})",
              "{reference_a_mean} ({reference_a_count})",
              "{reference_b_mean} ({reference_b_count})"
            ],
            [
              "{or_reference}, long only, ATR",
              "{long_atr_is_mean} ({long_atr_is_count})",
              "{long_atr_a_mean} ({long_atr_a_count})",
              "{long_atr_b_mean} ({long_atr_b_count})"
            ],
            [
              "{or_reference}, long and short, ATR",
              "{discovery_mean} ({primary_is_count})",
              "{a_mean} ({primary_a_count})",
              "{b_mean} ({primary_b_count})"
            ],
            [
              "{or_short}, long only, no ATR",
              "{short_is_mean} ({short_is_count})",
              "{short_a_mean} ({short_a_count})",
              "{short_b_mean} ({short_b_count})"
            ]
          ]
        },
        "figure": "orb-setup-filters-comparison.svg",
        "alt": "All four frozen US500 setups have lower mean gross R per natural close in both later cohorts than in discovery",
        "caption": "Same settings, different historical samples. Cohort A is incomplete, so these observed closes do not establish a complete-cohort return. Enabling shorts also changes which signals occupy the session's position slot; this does not isolate a causal benefit from short selling.",
        "sources": [
          "ORBF1",
          "ORBF2"
        ]
      },
      {
        "heading": "What adding EMA changed",
        "paragraphs": [
          "I compared every matched {ema}-off/on pair while holding market, range length, direction and ATR fixed. The chart includes all {ema_pairs} pairs on a common discovery calendar. Positive values favor EMA.",
          "The effect depended on the metric. Profit factor (PF), gross winning R divided by absolute gross losing R, often improved on {tech}. In the table, daily R is commission-scenario R per common eligible day; drawdown is realized gross drawdown. Lower drawdown came with fewer trades, so it does not by itself establish a stronger edge.",
          "The paired daily analysis did not establish an EMA improvement. None of the {contrasts} fixed contrasts survived Holm multiple-testing correction, which accounts for testing several comparisons. Those tests concern differences among configurations, not every strategy's absolute expectancy. The shortlisted EMA-on {tech} variant was blocked by defective source history; EMA's later performance remains unknown."
        ],
        "table": {
          "label": "Effects of enabling EMA across all matched discovery comparisons",
          "compact": true,
          "heading": [
            "Effect of EMA",
            "{us}: {pairs_per_market} pairs",
            "{tech}: {pairs_per_market} pairs"
          ],
          "rows": [
            [
              "PF: higher / lower / same",
              "{us_pf_counts}",
              "{tech_pf_counts}"
            ],
            [
              "Daily R: higher / lower",
              "{us_daily_counts}",
              "{tech_daily_counts}"
            ],
            [
              "Drawdown: lower / higher / same",
              "{us_drawdown_counts}",
              "{tech_drawdown_counts}"
            ],
            [
              "Fewer trades",
              "{pairs_per_market}",
              "{pairs_per_market}"
            ]
          ]
        },
        "figure": "orb-setup-filters-ema.svg",
        "alt": "All twenty-four matched EMA-on minus EMA-off differences in commission-scenario R per common eligible day, split by market",
        "caption": "Each dot is EMA on minus off. The configurations overlap; these are descriptive differences, not independent trials or individual significance estimates. Same in the table means unchanged at published precision.",
        "sources": [
          "ORBF1",
          "ORBF2"
        ]
      },
      {
        "heading": "How much margin survived costs?",
        "paragraphs": [
          "Under the published-commission assumption, the bidirectional ATR candidate produced approximately {scenario_total}R across {closes} natural closes, or {scenario_mean}R per close. This combines separately initialized cohorts, not a continuous account return or complete daily series.",
          "An extra hypothetical {extra_cost}R per fill side reduces that total to approximately {stressed_total}R. The calculation debits entry and exit while keeping the trades fixed. It is a sensitivity calculation, not measured slippage. Financing remains extra, and the later published commission schedule does not establish historical all-in broker net performance.",
          "The fully observed cohort B supplied a supplemental estimate of {daily_mean} commission-scenario R per eligible day, with a {interval_level} block-bootstrap interval from {daily_lower} to {daily_upper}. That spans losses and gains. Incomplete confirmation coverage in cohort A prevented estimation of the full primary daily-return statistic."
        ],
        "figure": "orb-setup-filters-cost-sensitivity.svg",
        "alt": "The positive observed closed-trade scenario total disappears as hypothetical extra cost per fill side increases",
        "caption": "Break-even is approximately {break_even}R extra per fill side, using rounded public aggregates and the same observed closes. The supplemental daily interval is a different statistic and does not complete the missing primary test.",
        "sources": [
          "ORBF2"
        ]
      },
      {
        "heading": "The decision and the research lessons",
        "paragraphs": [
          "No candidate was promoted. The later observations weakened the discovery case, and the remaining positive margin was fragile. This conclusion applies to these tested setups and samples; it does not establish that every opening-range breakout is ineffective.",
          "Execution rules are part of the strategy. Stops and targets outside the diagnostic contract's price grid were rejected without rounding. For the primary {us} bidirectional ATR candidate in discovery, {off_grid} of {signals} signals received that rejection status and {admitted} became trades. These results belong to that admission policy. The diagnostic contract tests the declared mechanics; it does not verify historical broker-account fills.",
          "Missing observations also matter. Discovery retained missing-source sessions in the calendar denominator with zero recorded execution contribution. Later unavailable daily outcomes stayed missing, and cutoff-censored trades were excluded from natural-close results. Absent quotes are not observed no-signal days.",
          "I kept the candidate rules frozen and withheld promotion when the evidence was insufficient. A useful next test would need complete admissible data, declared costs and a fresh evaluation sample. Retuning on these now-observed results would begin another development cycle."
        ],
        "sources": [
          "ORBF1",
          "ORBF2"
        ]
      },
      {
        "chapter": "{us} timing search",
        "heading": "{timing_claim_a}",
        "paragraphs": [
          "{timing_claim_b}",
          "{timing_claim_c}"
        ],
        "sources": [
          "US5D"
        ],
        "table": {
          "heading": [
            "Property",
            "Separate timing-search rule"
          ],
          "rows": [
            [
              "Clock",
              "America/New_York with historical daylight saving rules"
            ],
            [
              "Opening range",
              "{timing_claim_d}"
            ],
            [
              "Entry",
              "{timing_claim_e}"
            ],
            [
              "Exit",
              "Midpoint stop; target one range width beyond the break"
            ],
            [
              "State",
              "Per-cell occupancy; natural exits or explicit censor at tape fence"
            ],
            [
              "Outcome in R",
              "side × (exit price − entry price) / absolute(entry price − initial stop), where side is plus one for long and minus one for short"
            ]
          ],
          "compact": true
        }
      },
      {
        "heading": "Search the whole clock before selecting",
        "paragraphs": [
          "{timing_claim_f}",
          "{timing_claim_g}"
        ],
        "figure": "us500-timing-surface.svg",
        "alt": "Three direction panels show the complete discovery grid; invalid and no-opening-quote states are distinct and the selected morning cell is outlined",
        "caption": "Mean price R per closed trade rounded to thousandths. Colour bins saturate at extremes. Invalid cells are not zero returns; white cells have no opening quotes or completed trades.",
        "sources": [
          "US5D"
        ]
      },
      {
        "heading": "Freeze candidates and test later history",
        "paragraphs": [
          "{timing_claim_h}",
          "{timing_claim_i}"
        ],
        "figure": "us500-timing-transfer.svg",
        "alt": "All frozen candidates and the control plotted on their discovery and later mean R per trade; primary and stressed survivors highlighted",
        "caption": "The diagonal means unchanged raw R per trade. The points are correlated configurations, not independent trials or broker-net results.",
        "sources": [
          "US5O",
          "US5D"
        ]
      },
      {
        "heading": "The primary did not qualify; both baskets lost",
        "paragraphs": [
          "{timing_claim_j}",
          "{timing_claim_k}"
        ],
        "table": {
          "heading": [
            "Primary metric",
            "Discovery",
            "Historical OOS"
          ],
          "rows": [
            [
              "Natural closes",
              "{timing_claim_l}",
              "{timing_claim_m}"
            ],
            [
              "Raw total R",
              "{timing_claim_n}",
              "{timing_claim_o}"
            ],
            [
              "{timing_claim_p}",
              "{timing_claim_q}",
              "{timing_claim_r}"
            ],
            [
              "Win rate",
              "{timing_claim_s}",
              "{timing_claim_t}"
            ]
          ]
        },
        "figure": "us500-timing-annual.svg",
        "alt": "Annual raw and extra-debit price-risk totals for the unchanged primary candidate",
        "caption": "Returns are attributed to signal-origin year. The boundary years have shorter origin windows. Extra cost is a hypothetical debit, not measured commission or slippage.",
        "sources": [
          "US5O",
          "US5M"
        ]
      },
      {
        "heading": "What changed in the completed trades?",
        "paragraphs": [
          "{timing_claim_u}",
          "{timing_claim_v}"
        ],
        "figure": "us500-timing-decomposition.svg",
        "alt": "Arithmetic contribution of win-frequency and average winning and losing sizes to the observed expectancy change",
        "caption": "Arithmetic decomposition at published rounding, not a causal explanation or a statistically established structural break.",
        "sources": [
          "US5M"
        ]
      },
      {
        "heading": "Follow the original held paths",
        "paragraphs": [
          "{timing_claim_w}",
          "Market entries dominated both samples; retests were too sparse for a strong separate conclusion. The later dense gap-free sensitivity still lost. Neither requested-entry risk normalization nor removing gap-exposed observations rescued the primary."
        ],
        "table": {
          "heading": [
            "First passage",
            "Discovery target conversion",
            "Later target conversion"
          ],
          "rows": [
            [
              "Favourable",
              "{timing_claim_x}",
              "{timing_claim_y}"
            ],
            [
              "Adverse",
              "{timing_claim_z}",
              "{timing_claim_aa}"
            ]
          ]
        },
        "figure": "us500-timing-passage.svg",
        "alt": "Target-conversion rates after first favourable or adverse quarter-risk move",
        "caption": "Each denominator is the number of original paths in that first-state group. Both conditional-change intervals span zero.",
        "sources": [
          "US5M"
        ]
      },
      {
        "heading": "Was it the signal or the market?",
        "paragraphs": [
          "{timing_claim_ab}",
          "{timing_claim_ac}"
        ],
        "figure": "us500-timing-benchmark.svg",
        "alt": "Five exploratory 60-minute period-change estimates and date-block intervals for clock, fill and paired difference",
        "caption": "Endpoint Bid minus start Ask, scaled by opening width. Paired dates condition on original fills; the comparison does not isolate a causal signal effect.",
        "sources": [
          "US5M"
        ]
      },
      {
        "heading": "Why I stopped the prospective study",
        "paragraphs": [
          "{timing_claim_ad}",
          "{timing_claim_ae}",
          "{timing_claim_af}"
        ],
        "figure": "us500-timing-calibration.svg",
        "alt": "Synthetic false-positive and interval-coverage results across ten predeclared validation families with long-regime failure highlighted",
        "caption": "Synthetic validation, not market data. Rates condition on supported paths. A false positive is any rejection across the registered null shifts; coverage requires all shifted interval truths to be covered. Lines show nominal targets; qualification uses simultaneous exact binomial bounds. No prospective evaluation or trading occurred.",
        "sources": [
          "US5S"
        ]
      }
    ],
    "verification": [
      "Matched summaries and displayed cost arithmetic can also be rebuilt from the released aggregates. Recomputing the bootstrap intervals and adjusted significance tests requires private daily series.",
      "This is a separate study from ORBINDEX. I directed the research questions, comparisons and final decisions; implementation and test automation were AI-assisted.",
      "The timing-search aggregates include the complete discovery grid, all frozen later identities, original-ledger diagnostics and synthetic calibration summaries. Public figures reproduce the disclosed values, not original quote replay or calibration simulations."
    ],
    "expanded": true,
    "reading_paths": [
      {
        "section": 1,
        "title": "Cash-open filters",
        "description": "The trading rules, matched filters and later historical results."
      },
      {
        "section": 8,
        "title": "{us} timing search",
        "description": "The full timing surface, frozen evaluation, decay and closure."
      }
    ],
    "extension_data": "data/us500-timing-public.json"
  },
  "orbindex": {
    "name": "ORBINDEX",
    "title": "ORBINDEX: promising timings, later losses",
    "technical": "studies/orbindex.md",
    "cover": "orbindex-economics.svg",
    "cover_alt": "Fixed-volume EUR outcomes in discovery and the later historical comparison",
    "subtitle": "An opening-range timing search tested neighbouring configurations, cross-market robustness and portfolio interactions before a later economic comparison.",
    "decision": "None of the frozen portfolios was promoted. Each lost fixed-volume EUR in the later historical comparison before additional commission or financing.",
    "caveat": "The later period may already have been inspected in other German-index research, so it cannot be treated as a completely fresh independent test. Broker-net returns also remain unverified.",
    "facts": {
      "configurations": {
        "value": "3,456",
        "source": "IX1"
      },
      "period": {
        "value": "2024–July 2026",
        "source": "IX3"
      },
      "a_eur": {
        "value": "−€18.73",
        "source": "IX3"
      },
      "b_eur": {
        "value": "−€15.34",
        "source": "IX3"
      },
      "c_eur": {
        "value": "−€159.73",
        "source": "IX3"
      }
    },
    "sections": [
      {
        "heading": "Where the candidates came from",
        "paragraphs": [
          "The discovery searched {configurations} opening-range configurations across German, Japanese and UK index CFDs. Different start times, range lengths and trade directions overlapped, so the strongest result was not automatically the most convincing.",
          "On the German index, some favourable timings had nearby settings that also looked promising. That mattered more than a single isolated peak, but the evidence was sensitive to even modest additional costs."
        ],
        "figure": "orbindex-search.svg",
        "alt": "German-index timing heatmap showing results across the local trading day",
        "caption": "The verified German-index heatmap shows one slice of the discovery search, not net broker profit.",
        "sources": [
          "IX1"
        ]
      },
      {
        "heading": "Did the pattern hold across markets?",
        "paragraphs": [
          "Japan and the UK produced occasional positive configurations, but neither supplied a neighbourhood that passed the same robustness screen. The result applies to this particular rule and search, not to those markets generally."
        ],
        "figure": "orbindex-jp-uk-heatmaps.svg",
        "alt": "Japanese and UK index opening-range timing heatmaps across directions and range lengths",
        "caption": "The original cross-market heatmaps help distinguish isolated peaks from a supported region.",
        "sources": [
          "IX1"
        ]
      },
      {
        "heading": "From individual trades to portfolios",
        "paragraphs": [
          "The German candidates were combined into three frozen portfolios. A shared pending-order or position slot mattered: an earlier order could block a later opportunity, so simply adding standalone backtest returns would have been misleading.",
          "Each portfolio was evaluated under those same order-ownership rules before being carried into the later historical comparison."
        ],
        "sources": [
          "IX2"
        ]
      },
      {
        "heading": "Discovery versus later performance",
        "paragraphs": [
          "The discovery portfolios accumulated positive gross price R, but their later-period trajectories weakened considerably. Each sample restarts at zero, so these are not continuous account equity curves."
        ],
        "figure": "orbindex-curves.svg",
        "alt": "Cumulative gross price R lines for frozen German-index portfolios in discovery and the later historical test",
        "caption": "Quarter-end cumulative gross price R snapshots are connected by straight segments. They do not show intraperiod drawdowns, and the periods differ in length. This is not an annualized or broker-net comparison.",
        "sources": [
          "IX3"
        ]
      },
      {
        "heading": "What happened later",
        "paragraphs": [
          "Across the {period} historical scenario, all three portfolios lost money in fixed-volume euros with Bid/Ask spread already included. The comparison below is gross of additional commission and financing; it is not verified historical broker-net profit."
        ],
        "table": {
          "heading": [
            "Frozen portfolio",
            "Later gross EUR"
          ],
          "rows": [
            [
              "A",
              "{a_eur}"
            ],
            [
              "B",
              "{b_eur}"
            ],
            [
              "C",
              "{c_eur}"
            ]
          ]
        },
        "figure": "orbindex-economics.svg",
        "alt": "Discovery and later-period fixed-volume EUR results for three frozen German-index portfolios",
        "caption": "All three later monetary outcomes were negative before additional commission or financing.",
        "sources": [
          "IX3"
        ]
      },
      {
        "heading": "What the result means",
        "paragraphs": [
          "The subsequent review found that spread costs contributed to weaker results, but unfavourable midquote movement mattered too. Breakouts could briefly move in the expected direction and still fail to finish as winners.",
          "The frozen portfolios were closed, not retuned using already-seen history. The finding is about these specific portfolios, not proof that opening-range strategies cannot work elsewhere.",
          "The later test is informative but not a pristine independent holdout, because some of its history may have been inspected in earlier research."
        ],
        "sources": [
          "IX3",
          "IX4"
        ]
      }
    ],
    "data": "data/orbindex-public.json"
  },
  "macroimpulse": {
    "name": "News-Release Trading",
    "title": "News-Release Trading: poor live execution",
    "technical": "studies/news-research.md",
    "cover": "macro-mechanics.svg",
    "cover_alt": "Conceptual buy-stop and sell-stop triggers around an economic release",
    "subtitle": "A scheduled-news strategy tested historical momentum, then confronted the spreads, slippage and fills available around real releases.",
    "decision": "Shelved because live spreads, fills and slippage across brokers made the trading conditions unworkable.",
    "caveat": "This is a practical execution decision, not a verified broker-by-broker measurement of live trading costs. The historical tests used narrower cost assumptions.",
    "facts": {
      "period": {
        "value": "2023–2024",
        "source": "B09"
      },
      "trades": {
        "value": "1,396",
        "source": "B09"
      },
      "pnl": {
        "value": "+$4,250.48",
        "source": "B09"
      }
    },
    "sections": [
      {
        "heading": "Why I shelved this",
        "paragraphs": [
          "The problem was execution, not a lack of interesting historical signals. Around scheduled releases, spreads widened, orders filled away from intended prices and slippage consumed too much of the move. Those were the conditions faced across the brokers tried.",
          "That was enough to stop pursuing the strategy. It does not establish that every news-trading approach is unworkable, and there is no new verified broker-level slippage study behind this decision."
        ],
        "sources": [
          "B08"
        ]
      },
      {
        "heading": "What the strategy attempted",
        "paragraphs": [
          "Before a scheduled release, the strategy placed triggers on both sides of the market. A sharp move could activate one side; a stop-out could leave the opposite trigger available. Bid and Ask prices, order timing and broker fills are central to whether such a setup can be traded."
        ],
        "figure": "macro-mechanics.svg",
        "alt": "Fictional two-sided order triggers with protective and possible opposite-side exits",
        "caption": "Conceptual order mechanics, not a measured historical fill or price path.",
        "sources": [
          "B08"
        ]
      },
      {
        "heading": "What the backtest could, and couldn't, show",
        "paragraphs": [
          "The {period} high-impact baseline recorded {trades} trades and {pnl} under historical spread-only accounting, before commission. That justified further investigation; it did not prove that trades could be filled at those prices during live releases.",
          "A separate spread-filter comparison removed profitable trades rather than improving the historical result. The tested interventions did not solve the execution conditions that ultimately mattered."
        ],
        "figure": "macro-baseline.svg",
        "alt": "Historical FX news baseline trades and spread-only results by currency pair and year",
        "caption": "Historical spread-only outcomes must not be read as independently verified live profitability.",
        "sources": [
          "B09"
        ]
      }
    ],
    "data": "data/macro-public.json"
  }
}""")
