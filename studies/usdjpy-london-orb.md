# London Breakout

What happens after London breaks the morning range?

A simple USDJPY rule gives the market one hour to break out and the rest of the London day to keep going. There is no profit target.

Ten trades accounted for nearly all of the later profit. Without them, +59.74R fell to +0.91R.

### The trade

## A one-hour window in London

From 06:00 up to 09:00 London time, record the highest and lowest bid. From 09:00 up to 10:00 enter once on the first bid strictly outside that range. A touch does not trigger an entry. A break above buys at the ask. A break below sells at the bid. Historical London daylight saving determines both windows.

The opposite edge is the stop. I accept the available exit price if the market jumps past it. If the trade survives, close on the first supported quote from 18:00. One R is the distance from the executable entry to the original stop. A small opening range can make an ordinary afternoon move worth several R.

![The morning range sets the risk on both sides](../figures/usdjpy-london-orb-entry.svg)

Illustrative long trade. The trigger uses the first qualifying quote, without waiting for the candle to close. If neither edge breaks in the entry hour, the day finishes flat.

### Performance

## How much came after the split?

From January 1, 2024, the rule added 59.74R at recorded prices and 32.42R under higher costs. The two lines show how the cost gap widened over time.

### Returns by period and how to read the line

Returns are added before rounding. The vertical marker shows the first calendar day of the later test. Monthly totals hide fluctuations within each month.

| Result in R | Discovery | Later test with prior exposure | Total |
| --- | --- | --- | --- |
| Recorded spread and commission | +92.24 | +59.74 | +151.98 |
| Fixed spread, commission and slippage | +41.87 | +32.42 | +74.29 |

![London Breakout  /  Cumulative R](../figures/london-history.svg)

January 2020 to November 2026. Each eligible London day starts flat. Both lines include commission. The stress test uses a fixed 1.2-pip spread and one extra pip of round-trip slippage. The curve excludes open losses.

### In sample · January 2020 to December 2023

## Which days count?

I could evaluate 963 weekdays. On 386 the price stayed inside the range during the entry hour. Counting those days at zero, the rule made +0.09579R per day.

### Coverage, commissions and the denominator

Each London date starts hypothetically flat. Before scoring a trade I check whether Exness Raw Spread quotes can support that day’s range, entry and exit rules. This gives the return on an eligible day. It leaves continuous account exposure during outages unanswered.

From January 29, 2020 through December 29, 2023 I admitted 963 of 1,023 weekdays. On 386 of those days the market never broke the range in time. Those zeros belong in the average. The remaining 577 trades earned +92.24R after observed spreads and a modeled commission of USD 3.50 per 100,000 units per side.

Dividing by trades gives about +0.160R per trade. Dividing by every admitted day gives +0.09579R. The second figure is the more useful one when comparing two schedules that trade at different frequencies.

### Later test with prior exposure · January 2024 to November 2026

## Did the same clock still work?

The later test earned +59.74R. Nearly three quarters came in 2024. In 2025 the same rule earned just +1.55R and lost 5.91R under higher costs. Related USDJPY studies had already used some of this history.

### Dates, exposure and annual breakdown

I froze the rule before evaluating January 1, 2024 through November 30, 2026. The first usable date was January 2. Of 761 weekdays, 749 qualified and 313 had no breakout. The win rate barely changed, but mean return fell to +0.07976R per admitted date. Other USDJPY work had already used related history. This is a chronological check with prior exposure.

The path matters. In 2024 the rule made +44.09R. In 2025 it added only +1.55R at recorded prices and lost 5.91R under higher costs. The first eleven months of 2026 contributed +14.10R in the base case and +2.72R under stress.

## What if spreads were wider?

The recorded spread was zero at 432 of 436 entries. Charging a fixed spread and extra slippage still left a profit, but the range of plausible average returns included zero.

### 20,000 block draws and uncertainty around the mean

In the later sample, 432 of 436 entry quotes showed zero spread. Observed prices enter the base model directly and assume zero latency. What if a trader consistently paid more? I replaced the recorded spread with a fixed 1.2 pips, kept commission, then added another pip of round-trip slippage.

Using 20,000 block draws, I varied the sign of centered daily returns together within 28-calendar-day blocks. This preserves some dependence between nearby dates. The conditional 95% intervals for base mean R per admitted day were [0.02807, 0.16418] in discovery and [0.00703, 0.15268] later. The reported later interval under combined stress includes zero. A positive stressed total alone cannot settle the question.

| Cost model | Discovery | Later |
| --- | --- | --- |
| Recorded spread and commission | +92.24R | +59.74R |
| Fixed spread and commission | +66.13R | +45.40R |
| Fixed spread, commission and extra slippage | +41.87R | +32.42R |

## How many winners carried the result?

I ranked the settled trades separately within each cost model and removed the largest gains without replacing them. Dropping a single winner left +46.29R in the base case. Dropping ten removed roughly 98.5% of the net gain. At higher costs, removing just five already pushed the total below zero.

A trader cannot identify those winners in advance. This exercise measures how sensitive the history is to missing a handful of moves. It also explains why capping profits would change the strategy enough to require its own test.

![The later result depends on a small number of trades](../figures/usdjpy-london-orb-tail.svg)

The ten largest base-case wins contributed about 58.83R. Under stress, the remaining trades lost 23.88R.

### After the split · Schedule sensitivity

## Could I have picked a better hour?

I compared 27 nearby schedules. With higher costs, the schedule chosen on one half of the data lost money on the other half in roughly one split out of five.

### Probability of Backtest Overfitting (PBO) and split results

I went back to discovery history and varied range start, range end and exit across 27 nearby schedules. Requiring usable quotes for every schedule left 929 common dates. I trimmed the last one to form 16 consecutive blocks of 58. Each of the 12,870 ways to choose eight blocks for training leaves eight for comparison.

Rank the schedules by average daily R on the training half. How often does the winner fall to the middle of the pack or worse on the other half? At recorded costs it happened in 39.21% of splits. Under stress the fraction rose only slightly, but the frequency of an outright loss in the other half changed sharply.

Here PBO counts a training winner that ranks at or below the median on the complementary dates. It rose from 39.21% to 41.52%. A poor rank and a loss are different outcomes. Several schedules can make money together.

| Training winner on complementary dates | Recorded + commission | Combined stress |
| --- | --- | --- |
| Median rank or worse | 39.21% | 41.52% |
| Negative mean R | 1.06% | 21.90% |
| Mean R per day in training | +0.1346 | +0.0711 |
| Mean R per day on remaining dates | +0.0956 | +0.0355 |

## Sharpe ratios after costs and selection

On the later sample, the statistical score for a positive Sharpe ratio fell from 98.66% to 87.74% when trading costs rose. Adjusting for the choice of schedule also weakened the discovery result.

### PSR versus DSR and why the dates differ

The Probabilistic Sharpe Ratio (PSR) measures evidence that average return per unit of volatility exceeds zero. It accounts for skewness and unusually large moves. A few extreme wins can still make these estimates unstable.

The Deflated Sharpe Ratio (DSR) raises the benchmark to allow for trying 27 schedules. This calculation uses 929 shared discovery dates. The PBO exercise needed equal blocks, so it used 928. Counting all 27 schedules as independent is an assumption. Their returns were correlated, and the full search history is unknown. These percentages do not give the probability of future profit.

| Test and sample | Recorded + commission | Combined stress |
| --- | --- | --- |
| PSR, 963 discovery days | 99.77% | 89.45% |
| PSR, 749 later days | 98.66% | 87.74% |
| DSR, 929 shared discovery days | 99.30% | 79.87% |

## The two historical samples side by side

The original schedule ranked sixth of 27 at recorded prices and second under stress. There was little reason to switch hours after seeing those results.

### Full comparison and metric definitions

The original schedule ranked sixth of 27 by mean on the common discovery panel and second under stress. The schedule test reuses overlapping dates and closely related rules. The full number of earlier trials is unknown.

The table returns to the full eligible samples. Profit factor (PF) divides gains by absolute losses in net R. Drawdown (DD) measures declines in cumulative closed daily returns. Open-position losses can be larger.

| Comparison | Discovery | Later test |
| --- | --- | --- |
| Admitted / weekdays | 963 / 1,023 | 749 / 761 |
| Closes | 577 | 436 |
| Win rate (%) | 46.79 | 46.33 |
| PF | 1.342 | 1.307 |
| Net R | +92.24 | +59.74 |
| R per admitted day | +0.09579 | +0.07976 |
| Closed DD (R) | 13.07 | 11.00 |
| Net R excluding ten largest wins | +25.52 | +0.91 |
| Combined stress · net R | +41.87 | +32.42 |
| Combined stress · PF | 1.146 | 1.159 |
| Combined stress · closed DD (R) | 17.79 | 17.12 |

![Modeled net R by historical sample](../figures/usdjpy-london-orb.svg)

The historical comparison and the winner-removal test answer different questions. The last pair uses base costs and excludes the top ten winners in each period.

### Verdict

## What would count as new evidence?

I still need genuinely new dates and real execution costs. A few missed breakouts could change the conclusion.

### What the historical records can establish

The later period finished positive at both cost levels. The much weaker middle year, the dependence on a few winners and the uncertain stressed mean make execution central to the next test. I would need unseen dates with the clock unchanged, including rejected orders, missed breakouts and realized costs. I have no completed prospective sample to append.

The reconstruction and chronological evaluation provide the daily and cost ledgers. The interval estimates and local schedule rankings come from separate reports. Financing, actual account access and fills remain unresolved. The monthly curve represents hypothetical trades starting flat each day.

## Sources and scope

The USDJPY reconstruction uses the same London clock and execution rules in both periods.

C001 discovery and C002 chronological evaluation. Monthly totals and winner-removal scenarios were recalculated from the later cost ledger.

The local schedule study uses discovery dates only. Its training and comparison splits overlap. The confidence intervals come from the archived evaluation.
