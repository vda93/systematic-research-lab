# London ORB · USDJPY

## Original rule and reconstruction

The starting point was TradingSteady’s video “I Backtested the London Breakout Strategy – Here’s What Worked”, which presented the fixed USDJPY London breakout. The reconstruction froze the creator's chosen schedule and protective stop. Exact trigger comparisons, zero latency and quote-side fills were engineering conventions.

Build the Bid range from six to nine in London local time, with historical daylight saving transitions. Enter on the first strict Bid break before ten, buying at Ask or selling at Bid. Use the opposite range edge as the stop and the first available exit quote at or after 18:00 London time if the stop has not fired.

Discovery (C001) covers January 29, 2020 to December 29, 2023. The chronological comparison (C002) covers January 1, 2024 to November 30, 2026, with the first admitted session on January 2, 2024. Each London date starts flat. R measures the original executable fill-to-stop distance. Profit factor divides positive net R by absolute negative net R. Drawdown uses closed daily results and excludes open-position losses. Flat no-breakout dates count in daily expectancy. Dates without enough coverage are excluded under the contract.

## Discovery and later test

The main model uses observed Bid and Ask and a commission of USD 3.50 per 100,000 units per side. The stress combines a 1.2 pip counterfactual fixed spread, the same commission and 1 pip extra round-trip slippage.

Zero spread appears at 432 of 436 later-sample entries, making the fixed-spread panel important. The ten largest winners accounted for 98.5% of later net R. Removing them measures concentration. It does not simulate a tradable filter. The stressed later interval includes zero.

## What the local search tested

The discovery analysis compared 27 nearby start, end and exit schedules on common dates. Ranking by mean return, the estimated probability of backtest overfitting rose from 39.21% to 41.52% under stress. This measures how often the training winner ranked at or below the median on the complementary sample. Split overlap and highly correlated variants limit interpretation.

Across complementary splits, the original schedule generally beat the schedule selected on the training half. The creator's wider search is unknown. Both chronological samples are spent, and the later dates had prior exposure through other USDJPY work.

The results describe a historical quote model with assumed costs. Actual account fills, periods of venue unavailability and broker cash economics require separate evidence.

## Results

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

## Verification

Sources: TradingSteady’s original rule and the discovery and later London episode ledgers. The ledger review recomputed returns, concentration and closed drawdowns from the retained scenarios. It did not rerun order execution from ticks or recalculate the archived intervals. The later interval under combined stress includes zero, so the historical result remains inconclusive under that assumption.

These historical models do not establish live returns.

[Evidence register](../docs/evidence.md#lorb) · [Aggregate table](../data/usdjpy-london-orb-public.json)
