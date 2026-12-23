# Systematic trading research

**[Read the studies and see the charts](https://vda93.github.io/systematic-research-lab/)** · [Andrew Vu on LinkedIn](https://www.linkedin.com/in/andrew-vu-4861b9191/)

I test short-term trading rules in currencies and stock indices. The part I care about most is what happens after I stop changing the rules. Do they still work on later dates? Could I actually trade at the prices in the backtest?

| Study | What I found |
| --- | --- |
| [FX Opening Range Breakouts](https://vda93.github.io/systematic-research-lab/ror-retest.html) | Buying at a fixed time earned more. The drawdown on closed trades was nearly four times as deep. |
| [Noise Band Momentum](https://vda93.github.io/systematic-research-lab/noise-band-momentum.html) | The Nasdaq rule made money on reserved dates. Across the full sample, a one-second delay cost about a third of the gain. |
| [London Breakout](https://vda93.github.io/systematic-research-lab/usdjpy-london-orb.html) | Ten trades accounted for almost all the later profit on USDJPY. |
| [US Cash Open Breakouts](https://vda93.github.io/systematic-research-lab/orb-setup-filters.html) | Every long-only setup I took forward lost money in both later periods. |
| [US500 Breakout Timing](https://vda93.github.io/systematic-research-lab/us500-breakout-timing.html) | After costs, none of the shortlisted start times passed the test for a positive average return. |
| [Global Index Breakouts](https://vda93.github.io/systematic-research-lab/orbindex.html) | Two German portfolios gained in risk units. All three lost euros at a fixed trade size. |
| [Trading Economic News](https://vda93.github.io/systematic-research-lab/macroimpulse.html) | Spreads widened and orders slipped around releases. I shelved the strategy. |

## Check the research

[Technical records by study](studies/README.md) · [Sample limitations](docs/research-atlas.md) · [Data and figures](data/README.md)

The charts show simulated trades. You can [rebuild the figures](docs/security.md#reproduce-the-checks) from the published summaries. The original quotes, trade logs and trading software are private, so you can’t rerun the market backtests here.

I choose the questions and make the research decisions. I use AI to help with implementation, analysis and testing. [Sources and authorship](docs/provenance.md)
