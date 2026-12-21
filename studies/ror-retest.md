# FX Opening Range Breakouts

Does waiting for a breakout improve the trade?

Should you buy when the clock says so, or wait for price to break the morning range? I tested both on USDJPY and AUDJPY.

Buying without confirmation earned more, but the largest decline in closed results was nearly four times as deep. The two rules also faced very different rejection rates.

### The trade

## How far is too far to chase?

Suppose a currency pair trades between 99 and 101. Once the range closes, the high becomes the trigger, the midpoint at 100 becomes the stop and a full range above the high gives a target of 103. The trade is long. I want a move that has begun, with enough distance left to pay for being wrong.

For the next 120 minutes, wait for the first completed five-minute bid candle to close strictly above the high. On the next quote, buying at an ask of 101.40 risks 1.40 to make 1.60. The trade qualifies. Buying at 102 risks 2 to make 1. In that case the rule waits for a pullback to the high. If price runs away, I can miss the move.

That test uses the original range geometry even when I later change the exit. Otherwise, a more distant target could let extra trades through the entry filter and I would be comparing different signals.

![A close above the range still has to pass a price test](../figures/ror-retest-entry.svg)

Illustrative prices. A wick above the range does not qualify. The close triggers the check and the ask determines whether there is room to enter.

### Performance

## How did the portfolios perform across the split?

I applied the same weights to both periods, splitting risk between two rules in P0 and three in P3. After January 1, 2024, P0 added 43.25 budget-R and P3 added 52.06. One budget-R is the risk shared across the portfolio.

### Returns by period and how to read the line

Returns are added before rounding. The vertical marker shows the first calendar day of the later test. Monthly totals hide fluctuations within each month.

| Result in budget-R | Discovery | Retrospective comparison | Total |
| --- | --- | --- | --- |
| Two-way baseline (P0) | +36.24 | +43.25 | +79.49 |
| Three-way challenger (P3) | +83.46 | +52.06 | +135.52 |

![FX opening ranges  /  Cumulative budget-R](../figures/fx-history.svg)

February 2020 to July 2026. Returns follow the setup date after a 0.05R debit per close. The portfolios were assembled with hindsight, so the split is chronological. December 2023 allowed trades to settle. The later September to November comparison is shown separately.

### In sample · 2020 to 2023

## What happens if I let winners run?

Across 40 starting rules and 12 range lengths, larger targets earned more per trade. The price was a longer wait between wins. At a 5R target, the typical longest losing streak reached 22 trades. One R is the initial risk per trade.

### How the 2,400 tests were built

I started with 40 timing and direction rules from earlier research. The discovery history contains 386.45 million ordered Exness bid and ask observations across seven currency pairs and the German equity index. I used February 1, 2020 through November 30, 2023 for new setups and left December for existing positions to finish.

For each rule I tried 12 range lengths, from 5 to 60 minutes in five-minute steps. Each had the original exit and four fixed targets. This made 2,400 combinations. One R measures the distance from requested entry to initial stop. A worse fill can therefore lose more than one R.

The first pass had 478 valid combinations per fixed target. Moving the target from 2R to 5R increased the median return per trade. It also nearly doubled the typical longest losing streak. Each column below is a separate median across rules.

| Target | Mean R per trade | Closed drawdown | Longest losing run |
| --- | --- | --- | --- |
| 2R | +0.081 | 24.53R | 12 |
| 3R | +0.108 | 28.08R | 16 |
| 4R | +0.118 | 33.68R | 19 |
| 5R | +0.131 | 36.24R | 22 |

## Why the longer targets became harder to judge

I tried targets as far away as 15R. A trade that stays open longer has more chances to hit a gap in the quotes. By 15R I could fully trace just four of the 480 rules.

### Coverage and costs across all 7,200 tests

I extended the grid to 15R, then required every position to have a traceable outcome. Longer trades have more opportunity to encounter a gap in the quote history. At 2R I could follow 233 of 480 policies completely. At 15R only four survived. Ranking those four against the earlier 233 would mix a target change with a change in who made it into the comparison.

Across all 7,200 combinations, 6,051 policies were censored, 72 reached the cutoff and 30 were invalid. The 1,047 complete policies included 289 original exits. I kept known days with no trade in daily averages. At added debits of zero, 0.05R and 0.10R per close, respectively 830, 659 and 425 complete policies had positive average daily returns. Many shared the same trades.

![Complete price histories become scarce at distant targets](../figures/ror-retest-coverage.svg)

The stricter reconstruction changed the denominator. Bars count fully observed rules, including losing ones. They do not measure profitability.

### Retrospective comparison · January 2024 to July 2026

## Would a wider stop survive the next period?

I gave five promising rules 25% more room before stopping out. Two still earned more in the later period. All five suffered deeper losses while positions were open. I kept the original stops.

### Five paired tests, uncertainty and prior exposure

I carried 19 frozen rules into 943 New York calendar dates and allowed August for settlement. Fifteen paths were complete. Four had gaps. Related research had already touched these dates, so the split tests chronological persistence with limited independence.

Five comparisons widened the stop by 25% while keeping returns in the original risk unit. A fixed trail follows the best price by a set distance. A volatility trail adjusts that distance to recent movement. Each row subtracts the standard stop’s daily result from the wider stop’s result on matching dates after a 0.05R charge per close. All five differences were positive in discovery. Only two stayed positive.

I required evidence of improvement after accounting for five attempts. Every one-sided Bonferroni-adjusted lower bound was negative. All five wider stops also increased drawdown when open positions were marked to market. I kept the original stop.

| New York start and exit | Discovery Δ | Later Δ | Later lower bound |
| --- | --- | --- | --- |
| USDJPY 07:00 range | +0.01308 | −0.00391 | −0.02802 |
| USDJPY 00:30 range | +0.00620 | −0.00661 | −0.03499 |
| USDJPY 03:15 fixed trail | +0.02148 | +0.01346 | −0.02538 |
| USDJPY 03:15 volatility trail | +0.01958 | +0.00673 | −0.02802 |
| AUDJPY 21:45 volatility trail | +0.00526 | −0.02157 | −0.03506 |

## Could buying at the same time do as well?

One budget-R is the total risk shared across the rules. The baseline buys USDJPY and AUDJPY, risking half the budget on each. I deduct 0.05R per closed trade before applying those weights. Dropping the breakout requirement earned an extra 7.31 budget-R, but drawdown rose from 8.94 to 34.74. The filter may help most by changing when I take risk.

### Entry times, position weights and rejected orders

The baseline puts half its risk in a 20-minute USDJPY range starting at 03:15 New York time and half in a 45-minute AUDJPY range starting at 21:45. Both buy only. Each uses the midpoint stop and range target. Unused risk stays idle. A 1R gain on one half contributes 0.5 budget-R before the extra debit.

I removed the need for breakout confirmation while keeping the clock. The control closed 679 trades against 671 and made 7.31 more budget-R. That undermines the simplest explanation for the profit. Buying the US and Australian dollars against the yen at those hours could already have captured much of the drift.

The paths differed. The control recorded 637 modeled rejections against 10. Its largest decline in cumulative realized returns, assigned to setup dates, grew from 8.94 to 34.74 budget-R. Waiting may change when capital is tied up. The comparison cannot isolate the cause of the smaller drawdown.

![Buying without confirmation earned more](../figures/ror-retest-control.svg)

Drawdown is shown as a positive loss magnitude. This calculation omits open losses. The marked drawdowns in the portfolio table use a different path.

### Robustness checks

## Could a random rule do as well?

The breakout beat 9,996 of 9,999 random direction rules. The entry hour was much harder to defend. More than half the alternative schedules had incomplete histories.

### Placebo design and missing outcomes

Both tests replayed orders on the historical quotes at an extra 0.05R per close. Against random directions the baseline gained an average 0.04452 budget-R per day. Its paired 28-day block interval was +0.02410 to +0.06543. Both baseline trades sell yen, so a long period of yen weakness could help both at once.

The timing placebo lost 5,206 of 9,999 paths to incomplete coverage. The baseline beat 4,784 of the 4,793 complete alternatives. Depending on the missing outcomes, its overall win fraction could be anywhere from 47.84% to 99.91%. On the first 109 shared dates the paired interval included zero. Prior selection prevents interpreting these ranks as formal p-values.

## Permutation and Monte Carlo tests

The baseline’s longest losing streak was seven trades. When I shuffled the same trades 10,000 times, the 95th percentile was 13. In a separate Monte Carlo test, doubling the cost per trade raised the share of simulated years ending in loss from 4.20% to 15.30%.

### Trade permutations, block bootstrap and Monte Carlo

A permutation keeps every gain and loss but changes the order. The 95th percentile of closed-trade drawdown was 14.67 budget-R at the primary debit. Random ordering breaks real streaks, so I also kept neighboring days together.

I resampled both pairs together in 28-day blocks. In 20,000 bootstrap draws the 95% interval for daily budget-R was +0.01330 to +0.07552 at the primary debit. Doubling costs widened the downside to −0.00436, with an upper bound of +0.05752.

A separate Monte Carlo exercise built 25,000 simulated 365-day paths per scenario. It sampled recorded daily profit and loss without rebuilding positions across block boundaries. Using only January to July 2026 raised the loss frequencies to 42.77% and 64.64%. That shorter window gave uneven weight to dates near the ends. None of these frequencies forecasts next year.

| Full historical sample | 0.05R debit | 0.10R debit |
| --- | --- | --- |
| Simulations ending below start | 4.20% | 15.30% |
| 95th percentile of closed daily drawdown | 11.40R | 14.37R |
| Result without ten best wins | +33.15R | +16.62R |

### Post-selection · September to November 2026

## What changed in the three-way portfolio?

The baseline (P0) splits risk equally across two rules. The challenger (P3) changes one target and adds an earlier USDJPY trade. Each of its three rules gets one third of the same risk budget. P3 led historically. P0 led in the later comparison.

### Exact allocations, sample dates and performance table

After seeing historical outcomes I compared the baseline (P0) with a second portfolio (P3). The new portfolio divides the same budget into thirds. It keeps AUDJPY, gives the original USDJPY signal a target of three average true ranges (ATR) and adds another USDJPY trade. ATR measures recent movement. The extra trade starts at 00:30, builds a 15-minute range and uses a 0.75 ATR stop with a 3 ATR target.

The new portfolio led historically by 8.82 budget-R using unrounded values. Its longest losing run was 22 trades against seven. The paired historical intervals included zero. Picking among 16 portfolios on overlapping history also gives a lucky combination more chances to surface.

I then kept both allocations unchanged from September 1 to November 29. The comparison includes 90 matched dates, 13 without opening quotes. One rule lacked a complete window on November 30. Its calendar marks still count for drawdown.

| Comparison | P0 | P3 |
| --- | --- | --- |
| Jan 2024–Jul 2026 · closes | 671 | 1043 |
| Jan 2024–Jul 2026 · win rate (%) | 46.05 | 31.35 |
| Jan 2024–Jul 2026 · weighted PF | 1.226 | 1.206 |
| Jan 2024–Jul 2026 · budget-R at 0.05R debit | +43.25 | +52.06 |
| Jan 2024–Jul 2026 · longest losing run | 7 | 22 |
| Jan 2024–Jul 2026 · mean budget-R per close | +0.06445 | +0.04992 |
| Sep–Nov 2026 · closes | 67 | 105 |
| Sep–Nov 2026 · win rate (%) | 52.24 | 28.57 |
| Sep–Nov 2026 · weighted PF | 1.610 | 1.075 |
| Sep–Nov 2026 · budget-R at 0.05R debit | +10.25 | +1.96 |
| Sep–Nov 2026 · longest losing run | 5 | 9 |
| Sep–Nov 2026 · mean budget-R per close | +0.15295 | +0.01871 |
| Historical · budget-R at 0.10R debit | +26.47 | +34.68 |
| Later · budget-R at 0.10R debit | +8.57 | +0.21 |
| Historical · reported marked drawdown (budget-R) | 9.77 | 9.58 |
| Later calendar · reported marked drawdown (budget-R) | 4.87 | 4.33 |

![Budget-R after 0.05R sleeve debit](../figures/ror-retest.svg)

The three-way portfolio went from ahead by 8.82 to behind by 8.28 budget-R on unrounded returns. Compare portfolios within each window. The windows differ greatly in length.

## Did the baseline lead all the way?

September accounted for most of the difference. In October the three-way portfolio made money while the baseline lost it. The reversal within the comparison is a warning against projecting any one month forward.

![The lead narrowed in October](../figures/ror-retest-months.svg)

Returns follow the date of the setup. November ends on the last date for which all four rules had comparable coverage.

## Which trade changed the ranking?

Before weighting, the two versions of the 03:15 trade finished within half an R of each other. The additional 00:30 trade lost 15.09R. It also displaced some of the profitable positions because all three shared the same fixed budget. Deleting it now would create another strategy selected with hindsight.

![One extra USDJPY trade explains most of the gap](../figures/ror-retest-attribution.svg)

Average the first and third rows for the baseline. Average the second, third and fourth for the challenger. Shared signals make the two results dependent.

## Selection risk · PBO and DSR

I compared 16 portfolios after seeing earlier results. When I excluded days near the boundaries between training and test periods, the share of winners that fell below the median rose from 15% to 38%.

### PBO and Deflated Sharpe Ratio for both portfolios

Probability of Backtest Overfitting (PBO) asks how often the training winner ranks poorly on the other half of the data. I divided setup dates into 12 blocks and tested all 924 overlapping half splits at the primary debit. Strict PBO counts a rank below the median. Ranking by mean gave 14.83%, rising to 37.99% with seven days stripped on either side of boundaries. Ranking by Sharpe gave 38.20% before stripping.

The Probabilistic Sharpe Ratio (PSR) scores evidence that average return per unit of volatility exceeds a benchmark, here zero. The Deflated Sharpe Ratio (DSR) raises the hurdle to account for trying multiple alternatives. I used 943 daily portfolio marks and assumed 16 trials. Neither primary DSR cleared the descriptive 95% reference. Earlier experiments make the full trial count unknown.

| Marked daily returns | P0 | P3 |
| --- | --- | --- |
| PSR against zero at 0.05R | 99.56% | 99.60% |
| DSR at 0.05R | 93.08% | 92.91% |
| DSR at 0.10R | 67.13% | 70.98% |

### Verdict

## What remains unresolved?

Neither portfolio has a convincing lead. The later period provided three complete 28-day blocks. The planned comparison needed four.

### Shorter-block sensitivity and accounting definitions

Three complete 28-day blocks were available. The planned interval required four. A sensitivity check with 14-day blocks placed the difference between the challenger and baseline at −0.245 to +0.136 budget-R per matched day. That range permits either ranking. A longer untouched comparison with the same weights and modeled costs is the next informative test.

The historical reconstruction supplies the target grid, paired stops and timing control. The portfolio review and matched extension supply the two allocation panels. Profit factor divides weighted gains by absolute weighted losses. The debit applies before weighting and is additional to bid and ask costs. Historical marked drawdowns come from saved reports. The later review checked peaks and troughs without rebuilding the entire tick path. None of these totals measures broker cash profit.

## Sources and scope

FX discovery grid and quote-gap reconstruction. The first pass and the complete-path census apply different eligibility tests.

Frozen stop comparison and same-clock benchmark. Each paired estimate uses the corresponding unchanged rule.

Portfolio qualification and matched-date extension. The selection review, placebo comparisons and resampling tests use historical returns. The historical curves combine structural and ATR discovery records with the subsequent tests on the same rules. The portfolio choices used previously viewed outcomes.
