# RROR · Two FX opening-range portfolios

## Hypothesis and design

The research asked whether volatility-based exits and an extra USDJPY sleeve could improve on a structural opening-range baseline at the same nominal portfolio risk budget.

The baseline (P0) splits its budget between a USDJPY structural-exit sleeve and the shared AUDJPY sleeve. The challenger (P3) assigns one third each to the shared AUDJPY sleeve and two USDJPY sleeves. The baseline USDJPY sleeve and its ATR-target counterpart share entry intent. The additional sleeve applies its own ATR stop and target geometry.

A five-minute bid close above the range high signals a potential entry. If less than one unit of structural reward remains per unit of risk, the strategy waits for a retest of the high. ATR stands for average true range, a measure of recent volatility. The first two USDJPY variants share a 03:15 New York anchor and a 20-minute range. The shared AUDJPY sleeve uses 21:45 and a 45-minute range. The third USDJPY variant uses 00:30 and a 15-minute range. Idle sleeve risk stays idle. Stop and target studies followed. Portfolio selection used previously exposed outcomes, so the subsequent qualification could test the frozen construct but could not restore sample independence.

## Paired results

Exness bid and ask prices include the spread. One R is the distance from the requested entry to the initial stop. Subtract 0.05R per close, or 0.10R in the stress test, then multiply by the rule’s budget weight. Summing these weighted returns gives budget-R. All non-stress rows use the primary debit. Profit factor divides positive weighted trade returns by absolute negative weighted trade returns.

The historical comparison covers 943 New York start dates from January 2024 through July 2026. August stays separate so earlier trades can settle. The later sample covers 90 matched dates from September 1 to November 29, 2026, including thirteen days without opening quotes. Returns follow the setup date. Calendar drawdown includes eligible marks on November 30, a date excluded from the matched returns because one rule lacked a complete window.

## What the reversal tells us

The archived attribution traced most of the later shortfall to the additional USDJPY rule. The ATR-target counterpart was close to the structural sleeve on the same entries. Keeping the allocations frozen prevents the observed shortfall from becoming a retrospective sleeve deletion.

Using unrounded totals, the challenger led by 8.82 budget-R historically and trailed by 8.28 later. The historical paired intervals include zero. A selection check compared 16 portfolios. Removing dates near split boundaries increased the estimated risk of selecting a weak portfolio. The unknown full search universe and overlapping blocks limit the inference. The later sample supplied three complete 28-day blocks where the registered interval required four. The shorter 14-day sensitivity interval for challenger minus baseline was [−0.245, +0.136] budget-R per matched day. Both rankings remain uncertain. Overlap and simultaneous sleeve exposure matter for account risk. A proxy challenge simulation also changed rank when the sizing cap was removed.

This comparison uses retained historical quote-model returns. Broker cash net and live economics remain unknown. Any separate demo history needs its own accounting and attribution.

## Results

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

## Verification

Sources: RROR portfolio qualification and the separate matched-date extension. The ledger review recalculated trade statistics and weighted returns from the retained ledgers. Marked drawdowns come from saved reports. The audit checked the later peak and trough without rebuilding the full price path. Interval and selection results come from the archived analyses.

These historical models do not establish live returns.

[Evidence register](../docs/evidence.md#rror) · [Aggregate table](../data/ror-retest-public.json)
