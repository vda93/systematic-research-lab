# Evidence register

[Portfolio](../README.md) · [ORBINDEX aggregates](../data/orbindex-public.json) · [MacroImpulse aggregates](../data/macro-public.json)

This register identifies the reports behind the published studies and the evidence for the public engineering examples. The historical results come from private research. Public readers can check the disclosed figures, source hashes and arithmetic. Independent historical replay requires the original market records.

The historical MacroImpulse entries include costs and calendar coverage from a separate medium-impact evaluation. They preserve the recorded limitations of that sample. My practical decision to shelve the system is documented in the [execution closeout](provenance.md#macroimpulse-closeout-clarification).

## ORBF1

**ORB setup, later EMA extension, and 48-configuration discovery study.** Retained review ZIP SHA256: `9662b717d6f9187ab6c322d52507c26a604f71c05d938f818950dc6e4c2aef06`; private source commit `9ada0aac74cd5c64c4d956b724635aadf2942e16`. The scientific report contains 48 native Model 4 summaries, 10,895 overlapping trade observations, the setup and filter definitions, published-commission scenarios, and 27 paired contrasts. Their family contains ten within-market main effects, twelve within-market interactions, and five between-market differences; none survived Holm correction (minimum adjusted p 0.4697). The EMA-on minus EMA-off daily estimates were -0.00535R for US500 and +0.00195R for USTEC, both Holm p 1.0. These are configuration contrasts, not tests of every absolute strategy expectancy.

For this publication, the supplied 18,714,360-byte archive passed CRC and duplicate-member checks; all 1,500 checksum-listed members matched. The additional artifact manifest matched all 1,499 sizes and hashes. Scientific report SHA256: `1ac86e540589f4255b7de285779437e6ab33ef8f759bd287869552c9ddec1718`. The 48 public rows were reconciled against the report at its stated precision. These checks establish supplied-package integrity and transcription consistency; they are not a fresh native backtest or an independent replay from raw market ticks. [Public aggregates](../data/orb-setup-filters-public.json) · [Setup and study](../studies/orb-setup-filters.md).

The case-study revision additionally checked the retained native master and common-daily tables. The selected US500 bidirectional ATR candidate has 1,890 direction-permitted signals, 715 mutually exclusive price-grid rejections, and 377 fills; the separate 1,192 independent grid violations overlap other causes. Its native pass coexists with a strict reference `FAIL_DIFF_EXPLAINED` classification. Discovery's two missing-source dates have zero recorded execution contribution in the calendar denominator. These facts qualify the tested implementation and missingness convention; they do not demonstrate historical broker parity. Complete EMA pair counts are derived at the released precision, including one displayed US500 PF tie that is a small decline in the higher-precision source. [Execution and missingness details](../studies/orb-setup-filters-appendix.md).

## ORBF2

**EXP-ORB-011: frozen ORB candidates in later historical periods.** Retained review ZIP SHA256: `e0fa1e2770ef46c374e5060f8b02a05ac2f1b8d08e4977e1c9263db3360e9579`; private source commit `d7185944446fe85a064c8e73193ec035a44bdf7d`. The current observation section records eight US500 cohort/configuration cells, 366 entries, 364 natural closes, two cutoff-censored entries, and incomplete confirmation coverage on 16 October 2025. The complete-cohort primary statistic is currently unavailable. The B-only supplemental interval is [-0.0573, +0.0870] scenario R per eligible day (Holm p 1.0). Every executed later US500 configuration has EMA off. The nominated EMA-on USTEC candidate has no qualified later result because USTEC source defects blocked execution. Related cross-strategy prior exposure is documented for USTEC; the study does not claim globally untouched later samples.

The supplied 276,055-byte archive passed CRC and duplicate-member checks; all 99 manifest-listed members matched. Analysis SHA256: `efde00ae6d56f01e2164bdbf90591110b0689fa0e4e46aab579daae7fee4a36c`. All eight public rows were reconciled against the current observation section. The package preserves the initial callback-prefix failure and the reviewed warmup-rebuild evidence. This publication did not rerun native tests, and the slim package does not include the full raw quote/trade tapes. Closed-trade scenario totals and complete-day inference use different observation sets; missing days and censored positions are not zero returns. [Public aggregates](../data/orb-setup-filters-public.json).

The revised [case study](../studies/orb-setup-filters.md) and [appendix](../studies/orb-setup-filters-appendix.md) preserve those outcomes. The appendix makes the frozen candidate selection reasons, separate natural-close and complete-day observation sets, hypothetical extra-cost arithmetic, and statistical specification explicit. Released aggregates reproduce selected arithmetic and figures; the reported bootstrap intervals and adjusted p-values still require the private daily inputs.

## ORBN1

**Cash-open primary MT5 report recovery.** Retained review ZIP SHA-256 `040793e442dbd8f748bf4750002dbe23305fbfe82e0703c0f412de5a13bfa3a4`. CRC checks passed for all 32 members. All 31 files declared by the internal manifest matched their hashes and byte counts. The recovered aggregate metric table SHA-256 is `d80400909d2ca4d01d9d32cf5c0938c5be92188989834e7b2394d0ee77d63fdc`. The scorecard records the member digests for the metric definitions, reconciliation, qualification, run manifest and original report-label extract. [Member pins and aggregates](../data/orb-primary-scorecards.json).

The recovery matched 377 discovery, 74 OOS A and 40 OOS B native trades to the original natural closes. OOS A still has incomplete confirmation on 16 October 2025. The three simulated USD accounts preserve independent initializations and recorded tester swaps. Historical broker net remains unknown. The timing source records `BLOCKED_NATIVE_R1_PARITY` for both periods. The release contains aggregate values and digests. The reports, ledgers and source archives remain private. [Native methods and diagnostics](../studies/orb-setup-filters-appendix.md#recovered-cash-open-mt5-accounts).

## IX1

**ORBINDEX 24-hour discovery, 2020–2023.** The private EXP-ORBINDEX-002 protocol and immutable review package supply the 3,456-cell enumeration, valid/invalid classifications, DE30/JP/UK positive-cell counts, six regions and ten rectangle memberships and hypothetical cost-debit stress. Source ZIP SHA-256: `659fac1dee8fa04aa59cbcb1bf9ccf7f6755080bf87f96758e01fe956a3b4b95`. The public source extract is a curated slice, not a raw-trade replay. The 2020–2023 selection set was spent before portfolio nomination.

The JP225X/UK100X cross-market addendum was reconciled against the same original archive and its `results/CELL_SUMMARY.csv` member, SHA-256 `fcfeb019e2a0a772a4d87adac9075df198f36571fed3f86e9f4d71b1ae640946`. All 2,304 displayed mean-R cells, including 95 invalid-state nulls and two valid zero-trade nulls, match the source at the extract's recorded precision. Market counts, isolated-cell examples and zero supported rectangles/regions were checked against retained outputs. The supplied addendum ZIP passed CRC checks; its recorded SHA-256 is `e5bd8077860fd2fae25a7ffad1d49fd3a1353a5fb8c09b9a5249d6640e9f94ae`. It contains no independent hash manifest; source authentication rests on the original archive/member checks and value reconciliation. This adds discovery presentation, with no new strategy execution or cross-market OOS claim.

## IX2

**ORBINDEX synchronized portfolio discovery and physical parity.** The private DE30 portfolio review supplies 1,320 / 1,661 / 2,372 native A/B/C fills, R and EUR discovery summaries, one-position/pending-order ownership and bounded MT5 execution parity. Source ZIP SHA-256: `fd439165db1e36e16567cc5d7aebdd0be5c9c5d771d39f7e06df3ac5578a49a2`. Current custom-template physical parity is narrower than historical broker/session certification.

## IX3

**ORBINDEX frozen 2024–July 2026 later-period test.** The sealed A/B/C historical scenario report provides full trade counts, realized gross price R, fixed-volume EUR, cost scenarios and drawdowns. Source ZIP SHA-256: `52adad6c3eae42b125f7c43b3a4af6ac91d3b09d050b637956a0164033a0a23e`. All three had negative S0 fixed-volume EUR. Outcome history is spent and designated OOS_EXPLORATORY / POSSIBLE_PRIOR_EXPOSURE; broker net and calibrated significance are not qualified.

## IX4

**ORBINDEX full-tick OOS mechanism audit.** Retained 2024–2026 derived quote/path forensics reconcile recorded entries/exits and separate same-trade midquote outcomes from quoted spread. Source ZIP SHA-256: `473f6770bd882fee27d01e89c2e3e5f495e050e7275a718792ed1b9db7402828`. The 2025 negative follow-through interpretation is post-OOS descriptive, not a validated causal filter or new optimization permission.

### ORBINDEX publication verification

The supplied publication ZIP matched its expected SHA-256 and complete member manifest. The original `EXP_ORBINDEX_002_DISCOVERY_REVIEW.zip`, `DE30_PORTFOLIO_REVIEW.zip` and `ORBINDEX_OOS_ABC_REVIEW.zip` were read independently: each actual archive hash matches IX1, IX2 or IX3 above, and each passed CRC validation. The discovery cell classifications, displayed heatmap, native A/B/C totals and cumulative snapshots were reconciled against those retained outputs. This verifies transcription and archive identity, without rerunning the private strategies or authenticating historical broker economics.

The original `ORBINDEX_OOS_FullTick_Forensic_Audit.zip` was not available in this publication pass. IX4's recorded hash and forensic summaries come from the hash-verified publication handoff; they are **package-based evidence**, without independent byte or full-quote replay verification here. The economic closeout rests on the independently checked IX3 outcomes and does not depend on the explanatory forensic interpretation.

## E1

**Research OS v004: Evidence catalog and closeout.** Maintained private implementation documentation inspected; public description, no private code import.

## E2

**Research OS v004 QA: Mutation and reference checks.** Private tests and recorded QA inspected; tests not rerun here. Synthetic fixtures are not historical economics.

## E3

**Research guardrails: Separate evidence and authorization gates.** Private guardrail implementation inspected; no live qualification inferred.

## E4

**Worktree freshness gate: Checkout identity and ancestry.** Reviewed private gate and documentation inspected; historical roots missing skills remain historical.

## Engineering source register

E1 to E4 describe the maintained tooling checkout. Older research branches were inspected under an explicit read-only frozen-ancestry exception, with missing skills recorded privately. Their age was not repaired by rewriting scientific history. Tool availability is not deployment authorization.

## Interpreting reported numbers

Cumulative charts plot selected aggregate observations. The line between points does not show intraperiod drawdowns or a continuous funded account. The [period data](../data/period-curves.json) uses the next month boundary for each completed month. A repeated level after a gap starts a separately initialised test. The other three studies store month-end totals in their individual public datasets.

**US cash open.** I grouped the discovery ledger by entry month and used verified monthly natural closes for the later windows. One incomplete session still has a verified trade. Including that close does not establish full coverage. The curve sums gross price risk before separate charges. The dollar accounts restart independently.

**Breakout timing.** I grouped the primary trade paths by signal month and checked the gross and debited totals against the scorecards. The settlement month separates the two windows. I used the same trades for both lines.

**Global indices.** Each line carries the discovery total forward and adds the separately reported quarterly cumulative returns for the frozen portfolio. The last partial quarter includes settlement. The euro comparison uses fixed volume.

**Economic news.** For the new chart I checked the baseline exit records against the currency and year summaries and aggregated the earlier filter exits separately. Each line sums realised spread-only dollars by exit month from zero. The boundary is a reset between different tests.

**Selection and timing.** The FX allocations were selected retrospectively. The London and German index comparisons may share history with related work. The Nasdaq rule had an originally reserved period, subsequently reused for diagnostics. A dated split describes when returns occurred. Only the research record can establish when choices were made.

**Reproduction scope.** The public aggregates reproduce the figures. Underlying quotes, order records and execution code stay private. No confidence interval is manufactured for an aggregate lacking one. Price-space R, net R under the source cost model, monetary PF and account-model probabilities remain distinct. Rounding in figure labels is presentational; the machine-readable table retains transcribed precision.

The [research atlas](research-atlas.md) connects the studies to their decision records. Each result belongs to its own setup, sample and cost assumptions.

## B08

**Controlled reference parity and historical clock alignment.**

Inspected the current controlled-parity and timestamp-qualification research summaries, with historical implementation records as context. The comparator finding is bounded to the reported controlled cases. It does not establish full-year event-selection parity, standalone reference-strategy alpha, or publication-latency proof.

## B09

**Baseline bridge and spread-filter validation.**

Inspected the current baseline and frozen-filter validation summaries, including their recorded archive-integrity references. The original portfolio pass used summaries. The later cumulative chart check used exit records as described above. Baseline and treatment values retain their spread-only accounting, and the filter's rejected decision is preserved.

## B10

**Sequential reversals and cross-broker correction.**

Inspected the current opposite-order suppression, cross-broker mechanism, and rapid-reversal research records. The cited sequence counts and leg outcomes are retained historical aggregates. They correct an overgeneralized mechanism; they do not establish a newly profitable management action.

## B11

**Early failure detection and generic aborts.**

Inspected the current EventPath, blanket time-stop, and reverse-exit decision summaries. Capture and harm rates describe the frozen operational test, rather than a new classifier evaluation. These development studies retain spread-only limitations and rejected intervention decisions.

## B12

**Trigger-time information filters.**

Inspected the current breadth, drift, and future-double-trigger classifier decision summaries. The evidence explicitly distinguishes future descriptive labels from observable trigger-time features. Reported discrimination does not independently establish action value, and no classifier was rerun for this atlas.

## B13

**Event families and simultaneous-release density.**

Inspected the current family-allocation and density-confound summaries, including uncertainty and leave-one-year-out comparisons. The positive allocation estimate is a spread-only development counterfactual. Confounding, limited incremental model value, and later validation gates remain explicit.

## B14

**Medium-impact cost re-accounting.**

Inspected the current parent and four-pair candidate research summaries and the historical commission-study lineage. The numerical aggregates retain their documented commission model and failed annual-stability gate. Documentation-only commission qualification is not same-account empirical cost validation.

## B15

**Calendar coverage forensics.**

Refreshed the full canonical later-period decision on 21 October 2026, including the 2 September vendor-audit correction. Vendor trading was overwhelmingly HIGH-impact and cannot independently validate MEDIUM-event completeness. The earlier counts sum to 16,059, whereas the later forensic table reports 16,288; extraction scopes remain unreconciled. The [historical figure record](macro-visual-evidence.md) identifies the table behind the density comparison. Original vendor statements and calendar data were not reopened. The recorded coverage failure invalidates the provisional clean-OOS interpretation; it does not repair that sample or settle strategy profitability.

## B16

**Native shadow-intent engineering.**

Inspected the preserved native-intent qualification report, including exact field-comparison counts and boundary-corpus results. This is bounded engineering evidence under the reported tester conditions. The record explicitly keeps runtime startup and live order transmission outside the demonstrated result.

## SYN1

**Synthetic methods calibration: no historical market evidence.**

[Protocol](../experiments/protocol.json), [implementation](../src/srl/study.py) and [results](../results/study.json) define an entirely synthetic teaching/calibration exercise. This source is reserved for illustration and cannot support a historical-market alpha claim.

## E5

**Public evidence package: Agent implementation provenance.** Contemporaneous implementation receipt records agent creation of the evidence API, CLI, tests and example under the user's portfolio requirements. Public source/tests verify behavior; manual human coding, independent review and technical mastery are not established by the receipt.

## E6

**Exact circular-block means: public engineering and measurements.** The [walkthrough](exact-block-means.md), [source](../src/srl/block_means.py), [oracle tests](../tests/test_block_means.py) and [before/after receipt](../data/block-means-benchmark.json) expose the numerical contract, local performance and memory tradeoff. Mathematical fixtures are not market evidence.

## US5D

**US500 timing discovery (EXP-ORBUS500-001).** Retained complete review archive SHA-256 `31150962034072a682a83b1a31170df13f3c9835820ede60f7919b4a2be768b2`; CELL_METRICS.csv SHA-256 `a8b6cbc5b25246d6e69043f0cb8533cb2efacc8187c667834756d853c3d6b7f2`. The source calendar is February 2020 through November 2023 with December burnoff. The 1,152 terminal identities include 1,137 valid and 15 scientific-invalid, 171 positive raw total cells and 36 no-trade cells. The rounded 12-by-96 grid was independently extracted again from the original table for this publication and matched the prepared display data at published precision. The original discovery includes 568,344 overlapping closed-trade rows, not unique economic trades. The price-space Python replay does not qualify native US500 Model 4 or historical broker net. [Public extract](../data/us500-timing-public.json) · [Research record](../studies/orb-setup-filters.md#us500-timing-search-extension).

## US5O

**Frozen later historical evaluation (EXP-ORBUS500-OOS-V001).** Review ZIP SHA-256 `05b5a8a4008fd49cf3117d6c2ae4dac558d83120f23182676a57dcd91cbe2165`; ALL_93_CELLS.csv SHA-256 `e5c34ff82af936e92f27d74909a6f0a1f37f86ebdd7c2741e98762713a40441a`; frozen registry SHA-256 `5ffe141273adfc5ca1b590c1c277c565c70f10a1bc6fc3b7a7842beee184b809`. All 93 identities were joined to the exact discovery table, and public paired counts and totals were verified at disclosed precision. The evaluation comprises 36,229 overlapping closes across 93 cells; 76 inference-eligible, no positive Holm-qualified member. Prior related US500 exposure remains disclosed. Primary criterion not met. Weighted standalone baskets are not shared-account execution. No new strategy replay was performed for this publication.

## US5M

**Post-hoc failure-mechanism investigation.** Stage 2 ZIP SHA-256 `4d6b90f1fd8ad9cc930d315cfb53f3bcafc49c9c0ff0b4ef1d0aeb021542b589`; Stage 3 ZIP SHA-256 `474c2fb2b9ba5ab5bb2396d68ffbee64e68ef7b983439b072a8ddbff7410b406`. The original host reconciliation used 4,826 trades and 9,652 fill witnesses across six fixed cells. Primary annual counts, frequency/payoff decomposition, first-passage counts and paired 60-minute benchmark intervals were read from retained original diagnostic tables and reports. Historical cause remained inconclusive. Public aggregates and renderers do not replicate underlying original tapes or interval bootstrap. All historical samples are spent. [Technical limitations](../studies/orb-setup-filters-appendix.md#us500-timing-study).

## US5S

**Prospective method calibration and owner closeout (synthetic, not market evidence).** V001 preflight ZIP SHA-256 `0b356a613435b3d275a113b1dc57cc938db2eb268ab11c39fe313520989971dd`; V002 review ZIP SHA-256 `0625c80ba596b1de2a72061596bde691151e46abc32d5ce991aa07088ec3a51f`. V002 failed its joint qualification on the long-regime challenge despite nine passing families. The simulation counts and method limits are reported in the appendix; the public graph reproduces reported counts rather than rerunning the 500,000 validation paths. The calibration archives predate closeout and preserve the proposed, unreleased state. I subsequently closed the branch on 4 December 2026 and withdrew Stage 4 before release. No prospective strategy observations or orders were made. [Calibration and closure](../studies/orb-setup-filters-appendix.md#prospective-methodology-and-decision-to-stop).

## RROR

The cumulative curves combine the discovery stop and volatility studies with later frozen-rule evaluations. Portfolio weights were assigned retrospectively.

**FX Opening Range Breakouts.** The qualification and matched-date extension use overlapping USDJPY and AUDJPY rules. The review recalculated portfolio returns from weighted trade ledgers after spreads and modeled debits. The four historical and later marked drawdowns are saved statistics. Later peak and trough observations were checked separately. Paired uncertainty and selection results come from the archived studies. The later comparison lacked enough full blocks for its primary interval.

[Study](../studies/ror-retest.md) · [Published table](../data/ror-retest-public.json)

## NBM

The Nasdaq curve uses the corrected supported-session ledger. The robustness analysis uses matched dates, placebo controls, walk-forward tests and a retrospective comparison of band settings.

**Noise Band Momentum.** The paired account simulations use separate Vantage and Exness price histories under common Vantage monetary assumptions. Recalculation covered supported days, trade results, daily Sharpe ratios and fixed-fill stresses. Maximum marked drawdowns come from segment reports. The separate standalone simulation does not contribute to portfolio results.

[Study](../studies/noise-band-momentum.md) · [Published table](../data/noise-band-momentum-public.json)

## LORB

The cumulative series uses discovery and later cost ledgers. The schedule and selection analyses reuse discovery dates.

**London Breakout.** The reconstruction uses a fixed morning range and one entry window. The review checked admitted dates, trade returns, benchmark charges, concentration and closed drawdowns against the discovery and chronological episode ledgers. Cost scenarios use saved execution paths. The later history had prior related exposure. Confidence intervals and schedule selection diagnostics come from the archived analysis.

[Study](../studies/usdjpy-london-orb.md) · [Published table](../data/usdjpy-london-orb-public.json)
