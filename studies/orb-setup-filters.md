# Opening-range breakout: do the filters hold up in later history?

**Another ORB study | New York cash open | US500 and USTEC CFDs**

[Research library](README.md) · [Technical appendix](orb-setup-filters-appendix.md) · [Aggregate results](../data/orb-setup-filters-public.json) · [Sources](../docs/evidence.md#orbf1)

I tested a cash-open breakout setup, compared range lengths and directions, and later added an exponential moving average (EMA) trend filter. The research question was whether filtering the entries improved performance and whether the selected setups held up in later historical data.

**Finding:** every selected US500 setup weakened in the later periods. The bidirectional setup with a volatility filter retained a small positive observed result, but a hypothetical extra-cost debit erased it. EMA's discovery results were mixed, and no EMA-filtered variant received a qualified later test. **Decision: no candidate promoted.** [ORBF1](../docs/evidence.md#orbf1), [ORBF2](../docs/evidence.md#orbf2)

## The idea and the exact setup

The working hypothesis is that a confirmed move beyond the opening range can capture continuation. A volatility filter based on average true range (ATR) asks whether the opening range is suitably sized relative to recent movement; a trend filter asks whether the breakout agrees with the prevailing direction. These are plausible mechanisms to test, not demonstrated explanations for the results or claims of a novel trading idea.

The reference setup uses a **15-minute range starting at 09:30 New York time**, a completed candle to confirm the breakout, and a **1.5R target**. Here, R measures outcome relative to the trade's initial price risk. [ORBF1](../docs/evidence.md#orbf1)

![Candlestick illustration of the opening range, completed confirmation, next-quote entry, stop, and target](../figures/orb-setup-filters-setup-candles.svg)

*Illustrative M15 midpoint candles.* The highlighted candle spans 09:30 to 09:45 New York time; the following candle confirms the breakout at 10:00. Entry uses the next eligible Ask quote, with the stop exactly at the range low and a target 1.5 times initial price risk from entry. The EMA200 line illustrates the optional filter added later during discovery. Prices and EMA context are synthetic, and the trade's later outcome is unspecified. [ORBF1](../docs/evidence.md#orbf1)

| Component | Rule |
| --- | --- |
| Range | High and low of midpoint quotes, `(Bid + Ask) / 2`, from the cash open; alternatives use 5 or 30 minutes |
| Confirmation | Completed M15 midpoint close outside the range; preceding completed M15 close inside it, including the boundaries |
| Direction | Long only in the reference; long and short in the bidirectional variant |
| Entry and exit | Next eligible quote: buy at Ask and exit at Bid; sell at Bid and exit at Ask |
| Risk and target | Stop at the opposite range boundary; target 1.5 times initial price risk from actual entry |
| Entry window | First confirmation at 10:00 for OR5/OR15, 10:15 for OR30; last signal candle starts 11:45 and closes 12:00 |
| Positions | One currently open position per entry session; older sessions may overlap; no scheduled daily exit, breakeven, or trailing stop |
| Volatility filter | Optional Wilder ATR(1344) on M15; opening-range width / ATR must be within [1.25, 3.0] |
| Later EMA extension | Optional EMA200 on M15; long signal above the average, short below; equality rejects |

The clock follows New York daylight saving time. Indicators use **all available completed CFD M15 bars**, including outside the cash session. [ORBF1](../docs/evidence.md#orbf1)

**Execution changes the tested strategy.** Raw stop or target prices outside the diagnostic contract's tick grid were rejected, never rounded. For the selected US500 bidirectional ATR setup in discovery, the recorded rejection sequence assigned **715 of 1,890 signals** to this check; **377 became trades**. These results belong to that admission rule. [Exact mechanics and qualification limits](orb-setup-filters-appendix.md#execution-and-native-qualification). [ORBF1](../docs/evidence.md#orbf1)

## The experiment

I compared **2 markets × 3 range lengths × 2 directions × ATR on/off × EMA on/off = 48 configurations**. The matrix was fixed before the comparison outcomes, but the historical sample had already been inspected. This was discovery, not a pristine holdout. I later froze seven candidates, including benchmarks and exploratory alternatives, before opening their later strategy results. [Selection reasons](orb-setup-filters-appendix.md#candidate-selection). [ORBF1](../docs/evidence.md#orbf1), [ORBF2](../docs/evidence.md#orbf2)

| Sample | Entry-session period | Purpose |
| --- | --- | --- |
| US500 discovery | 1 March 2020 through 31 March 2025 | Compare variants and select candidates |
| USTEC discovery | 1 March 2020 through 28 February 2025 | Same discovery design |
| Later cohort A | 1 June 2025 through 28 February 2026 | Frozen evaluation; 187 eligible sessions, incomplete coverage |
| Later cohort B | 1 April through 31 October 2026 | Frozen evaluation; 148 eligible sessions |

Here, **historical OOS** means a later evaluation under frozen rules. These were retrospective tests. March 2026 entries were excluded after an engineering test disclosed a US500 outcome; related prior exposure also existed for USTEC. Globally untouched later history was not established. Only US500 completed qualified later tests. [ORBF2](../docs/evidence.md#orbf2)

## In sample versus later history

The comparison holds each setup fixed and uses **average gross R per natural close**, with trade counts alongside it. Gross price R includes quoted spread through Bid/Ask execution, but excludes commission and other account charges. A natural close reaches the strategy's stop or target; cutoff liquidation is excluded.

![Same US500 setups: average gross R per close in discovery and two later cohorts](../figures/orb-setup-filters-comparison.svg)

| US500 setup, EMA off | IS closes | IS mean R | A closes | A mean R | B closes | B mean R |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| OR15, long only, no ATR | 322 | +0.163 | 65 | -0.110 | 35 | -0.005 |
| OR15, long only, ATR | 211 | +0.245 | 41 | -0.013 | 26 | -0.045 |
| **OR15, long and short, ATR** | **377** | **+0.187** | **74** | **+0.063** | **40** | **+0.056** |
| OR5, long only, no ATR | 240 | +0.238 | 54 | -0.234 | 29 | -0.142 |

**All four later-tested setups have EMA off.** Cohort A contains incomplete observations, so these closes do not establish a complete-cohort return. The table is a descriptive comparison, not a formal test of a regime change. [ORBF1](../docs/evidence.md#orbf1), [ORBF2](../docs/evidence.md#orbf2)

The long-only alternatives turned negative in both later cohorts. The bidirectional ATR candidate retained a smaller positive result. This does not isolate a causal benefit from short selling: enabling shorts also changes which signals occupy the session's position slot. [Profit factors, drawdowns, and totals](orb-setup-filters-appendix.md#matched-results).

## What did adding EMA change?

**I later added EMA200 during discovery**, before freezing the later shortlist. To avoid judging it from attractive examples, the summary below includes every matched EMA-off/on pair, holding market, range, direction, and ATR setting fixed. PF is gross winning R divided by the absolute value of gross losing R. [ORBF1](../docs/evidence.md#orbf1)

![Every matched EMA-on minus EMA-off difference in commission-scenario R per common eligible day](../figures/orb-setup-filters-ema.svg)

Each dot shows **EMA on minus off**, using the common discovery calendar. Positive values favor EMA. The chart contains all **24 matched comparisons**, twelve per market, on commission-scenario R per common eligible day. These configurations overlap; the dots are descriptive differences, not independent trials or individual significance estimates. [ORBF1](../docs/evidence.md#orbf1)

| Effect of enabling EMA | US500, 12 pairs | USTEC, 12 pairs |
| --- | ---: | ---: |
| PF higher / lower / unchanged at published precision | 5 / 6 / 1 | 11 / 1 / 0 |
| Commission-scenario R per common day higher / lower | 2 / 10 | 6 / 6 |
| Realized gross drawdown lower / higher / unchanged at published precision | 12 / 0 / 0 | 8 / 3 / 1 |
| Fewer trades | 12 | 12 |

Lower drawdown came with reduced participation, so it cannot by itself establish a stronger edge. For example, US500 OR5 long-only without ATR saw PF **fall from 1.456 to 1.360** after adding EMA. [Matched examples and full surface](orb-setup-filters-appendix.md#ema-comparisons). [ORBF1](../docs/evidence.md#orbf1)

The paired daily-return analysis did not establish an EMA improvement. Across the full **27-contrast family**, no main effect, interaction, or cross-market difference survived Holm correction. These comparisons test differences between configurations, not every strategy's absolute expectancy. The shortlisted EMA-on USTEC variant was blocked by source defects, so **EMA's later performance remains unknown**. [ORBF1](../docs/evidence.md#orbf1), [ORBF2](../docs/evidence.md#orbf2)

## Was the remaining positive result convincing?

Under the published-commission assumption, the primary bidirectional ATR setup produced approximately **+5.32R across 114 natural closes**, or **+0.047R per close**, across the two separately initialized later cohorts. A fixed-trade sensitivity shows how little margin remained. [ORBF2](../docs/evidence.md#orbf2)

![Observed closed-trade scenario total as additional hypothetical cost per fill side increases](../figures/orb-setup-filters-cost-sensitivity.svg)

At the released rounding, the line is `adjusted R = 5.319 - 2 × 114 × c = 5.319 - 228c`, where c is the additional R debit per fill side. It crosses zero at approximately **0.0233R per side**. This is arithmetic on the same observed closes from separately initialized cohorts, not a complete-cohort or continuous account return. [ORBF2](../docs/evidence.md#orbf2)

| Additional hypothetical cost per fill side | Combined observed scenario R |
| --- | ---: |
| None | +5.32 |
| 0.025R | -0.38 |
| 0.05R | -6.08 |

This subtracts two fill-side debits per closed trade. It is not measured slippage, and financing remains extra. The commission schedule is a later published assumption applied to history; historical all-in broker net performance remains unknown. [Cost definition and arithmetic](orb-setup-filters-appendix.md#costs-and-uncertainty). [ORBF2](../docs/evidence.md#orbf2)

For fully observed Cohort B, the supplemental mean was **+0.0120 scenario R/day**, with a **95% block-bootstrap interval of [-0.0573, +0.0870]**. The interval includes meaningful losses and gains. The complete primary statistic remained unavailable because of Cohort A's missing confirmation coverage. A small positive closed-trade total did not resolve that uncertainty. [ORBF2](../docs/evidence.md#orbf2)

## What the evidence supports

**No candidate promoted.** The later observations weakened the discovery case, and the remaining positive margin was sensitive to additional costs. This conclusion applies to these tested setups and samples; it does not establish that every opening-range breakout is ineffective.

Two data limits matter to that decision. Discovery retained missing-source sessions with zero recorded execution contribution in its calendar denominator. Later missing daily outcomes were unavailable, not zero; censored trades were excluded from natural-close results. USTEC received no qualified later result. These policies and their implications are explicit in the [coverage record](orb-setup-filters-appendix.md#coverage-and-missing-observations).

The useful research outcome is a narrower claim: attractive discovery metrics, native execution qualification, and evidence of a tradable edge are separate achievements. I kept the candidate rules frozen and withheld promotion when the later evidence was insufficient. Further work would require complete admissible data and a fresh evaluation sample, rather than tuning on these now-observed results.

## US500 timing-search extension

This is a distinct frozen rule set, not another ATR/EMA variant of the cash-open experiment. [Timing-study appendix](orb-setup-filters-appendix.md#us500-timing-study).

### Part II: a separate US500 timing study

I next tested whether time of day itself carried a repeatable breakout advantage. This is a different rule set from the cash-open filter tests above. It uses a Bid opening range, completed M5 breakout logic with frozen first-bar and market-versus-retest rules, a midpoint stop, and a structural target one range width beyond the broken boundary. Entry expires two hours after the range ends; open positions and pending orders can block subsequent anchors. No forced midnight exit.

The fixed design was 96 New York quarter-hour anchors, opening ranges of 5, 15, 30 and 60 minutes, and LONG, SHORT or BOTH: 1,152 configurations. Discovery ran from 1 February 2020 to 30 November 2023, with December reserved for existing exposure. The Python quote-side replay consumed 32,405,629 ordered Exness observations. This is a price-space model, not qualified native execution or all-in broker economics.

| Property | Separate timing-search rule |
| --- | --- |
| Clock | America/New_York with historical daylight saving rules |
| Opening range | Bid highs and lows; 5, 15, 30 or 60 minutes |
| Entry | Frozen first-bar and completed M5 logic; market or boundary retest |
| Exit | Midpoint stop; target one range width beyond the break |
| State | Per-cell occupancy; natural exits or explicit censor at tape fence |
| Outcome in R | side × (exit price − entry price) / absolute(entry price − initial stop), where side is plus one for long and minus one for short |

[US5D](../docs/evidence.md#us5d)

### Search the whole clock before selecting

All 1,152 cells reached a terminal disposition: 1,137 valid and 15 scientific-invalid. Valid means the result passed the recorded replay checks; it does not establish complete historical quotes or qualified native execution. Within the valid group, 36 had no completed trades or opening quotes. There were 171 positive raw total price-R cells and only 54 remained positive after an illustrative 0.05R extra debit per trade.

I looked for neighbouring settings, not a single attractive peak. Each rectangle consisted of three consecutive clock anchors and two adjacent range lengths in the same direction. All members had to meet the trade-count, profit-factor and annual-stability screen. There were 82 individually passing cells, but none of the 846 rectangles passed in full.

![Three direction panels show the complete discovery grid; invalid and no-opening-quote states are distinct and the selected morning cell is outlined](../figures/us500-timing-surface.svg)

*Mean price R per closed trade rounded to thousandths. Colour bins saturate at extremes. Invalid cells are not zero returns; white cells have no opening quotes or completed trades.*

[US5D](../docs/evidence.md#us5d)

### Freeze candidates and test later history

The union of the descriptive screen and sufficiently traded extra-cost survivors, plus a negative comparison control, produced 93 frozen identities. The sole primary was 09:45 NY OR60 LONG. The later New York origins were 1 January 2024 to 30 September 2026, with October burnoff. Related US500 strategies had already inspected some of this history, so this was historical OOS relative to discovery, not a globally untouched holdout.

All 93 completed. Raw mean R/trade declined in 86; 23 retained positive raw totals and only 3 stayed positive after the 0.05R debit. Of 76 inference-eligible cells, none passed even an unadjusted positive-mean test at the five-percent level (minimum marginal p = 0.2733). None survived the frozen Holm correction. Ineligible cells remain visible.

![All frozen candidates and the control plotted on their discovery and later mean R per trade; primary and stressed survivors highlighted](../figures/us500-timing-transfer.svg)

*The diagonal means unchanged raw R per trade. The points are correlated configurations, not independent trials or broker-net results.*

[US5O](../docs/evidence.md#us5o) · [US5D](../docs/evidence.md#us5d)

### The primary did not qualify; both baskets lost

The primary fell from +70.57R on 418 discovery closes to +12.49R on 320 later closes. After the illustrative 0.05R debit, the total moved from +49.67R to -3.51R. The primary endpoint was the later mean per nominal New York origin date, not per executed trade: -0.00350R, with reported 95% block-bootstrap interval [-0.04048, +0.03384] R per origin and Holm p equal to one. The interval spans gains and losses; it does not establish negative expectancy.

Both fixed-weight baskets lost after the debit (-25.82R and -45.00R). These are weighted sums of standalone ledgers, not shared-account execution. No exploratory survivor was promoted.

| Primary metric | Discovery | Historical OOS |
| --- | --- | --- |
| Natural closes | 418 | 320 |
| Raw total R | +70.57R | +12.49R |
| After 0.05R per trade | +49.67R | -3.51R |
| Win rate | 45.22% | 40.00% |

![Annual raw and extra-debit price-risk totals for the unchanged primary candidate](../figures/us500-timing-annual.svg)

*Returns are attributed to signal-origin year. The boundary years have shorter origin windows. Extra cost is a hypothetical debit, not measured commission or slippage.*

[US5O](../docs/evidence.md#us5o) · [US5M](../docs/evidence.md#us5m)

### What changed in the completed trades?

I reconciled the original ledgers rather than retune the strategy. Winning closes fell from 189/418 (45.22%) to 128/320 (40.00%), with no breakevens. Target and stop classifications matched those signs. Signal and fill rates per calendar date rose, while average winning and losing magnitudes changed little.

A symmetric expectancy decomposition attributes -0.13783R per trade to sign-frequency change, offset by +0.00415R and +0.00387R from payoff sizes. The total change was -0.12981R per trade. Exploratory date-block intervals for the win-rate difference [-12.08, +1.27] percentage points and mean-return difference [-0.31179, +0.04210] R/trade both contain zero.

![Arithmetic contribution of win-frequency and average winning and losing sizes to the observed expectancy change](../figures/us500-timing-decomposition.svg)

*Arithmetic decomposition at published rounding, not a causal explanation or a statistically established structural break.*

[US5M](../docs/evidence.md#us5m)

### Follow the original held paths

I divided held paths by which threshold was first crossed: favourable or adverse 0.25R relative to actual entry risk. Target conversion fell within both groups. The first-state mix accounts for -0.65 percentage points of the win-rate shift and within-state conversion for -4.56 points. This is descriptive and uses post-entry information.

Market entries dominated both samples; retests were too sparse for a strong separate conclusion. The later dense gap-free sensitivity still lost. Neither requested-entry risk normalization nor removing gap-exposed observations rescued the primary.

| First passage | Discovery target conversion | Later target conversion |
| --- | --- | --- |
| Favourable | 109/189 (57.67%) | 70/135 (51.85%) |
| Adverse | 80/229 (34.93%) | 58/185 (31.35%) |

![Target-conversion rates after first favourable or adverse quarter-risk move](../figures/us500-timing-passage.svg)

*Each denominator is the number of original paths in that first-state group. Both conditional-change intervals span zero.*

[US5M](../docs/evidence.md#us5m)

### Was it the signal or the market?

I compared forward quote moves from actual fills with those from the fixed 10:45 New York clock at 30, 60 and 120 minutes. At 60 minutes on paired dates, the clock weakened by 0.09758 opening widths and the fill-relative move by 0.05297. Fill minus clock improved by 0.04461, with interval [-0.01154, +0.09857]. The broad supported-date and no-signal reference intervals also spanned zero.

The paired dates condition on fills, actual fill times differ from the clock, and some endpoints follow the original exits: they are counterfactual observations, not extra strategy profit. Past-only covariates did not establish a market-state explanation. Omitting discovery 2021 reduced the raw mean change to -0.0774R/trade. Broad market change, signal-specific change and discovery selection luck remain observationally unresolved.

![Five exploratory 60-minute period-change estimates and date-block intervals for clock, fill and paired difference](../figures/us500-timing-benchmark.svg)

*Endpoint Bid minus start Ask, scaled by opening width. Paired dates condition on original fills; the comparison does not isolate a causal signal effect.*

[US5M](../docs/evidence.md#us5m)

### Why I stopped the prospective study

A separate prospective study was proposed with unchanged rules and a frozen future calendar. The initial synthetic calibration passed its written permissive gate but did not establish its nominal error-rate target. A revised fixed-calendar studentized method was tested on 500,000 fresh synthetic paths; 9 of 10 families met both the 1% false-positive and 95% interval-coverage gates. Qualification required every family to pass both gates.

The prespecified long-regime challenge failed: 13.186% false positives and 62.718% coverage. The method therefore remained unqualified. Coverage is the share of supported paths whose intervals covered all three prespecified shifted truths. These are synthetic calibration results, not evidence of an actual US500 regime. The method also had low simulated power at modest positive means.

After reviewing these results, I closed the US500 timing branch on 4 December 2026 and withdrew the proposed 2027 to 2028 programme before release. This was my subsequent research decision; the calibration archives record the preflight results, not the later withdrawal. The primary did not meet its frozen promotion criterion, the cause of its observed deterioration remained unresolved, and further acquisition and inference had low expected informational value relative to cost.

![Synthetic false-positive and interval-coverage results across ten predeclared validation families with long-regime failure highlighted](../figures/us500-timing-calibration.svg)

*Synthetic validation, not market data. Rates condition on supported paths. A false positive is any rejection across the registered null shifts; coverage requires all shifted interval truths to be covered. Lines show nominal targets; qualification uses simultaneous exact binomial bounds. No prospective evaluation or trading occurred.*

[US5S](../docs/evidence.md#us5s)

## Primary strategy performance scorecards

The two primary configurations retain their original definitions and cost assumptions. [Machine-readable scorecards](../data/orb-primary-scorecards.json) · [Metric definitions and source checks](orb-setup-filters-appendix.md#primary-scorecard-methods).

### Cash-open primary

| Primary metric | Discovery | Later A | Later B |
| --- | --- | --- | --- |
| Natural closes | 377 | 74 | 40 |
| Win rate | 47.21% | 43.24% | 42.50% |
| Raw total R | +70.55R | +4.69R | +2.22R |
| Commission-scenario total | +63.74R | +3.54R | +1.78R |
| Profit factor, raw | 1.348 | 1.101 | 1.095 |
| Expected payoff, raw / commission scenario | +0.187 / +0.169R | +0.063 / +0.048R | +0.056 / +0.044R |
| Closed-trade drawdown, raw | 23.90R | 9.13R | 7.07R |
| Quote-marked drawdown, raw | 24.46R | 9.76R | 7.65R |
| Daily R Sharpe proxy, commission scenario | 1.135 | Not available | 0.283 |
| Recovery, raw | 2.952 | 0.514 | 0.314 |
| Planned reward/risk | 1.50:1 | 1.50:1 | 1.50:1 |
| Realised average win/loss | 1.507:1 | Not available | Not available |

The cash-open primary uses the original observed natural closes. Its gross closed-trade and source-quote-marked drawdowns are measured in R, not account balance or equity. The cost scenario uses the published commission assumption. Later A has incomplete daily coverage, and the later compact receipts do not establish individual losing-trade counts or realised average payoff ratios. The cohorts remain separate. Historical broker net is unknown. [ORBF1](../docs/evidence.md#orbf1) · [ORBF2](../docs/evidence.md#orbf2)

### Full-day timing primary

| Primary metric | Discovery | Historical OOS |
| --- | --- | --- |
| Natural closes | 418 | 320 |
| Win rate | 45.22% | 40.00% |
| Raw total R | +70.57R | +12.49R |
| After 0.05R per trade | +49.67R | -3.51R |
| Profit factor, raw / after debit | 1.301 / 1.202 | 1.064 / 0.983 |
| Expected payoff, raw / after debit | +0.169 / +0.119R | +0.039 / -0.011R |
| Closed-trade drawdown, raw / after debit | 15.56 / 18.68R | 12.22 / 16.11R |
| Daily R Sharpe proxy, raw / after debit | 1.317 / 0.930 | 0.321 / -0.090 |
| Recovery, raw / after debit | 4.537 / 2.659 | 1.022 / -0.218 |
| Average winning trade, raw | 1.616R | 1.626R |
| Average losing trade magnitude, raw | 1.025R | 1.019R |
| Realised average win/loss | 1.576:1 | 1.596:1 |
| Mean entry reward/risk geometry | 1.612:1 | 1.619:1 |
| Quote-marked drawdown | Not available | Not available |

The timing primary uses raw price R and the illustrative per-trade cost debit. Drawdown follows the exit-ordered closed-trade series. No quote-marked account equity curve or historical broker-net result is established. The payoff ratio is the observed average winner divided by the average losing magnitude; entry geometry measures the target relative to the actual initial risk. [US5D](../docs/evidence.md#us5d) · [US5O](../docs/evidence.md#us5o) · [US5M](../docs/evidence.md#us5m)

The daily R Sharpe proxy uses calendar-date outcomes for the timing study and eligible-session outcomes for the cash-open study. It assumes a zero benchmark and annualises the mean divided by sample standard deviation, without adjusting for serial dependence. It is descriptive, not an account-return Sharpe or an additional promotion test.

## What readers can reproduce

The [released aggregates](../data/orb-setup-filters-public.json) and [renderer](../scripts/render_orb_setup_filters.py) rebuild the charts, paired summaries, and displayed cost arithmetic. They do **not** reproduce the reported bootstrap inference without the private daily series, or the market experiments without private quote, trade, and implementation records. [Reproducibility boundary](orb-setup-filters-appendix.md#evidence-and-reproducibility).

This is a separate study from [ORBINDEX](orbindex.md). I directed the research questions, comparisons, and final decisions; implementation and test automation were **AI-assisted**.

The [timing-search aggregate](../data/us500-timing-public.json) and [renderer](../scripts/render_us500_timing.py) reproduce the extension's figures. Original strategy replay, date-block inference and Monte Carlo calibration require retained private evidence.

*Presentation revised 4 December 2026; all original research outcomes unchanged.*
