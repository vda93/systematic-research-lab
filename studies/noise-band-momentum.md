# Noise Band Momentum

How far does the Nasdaq have to move before we follow it?

A move that looks extreme half an hour after the open might be ordinary by lunchtime. Noise Band Momentum gives the market more room as the day goes on.

The signal stayed profitable after the split. One R is the initial risk per trade. Waiting one second to enter cut the combined result by about a third.

### The idea

## Why the band widens

Zarattini, Aziz and Barbon asked how far the S&P 500 ETF normally moves by each time of day. We adapted that idea for the Nasdaq-100. Our threshold doubles when four times as much time has passed.

[Original paper](https://concretumgroup.com/wp-content/uploads/2026/02/Beat-the-Market.pdf) · [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4824172)

### The paper’s rule and our square-root formula

Zarattini, Aziz and Barbon’s study of the S&P 500 ETF asked how far price usually travels by a given time of day. Their band uses absolute moves at the same clock time over the preceding 14 sessions and accounts for the overnight gap. We borrowed the question and tested a different volatility measure on a Nasdaq-100 contract for difference.

Imagine independent half-hour moves of similar variance. After four steps the variance is four times as large, but the standard deviation only doubles. We use that square-root relationship as a starting point. Actual returns can be dependent, and average true range (ATR) is only a proxy for dispersion.

At checkpoint K, subtract the pre-open bid close from the latest completed bid close and divide by ATR. Buy above +1.4 × √K and sell below −1.4 × √K. Round the boundary to the nearest 0.05 ATR before comparing. A close exactly on the line does nothing.

![The same move matters more early in the day](../figures/noise-band-momentum-entry.svg)

Illustration with a fixed reference and volatility. At checkpoint four the upper boundary is 2.80 ATR. The blue close at 3.10 qualifies. Later points illustrate the signal only.

## From a signal to an exit

At each half-hour close, compare the move since before the open with recent volatility, measured by average true range (ATR). Buy above the band or sell below it. At the fourth check, the move must exceed 2.8 ATR.

### How to calculate ATR and a worked example

The regular New York cash session provides eleven decision points. At each one we count back K bars from the completed bar to obtain the reference. We use bars that actually exist, including overnight history when estimating volatility. True range is the largest of the high minus low and the absolute distances from each extreme to the previous close. ATR is the simple average of the last 14 completed true ranges.

For example, with a reference of 15,000 and ATR of 20 points, the fourth boundary sits 56 points away. A close of 15,062 qualifies. The buy pays the ask, so its initial 40-point risk is measured from the entry price. A short enters at the bid. We use the opposite side to exit.

| Decision | Frozen rule |
| --- | --- |
| Initial protection | Two ATR, the raw distance defining 1R |
| Once ahead by 1R | Trail two ATR behind the best qualifying price |
| Stop updates | At least 300 seconds apart |
| Maximum hold | 20 actual half-hour bars |
| Time exit | 90 seconds before the cash close, adjusted for short sessions |
| Primary cost | Recorded bid and ask plus one index point per round trip |

### Performance

## Did the gains continue after the split?

The Nasdaq rule earned 67.78R in discovery. It added 31.69R from January 1, 2025 through July 2026, taking the total to 99.46R before rounding the separate periods.

### Returns by period and how to read the line

Returns are added before rounding. The vertical marker shows the first calendar day of the later test. Monthly totals hide fluctuations within each month.

| Result in R | Discovery | Out of sample | Total |
| --- | --- | --- | --- |
| Nasdaq-100, spread plus one point | +67.78 | +31.69 | +99.46 |

![Noise Band Momentum  /  Cumulative R](../figures/nasdaq-history.svg)

January 2020 to July 2026. The curve sums returns on 1,598 fully supported dates. It excludes unknown outcomes and keeps valid no-trade days at zero. This is the original signal test, separate from the two-index account replay.

### In sample · 2020 to 2024

## The first backtest barely had a signal to test

Our first implementation had enough price history to calculate volatility at just four of 2,756 checkpoints in 2022. We corrected the history before evaluating the signal. Two discovery years still lost money.

### Data repairs, missing quotes and exclusions

In 2022 the initial reconstruction had a valid volatility estimate at only four of 2,756 checkpoints. The current bar could be present while the indicator lacked the preceding bars. We corrected the history used to warm the indicator. We also found instances where the platform received a quote but its configured session rejected trading. The corrected replay assumes permission during the research session.

We read 79 monthly Exness USTEC2 archives containing about 198 million observations. We require an executable quote within five seconds at the cutoff. A gap over 60 seconds while exposed leaves the path unresolved. Of 1,653 scheduled dates across both periods, 18 predate the feed, 11 have no cash quotes and 26 are censored. A supported day with no trade adds zero. An unknown outcome stays unknown.

The discovery years include both weak and strong periods. The next chart counts individual completed trades, so it includes known exits on partially observed days. That distinction explains why its annual returns add to more than the primary result.

![Two losing years in the original Nasdaq sample](../figures/noise-band-momentum-years.svg)

The feed begins on January 29, 2020. The year 2025 starts the later sample. Only the first seven months of 2026 are included.

### Out of sample · January 2025 to July 2026

## Did the unchanged rule keep working?

Average profit per usable day rose from 0.0559R to 0.0821R. The win rate hardly changed. The size of the wins relative to the losses made the difference.

### Sample history, resolved trades and complete dates

Yes, within this historical model. The mean rose from 0.0559R to 0.0821R per supported date. The win rate barely moved. The ratio of gross winning R to gross losing R improved, so the payoff distribution mattered more than the proportion of winners.

We originally reserved the later history. It was opened on November 16, 2026. We have since used it for diagnostics. A higher mean in the second column alone cannot establish that the underlying effect grew.

| Nasdaq-100 | Discovery | Later |
| --- | --- | --- |
| Scheduled dates | 1,258 | 395 |
| Fully supported dates | 1,212 | 386 |
| Supported-date result | +67.78R | +31.69R |
| Mean per supported date | +0.0559R | +0.0821R |
| Resolved trades | 857 | 282 |
| Censored trades | 25 | 1 |
| Resolved-trade result | +76.43R | +31.69R |
| Profit factor per trade | 1.203 | 1.299 |
| Win rate | 51.11% | 51.42% |

## Two totals for the same backtest

Adding every known exit gives +108.11R. Restricting the calculation to days we can fully reconstruct gives +99.46R. We use the second figure to compare signals.

### Why incomplete days matter

Across all 1,139 completed trades the total was +108.11R. Known exits on days with an unresolved path contributed +8.65R. Leaving those days out gives +99.46R for the primary comparison, computed before rounding. The five best months contributed +49.98R. The other months together earned +49.48R.

We can sum returns across supported periods. We cannot tell how much an uninterrupted account would have lost during a gap. That is why a chart joining those periods into a continuous account balance would be misleading.

### After the split · Retrospective checks

## Did the signal beat the placebos?

The rule beat all 1,000 random direction controls and 999 of 1,000 random entry schedules. Moving the checkpoints gave no clear winner. Following the move looks more convincing than trading at these exact minutes.

### Placebos, signal permutations and sign randomization

Each placebo used dates available to both rules. Reversing direction also hurt. The permutation test shuffled the order of signals. Only 74.16% of dates were usable across every shuffle, below the required 90%. The test was inconclusive.

We also flipped the signs of entire blocks of returns 40,000 times per block length. Under the assumption that either sign was equally likely, the one-sided tail fractions were 0.315% for five-date blocks and 0.275% for twenty. These checks use history already examined during development.

## Would annual refitting help?

We chose new settings using past data, then tested them on the next year. The refitted version won twice in five attempts. Delaying entries by one second did much more damage.

### Walk-forward design, parameters and cost assumptions

We tried nine combinations of band width and ATR length on an expanding training window. Each time we took the training winner into the following held year and scored it against the original rule on common dates. All five rounds chose a multiplier of 1.6 and a 12-bar ATR. The refitted version won only two of five rounds at the two-point cost.

Execution timing mattered more. In a separate one-point comparison on matching dates, waiting one second to enter reduced the result by 32.72R. A delayed order can pay a worse price precisely when a fast move triggers the signal.

![Refitting and execution delay answer different questions](../figures/noise-band-momentum-timing.svg)

The upper pair covers five walk-forward comparisons. The lower pair measures a one-second delay on the full matched replay. The two experiments use different support and costs.

## Did we pick lucky settings?

Using the original scoring rule, the best settings in one half of the data fell below the median in the other half about 70% of the time (PBO). Ranking by Sharpe cut that figure to 20%.

### PBO, DSR and a Monte Carlo test across nine settings

For the Probability of Backtest Overfitting (PBO) check we compared nine band and ATR combinations on 1,591 shared dates. Each of 924 splits used six of twelve blocks for selection and the other six for evaluation. With two extra points of cost, the original return score penalized lost dates. Its winner fell below the median in 644 splits (69.70%). Sharpe ranking gave 188 (20.35%). The splits overlap.

The Deflated Sharpe Ratio (DSR) compares the frozen signal with a hurdle for trying nine settings. Using the observed spread of Sharpe ratios gave 96.08% at two points. Assuming independent daily observations to estimate uncertainty gave 73.03%. The settings were highly correlated, and the original search may have been larger.

For the Monte Carlo check we removed each setting’s mean return and sampled the same blocks across all nine. In 20,000 draws per block length, how often did the best simulated Sharpe reach the actual frozen rule’s Sharpe? Across 5, 20 and 60 sessions the frequencies ranged from 2.01% to 3.26% at two points and from 6.38% to 8.30% at three. These are results under a specified zero-mean model.

| Added cost | Annualized Sharpe | DSR, nine settings | Alternative DSR |
| --- | --- | --- | --- |
| 1 point | 1.002 | 98.75% | 84.98% |
| 2 points | 0.842 | 96.08% | 73.03% |
| 3 points | 0.682 | 90.05% | 57.82% |

### Portfolio follow-up · Overlapping history

## What survived when orders had to fit a small account?

We then split risk equally between the S&P 500 and Nasdaq-100. After a 0.10R charge per close, missing the five best wins turned both quote histories negative. Each stretch restarted at $10,000. The Nasdaq curve above uses a single index.

### Account resets, quote sources and full portfolio results

We paired the S&P 500 and Nasdaq-100 with half the nominal risk assigned to each. This later experiment, D003, asks whether a portfolio can implement the signal with minimum lot sizes. It reuses earlier dates. Each supported stretch starts flat with USD 10,000 and targets 0.20% combined nominal risk. Rounding can leave the legs with different actual cash risk.

Vantage runs from March 28, 2022 to December 4, 2026. The Exness attempt runs from January 2, 2020 to October 23, 2026, with first support on January 30. The second replay projects Vantage monetary terms onto Exness quotes. The histories differ in length, and unusually frequent zero spreads on the S&P feed make the base costs uncertain.

S&P alone made the most modeled dollars among five allocations at observed prices. Equal weights produced a higher daily Sharpe than S&P alone on both feeds. On Vantage, the interval comparing a 70% S&P tilt with equal weights still included zero at the smaller stress.

In the separate five-allocation test at +0.05R, strict Sharpe PBO was 43.40% on Vantage and 35.71% on Exness quotes. The equal split’s five-trial DSR was 89.80% and 93.32%, respectively. The feeds share market history.

| Comparison | Vantage | Exness quotes |
| --- | --- | --- |
| Period | Mar 2022–Dec 2026 | Jan 2020–Oct 2026 |
| Supported / scheduled | 1,142 / 1,178 | 1,598 / 1,712 |
| Reset segments | 34 | 79 |
| Reported maximum segment drawdown (marked) | 1.18% | 1.51% |
| Closes | 1,193 | 1,649 |
| Win rate (%) | 50.38 | 51.79 |
| Cash profit factor | 1.272 | 1.277 |
| Observed quotes · USD | +1,156.41 | +1,610.75 |
| Observed quotes · Sharpe | 1.236 | 1.267 |
| +0.05R · USD | +653.13 | +919.17 |
| +0.05R · Sharpe | 0.701 | 0.726 |
| +0.10R · USD | +149.86 | +227.59 |
| +0.10R · Sharpe | 0.161 | 0.181 |
| +0.10R · USD excluding top five stressed wins | -81.49 | -25.28 |

![Modeled USD across reset segments](../figures/noise-band-momentum.svg)

Each extra debit is a fraction of initial dollar risk per close. Holding orders fixed, the 0.10R charge plus removal of the five largest remaining wins leaves both totals negative.

### Verdict

## Where the evidence stops

The signal held up better than the case for tuning it. The next test should measure what orders actually cost in the second after a signal, including rejected orders.

### Return conventions and limits of the replay

The Nasdaq signal persisted in the later period. The portfolio could lose its entire modeled surplus to a combination of higher costs and a few missed winners. A useful next measurement would compare the recorded signal price with actual executable quotes one second later, including rejected orders.

The standalone replay and walk-forward reports use normalized returns. The paired account ledgers use cash gains divided by absolute cash losses for profit factor. Daily Sharpe uses the mean divided by the sample standard deviation times √252. No additional commission is booked in the base case. Cash totals sum reset segments. Drawdown is the largest reported within-segment marked loss. The separate platform simulation uses different capital and risk settings.

## Sources and scope

Zarattini, Aziz and Barbon (2024), Beat the Market: An Effective Intraday Momentum Strategy for S&P500 ETF (SPY), SSRN 4824172.

Nasdaq technical record, revision 3. Corrected replay V003 and robustness study RB001 cover support, annual returns, controls, delays and walk-forward selection.

D003 synchronized portfolio replays. Retained account ledgers supply cash outcomes. Segment reports supply marked drawdown. The nine-setting review supplies selection diagnostics. The supported-date ledger supplies the Nasdaq curve.
