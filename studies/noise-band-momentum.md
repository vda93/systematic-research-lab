# Noise Band Momentum

## Hypothesis and benchmark

The D003 portfolio splits target risk equally between S&P 500 and Nasdaq 100 index CFDs. A move beyond the band triggers a trade in its direction. At eleven half-hour New York cash checkpoints the signal compares completed Bid closes across the frozen lookback. The threshold is 1.4 times the square root of the lookback in bars times the arithmetic average of the last 14 true ranges. The frozen settings came from earlier research. A synchronized replay asked whether shifting more nominal risk to SP improved on the equal-risk anchor after executable sizing constraints.

Five allocation arms shared each venue-specific support mask. Minimum lots made equal nominal risk different from equal deployed cash exposure. SP-only earned the most modeled dollars at the observed quote cost in both histories. The equal split had a higher daily Sharpe than the S&P-only model on both feeds. In the Vantage comparison, the interval for the difference between a 70% S&P tilt and equal weights included zero after the smaller cost stress.

## Paired account model

Each supported stretch starts flat with USD 10,000 and targets 0.20% aggregate nominal risk. The dollar totals sum separate segments. The drawdown row gives the maximum of the retained within-segment marked drawdowns.

The Vantage sample begins March 28, 2022 and ends December 4, 2026. The Exness attempt spans January 2, 2020 to October 23, 2026, with the first supported date on January 30, 2020. The Exness panel uses Exness quotes under the Vantage monetary assumptions. Unusually frequent zero spreads in the SP feed limit what this comparison can say about executable costs. Both histories share market regimes and the same account model.

## Costs and selection

The base model uses bid and ask prices with no additional booked commission. Cash profit factor divides winning dollars by absolute losing dollars. Sharpe divides mean daily modeled profit by its sample standard deviation over supported dates and multiplies by the square root of 252. The stress test deducts a fraction of each opening trade's actual dollar risk from the saved closing cash result. Fills, lots and admission stay fixed. At the higher debit, removing the largest five stressed winners leaves both samples negative.

Retrospective diagnostics tested the known band and volatility grid and the separate allocation family. Results varied with the scoring objective, block length and deflation assumptions. The wider discovery search remains only partly known. These data have been used for selection or diagnostics.

The separate Tester Lite report contains 1,168 trades and uses a different starting equity and risk model. Standalone legs, ideal fixed-dollar controls and runtime sizing are separate records. The replay target cannot be used to interpret runtime leverage or demo and live performance.

## Results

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

## Verification

Sources: synchronized Vantage and Exness portfolio replays. The ledger review recomputed cash results and cost scenarios from saved fills. It read the largest marked drawdown from each set of segment reports. Neither drawdown describes a continuous account. The standalone test and selection diagnostics come from separate reports.

These historical models do not establish live returns.

[Evidence register](../docs/evidence.md#nbm) · [Aggregate table](../data/noise-band-momentum-public.json)
