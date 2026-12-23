# ORB setup and filters: technical appendix

[Main case study](orb-setup-filters.md) · [Public aggregates](../data/orb-setup-filters-public.json) · [Discovery source](../docs/evidence.md#orbf1) · [Later source](../docs/evidence.md#orbf2)

This appendix records the details behind the readable case study. It preserves the original research outcomes while making selection, execution, missingness, inference, and public reproducibility boundaries explicit. The rationale in the main article is a hypothesis about the rules, not evidence that the proposed mechanism caused the observed returns.

## Exact strategy specification

The baseline is a cash-open ORB with midpoint range construction and completed-candle confirmation. US500 and USTEC refer to the tested Exness CFD quote histories. They are not exchange futures or cash-index execution records. [ORBF1](../docs/evidence.md#orbf1)

| Component | Implementation detail |
| --- | --- |
| Clock | 09:30 America/New_York, date-aware daylight saving time |
| Range | Midpoint `(Bid + Ask) / 2` high and low over 5, 15, or 30 minutes from the anchor |
| Confirmation | Completed M15 midpoint candle, even for a 5- or 30-minute range |
| Previous candle | Adjacent completed M15 candle must close inside the range, boundaries inclusive |
| Long / short | Signal close strictly above the range high / below the range low; shorts only when bidirectional |
| First confirmation | 10:00 New York for OR5/OR15; 10:15 for OR30 |
| Last signal | Candle starting 11:45 and completing 12:00; entry on its next eligible quote |
| Fills | Long entry Ask, exit Bid; short entry Bid, exit Ask |
| Stop | Opposite range boundary |
| Target | 1.5 initial price R from actual entry |
| Management | No scheduled liquidation, breakeven, or trailing stop |
| Position constraint | One currently open position per entry session, with possible overlap across sessions |

These are fixed research specification choices, not established optimal settings. A shorter range does not move confirmation off the M15 clock. One open position per session also does not mean one trade per day: another eligible signal may be admitted after the session's previous position closes. [ORBF1](../docs/evidence.md#orbf1)

The optional ATR filter uses Wilder ATR(1344) on completed M15 midpoint bars and admits range-width / ATR within [1.25, 3.0], inclusive. It samples ATR at the completion of the bar containing the range end: 09:45 for OR5/OR15, 10:00 for OR30. [ORBF1](../docs/evidence.md#orbf1)

The later EMA200 extension uses completed M15 midpoint closes, seeded with the arithmetic average of the first 200 closes, then updated with weight 2/201. The completed signal candle is included. Long signals must close strictly above EMA and short signals strictly below; equality or unavailable EMA rejects. Both ATR and EMA update on all available completed CFD bars before the cash-session entry checks, including outside that session. [ORBF1](../docs/evidence.md#orbf1)

Quote freshness is also part of admission: the first range quote must be within 60 seconds of the anchor, the last range quote within 90 seconds of the exact range end, previous/signal candle last quotes within 90 seconds of their closes, and the next executable quote within 60 seconds of confirmation. The adjacent previous bar must exist. [ORBF1](../docs/evidence.md#orbf1)

## Execution and native qualification

Native MT5 Model 4 tests used an isolated diagnostic contract: tick size 0.01, minimum and step volume 0.10 lots, contract size 1 in USD, hedging mode 2, zero stop/freeze levels, and margin rate 0.005. This contract supports a controlled execution experiment. It does not authenticate the historical account's tradable size, margin, financing, or actual fills. [ORBF1](../docs/evidence.md#orbf1)

**Raw off-grid stops and targets were rejected, not rounded.** The following mutually exclusive recorded statuses account for the selected US500 OR15 bidirectional ATR-on EMA-off discovery candidate. Counts follow the implementation's rejection precedence; a signal can violate more than one condition even though it receives one final status. [ORBF1](../docs/evidence.md#orbf1)

![Recorded final statuses for every direction-permitted signal in the primary discovery candidate](../figures/orb-setup-filters-admission.svg)

The bars show final-status accounting, not a sequence of hypothetical trades removed by each check. They sum to the same **1,890 direction-permitted signals** in the table below. Counts cannot establish how rejected signals would have performed. [ORBF1](../docs/evidence.md#orbf1)

| Recorded status | Signals |
| --- | ---: |
| ATR filter | 693 |
| Off-grid price | 715 |
| Filled | 377 |
| Session already occupied | 94 |
| Calendar unknown or closed | 5 |
| Missing previous bar | 2 |
| Stale next quote | 2 |
| Stale previous bar | 2 |
| **Total direction-permitted signals** | **1,890** |

A separate independent grid diagnostic counted 1,192 violations, overlapping other failures. It is not an alternative count of uniquely rejected trades. This distinction prevents treating a mechanical rejection diagnostic as a causal estimate of lost profit. [ORBF1](../docs/evidence.md#orbf1)

All 48 discovery configurations received native qualification. That means recorded native fills, exits, price admission, and position handling were reconciled under the declared contract. Strict floating-reference comparison remained separate: the primary US500 row has native status `PASS` but strict reference status `FAIL_DIFF_EXPLAINED`, with six recorded differences. The study does not claim exact Python/MQL agreement across all signals. [ORBF1](../docs/evidence.md#orbf1)

All eight later US500 cohort/configuration cells passed the bounded native lifecycle check after a reviewed startup repair recovered the 332,352-tick warmup prefix for Cohort A. The repair addressed initialization, with no strategy-parameter change. The failed startup evidence was retained. [ORBF2](../docs/evidence.md#orbf2)

Holding is not limited to the cash session. In the selected discovery candidate, 67 of 377 trades crossed a New York date, the longest lasted approximately 118.75 hours, and the worst gross outcome was about -1.537R. Stops therefore do not guarantee a maximum realized loss of exactly 1R when prices gap. [ORBF1](../docs/evidence.md#orbf1)

## Candidate selection

The discovery design crossed 2 markets, 3 range lengths, 2 directions, and both states of ATR and EMA, producing 48 configurations. The matrix preceded the factorial outcomes, but the source history had already been inspected. The 10,895 reported trade observations overlap across variants; they are not independent trials. [ORBF1](../docs/evidence.md#orbf1)

The later shortlist was selected after discovery and frozen before its nominated later strategy outcomes were opened. Its recorded selection reasons are preserved below. In the IDs, `L` means long only, `LS` both directions, `A` ATR, and `E` EMA. [ORBF2](../docs/evidence.md#orbf2)

| Frozen candidate | Role | Recorded selection basis | Native execution status |
| --- | --- | --- | --- |
| US500 OR15 LS A1 E0 | Primary H1 | Highest US500 gross R with ATR | Both cohorts passed |
| USTEC OR30 LS A0 E0 | Primary H2 | Highest USTEC gross R unfiltered | Source-blocked |
| US500 OR15 L A0 E0 | Benchmark | Original baseline | Both cohorts passed |
| US500 OR15 L A1 E0 | Benchmark | Original ATR comparison | Both cohorts passed |
| USTEC OR30 L A0 E0 | Benchmark | Direction control | Source-blocked |
| US500 OR5 L A0 E0 | Exploratory | Distinct short-range challenger | Both cohorts passed |
| USTEC OR30 LS A0 E1 | Exploratory | EMA extension | Source-blocked |

The primary choice was not an independently selected winner: the gross-R ranking was observed during discovery. The benchmarks and exploratory candidates help distinguish that selected result from its alternatives. Inference retains the frozen two-primary-hypothesis family; exploratory rows are not additional confirmed primary findings. [ORBF2](../docs/evidence.md#orbf2)

## Coverage and missing observations

| Sample | Scored entry sessions | Coverage boundary |
| --- | --- | --- |
| US500 discovery | 1 March 2020 through 31 March 2025 | 1,278 eligible exchange days |
| USTEC discovery | 1 March 2020 through 28 February 2025 | Shared cross-market comparisons use 1,257 days |
| Later A | 1 June 2025 through 28 February 2026 | 187 eligible days; one incomplete confirmation day |
| Later B | 1 April through 31 October 2026 | 148 eligible days; scored entry coverage verified |

Discovery endpoints follow admissible source availability: US500 April 2025 and USTEC March 2025 were quarantined. The common-day measure uses the same calendar denominator across markets. [ORBF1](../docs/evidence.md#orbf1)

**Discovery accounting:** 1 May 2020 and 3 March 2021 remain in the denominator with zero recorded execution contribution. Both dates appear for all 48 configurations in the retained common-daily table, producing 96 such rows. They are flagged no-data/no-execution sessions, not observed no-signal days. This convention does not establish what the strategy would have done with complete market history. The revision preserves the reported calculation. [ORBF1](../docs/evidence.md#orbf1)

**Later accounting:** 16 October 2025 has incomplete signal-confirmation coverage and a null daily outcome across the four US500 variants. Two unfiltered long-only positions entered on 27 February 2026 remained open at the cutoff; they are censored, not assigned a synthetic natural exit or zero return. Across the eight later cells, 366 entries produced 364 natural closes and two censored entries. [ORBF2](../docs/evidence.md#orbf2)

A has 185 complete observed days for each unfiltered long-only variant and 186 for each ATR variant, against the 187-day denominator. Full-cohort gross R, scenario R, and R/day remain unavailable for every A variant, including the primary candidate without a censored trade. A verified natural close can occur on an incomplete day, so the natural-close totals and complete-day inference use different observation sets. Summing only complete observed days need not reproduce the natural-close totals. [ORBF2](../docs/evidence.md#orbf2)

These policies differ deliberately in the recorded analyses: discovery retained flagged zero execution contributions, whereas the later protocol withheld incomplete daily outcomes. Neither permits interpreting missing market history as evidence of a flat trading day.

USTEC's proposed later source contained an October 2025 timestamp reversal, three missing cash sessions in A, eight in B, and a truncated October 2026 archive. Re-downloading did not restore an admissible stream. None of its six candidate/cohort tests ran on qualified later data. [ORBF2](../docs/evidence.md#orbf2)

The later evaluation is historical OOS under frozen candidate rules, not live forward evidence. March 2026 entries were excluded after a US500 engineering test exposed an outcome. USTEC had related cross-strategy exposure in both proposed later periods. The audit did not prove that every later date had been globally unseen in all previous work. [ORBF2](../docs/evidence.md#orbf2)

## Matched results

The main article compares gross R per natural close across the same four US500 configurations. The supporting profit factors below use gross winning R divided by absolute gross losing R. All four later-tested configurations have EMA off. [ORBF1](../docs/evidence.md#orbf1), [ORBF2](../docs/evidence.md#orbf2)

| US500 setup, EMA off | IS gross PF | A gross PF | B gross PF |
| --- | ---: | ---: | ---: |
| OR15, long only, no ATR | 1.298 | 0.844 | 0.992 |
| OR15, long only, ATR | 1.475 | 0.980 | 0.928 |
| OR15, long and short, ATR | 1.348 | 1.101 | 1.095 |
| OR5, long only, no ATR | 1.456 | 0.670 | 0.785 |

![Later US500 commission-scenario R for the four frozen setups](../figures/orb-setup-filters-oos.svg)

| US500 setup, EMA off | A scenario R | B scenario R | IS realized DD R | A realized DD R | B realized DD R |
| --- | ---: | ---: | ---: | ---: | ---: |
| OR15, long only, no ATR | -8.015 | -0.540 | 16.707 | 13.081 | 7.686 |
| OR15, long only, ATR | -1.171 | -1.448 | 14.432 | 7.106 | 4.513 |
| OR15, long and short, ATR | +3.539 | +1.780 | 23.899 | 9.133 | 7.069 |
| OR5, long only, no ATR | -13.708 | -4.513 | 13.211 | 15.644 | 6.109 |

Scenario totals are on verified natural closes after the published commission assumption; realized drawdown uses gross price R. Later cohorts were initialized separately. Smaller later drawdowns do not demonstrate lower underlying risk across unequal horizons. Quote-marked drawdown is separately available in the [aggregate rows](../data/orb-setup-filters-public.json), with null values retained where censored positions prevent estimation. These variants share signals and cannot be summed into a portfolio. [ORBF1](../docs/evidence.md#orbf1), [ORBF2](../docs/evidence.md#orbf2)

## EMA comparisons

The main article summarizes all 12 matched EMA-off/on pairs per market. Its unchanged labels refer to published precision. One US500 PF pair is displayed as 1.163 in both states but has a small decline in the higher-precision retained source; it is not an exact economic tie. [ORBF1](../docs/evidence.md#orbf1)

For detail, the following pairs cover every frozen US500 candidate and the exploratory EMA-on USTEC candidate. This rule chooses examples by the frozen shortlist rather than by whether EMA improves their PF. Arrows run EMA off to EMA on; all observations are discovery results. [ORBF1](../docs/evidence.md#orbf1), [ORBF2](../docs/evidence.md#orbf2)

| Discovery setup | Closes | Gross total R | Gross PF | Realized gross DD R |
| --- | ---: | ---: | ---: | ---: |
| US500 OR15, long, no ATR | 322 → 232 | +52.53 → +40.12 | 1.298 → 1.319 | 16.707 → 12.016 |
| US500 OR15, long, ATR | 211 → 159 | +51.61 → +43.59 | 1.475 → 1.548 | 14.432 → 11.383 |
| US500 OR15, both directions, ATR | 377 → 256 | +70.55 → +59.17 | 1.348 → 1.444 | 23.899 → 15.795 |
| US500 OR5, long, no ATR | 240 → 168 | +57.24 → +32.55 | 1.456 → 1.360 | 13.211 → 7.530 |
| USTEC OR30, both directions, no ATR | 353 → 258 | +50.14 → +46.51 | 1.258 → 1.337 | 16.142 → 13.129 |

![All discovery configurations: gross profit factor by market, range, and filter settings](../figures/orb-setup-filters-factorial.svg)

Each cell is a historical configuration, not an independent replication. Shared dates and trades make paired contrasts appropriate for the specified comparisons. No later EMA-on performance is established. [ORBF1](../docs/evidence.md#orbf1), [ORBF2](../docs/evidence.md#orbf2)

## Discovery inference

The fixed family contains 27 contrasts: ten within-market main effects, twelve within-market interactions, and five between-market main-effect differences. The outcome is published-commission-scenario R per common eligible day. Shared circular block-bootstrap draws preserve paired calendar alignment: 5,000 draws, block length 20 sessions, PCG64 seed 20261118. Intervals are pointwise 95%; Holm correction applies to the full family at 0.05. No contrast survived; the minimum adjusted p-value was 0.4697. [ORBF1](../docs/evidence.md#orbf1)

| EMA-on minus EMA-off daily effect | Mean R/day | Pointwise 95% interval | Holm-adjusted p |
| --- | ---: | --- | ---: |
| US500 | -0.00535 | [-0.01861, +0.00727] | 1.0000 |
| USTEC | +0.00195 | [-0.00604, +0.00966] | 1.0000 |

These estimates average matched settings. Neither interval excludes zero. The analysis concerns configuration contrasts; it is not a test of every individual strategy's absolute expectancy. Confidence intervals and p-values are retained report results, not recomputed from the released aggregate rows. [ORBF1](../docs/evidence.md#orbf1)

## Costs and uncertainty

Quoted spread is already embedded through Bid/Ask entry and exit. The commission scenario applies USD 0.125 per lot per side for US500 and USD 0.3125 for USTEC, from a schedule recorded on 18 November 2026. Historical account applicability, financing, dividends, and additional slippage remain unverified. Gross R and this commission scenario are not authenticated historical all-in broker net returns. [ORBF1](../docs/evidence.md#orbf1), [ORBF2](../docs/evidence.md#orbf2)

For a fixed set of natural closes, the extra-cost calculation is `adjusted R = commission-scenario R - 2 × N × c`, where N is the number of closes and c is an additional R debit per fill side. This assumes an entry and exit debit for each closed trade. It does not simulate altered fills, changed trade selection, or a continuous account equity curve.

The primary candidate has 114 natural closes. The rounded public cohort totals sum to 5.319R; the retained higher-precision source sum is approximately 5.318307R. Subtracting the extra debits from either basis gives the same two-decimal article values: +5.32R with none, -0.38R with 0.025R per side, and -6.08R with 0.05R per side. The public JSON records its rounding basis. These are hypothetical stresses, not observed cost estimates. [ORBF2](../docs/evidence.md#orbf2)

The main article's cost curve uses that rounded public basis, with slope `-2 × 114 = -228` and an exact arithmetic zero at `5.319 / 228` R per fill side, displayed as approximately 0.0233R. This crossing describes only the fixed observed trade set, before extra financing; it does not estimate a broker's attainable execution costs. [ORBF2](../docs/evidence.md#orbf2)

The previously released additional stress also charges 0.01R per New York date crossed, alongside 0.05R per fill side. It gives -4.061R for A and -2.400R for B. That includes financing sensitivity absent from the main article's simpler table. [ORBF2](../docs/evidence.md#orbf2)

The complete primary H1 statistic is unavailable because A contains incomplete daily coverage. Primary H2 remains unavailable because USTEC is unqualified. The supplemental B-only H1 result uses 148 eligible days: mean +0.0120 scenario R/day, pointwise 95% interval [-0.0573, +0.0870], raw p 0.72545, Holm-adjusted p 1.0 in the frozen two-primary family. It uses 5,000 circular block draws, 20-session blocks, and PCG64 seed 20261119. It does not replace the unavailable complete primary test. [ORBF2](../docs/evidence.md#orbf2)

## Evidence and reproducibility

| Public reader can reproduce | Requires additional private evidence |
| --- | --- |
| Charts from released aggregates | Native market replay from quotes, implementation, contract, and run artifacts |
| Matching EMA-on/off configurations and published-precision comparison counts | Higher-precision results beyond the released rows |
| Displayed mean-R and fixed-trade extra-cost arithmetic | Reported bootstrap intervals and adjusted p-values from the daily series and full analysis inputs |
| Recorded signal-status totals and the illustrative setup from the declared rules | Counterfactual outcomes for rejected signals, which the status counts cannot establish |
| Source bindings, file inventory, and deterministic output checks | Historical account execution and all-in costs, which remain unverified |

The public file retains all 48 discovery rows and all eight later US500 rows. The source register records immutable research commits, archive hashes, checked manifests, and report hashes. The supplied review packages passed the documented integrity checks, and public values were reconciled against them. This revision changes presentation and adds derived summaries; it does not rerun the native experiments. [ORBF1](../docs/evidence.md#orbf1), [ORBF2](../docs/evidence.md#orbf2)

From the repository's pinned environment:

```sh
python scripts/render_orb_setup_filters.py
python scripts/render_site.py
python -m coverage run scripts/reproduce.py --check
python -m coverage report
python scripts/audit_public.py --history
```

The conclusion remains **inconclusive, no candidate promoted**. Complete admissible later data and a fresh evaluation sample are needed before renewed validation. Changing the rules after observing these outcomes would begin a new development exercise.

## US500 timing study

**Separate lineage:** EXP-ORBUS500-001, EXP-ORBUS500-OOS-V001 and EXP-ORBUS500-DECAY-D001. Original R1 lifecycle preserved. [Discovery](../docs/evidence.md#us5d) · [Later evaluation](../docs/evidence.md#us5o) · [Diagnosis](../docs/evidence.md#us5m) · [Calibration](../docs/evidence.md#us5s) · [Aggregates](../data/us500-timing-public.json).

### Geometry and source limits

Discovery uses 96 quarter-hour New York anchors, OR 5/15/30/60 and LONG/SHORT/BOTH. Opening ranges use Bid quotes in the half-open anchor-to-range-end interval, known on the first quote at or after range end. R1's completed-M5 recognition and first-M5 direction logic determine market entry or pending boundary retest. Entry expires at OR end plus 120 minutes; the diagnostic horizon is OR end plus 240 minutes, not a forced exit. Positions may survive weekends and subsequent anchors. Signed R = side × (actual exit − actual entry) / absolute(actual entry − initial stop), where side is plus one for long and minus one for short. This is a normalized outcome, not a measured percentage loss on a broker account. It includes quoted spread; a collapsed tick-grid denominator is undefined, never replaced with zero. Wrong-side stops and gap-driven losses remain in the ledger. Historical broker permissions, financing, commissions, fills and net profitability are unknown. Bounded reference fixtures do not qualify full native Model 4 execution. [US5D](../docs/evidence.md#us5d).

Discovery spans 1,399 civil dates from 2020-02-01 through 2023-11-30 NY; source interval ends before 2024-01-01 UTC. December carries existing exposure. Later evaluation spans 1,004 civil dates from 2024-01-01 through 2026-09-30 NY, October burnoff and exclusive 2026-11-01 UTC quote fence. Nominal dates include observed no-action states; no-opening-quote dates are not proof of broker closure. Unverified, undefined or right-censored paths cannot establish a complete test. Later source has 89,073,987 ordered quotes, including 58,544,106 zero-spread observations; day-order reconciliation was lossless. Historical quote completeness and executable coverage remain unknown. [US5D](../docs/evidence.md#us5d) · [US5O](../docs/evidence.md#us5o).

### Selection and inference

Individual screen: at least 100 closes, positive total R, PF above 1 and positive R in at least three of four origin years. Union of 82 descriptive candidates and 45 sufficiently traded 0.05R survivors, with 35 in both sets, gave 92 candidates plus negative 09:30 OR30 LONG control. The registry was frozen before evaluation. Its referenced discovery metric export was not recovered byte-identically, but all 93 identities matched the retained registry and both runs. Related US500 outcomes were previously inspected. [US5D](../docs/evidence.md#us5d) · [US5O](../docs/evidence.md#us5o).

Sole primary 09:45 NY OR60 LONG. Endpoint: natural-close R attributed to origin date minus 0.05R per close, divided by 1,004 nominal dates. Known no-action states contribute zero on observed tape; unknown or undefined states prevent eligibility. Require 80% structural support per year among civil weekdays, positive width known before deadline and quote within five minutes after deadline; at least 100 finite closes overall and 25 per year, complete date statuses and nonconstant series. The 17 ineligible cells retain outcomes and reserved p=1 in the 93-member family. Use 9,999 circular stationary-bootstrap common-date draws with mean length 28 days (sensitivities 7 and 56), centered boundary null, basic 95% intervals and inclusive exceedance with plus-one correction. Positive mean and Holm-adjusted p at most 0.05 required. Persistent dependence can weaken these assumptions; later prospective calibration was a distinct exercise. [US5O](../docs/evidence.md#us5o).

Primary raw discovery PF 1.301, later PF 1.064 and stressed later PF 0.983. Worst later loss -2.369R, no wrong-side stops in this primary. Basket A is equal thirds of 06:00 OR60 SHORT, 09:45 OR60 LONG and 20:45 OR60 LONG; B equal halves of 06:00 OR60 SHORT and 21:15 OR30 LONG. Stressed later totals -25.8176R and -45.0041R. Neither is a shared-account execution model. Three post-selected stressed-positive members are exploratory only. [US5O](../docs/evidence.md#us5o).

### Original-ledger diagnostics

The host mechanism study reconciled 4,826 original closes and 9,652 fill witnesses across six fixed morning cells. Primary selected signals 444 versus 332; fills 418 versus 320 over different calendar lengths. Market entries 403 and 310, retests 15 and 10. Symmetric frequency decomposition weights by average conditional magnitudes across periods. Within-market performance accounts for approximately 92.2% of the decline, but market fills dominate both samples. This does not identify a route-specific causal failure. [US5M](../docs/evidence.md#us5m).

The dense retrospective mask requires occupied M5 buckets and excludes silences of at least 15 minutes intersecting setup or exposure. The 317 versus 238 retained primary closes returned +7.94R and -26.65R after the debit. Requested-risk later total -3.44R versus original -3.51R. Dense mask conditions partly on realized exposure; it is not a live filter. Eight fixed past-only covariates generally show larger within-bin shifts than composition changes, with intervals spanning zero. [US5M](../docs/evidence.md#us5m).

The 60-minute benchmark uses start Ask and endpoint Bid, divided by opening width. Paired counts 410 and 320; all-supported clock counts 972 and 707. Endpoints need quotes within five minutes and no intersecting 15-minute material gap. At that horizon 94 discovery and 91 later fill-relative endpoints follow actual exit, counterfactual observations only. Diagnostics use 4,999 circular stationary date resamples, mean length 28 days, sensitivity 7 and 56. Intervals are exploratory and not multiplicity-adjusted; all historical samples are spent. [US5M](../docs/evidence.md#us5m).

### Prospective methodology and decision to stop

Proposed 728 civil dates, 502 NYSE cash-session analysis origins and fixed burnoff, not a certified Exness trading calendar. Trial never released. V001 used 4,800 synthetic null trials and passed its written 5% simultaneous upper-bound gate, not the nominal 1% target; weakest nominal 95% coverage 90.125%. V002 retained the mask and used a 28-lag Bartlett studentized statistic, 450,000 training paths and 500,000 fresh validation paths across ten families. Long-regime challenge had symmetric zero ensemble mean, sign regimes lasting 200 days on average. It rejected 6,593/50,000 paths and covered all three prespecified shifted truths on 62.718% of supported paths; simultaneous rejection upper bound 13.616%, coverage lower bound 62.109%. Nine other families passed, but qualification required every family to pass both gates, so the overall V002 method remained UNQUALIFIED. At true +0.05R per origin, simulated power in IID normal, moderately correlated normal and persistent skew examples was 3.76%, 1.40% and 0.18%. These are assumed synthetic generators, not measured market errors or power. [US5S](../docs/evidence.md#us5s).

Subsequent owner decision on 4 December 2026: withdraw Stage 4 before release. The calibration archives record the preceding preflight results, not this later author decision. Source binding and continuity remained unresolved at closure. No prospective capture, shadow replay or trade occurred. The unmet historical promotion criterion and inconclusive mechanism are preserved. This is resource allocation, not proof that all ORBs are ineffective. [US5S](../docs/evidence.md#us5s).

### Reproducibility of the extension

Public JSON preserves the rounded discovery surface (milli-R), the complete frozen later join (closed totals in micro-R), annual cohorts, first-passage counts, reported benchmark intervals and synthetic validation counts. All 1,152 grid identities and 93 paired rows were checked against retained CSVs at disclosed rounding. The public renderer rebuilds the figures, not the original daily series, quote replay, significance tests or Monte Carlo trials. Implementation and publication were AI-assisted under the research owner's direction.

## Primary scorecard methods

The [scorecards](../data/orb-primary-scorecards.json) contain aggregate inputs and derived statistics for the previously frozen cash-open primary and timing primary. The price-R verification checked all five source archive SHA-256 digests and eleven selected member hashes against the retained original packages and their manifests; exact member pins are in the scorecard file. The extraction reconciled 738 timing trade outcomes and 2,403 nominal origin-date outcomes to the discovery and later reports. Both timing periods' raw profit factors and exit-ordered closed-trade drawdowns matched the report; the later 0.05R-debit profit factor and drawdown matched as well. The discovery debit metrics were calculated from its original closes with the same deduction, without changing entry or exit rules. The later outcome history is spent. [US5D](../docs/evidence.md#us5d) · [US5O](../docs/evidence.md#us5o) · [US5M](../docs/evidence.md#us5m).

For the cash-open primary, the 377 native discovery closes reconcile to the original summary. The eligible calendar of 1,278 dates includes the flagged zero recorded execution convention; the full-calendar daily series was rebuilt from the qualified commission scenario trade ledger and checked against every row of the 1,257-date common-calendar subset. The later receipt reports 74 and 40 natural closes for A and B, with 186/187 and 148/148 known daily outcomes. Only B supports a complete later daily Sharpe proxy. The original compact later receipt lacked individual losing-trade counts and payoff magnitudes, so later realised average win/loss ratios remain null in the price-R scorecard. The fixed planned target remains 1.5R. Observed natural-close totals from A are not a full-cohort result. [ORBF1](../docs/evidence.md#orbf1) · [ORBF2](../docs/evidence.md#orbf2).

### Definitions and comparability

- Raw total price R is the sum of the signed, initial-risk-normalised outcomes of natural closes. Expected payoff is total R divided by the number of closes, and win rate is strictly positive outcomes divided by all closes. Profit factor is positive R divided by absolute negative R.
- Cost-adjusted total and expected payoff use the original commission scenario for cash-open and the hypothetical 0.05R deduction per close for timing. The two cost models are distinct. Neither is historical all-in broker net.
- Closed-trade drawdown starts at zero and is the largest peak-to-trough decline in cumulative R ordered by exit. Recovery is total R divided by drawdown on the same basis. Negative recovery is possible. The quote-marked cash-open series includes open positions valued at source quotes and excludes fees and financing. It is not an account equity curve. No corresponding exact quote-marked timing drawdown is available; extrema alone cannot recover it. The cash-open simulator’s balance and equity drawdowns use a separate USD account basis. Historical broker-net P&L remains unknown.
- The realised average win/loss ratio divides mean positive R by absolute mean negative R; the timing entry-geometry ratio averages actual entry-to-target distance relative to initial risk before execution effects. These differ from one another and from the fixed cash-open planned target.
- Daily R Sharpe proxy = mean daily R / sample standard deviation times the square root of the annualisation factor. Timing uses 365 civil origin dates per year, including known zero-action dates. Cash-open uses 252 eligible sessions per year and the original entry-date attribution. Cash-open discovery keeps flagged no-data dates as zero recorded contribution; later incomplete data are not imputed. The zero benchmark and square-root scaling are descriptive conventions, without serial-dependence correction. The cash-open MT5 Sharpe is a separate report statistic, and the timing strategy has no qualified MT5 Sharpe. Do not compare the two studies' proxies as if they shared identical risk or calendar assumptions.

The scorecards expose sample means, sample deviations, counts, total R, reported drawdowns and payoff summaries so arithmetic ratios can be checked from public aggregates. Reproducing the drawdown path, daily moments, and trade signs from original events still requires retained private records. The publication update used recovered reports and the original price-R records.


### Recovered cash-open MT5 accounts

Three authenticated Strategy Tester reports cover the frozen cash-open primary, each independently initialized in USD with $100,000, a fixed 0.10 lots, 1:100 leverage and Model 4 real ticks. Their trade lifecycles reconcile with the corresponding original natural-close ledgers. OOS A retains incomplete confirmation coverage on 16 October 2025 (186 of 187 eligible dates). OOS B covers 148 of 148 eligible dates. Drawdowns and Sharpe ratios describe each account separately. Historical broker net remains unknown for both strategies. [Original later observation](../docs/evidence.md#orbf2) · [Report recovery](../docs/evidence.md#orbn1).

| Tester account metric | Discovery | OOS A | OOS B |
| --- | --- | --- | --- |
| Initial balance (USD) | 100000.00 | 100000.00 | 100000.00 |
| Simulated net profit (USD) | 118.77 | 1.51 | 13.38 |
| Gross profit (USD) | 459.96 | 89.84 | 69.25 |
| Gross loss (USD) | -341.19 | -88.33 | -55.87 |
| Profit factor | 1.35 | 1.02 | 1.24 |
| Expected payoff (USD/trade) | 0.32 | 0.02 | 0.33 |
| MT5 Sharpe ratio | 4.18 | 0.26 | 2.18 |
| MT5 recovery factor | 2.39 | 0.07 | 0.72 |
| Closed trades | 377 | 74 | 40 |
| Trading deals | 754 | 148 | 80 |
| Winning trades | 178 | 32 | 17 |
| Losing trades | 199 | 42 | 23 |
| Win rate (%) | 47.21 | 43.24 | 42.50 |
| Average winner (USD) | 2.58 | 2.81 | 4.07 |
| Average loser (USD) | -1.71 | -2.10 | -2.43 |
| Maximal balance drawdown (USD) | 48.18 | 20.06 | 15.69 |
| Balance drawdown at USD maximum (%) | 0.05 | 0.02 | 0.02 |
| Relative balance drawdown (%) | 0.05 | 0.02 | 0.02 |
| Balance drawdown at percentage maximum (USD) | 48.18 | 20.06 | 15.69 |
| Maximal equity drawdown (USD) | 49.66 | 21.61 | 18.56 |
| Equity drawdown at USD maximum (%) | 0.05 | 0.02 | 0.02 |
| Relative equity drawdown (%) | 0.05 | 0.02 | 0.02 |
| Equity drawdown at percentage maximum (USD) | 49.66 | 21.61 | 18.56 |
| Deal profit before charges (USD) | 138.44 | 4.40 | 17.22 |
| Recorded commission (USD) | 0.00 | 0.00 | 0.00 |
| Recorded swap (USD) | -19.67 | -2.89 | -3.84 |
| Recorded fee (USD) | 0.00 | 0.00 | 0.00 |
| Realised cash reward/risk | 1.507151 | 1.334937 | 1.676950 |

The net result reconciles to deal profit plus recorded commission, swap and fees. The tester recorded swaps and zero commission and fees. Profit factor divides profitable position cash by the magnitude of losing position cash. Expected payoff divides net profit by reported trades. Realised cash reward/risk divides the mean winning cash result by the magnitude of the mean losing cash result before rounding the two means. These are separate from the price-R measures and the hypothetical commission scenario. [Report recovery](../docs/evidence.md#orbn1).

The maximal drawdown gives the largest peak-to-trough drop in dollars and the percentage at that event. Relative drawdown gives the largest percentage drop and the dollar amount at that event. Absolute drawdown measures decline below the opening deposit. The HTML recovery factors in these three reports match net profit divided by maximal equity drawdown at display precision. The MQL5 API’s similarly named statistic uses maximal balance drawdown. Sharpe and equity drawdown are values emitted by the tester. The closed-deal ledger lacks the intratrade observations needed to reconstruct them. [MetaTrader 5 testing report](https://www.metatrader5.com/en/terminal/help/algotrading/testing_report) · [MQL5 testing statistics](https://www.mql5.com/en/docs/constants/environment_state/statistics) · [Report recovery](../docs/evidence.md#orbn1).

#### Additional report diagnostics

The tester labels below are transcribed at reported precision. MFE and MAE are maximum favourable and adverse excursion. The history-quality label describes the tester’s input classification. The original source coverage remains governed by the separate qualification and missing-data records. [MetaTrader 5 testing report](https://www.metatrader5.com/en/terminal/help/algotrading/testing_report) · [Report recovery](../docs/evidence.md#orbn1).

| Tester account metric | Discovery | OOS A | OOS B |
| --- | --- | --- | --- |
| Arithmetic holding-period return | 1.0000 (0.00%) | 1.0000 (0.00%) | 1.0000 (0.00%) |
| Geometric holding-period return | 1.0000 (0.00%) | 1.0000 (0.00%) | 1.0000 (0.00%) |
| Absolute balance drawdown (USD) | 17.22 | 20.06 | 3.42 |
| Absolute equity drawdown (USD) | 18.11 | 20.11 | 4.82 |
| Largest winner (USD) | 7.16 | 6.39 | 6.89 |
| Largest loser (USD) | -4.87 | -7.49 | -5.30 |
| Long trades (win rate) | 211 (49.29%) | 41 (41.46%) | 26 (38.46%) |
| Short trades (win rate) | 166 (44.58%) | 33 (45.45%) | 14 (50.00%) |
| Losing trades (share) | 199 (52.79%) | 42 (56.76%) | 23 (57.50%) |
| Longest win streak (USD) | 8 (23.44) | 4 (9.95) | 3 (11.73) |
| Longest loss streak (USD) | 10 (-20.37) | 7 (-20.06) | 6 (-11.37) |
| Largest streak profit (trades) | 24.40 (6) | 9.95 (4) | 11.73 (3) |
| Largest streak loss (trades) | -20.37 (10) | -20.06 (7) | -15.69 (5) |
| Average win streak | 2 | 2 | 2 |
| Average loss streak | 2 | 2 | 3 |
| Shortest holding time | 0:01:04 | 0:02:29 | 0:12:01 |
| Longest holding time | 70:45:00 | 49:00:23 | 94:42:53 |
| Average holding time | 7:06:40 | 6:21:24 | 11:18:00 |
| Correlation (profit, MFE) | 0.72 | 0.73 | 0.75 |
| Correlation (profit, MAE) | 0.59 | 0.76 | 0.71 |
| Correlation (MFE, MAE) | 0.0280 | 0.2461 | 0.2853 |
| Linear regression correlation | 0.83 | 0.38 | 0.58 |
| Linear regression standard error | 18.37 | 5.19 | 4.35 |
| Minimum margin level | 1735235.88% | 1519699.85% | 1314068.46% |
| Z-score (reported probability) | -1.39 (83.55%) | -0.20 (15.85%) | -0.67 (49.71%) |
| OnTester result | 0 | 0 | 0 |
| Tester bars | 116387 | 19373 | 16004 |
| Tester ticks | 53926382 | 27239432 | 32209594 |
| Tester symbols | 1 | 1 | 1 |
| Tester history quality label | 100% real ticks | 100% real ticks | 100% real ticks |

Public aggregates support arithmetic checks and reproduction of the displayed scorecards. The original HTML, deal ledgers, tester settings and quote archives stay private. Native parity with the frozen full-day timing R1 implementation was unresolved in both periods, so all timing MT5 account metrics remain unavailable. The existing timing price-R figures still come from the original Python replay. [Machine-readable scorecards](../data/orb-primary-scorecards.json) · [Report recovery](../docs/evidence.md#orbn1).
