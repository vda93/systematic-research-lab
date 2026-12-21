"""Curated, source-bound reading editions; complete research remains in studies/*.md."""

from __future__ import annotations

import json

STUDIES = json.loads(r"""{
  "ror-retest": {
    "name": "RROR · Two FX opening-range portfolios",
    "topic": "FX breakout comparison",
    "subtitle": "Two long-only opening-range breakout portfolios trade USDJPY and AUDJPY. The portfolio with the higher historical return fell behind in the later comparison.",
    "decision": "Retest. The earlier advantage for the challenger reversed in the later matched sample.",
    "caveat": "The portfolios share trades and market regimes. The earlier sample informed selection, and the later sample is too short for the registered primary interval.",
    "sections": [
      {
        "heading": "Hypothesis and design",
        "paragraphs": [
          "The research asked whether volatility-based exits and an extra USDJPY sleeve could improve on a structural opening-range baseline at the same nominal portfolio risk budget.",
          "The baseline ({baseline}) splits its budget between a USDJPY structural-exit sleeve and the shared AUDJPY sleeve. The challenger ({challenger}) assigns one third each to the shared AUDJPY sleeve and two USDJPY sleeves. The baseline USDJPY sleeve and its ATR-target counterpart share entry intent. The additional sleeve applies its own ATR stop and target geometry.",
          "A five-minute bid close above the range high signals a potential entry. If less than one unit of structural reward remains per unit of risk, the strategy waits for a retest of the high. ATR stands for average true range, a measure of recent volatility. The first two USDJPY variants share a {early} New York anchor and a {shortor} range. The shared AUDJPY sleeve uses {late} and a {longor} range. The third USDJPY variant uses {extraanchor} and a {extraor} range. Idle sleeve risk stays idle. Stop and target studies followed. Portfolio selection used previously exposed outcomes, so the subsequent qualification could test the frozen construct but could not restore sample independence."
        ],
        "sources": [
          "RROR"
        ]
      },
      {
        "heading": "Paired results",
        "paragraphs": [
          "Exness bid and ask prices include the spread. One R is the distance from the requested entry to the initial stop. Subtract {basecost} per close, or {adverse} in the stress test, then multiply by the rule’s budget weight. Summing these weighted returns gives budget-R. All non-stress rows use the primary debit. Profit factor divides positive weighted trade returns by absolute negative weighted trade returns.",
          "The historical comparison covers {origins} New York start dates from January {startyear} through July {endyear}. August stays separate so earlier trades can settle. The later sample covers {matched} matched dates from {window}, including thirteen days without opening quotes. Returns follow the setup date. Calendar drawdown includes eligible marks on {fence}, a date excluded from the matched returns because one rule lacked a complete window."
        ],
        "sources": [
          "RROR"
        ],
        "table": {
          "heading": [
            "Comparison",
            "{cellaw}",
            "{cellax}"
          ],
          "rows": [
            [
              "{cellay}",
              "{cellaz}",
              "{cellba}"
            ],
            [
              "{cellbb}",
              "{cellbc}",
              "{cellbd}"
            ],
            [
              "{cellbe}",
              "{cellbf}",
              "{cellbg}"
            ],
            [
              "{cellbh}",
              "{cellbi}",
              "{cellbj}"
            ],
            [
              "{cellbk}",
              "{cellbl}",
              "{cellbm}"
            ],
            [
              "{cellbn}",
              "{cellbo}",
              "{cellbp}"
            ],
            [
              "{cellbq}",
              "{cellbr}",
              "{cellbs}"
            ],
            [
              "{cellbt}",
              "{cellbu}",
              "{cellbv}"
            ],
            [
              "{cellbw}",
              "{cellbx}",
              "{cellby}"
            ],
            [
              "{cellbz}",
              "{cellca}",
              "{cellcb}"
            ],
            [
              "{cellcc}",
              "{cellcd}",
              "{cellce}"
            ],
            [
              "{cellcf}",
              "{cellcg}",
              "{cellch}"
            ],
            [
              "{cellci}",
              "{cellcj}",
              "{cellck}"
            ],
            [
              "{cellcl}",
              "{cellcm}",
              "{cellcn}"
            ],
            [
              "Historical · reported marked drawdown (budget-R)",
              "{cellco}",
              "{cellcp}"
            ],
            [
              "Later calendar · reported marked drawdown (budget-R)",
              "{cellcq}",
              "{cellcr}"
            ]
          ],
          "compact": true
        },
        "figure": "ror-retest.svg",
        "alt": "Budget-R after 0.05R sleeve debit",
        "caption": "Bars show the table totals for each sample. Compare like periods and cost assumptions."
      },
      {
        "heading": "What the reversal tells us",
        "paragraphs": [
          "The archived attribution traced most of the later shortfall to the additional USDJPY rule. The ATR-target counterpart was close to the structural sleeve on the same entries. Keeping the allocations frozen prevents the observed shortfall from becoming a retrospective sleeve deletion.",
          "Using unrounded totals, the challenger led by {lead} budget-R historically and trailed by {lag} later. The historical paired intervals include zero. A selection check compared {basket} portfolios. Removing dates near split boundaries increased the estimated risk of selecting a weak portfolio. The unknown full search universe and overlapping blocks limit the inference. The later sample supplied three complete {blocks} blocks where the registered interval required four. The shorter {small} sensitivity interval for challenger minus baseline was {ci} budget-R per matched day. Both rankings remain uncertain. Overlap and simultaneous sleeve exposure matter for account risk. A proxy challenge simulation also changed rank when the sizing cap was removed.",
          "This comparison uses retained historical quote-model returns. Broker cash net and live economics remain unknown. Any separate demo history needs its own accounting and attribution."
        ],
        "sources": [
          "RROR"
        ]
      }
    ],
    "title": "RROR · Two FX opening-range portfolios",
    "cover": "ror-retest.svg",
    "cover_alt": "Budget-R after 0.05R sleeve debit",
    "technical": "studies/ror-retest.md",
    "data": "data/ror-retest-public.json",
    "facts": {
      "baseline": {
        "value": "P0",
        "source": "RROR"
      },
      "challenger": {
        "value": "P3",
        "source": "RROR"
      },
      "origins": {
        "value": "943",
        "source": "RROR"
      },
      "matched": {
        "value": "90",
        "source": "RROR"
      },
      "window": {
        "value": "September 1 to November 29, 2026",
        "source": "RROR"
      },
      "fence": {
        "value": "November 30",
        "source": "RROR"
      },
      "basecost": {
        "value": "0.05R",
        "source": "RROR"
      },
      "adverse": {
        "value": "0.10R",
        "source": "RROR"
      },
      "lead": {
        "value": "8.82",
        "source": "RROR"
      },
      "lag": {
        "value": "8.28",
        "source": "RROR"
      },
      "blocks": {
        "value": "28-day",
        "source": "RROR"
      },
      "small": {
        "value": "14-day",
        "source": "RROR"
      },
      "ci": {
        "value": "[−0.245, +0.136]",
        "source": "RROR"
      },
      "startyear": {
        "value": "2024",
        "source": "RROR"
      },
      "endyear": {
        "value": "2026",
        "source": "RROR"
      },
      "early": {
        "value": "03:15",
        "source": "RROR"
      },
      "shortor": {
        "value": "20-minute",
        "source": "RROR"
      },
      "late": {
        "value": "21:45",
        "source": "RROR"
      },
      "longor": {
        "value": "45-minute",
        "source": "RROR"
      },
      "extraanchor": {
        "value": "00:30",
        "source": "RROR"
      },
      "extraor": {
        "value": "15-minute",
        "source": "RROR"
      },
      "basket": {
        "value": "16",
        "source": "RROR"
      },
      "cellaw": {
        "value": "P0",
        "source": "RROR"
      },
      "cellax": {
        "value": "P3",
        "source": "RROR"
      },
      "cellay": {
        "value": "Jan 2024–Jul 2026 · closes",
        "source": "RROR"
      },
      "cellaz": {
        "value": "671",
        "source": "RROR"
      },
      "cellba": {
        "value": "1043",
        "source": "RROR"
      },
      "cellbb": {
        "value": "Jan 2024–Jul 2026 · win rate (%)",
        "source": "RROR"
      },
      "cellbc": {
        "value": "46.05",
        "source": "RROR"
      },
      "cellbd": {
        "value": "31.35",
        "source": "RROR"
      },
      "cellbe": {
        "value": "Jan 2024–Jul 2026 · weighted PF",
        "source": "RROR"
      },
      "cellbf": {
        "value": "1.226",
        "source": "RROR"
      },
      "cellbg": {
        "value": "1.206",
        "source": "RROR"
      },
      "cellbh": {
        "value": "Jan 2024–Jul 2026 · budget-R at 0.05R debit",
        "source": "RROR"
      },
      "cellbi": {
        "value": "+43.25",
        "source": "RROR"
      },
      "cellbj": {
        "value": "+52.06",
        "source": "RROR"
      },
      "cellbk": {
        "value": "Jan 2024–Jul 2026 · longest losing run",
        "source": "RROR"
      },
      "cellbl": {
        "value": "7",
        "source": "RROR"
      },
      "cellbm": {
        "value": "22",
        "source": "RROR"
      },
      "cellbn": {
        "value": "Jan 2024–Jul 2026 · mean budget-R per close",
        "source": "RROR"
      },
      "cellbo": {
        "value": "+0.06445",
        "source": "RROR"
      },
      "cellbp": {
        "value": "+0.04992",
        "source": "RROR"
      },
      "cellbq": {
        "value": "Sep–Nov 2026 · closes",
        "source": "RROR"
      },
      "cellbr": {
        "value": "67",
        "source": "RROR"
      },
      "cellbs": {
        "value": "105",
        "source": "RROR"
      },
      "cellbt": {
        "value": "Sep–Nov 2026 · win rate (%)",
        "source": "RROR"
      },
      "cellbu": {
        "value": "52.24",
        "source": "RROR"
      },
      "cellbv": {
        "value": "28.57",
        "source": "RROR"
      },
      "cellbw": {
        "value": "Sep–Nov 2026 · weighted PF",
        "source": "RROR"
      },
      "cellbx": {
        "value": "1.610",
        "source": "RROR"
      },
      "cellby": {
        "value": "1.075",
        "source": "RROR"
      },
      "cellbz": {
        "value": "Sep–Nov 2026 · budget-R at 0.05R debit",
        "source": "RROR"
      },
      "cellca": {
        "value": "+10.25",
        "source": "RROR"
      },
      "cellcb": {
        "value": "+1.96",
        "source": "RROR"
      },
      "cellcc": {
        "value": "Sep–Nov 2026 · longest losing run",
        "source": "RROR"
      },
      "cellcd": {
        "value": "5",
        "source": "RROR"
      },
      "cellce": {
        "value": "9",
        "source": "RROR"
      },
      "cellcf": {
        "value": "Sep–Nov 2026 · mean budget-R per close",
        "source": "RROR"
      },
      "cellcg": {
        "value": "+0.15295",
        "source": "RROR"
      },
      "cellch": {
        "value": "+0.01871",
        "source": "RROR"
      },
      "cellci": {
        "value": "Historical · budget-R at 0.10R debit",
        "source": "RROR"
      },
      "cellcj": {
        "value": "+26.47",
        "source": "RROR"
      },
      "cellck": {
        "value": "+34.68",
        "source": "RROR"
      },
      "cellcl": {
        "value": "Later · budget-R at 0.10R debit",
        "source": "RROR"
      },
      "cellcm": {
        "value": "+8.57",
        "source": "RROR"
      },
      "cellcn": {
        "value": "+0.21",
        "source": "RROR"
      },
      "cellco": {
        "value": "9.77",
        "source": "RROR"
      },
      "cellcp": {
        "value": "9.58",
        "source": "RROR"
      },
      "cellcq": {
        "value": "4.87",
        "source": "RROR"
      },
      "cellcr": {
        "value": "4.33",
        "source": "RROR"
      }
    },
    "verification": [
      "Sources: RROR portfolio qualification and the separate matched-date extension. The ledger review recalculated trade statistics and weighted returns from the retained ledgers. Marked drawdowns come from saved reports. The audit checked the later peak and trough without rebuilding the full price path. Interval and selection results come from the archived analyses.",
      "These historical models do not establish live returns."
    ]
  },
  "noise-band-momentum": {
    "name": "Noise Band Momentum",
    "topic": "Index momentum and sizing",
    "subtitle": "The same S&P and Nasdaq momentum rules were tested on Vantage and Exness quotes. Higher trading costs left both results dependent on a handful of large wins.",
    "decision": "Keep the equal nominal split as the research benchmark. The cost and winner-removal tests expose how small the remaining margin is.",
    "caveat": "Lot thresholds changed realized risk weights, gaps reset the account, and the model projected current Vantage terms back through both histories.",
    "sections": [
      {
        "heading": "Hypothesis and benchmark",
        "paragraphs": [
          "The {version} portfolio splits target risk equally between S&P {sp} and Nasdaq {nas} index CFDs. A move beyond the band triggers a trade in its direction. At eleven half-hour New York cash checkpoints the signal compares completed Bid closes across the frozen lookback. The threshold is {factor} times the square root of the lookback in bars times the arithmetic average of the last {period} true ranges. The frozen settings came from earlier research. A synchronized replay asked whether shifting more nominal risk to SP improved on the equal-risk anchor after executable sizing constraints.",
          "Five allocation arms shared each venue-specific support mask. Minimum lots made equal nominal risk different from equal deployed cash exposure. SP-only earned the most modeled dollars at the observed quote cost in both histories. The equal split had a higher daily Sharpe than the S&P-only model on both feeds. In the Vantage comparison, the interval for the difference between a {tilt} S&P tilt and equal weights included zero after the smaller cost stress."
        ],
        "sources": [
          "NBM"
        ]
      },
      {
        "heading": "Paired account model",
        "paragraphs": [
          "Each supported stretch starts flat with {reset} and targets {risk} aggregate nominal risk. The dollar totals sum separate segments. The drawdown row gives the maximum of the retained within-segment marked drawdowns.",
          "The Vantage sample begins {vstart} and ends {vend}. The Exness attempt spans {estart} to {eend}, with the first supported date on {efirst}. The Exness panel uses Exness quotes under the Vantage monetary assumptions. Unusually frequent zero spreads in the SP feed limit what this comparison can say about executable costs. Both histories share market regimes and the same account model."
        ],
        "sources": [
          "NBM"
        ],
        "table": {
          "heading": [
            "Comparison",
            "Vantage",
            "Exness quotes"
          ],
          "rows": [
            [
              "Period",
              "{cellap}",
              "{cellaq}"
            ],
            [
              "Supported / scheduled",
              "{cellar}",
              "{cellas}"
            ],
            [
              "Reset segments",
              "{cellat}",
              "{cellau}"
            ],
            [
              "Reported maximum segment drawdown (marked)",
              "{cellav}",
              "{cellaw}"
            ],
            [
              "Closes",
              "{cellax}",
              "{cellay}"
            ],
            [
              "Win rate (%)",
              "{cellaz}",
              "{cellba}"
            ],
            [
              "Cash profit factor",
              "{cellbb}",
              "{cellbc}"
            ],
            [
              "Observed quotes · USD",
              "{cellbd}",
              "{cellbe}"
            ],
            [
              "Observed quotes · Sharpe",
              "{cellbf}",
              "{cellbg}"
            ],
            [
              "{cellbh}",
              "{cellbi}",
              "{cellbj}"
            ],
            [
              "{cellbk}",
              "{cellbl}",
              "{cellbm}"
            ],
            [
              "{cellbn}",
              "{cellbo}",
              "{cellbp}"
            ],
            [
              "{cellbq}",
              "{cellbr}",
              "{cellbs}"
            ],
            [
              "{cellbt}",
              "{cellbu}",
              "{cellbv}"
            ]
          ],
          "compact": true
        },
        "figure": "noise-band-momentum.svg",
        "alt": "Modeled USD across reset segments",
        "caption": "Bars show the table totals for each sample. Compare like periods and cost assumptions."
      },
      {
        "heading": "Costs and selection",
        "paragraphs": [
          "The base model uses bid and ask prices with no additional booked commission. Cash profit factor divides winning dollars by absolute losing dollars. Sharpe divides mean daily modeled profit by its sample standard deviation over supported dates and multiplies by the square root of {annual}. The stress test deducts a fraction of each opening trade's actual dollar risk from the saved closing cash result. Fills, lots and admission stay fixed. At the higher debit, removing the largest five stressed winners leaves both samples negative.",
          "Retrospective diagnostics tested the known band and volatility grid and the separate allocation family. Results varied with the scoring objective, block length and deflation assumptions. The wider discovery search remains only partly known. These data have been used for selection or diagnostics.",
          "The separate Tester Lite report contains {lite} trades and uses a different starting equity and risk model. Standalone legs, ideal fixed-dollar controls and runtime sizing are separate records. The replay target cannot be used to interpret runtime leverage or demo and live performance."
        ],
        "sources": [
          "NBM"
        ]
      }
    ],
    "title": "Noise Band Momentum",
    "cover": "noise-band-momentum.svg",
    "cover_alt": "Modeled USD across reset segments",
    "technical": "studies/noise-band-momentum.md",
    "data": "data/noise-band-momentum-public.json",
    "facts": {
      "tilt": {
        "value": "70%",
        "source": "NBM"
      },
      "factor": {
        "value": "1.4",
        "source": "NBM"
      },
      "period": {
        "value": "14",
        "source": "NBM"
      },
      "version": {
        "value": "D003",
        "source": "NBM"
      },
      "sp": {
        "value": "500",
        "source": "NBM"
      },
      "nas": {
        "value": "100",
        "source": "NBM"
      },
      "annual": {
        "value": "252",
        "source": "NBM"
      },
      "reset": {
        "value": "USD 10,000",
        "source": "NBM"
      },
      "risk": {
        "value": "0.20%",
        "source": "NBM"
      },
      "vstart": {
        "value": "March 28, 2022",
        "source": "NBM"
      },
      "vend": {
        "value": "December 4, 2026",
        "source": "NBM"
      },
      "estart": {
        "value": "January 2, 2020",
        "source": "NBM"
      },
      "eend": {
        "value": "October 23, 2026",
        "source": "NBM"
      },
      "efirst": {
        "value": "January 30, 2020",
        "source": "NBM"
      },
      "lite": {
        "value": "1,168",
        "source": "NBM"
      },
      "cellap": {
        "value": "Mar 2022–Dec 2026",
        "source": "NBM"
      },
      "cellaq": {
        "value": "Jan 2020–Oct 2026",
        "source": "NBM"
      },
      "cellar": {
        "value": "1,142 / 1,178",
        "source": "NBM"
      },
      "cellas": {
        "value": "1,598 / 1,712",
        "source": "NBM"
      },
      "cellat": {
        "value": "34",
        "source": "NBM"
      },
      "cellau": {
        "value": "79",
        "source": "NBM"
      },
      "cellav": {
        "value": "1.18%",
        "source": "NBM"
      },
      "cellaw": {
        "value": "1.51%",
        "source": "NBM"
      },
      "cellax": {
        "value": "1,193",
        "source": "NBM"
      },
      "cellay": {
        "value": "1,649",
        "source": "NBM"
      },
      "cellaz": {
        "value": "50.38",
        "source": "NBM"
      },
      "cellba": {
        "value": "51.79",
        "source": "NBM"
      },
      "cellbb": {
        "value": "1.272",
        "source": "NBM"
      },
      "cellbc": {
        "value": "1.277",
        "source": "NBM"
      },
      "cellbd": {
        "value": "+1,156.41",
        "source": "NBM"
      },
      "cellbe": {
        "value": "+1,610.75",
        "source": "NBM"
      },
      "cellbf": {
        "value": "1.236",
        "source": "NBM"
      },
      "cellbg": {
        "value": "1.267",
        "source": "NBM"
      },
      "cellbh": {
        "value": "+0.05R · USD",
        "source": "NBM"
      },
      "cellbi": {
        "value": "+653.13",
        "source": "NBM"
      },
      "cellbj": {
        "value": "+919.17",
        "source": "NBM"
      },
      "cellbk": {
        "value": "+0.05R · Sharpe",
        "source": "NBM"
      },
      "cellbl": {
        "value": "0.701",
        "source": "NBM"
      },
      "cellbm": {
        "value": "0.726",
        "source": "NBM"
      },
      "cellbn": {
        "value": "+0.10R · USD",
        "source": "NBM"
      },
      "cellbo": {
        "value": "+149.86",
        "source": "NBM"
      },
      "cellbp": {
        "value": "+227.59",
        "source": "NBM"
      },
      "cellbq": {
        "value": "+0.10R · Sharpe",
        "source": "NBM"
      },
      "cellbr": {
        "value": "0.161",
        "source": "NBM"
      },
      "cellbs": {
        "value": "0.181",
        "source": "NBM"
      },
      "cellbt": {
        "value": "+0.10R · USD excluding top five stressed wins",
        "source": "NBM"
      },
      "cellbu": {
        "value": "-81.49",
        "source": "NBM"
      },
      "cellbv": {
        "value": "-25.28",
        "source": "NBM"
      }
    },
    "verification": [
      "Sources: synchronized Vantage and Exness portfolio replays. The ledger review recomputed cash results and cost scenarios from saved fills. It read the largest marked drawdown from each set of segment reports. Neither drawdown describes a continuous account. The standalone test and selection diagnostics come from separate reports.",
      "These historical models do not establish live returns."
    ]
  },
  "usdjpy-london-orb": {
    "name": "London ORB · USDJPY",
    "topic": "FX session timing",
    "subtitle": "A reconstruction of a fixed creator-supplied rule followed by a chronological historical evaluation.",
    "decision": "Keep the original rule as the research comparator. Stressed returns and concentration limit the evidence for deployment.",
    "caveat": "The later sample shares prior USDJPY exposure, and most of its observed-cost profit came from the ten best trades.",
    "sections": [
      {
        "heading": "Original rule and reconstruction",
        "paragraphs": [
          "The starting point was TradingSteady’s video “I Backtested the London Breakout Strategy – Here’s What Worked”, which presented the fixed USDJPY London breakout. The reconstruction froze the creator's chosen schedule and protective stop. Exact trigger comparisons, zero latency and quote-side fills were engineering conventions.",
          "Build the Bid range from six to nine in London local time, with historical daylight saving transitions. Enter on the first strict Bid break before ten, buying at Ask or selling at Bid. Use the opposite range edge as the stop and the first available exit quote at or after {exit} London time if the stop has not fired.",
          "Discovery ({first}) covers {disc}. The chronological comparison ({second}) covers {later}, with the first admitted session on {admitted}. Each London date starts flat. R measures the original executable fill-to-stop distance. Profit factor divides positive net R by absolute negative net R. Drawdown uses closed daily results and excludes open-position losses. Flat no-breakout dates count in daily expectancy. Dates without enough coverage are excluded under the contract."
        ],
        "sources": [
          "LORB"
        ]
      },
      {
        "heading": "Discovery and later test",
        "paragraphs": [
          "The main model uses observed Bid and Ask and a commission of {fee} per {volume} units per side. The stress combines a {spread} counterfactual fixed spread, the same commission and {extra} extra round-trip slippage.",
          "Zero spread appears at {zeros} later-sample entries, making the fixed-spread panel important. The ten largest winners accounted for {share} of later net R. Removing them measures concentration. It does not simulate a tradable filter. The stressed later interval includes zero."
        ],
        "sources": [
          "LORB"
        ],
        "table": {
          "heading": [
            "Comparison",
            "Discovery",
            "Later test"
          ],
          "rows": [
            [
              "Admitted / weekdays",
              "{cellap}",
              "{cellaq}"
            ],
            [
              "Closes",
              "{cellar}",
              "{cellas}"
            ],
            [
              "Win rate (%)",
              "{cellat}",
              "{cellau}"
            ],
            [
              "PF",
              "{cellav}",
              "{cellaw}"
            ],
            [
              "Net R",
              "{cellax}",
              "{cellay}"
            ],
            [
              "R per admitted day",
              "{cellaz}",
              "{cellba}"
            ],
            [
              "Closed DD (R)",
              "{cellbb}",
              "{cellbc}"
            ],
            [
              "Net R excluding ten largest wins",
              "{cellbd}",
              "{cellbe}"
            ],
            [
              "Combined stress · net R",
              "{cellbf}",
              "{cellbg}"
            ],
            [
              "Combined stress · PF",
              "{cellbh}",
              "{cellbi}"
            ],
            [
              "Combined stress · closed DD (R)",
              "{cellbj}",
              "{cellbk}"
            ]
          ],
          "compact": true
        },
        "figure": "usdjpy-london-orb.svg",
        "alt": "Modeled net R by historical sample",
        "caption": "Bars show the table totals for each sample. Compare like periods and cost assumptions."
      },
      {
        "heading": "What the local search tested",
        "paragraphs": [
          "The discovery analysis compared {choices} nearby start, end and exit schedules on common dates. Ranking by mean return, the estimated probability of backtest overfitting rose from {pbo} to {stresspbo} under stress. This measures how often the training winner ranked at or below the median on the complementary sample. Split overlap and highly correlated variants limit interpretation.",
          "Across complementary splits, the original schedule generally beat the schedule selected on the training half. The creator's wider search is unknown. Both chronological samples are spent, and the later dates had prior exposure through other USDJPY work.",
          "The results describe a historical quote model with assumed costs. Actual account fills, periods of venue unavailability and broker cash economics require separate evidence."
        ],
        "sources": [
          "LORB"
        ]
      }
    ],
    "title": "London ORB · USDJPY",
    "cover": "usdjpy-london-orb.svg",
    "cover_alt": "Modeled net R by historical sample",
    "technical": "studies/usdjpy-london-orb.md",
    "data": "data/usdjpy-london-orb-public.json",
    "facts": {
      "exit": {
        "value": "18:00",
        "source": "LORB"
      },
      "choices": {
        "value": "27",
        "source": "LORB"
      },
      "pbo": {
        "value": "39.21%",
        "source": "LORB"
      },
      "stresspbo": {
        "value": "41.52%",
        "source": "LORB"
      },
      "first": {
        "value": "C001",
        "source": "LORB"
      },
      "second": {
        "value": "C002",
        "source": "LORB"
      },
      "disc": {
        "value": "January 29, 2020 to December 29, 2023",
        "source": "LORB"
      },
      "later": {
        "value": "January 1, 2024 to November 30, 2026",
        "source": "LORB"
      },
      "admitted": {
        "value": "January 2, 2024",
        "source": "LORB"
      },
      "share": {
        "value": "98.5%",
        "source": "LORB"
      },
      "fee": {
        "value": "USD 3.50",
        "source": "LORB"
      },
      "volume": {
        "value": "100,000",
        "source": "LORB"
      },
      "spread": {
        "value": "1.2 pip",
        "source": "LORB"
      },
      "extra": {
        "value": "1 pip",
        "source": "LORB"
      },
      "zeros": {
        "value": "432 of 436",
        "source": "LORB"
      },
      "cellap": {
        "value": "963 / 1,023",
        "source": "LORB"
      },
      "cellaq": {
        "value": "749 / 761",
        "source": "LORB"
      },
      "cellar": {
        "value": "577",
        "source": "LORB"
      },
      "cellas": {
        "value": "436",
        "source": "LORB"
      },
      "cellat": {
        "value": "46.79",
        "source": "LORB"
      },
      "cellau": {
        "value": "46.33",
        "source": "LORB"
      },
      "cellav": {
        "value": "1.342",
        "source": "LORB"
      },
      "cellaw": {
        "value": "1.307",
        "source": "LORB"
      },
      "cellax": {
        "value": "+92.24",
        "source": "LORB"
      },
      "cellay": {
        "value": "+59.74",
        "source": "LORB"
      },
      "cellaz": {
        "value": "+0.09579",
        "source": "LORB"
      },
      "cellba": {
        "value": "+0.07976",
        "source": "LORB"
      },
      "cellbb": {
        "value": "13.07",
        "source": "LORB"
      },
      "cellbc": {
        "value": "11.00",
        "source": "LORB"
      },
      "cellbd": {
        "value": "+25.52",
        "source": "LORB"
      },
      "cellbe": {
        "value": "+0.91",
        "source": "LORB"
      },
      "cellbf": {
        "value": "+41.87",
        "source": "LORB"
      },
      "cellbg": {
        "value": "+32.42",
        "source": "LORB"
      },
      "cellbh": {
        "value": "1.146",
        "source": "LORB"
      },
      "cellbi": {
        "value": "1.159",
        "source": "LORB"
      },
      "cellbj": {
        "value": "17.79",
        "source": "LORB"
      },
      "cellbk": {
        "value": "17.12",
        "source": "LORB"
      }
    },
    "verification": [
      "Sources: TradingSteady’s original rule and the discovery and later London episode ledgers. The ledger review recomputed returns, concentration and closed drawdowns from the retained scenarios. It did not rerun order execution from ticks or recalculate the archived intervals. The later interval under combined stress includes zero, so the historical result remains inconclusive under that assumption.",
      "These historical models do not establish live returns."
    ]
  },
  "orb-setup-filters": {
    "name": "ORB Setup and Filters",
    "title": "Do opening-range breakouts hold up?",
    "technical": "studies/orb-setup-filters.md",
    "appendix": "studies/orb-setup-filters-appendix.md",
    "data": "data/orb-setup-filters-public.json",
    "cover": "orb-setup-filters-comparison.svg",
    "cover_alt": "The same four opening-range setups compared on average gross risk units per close in discovery and two later historical cohorts",
    "subtitle": "I tested filters around the New York open, then looked for breakout opportunities throughout the day.",
    "decision": "Both studies looked better in discovery than in later tests. I decided against trading the selected setups.",
    "caveat": "These are historical CFD tests. Some data was incomplete or had been examined in other research. The timing study uses Python quote replay without qualified native execution; historical broker net is unknown.",
    "facts": {
      "range": {
        "value": "15",
        "source": "ORBF1"
      },
      "open": {
        "value": "09:30",
        "source": "ORBF1"
      },
      "target": {
        "value": "1.5",
        "source": "ORBF1"
      },
      "configurations": {
        "value": "48",
        "source": "ORBF1"
      },
      "us": {
        "value": "US500",
        "source": "ORBF1"
      },
      "tech": {
        "value": "USTEC",
        "source": "ORBF1"
      },
      "discovery_mean": {
        "value": "+0.187",
        "source": "ORBF1"
      },
      "a_mean": {
        "value": "+0.063",
        "source": "ORBF2"
      },
      "b_mean": {
        "value": "+0.056",
        "source": "ORBF2"
      },
      "closes": {
        "value": "114",
        "source": "ORBF2"
      },
      "scenario_total": {
        "value": "+5.32",
        "source": "ORBF2"
      },
      "extra_cost": {
        "value": "0.025",
        "source": "ORBF2"
      },
      "stressed_total": {
        "value": "-0.38",
        "source": "ORBF2"
      },
      "contrasts": {
        "value": "27",
        "source": "ORBF1"
      },
      "ema_pairs": {
        "value": "24",
        "source": "ORBF1"
      },
      "break_even": {
        "value": "0.0233",
        "source": "ORBF2"
      },
      "timeframe": {
        "value": "M15",
        "source": "ORBF1"
      },
      "short_range": {
        "value": "5",
        "source": "ORBF1"
      },
      "long_range": {
        "value": "30",
        "source": "ORBF1"
      },
      "or_short": {
        "value": "OR5",
        "source": "ORBF1"
      },
      "or_reference": {
        "value": "OR15",
        "source": "ORBF1"
      },
      "confirmation": {
        "value": "10:00",
        "source": "ORBF1"
      },
      "long_confirmation": {
        "value": "10:15",
        "source": "ORBF1"
      },
      "last_close": {
        "value": "12:00",
        "source": "ORBF1"
      },
      "atr": {
        "value": "ATR(1344)",
        "source": "ORBF1"
      },
      "atr_band": {
        "value": "[1.25, 3.0]",
        "source": "ORBF1"
      },
      "ema": {
        "value": "EMA200",
        "source": "ORBF1"
      },
      "us_discovery_dates": {
        "value": "1 March 2020 through 31 March 2025",
        "source": "ORBF1"
      },
      "tech_discovery_dates": {
        "value": "1 March 2020 through 28 February 2025",
        "source": "ORBF1"
      },
      "off_grid": {
        "value": "715",
        "source": "ORBF1"
      },
      "signals": {
        "value": "1,890",
        "source": "ORBF1"
      },
      "admitted": {
        "value": "377",
        "source": "ORBF1"
      },
      "pairs_per_market": {
        "value": "12",
        "source": "ORBF1"
      },
      "us_pf_counts": {
        "value": "5 / 6 / 1",
        "source": "ORBF1"
      },
      "tech_pf_counts": {
        "value": "11 / 1 / 0",
        "source": "ORBF1"
      },
      "us_daily_counts": {
        "value": "2 / 10",
        "source": "ORBF1"
      },
      "tech_daily_counts": {
        "value": "6 / 6",
        "source": "ORBF1"
      },
      "us_drawdown_counts": {
        "value": "12 / 0 / 0",
        "source": "ORBF1"
      },
      "tech_drawdown_counts": {
        "value": "8 / 3 / 1",
        "source": "ORBF1"
      },
      "reference_is_mean": {
        "value": "+0.163",
        "source": "ORBF1"
      },
      "reference_is_count": {
        "value": "322",
        "source": "ORBF1"
      },
      "long_atr_is_mean": {
        "value": "+0.245",
        "source": "ORBF1"
      },
      "long_atr_is_count": {
        "value": "211",
        "source": "ORBF1"
      },
      "primary_is_count": {
        "value": "377",
        "source": "ORBF1"
      },
      "short_is_mean": {
        "value": "+0.238",
        "source": "ORBF1"
      },
      "short_is_count": {
        "value": "240",
        "source": "ORBF1"
      },
      "a_dates": {
        "value": "1 June 2025 through 28 February 2026",
        "source": "ORBF2"
      },
      "b_dates": {
        "value": "1 April through 31 October 2026",
        "source": "ORBF2"
      },
      "a_sessions": {
        "value": "187",
        "source": "ORBF2"
      },
      "b_sessions": {
        "value": "148",
        "source": "ORBF2"
      },
      "excluded_month": {
        "value": "March 2026",
        "source": "ORBF2"
      },
      "reference_a_mean": {
        "value": "-0.110",
        "source": "ORBF2"
      },
      "reference_a_count": {
        "value": "65",
        "source": "ORBF2"
      },
      "reference_b_mean": {
        "value": "-0.005",
        "source": "ORBF2"
      },
      "reference_b_count": {
        "value": "35",
        "source": "ORBF2"
      },
      "long_atr_a_mean": {
        "value": "-0.013",
        "source": "ORBF2"
      },
      "long_atr_a_count": {
        "value": "41",
        "source": "ORBF2"
      },
      "long_atr_b_mean": {
        "value": "-0.045",
        "source": "ORBF2"
      },
      "long_atr_b_count": {
        "value": "26",
        "source": "ORBF2"
      },
      "primary_a_count": {
        "value": "74",
        "source": "ORBF2"
      },
      "primary_b_count": {
        "value": "40",
        "source": "ORBF2"
      },
      "short_a_mean": {
        "value": "-0.234",
        "source": "ORBF2"
      },
      "short_a_count": {
        "value": "54",
        "source": "ORBF2"
      },
      "short_b_mean": {
        "value": "-0.142",
        "source": "ORBF2"
      },
      "short_b_count": {
        "value": "29",
        "source": "ORBF2"
      },
      "scenario_mean": {
        "value": "+0.047",
        "source": "ORBF2"
      },
      "daily_mean": {
        "value": "+0.0120",
        "source": "ORBF2"
      },
      "interval_level": {
        "value": "95%",
        "source": "ORBF2"
      },
      "daily_lower": {
        "value": "-0.0573",
        "source": "ORBF2"
      },
      "daily_upper": {
        "value": "+0.0870",
        "source": "ORBF2"
      },
      "timing_claim_a": {
        "value": "Part II: a separate US500 timing study",
        "source": "US5D"
      },
      "timing_claim_l": {
        "value": "418",
        "source": "US5O"
      },
      "timing_claim_m": {
        "value": "320",
        "source": "US5O"
      },
      "timing_claim_n": {
        "value": "+70.57R",
        "source": "US5O"
      },
      "timing_claim_o": {
        "value": "+12.49R",
        "source": "US5O"
      },
      "timing_claim_p": {
        "value": "After 0.05R per trade",
        "source": "US5O"
      },
      "timing_claim_q": {
        "value": "+49.67R",
        "source": "US5O"
      },
      "timing_claim_r": {
        "value": "-3.51R",
        "source": "US5O"
      },
      "timing_claim_s": {
        "value": "45.22%",
        "source": "US5O"
      },
      "timing_claim_t": {
        "value": "40.00%",
        "source": "US5O"
      },
      "timing_claim_x": {
        "value": "109/189 (57.67%)",
        "source": "US5M"
      },
      "timing_claim_y": {
        "value": "70/135 (51.85%)",
        "source": "US5M"
      },
      "timing_claim_z": {
        "value": "80/229 (34.93%)",
        "source": "US5M"
      },
      "timing_claim_aa": {
        "value": "58/185 (31.35%)",
        "source": "US5M"
      },
      "plain_aa": {
        "value": "M5",
        "source": "US5D"
      },
      "plain_ab": {
        "value": "96",
        "source": "US5D"
      },
      "plain_ac": {
        "value": "5, 15, 30 and 60",
        "source": "US5D"
      },
      "plain_ad": {
        "value": "1,152",
        "source": "US5D"
      },
      "plain_ae": {
        "value": "1 February 2020 to 30 November 2023",
        "source": "US5D"
      },
      "plain_af": {
        "value": "32,405,629",
        "source": "US5D"
      },
      "plain_ag": {
        "value": "1,152",
        "source": "US5D"
      },
      "plain_ah": {
        "value": "1,137",
        "source": "US5D"
      },
      "plain_ai": {
        "value": "15",
        "source": "US5D"
      },
      "plain_aj": {
        "value": "36",
        "source": "US5D"
      },
      "plain_ak": {
        "value": "171",
        "source": "US5D"
      },
      "plain_al": {
        "value": "54",
        "source": "US5D"
      },
      "plain_am": {
        "value": "0.05R",
        "source": "US5D"
      },
      "plain_an": {
        "value": "82",
        "source": "US5D"
      },
      "plain_ao": {
        "value": "846",
        "source": "US5D"
      },
      "plain_ap": {
        "value": "93",
        "source": "US5O"
      },
      "plain_aq": {
        "value": "09:45 NY OR60 LONG",
        "source": "US5O"
      },
      "plain_ar": {
        "value": "1 January 2024 to 30 September 2026",
        "source": "US5O"
      },
      "plain_as": {
        "value": "86",
        "source": "US5O"
      },
      "plain_at": {
        "value": "23",
        "source": "US5O"
      },
      "plain_au": {
        "value": "3",
        "source": "US5O"
      },
      "plain_av": {
        "value": "0.05R",
        "source": "US5O"
      },
      "plain_aw": {
        "value": "76",
        "source": "US5O"
      },
      "plain_ax": {
        "value": "+49.67R",
        "source": "US5O"
      },
      "plain_ay": {
        "value": "-3.51R",
        "source": "US5O"
      },
      "plain_az": {
        "value": "-25.82R",
        "source": "US5O"
      },
      "plain_ba": {
        "value": "-45.00R",
        "source": "US5O"
      },
      "plain_bb": {
        "value": "-0.00350R",
        "source": "US5O"
      },
      "plain_bc": {
        "value": "95%",
        "source": "US5O"
      },
      "plain_bd": {
        "value": "[-0.04048, +0.03384]",
        "source": "US5O"
      },
      "plain_be": {
        "value": "45.22%",
        "source": "US5M"
      },
      "plain_bf": {
        "value": "40.00%",
        "source": "US5M"
      },
      "plain_bg": {
        "value": "-0.13783R",
        "source": "US5M"
      },
      "plain_bh": {
        "value": "-0.12981R",
        "source": "US5M"
      },
      "plain_bi": {
        "value": "[-12.08, +1.27]",
        "source": "US5M"
      },
      "plain_bj": {
        "value": "0.25R",
        "source": "US5M"
      },
      "plain_bk": {
        "value": "-0.65",
        "source": "US5M"
      },
      "plain_bl": {
        "value": "-4.56",
        "source": "US5M"
      },
      "plain_bm": {
        "value": "10:45",
        "source": "US5M"
      },
      "plain_bn": {
        "value": "0.09758",
        "source": "US5M"
      },
      "plain_bo": {
        "value": "0.05297",
        "source": "US5M"
      },
      "plain_bp": {
        "value": "0.04461",
        "source": "US5M"
      },
      "plain_bq": {
        "value": "[-0.01154, +0.09857]",
        "source": "US5M"
      },
      "plain_br": {
        "value": "2021",
        "source": "US5M"
      },
      "plain_bs": {
        "value": "-0.0774R/trade",
        "source": "US5M"
      },
      "plain_bt": {
        "value": "500,000",
        "source": "US5S"
      },
      "plain_bu": {
        "value": "9 of 10",
        "source": "US5S"
      },
      "plain_bv": {
        "value": "1%",
        "source": "US5S"
      },
      "plain_bw": {
        "value": "95%",
        "source": "US5S"
      },
      "plain_bx": {
        "value": "13.186%",
        "source": "US5S"
      },
      "plain_by": {
        "value": "62.718%",
        "source": "US5S"
      },
      "plain_bz": {
        "value": "4 December 2026",
        "source": "US5S"
      },
      "native_net_discovery": {
        "value": "$118.77",
        "source": "ORBN1"
      },
      "native_net_oos_a": {
        "value": "$1.51",
        "source": "ORBN1"
      },
      "native_net_oos_b": {
        "value": "$13.38",
        "source": "ORBN1"
      },
      "native_pf_discovery": {
        "value": "1.35",
        "source": "ORBN1"
      },
      "native_pf_oos_a": {
        "value": "1.02",
        "source": "ORBN1"
      },
      "native_pf_oos_b": {
        "value": "1.24",
        "source": "ORBN1"
      },
      "native_payoff_discovery": {
        "value": "$0.32",
        "source": "ORBN1"
      },
      "native_payoff_oos_a": {
        "value": "$0.02",
        "source": "ORBN1"
      },
      "native_payoff_oos_b": {
        "value": "$0.33",
        "source": "ORBN1"
      },
      "native_equity_dd_discovery": {
        "value": "$49.66 (0.05%)",
        "source": "ORBN1"
      },
      "native_equity_dd_oos_a": {
        "value": "$21.61 (0.02%)",
        "source": "ORBN1"
      },
      "native_equity_dd_oos_b": {
        "value": "$18.56 (0.02%)",
        "source": "ORBN1"
      },
      "native_tester_name": {
        "value": "MT5",
        "source": "ORBN1"
      },
      "native_opening_balance": {
        "value": "$100,000",
        "source": "ORBN1"
      },
      "native_position_size": {
        "value": "0.10",
        "source": "ORBN1"
      },
      "native_incomplete_date": {
        "value": "October 16, 2025",
        "source": "ORBN1"
      },
      "timing_revision": {
        "value": "R1",
        "source": "ORBN1"
      },
      "scorecard_a": {
        "value": "377",
        "source": "ORBF1"
      },
      "scorecard_b": {
        "value": "74",
        "source": "ORBF2"
      },
      "scorecard_c": {
        "value": "40",
        "source": "ORBF2"
      },
      "scorecard_d": {
        "value": "47.21%",
        "source": "ORBF1"
      },
      "scorecard_e": {
        "value": "43.24%",
        "source": "ORBF2"
      },
      "scorecard_f": {
        "value": "42.50%",
        "source": "ORBF2"
      },
      "scorecard_g": {
        "value": "+70.55R",
        "source": "ORBF1"
      },
      "scorecard_h": {
        "value": "+4.69R",
        "source": "ORBF2"
      },
      "scorecard_i": {
        "value": "+2.22R",
        "source": "ORBF2"
      },
      "scorecard_m": {
        "value": "1.348",
        "source": "ORBF1"
      },
      "scorecard_n": {
        "value": "1.101",
        "source": "ORBF2"
      },
      "scorecard_o": {
        "value": "1.095",
        "source": "ORBF2"
      },
      "scorecard_s": {
        "value": "23.90R",
        "source": "ORBF1"
      },
      "scorecard_t": {
        "value": "9.13R",
        "source": "ORBF2"
      },
      "scorecard_u": {
        "value": "7.07R",
        "source": "ORBF2"
      },
      "scorecard_ah": {
        "value": "418",
        "source": "US5D"
      },
      "scorecard_ai": {
        "value": "320",
        "source": "US5O"
      },
      "scorecard_aj": {
        "value": "45.22%",
        "source": "US5D"
      },
      "scorecard_ak": {
        "value": "40.00%",
        "source": "US5O"
      },
      "scorecard_al": {
        "value": "+70.57R",
        "source": "US5D"
      },
      "scorecard_am": {
        "value": "+12.49R",
        "source": "US5O"
      },
      "headline_cash_payoff_d": {
        "value": "+0.187",
        "source": "ORBF1"
      },
      "headline_cash_payoff_a": {
        "value": "+0.063",
        "source": "ORBF2"
      },
      "headline_cash_payoff_b": {
        "value": "+0.056",
        "source": "ORBF2"
      },
      "headline_timing_pf_d": {
        "value": "1.301",
        "source": "US5D"
      },
      "headline_timing_pf_o": {
        "value": "1.064",
        "source": "US5O"
      },
      "headline_timing_payoff_d": {
        "value": "+0.169",
        "source": "US5D"
      },
      "headline_timing_payoff_o": {
        "value": "+0.039",
        "source": "US5O"
      },
      "headline_timing_dd_d": {
        "value": "15.56",
        "source": "US5D"
      },
      "headline_timing_dd_o": {
        "value": "12.22",
        "source": "US5O"
      }
    },
    "sections": [
      {
        "chapter": "Cash-open filters",
        "heading": "The original idea",
        "paragraphs": [
          "I wanted to test whether buying a breakout after the New York cash open could capture a longer move. I used historical Exness {us} and {tech} CFD quotes.",
          "The reference strategy buys after a breakout of the first {range} minutes from {open}. Its target is {target} times the initial price risk (R). I also tested two filters: average true range (ATR) for volatility, and an exponential moving average (EMA) for trend."
        ],
        "figure": "orb-setup-filters-setup-candles.svg",
        "alt": "Synthetic M15 candles show the opening range, completed breakout confirmation, next eligible Ask entry, stop at the range low, a 1.5R target and the optional EMA200 filter",
        "caption": "Illustrative candles. The breakout confirms at {confirmation}; the next eligible Ask quote is the entry. Prices and the EMA line are synthetic.",
        "sources": [
          "ORBF1"
        ]
      },
      {
        "heading": "How the strategy works",
        "paragraphs": [
          "I used the midpoint of Bid and Ask for signals, and the appropriate quote side for fills. The clock follows New York daylight saving time. Indicators include all available completed {timeframe} bars."
        ],
        "table": {
          "label": "Exact opening-range breakout trading rules",
          "compact": true,
          "heading": [
            "Component",
            "Tested rule"
          ],
          "rows": [
            [
              "Opening range",
              "Midpoint high and low over {range} minutes from {open}; also {short_range} and {long_range} minutes."
            ],
            [
              "Signal",
              "A completed {timeframe} close outside the range, after a close inside it."
            ],
            [
              "Direction",
              "Long only or both long and short."
            ],
            [
              "Fills",
              "Buy at Ask, sell at Bid."
            ],
            [
              "Stop and target",
              "Opposite range boundary; target {target}R from entry."
            ],
            [
              "Entry window",
              "First confirmation {confirmation} or {long_confirmation}, depending on range. Last close {last_close}."
            ],
            [
              "Positions",
              "One open position per session. Older sessions may overlap. No daily liquidation or trailing stop."
            ],
            [
              "ATR",
              "Optional Wilder {atr}; range width / ATR within {atr_band}."
            ],
            [
              "EMA",
              "Optional {ema}; long above the average, short below. Equality or missing EMA rejects."
            ]
          ]
        },
        "sources": [
          "ORBF1"
        ]
      },
      {
        "heading": "The test periods",
        "paragraphs": [
          "I compared {configurations} configurations across the two markets. The search included range length, direction and both filters. I fixed seven candidates before looking at their nominated later results.",
          "Some of the history had already been used in related research. Here, out-of-sample (OOS) means later history under frozen rules. I excluded {excluded_month} after an engineering test exposed an outcome. Only {us} had qualified later results."
        ],
        "table": {
          "label": "Discovery and later evaluation entry-session dates",
          "compact": true,
          "heading": [
            "Sample",
            "Entry-session dates and role"
          ],
          "rows": [
            [
              "{us} discovery",
              "{us_discovery_dates}"
            ],
            [
              "{tech} discovery",
              "{tech_discovery_dates}"
            ],
            [
              "Later A",
              "{a_dates}; {a_sessions} sessions, incomplete coverage."
            ],
            [
              "Later B",
              "{b_dates}; {b_sessions} sessions."
            ]
          ]
        },
        "sources": [
          "ORBF1",
          "ORBF2"
        ]
      },
      {
        "heading": "How the same setups performed later",
        "paragraphs": [
          "Every selected {us} setup weakened. All the long-only variants lost in both later periods. The version that allowed longs and shorts with ATR kept a small positive result. These later tests all had EMA off.",
          "R expresses profit or loss relative to initial price risk. The figures include quoted spread and exclude account charges. Each entry in the table gives mean R per completed stop or target exit, followed by the number of closes."
        ],
        "table": {
          "label": "Four fixed {us} setups: mean gross R per natural close with close counts",
          "heading": [
            "{us} setup, EMA off",
            "Discovery (IS)",
            "Later A",
            "Later B"
          ],
          "rows": [
            [
              "{or_reference}, long only, no ATR",
              "{reference_is_mean} ({reference_is_count})",
              "{reference_a_mean} ({reference_a_count})",
              "{reference_b_mean} ({reference_b_count})"
            ],
            [
              "{or_reference}, long only, ATR",
              "{long_atr_is_mean} ({long_atr_is_count})",
              "{long_atr_a_mean} ({long_atr_a_count})",
              "{long_atr_b_mean} ({long_atr_b_count})"
            ],
            [
              "{or_reference}, long and short, ATR",
              "{discovery_mean} ({primary_is_count})",
              "{a_mean} ({primary_a_count})",
              "{b_mean} ({primary_b_count})"
            ],
            [
              "{or_short}, long only, no ATR",
              "{short_is_mean} ({short_is_count})",
              "{short_a_mean} ({short_a_count})",
              "{short_b_mean} ({short_b_count})"
            ]
          ]
        },
        "figure": "orb-setup-filters-comparison.svg",
        "alt": "All four frozen US500 setups have lower mean gross R per natural close in both later cohorts than in discovery",
        "caption": "Cohort A has incomplete observations. Allowing shorts also changes which signals can enter, so the comparison cannot isolate the benefit of short selling.",
        "sources": [
          "ORBF1",
          "ORBF2"
        ]
      },
      {
        "heading": "Did EMA help?",
        "paragraphs": [
          "I compared all {ema_pairs} matched pairs, switching EMA on or off while keeping everything else fixed.",
          "On {tech}, profit factor (total winning R divided by total losing R in absolute value) often improved. Both markets traded less. A lower drawdown with fewer trades does not establish better expectancy.",
          "None of the {contrasts} fixed daily-return comparisons passed Holm's correction for multiple tests. The EMA-on {tech} candidate could not be evaluated on qualified later data."
        ],
        "table": {
          "label": "Effects of enabling EMA across all matched discovery comparisons",
          "compact": true,
          "heading": [
            "Effect of EMA",
            "{us}: {pairs_per_market} pairs",
            "{tech}: {pairs_per_market} pairs"
          ],
          "rows": [
            [
              "PF: higher / lower / same",
              "{us_pf_counts}",
              "{tech_pf_counts}"
            ],
            [
              "Daily R: higher / lower",
              "{us_daily_counts}",
              "{tech_daily_counts}"
            ],
            [
              "Drawdown: lower / higher / same",
              "{us_drawdown_counts}",
              "{tech_drawdown_counts}"
            ],
            [
              "Fewer trades",
              "{pairs_per_market}",
              "{pairs_per_market}"
            ]
          ]
        },
        "figure": "orb-setup-filters-ema.svg",
        "alt": "All twenty-four matched EMA-on minus EMA-off differences in commission-scenario R per common eligible day, split by market",
        "caption": "Positive differences favour EMA. These overlapping configurations share dates and trades. Daily R includes the assumed commission; drawdown uses gross R.",
        "sources": [
          "ORBF1",
          "ORBF2"
        ]
      },
      {
        "heading": "How much profit survived costs?",
        "paragraphs": [
          "The long-and-short ATR setup earned about {scenario_total}R across {closes} later closes under the published commission assumption, or {scenario_mean}R per close.",
          "Adding a hypothetical {extra_cost}R on each fill side changes the total to {stressed_total}R. Financing and actual execution costs are still unknown.",
          "Cohort B's daily mean was {daily_mean}R, with a {interval_level} block-bootstrap interval from {daily_lower} to {daily_upper}. Missing data in A prevented a complete primary test.",
          "The same setup is compared across the three separate runs. These metrics use observed natural closes and raw price R, which includes quoted spread but excludes other charges. The cost scenarios are discussed above; the complete metrics are in the research record."
        ],
        "figure": "orb-setup-filters-cost-sensitivity.svg",
        "alt": "The positive observed closed-trade scenario total disappears as hypothetical extra cost per fill side increases",
        "caption": "Break-even extra cost was about {break_even}R per fill side. The calculation holds the observed trades fixed.",
        "sources": [
          "ORBF1",
          "ORBF2",
          "ORBN1"
        ],
        "table": {
          "label": "Cash-open primary performance by period",
          "heading": [
            "Primary metric",
            "Discovery",
            "Later A",
            "Later B"
          ],
          "rows": [
            [
              "Trade count",
              "{scorecard_a}",
              "{scorecard_b}",
              "{scorecard_c}"
            ],
            [
              "Win rate",
              "{scorecard_d}",
              "{scorecard_e}",
              "{scorecard_f}"
            ],
            [
              "Raw total R",
              "{scorecard_g}",
              "{scorecard_h}",
              "{scorecard_i}"
            ],
            [
              "Profit factor",
              "{scorecard_m}",
              "{scorecard_n}",
              "{scorecard_o}"
            ],
            [
              "Expected payoff (R/trade)",
              "{headline_cash_payoff_d}",
              "{headline_cash_payoff_a}",
              "{headline_cash_payoff_b}"
            ],
            [
              "Max closed-trade drawdown",
              "{scorecard_s}",
              "{scorecard_t}",
              "{scorecard_u}"
            ]
          ],
          "compact": false
        },
        "supplemental_table": {
          "label": "Cash-open {native_tester_name} account performance",
          "heading": [
            "Tester account metric",
            "Discovery",
            "OOS A",
            "OOS B"
          ],
          "rows": [
            [
              "Simulated net profit",
              "{native_net_discovery}",
              "{native_net_oos_a}",
              "{native_net_oos_b}"
            ],
            [
              "Profit factor",
              "{native_pf_discovery}",
              "{native_pf_oos_a}",
              "{native_pf_oos_b}"
            ],
            [
              "Expected payoff per trade",
              "{native_payoff_discovery}",
              "{native_payoff_oos_a}",
              "{native_payoff_oos_b}"
            ],
            [
              "Max equity drawdown",
              "{native_equity_dd_discovery}",
              "{native_equity_dd_oos_a}",
              "{native_equity_dd_oos_b}"
            ]
          ],
          "compact": false,
          "intro": "{native_tester_name} account results use USD and the tester’s recorded charges. Each run started with {native_opening_balance} and used a fixed position size of {native_position_size} lots. OOS A still has an incomplete confirmation window on {native_incomplete_date}. Historical broker net remains unknown."
        }
      },
      {
        "heading": "Why I stopped the first study",
        "paragraphs": [
          "I kept the rules fixed and did not promote any setup. The remaining positive result had too little margin for costs.",
          "Execution details mattered: {off_grid} of {signals} discovery signals in the selected bidirectional ATR setup were rejected because stops or targets fell off the price grid. Only {admitted} became trades.",
          "Discovery counted missing-data sessions as zero recorded execution; the later test left incomplete outcomes missing. The appendix explains these conventions and the native execution checks."
        ],
        "sources": [
          "ORBF1",
          "ORBF2"
        ]
      },
      {
        "chapter": "{us} timing search",
        "heading": "{timing_claim_a}",
        "paragraphs": [
          "I then ran a different breakout strategy to see whether other times of day worked better. It uses Bid prices for the range, a completed {plain_aa} breakout, a midpoint stop and a target one range width beyond the break. New entries are allowed for up to two hours after the range ends. Positions can carry into the next day.",
          "I tested {plain_ab} quarter-hour start times, {plain_ac} minute ranges, and long, short or both directions. That gives {plain_ad} configurations. Discovery covered {plain_ae}, with December for existing positions. The Python replay used {plain_af} ordered Exness quotes."
        ],
        "sources": [
          "US5D"
        ],
        "table": {
          "heading": [
            "Property",
            "Separate timing-search rule"
          ],
          "rows": [
            [
              "Clock",
              "New York local time, including daylight saving."
            ],
            [
              "Range",
              "Bid highs and lows."
            ],
            [
              "Entry",
              "Market entry or a retest of the range boundary, using the frozen candle rules."
            ],
            [
              "Exit",
              "Midpoint stop; target one range width beyond the break."
            ],
            [
              "Positions",
              "An existing position or pending order can block a new entry."
            ],
            [
              "Outcome in R",
              "Long: exit minus entry. Short: entry minus exit. Divide by the absolute distance from entry to the initial stop."
            ]
          ],
          "compact": true
        }
      },
      {
        "heading": "Looking for a stable region",
        "paragraphs": [
          "Of {plain_ag} configurations, {plain_ah} passed the recorded replay checks and {plain_ai} were invalid. {plain_aj} valid cells had no trades or opening quotes. {plain_ak} had positive total R, and only {plain_al} remained positive after an extra {plain_am} per trade.",
          "I wanted a region of good settings, so I checked groups of three adjacent start times and two neighbouring range lengths, within each direction. {plain_an} cells passed the individual screen; none of the {plain_ao} groups passed in full."
        ],
        "figure": "us500-timing-surface.svg",
        "alt": "Three direction panels show the complete discovery grid; invalid and no-opening-quote states are distinct and the selected morning cell is outlined",
        "caption": "Discovery mean R per close. The outline marks the primary candidate. Grey cells are invalid; white cells have no opening quotes or trades. Colours are capped at the extremes.",
        "sources": [
          "US5D"
        ]
      },
      {
        "heading": "Testing the shortlist",
        "paragraphs": [
          "I froze {plain_ap} configurations, including a comparison control. My main candidate was {plain_aq} (a long-only breakout of the hour starting at that time). The later test covered {plain_ar}, with October for positions that were still open. Some of this history had been used in related studies.",
          "All completed. {plain_as} had lower mean R per trade. Only {plain_at} had positive raw totals, and {plain_au} survived the extra {plain_av} per trade. None of the {plain_aw} configurations with sufficient data passed even the unadjusted positive-mean test at five percent. None passed after Holm's correction for testing multiple configurations."
        ],
        "figure": "us500-timing-transfer.svg",
        "alt": "All frozen candidates and the control plotted on their discovery and later mean R per trade; primary and stressed survivors highlighted",
        "caption": "Each dot is one frozen configuration. Below the diagonal, mean R per trade was lower in later history. The configurations share market data and trades.",
        "sources": [
          "US5O",
          "US5D"
        ]
      },
      {
        "heading": "The primary did not hold up",
        "paragraphs": [
          "The primary went from {plain_ax} after the cost debit to {plain_ay} in later history. Both baskets also lost after the debit ({plain_az} and {plain_ba}). Their totals combine weighted standalone results, with no shared-account replay.",
          "The primary's later mean was {plain_bb} per nominal origin date. The reported {plain_bc} interval was {plain_bd}. It includes both positive and negative means, so the strategy did not qualify; its true expectancy remains uncertain.",
          "The table uses raw price R, before the extra debit. The cost-adjusted totals above show why the candidate did not qualify. Comparable {native_tester_name} account metrics are unavailable because native parity with the frozen {timing_revision} strategy was never established."
        ],
        "table": {
          "label": "Full-day timing primary performance by period",
          "heading": [
            "Primary metric",
            "Discovery",
            "Historical OOS"
          ],
          "rows": [
            [
              "Trade count",
              "{scorecard_ah}",
              "{scorecard_ai}"
            ],
            [
              "Win rate",
              "{scorecard_aj}",
              "{scorecard_ak}"
            ],
            [
              "Raw total R",
              "{scorecard_al}",
              "{scorecard_am}"
            ],
            [
              "Profit factor",
              "{headline_timing_pf_d}",
              "{headline_timing_pf_o}"
            ],
            [
              "Expected payoff (R/trade)",
              "{headline_timing_payoff_d}",
              "{headline_timing_payoff_o}"
            ],
            [
              "Max closed-trade drawdown (R)",
              "{headline_timing_dd_d}",
              "{headline_timing_dd_o}"
            ]
          ],
          "compact": false
        },
        "figure": "us500-timing-annual.svg",
        "alt": "Annual raw and extra-debit price-risk totals for the unchanged primary candidate",
        "caption": "Annual totals by signal-origin year. Boundary years are partial. The cost debit is hypothetical.",
        "sources": [
          "US5D",
          "US5O",
          "ORBN1",
          "US5M"
        ]
      },
      {
        "heading": "Why did returns fall?",
        "paragraphs": [
          "I checked the original trades. The win rate dropped from {plain_be} to {plain_bf}. Signals and fills per calendar date had actually increased, and average winning and losing trade sizes changed very little.",
          "Breaking down the change in mean R per trade, the lower win frequency accounts for {plain_bg}, partly offset by small changes in payoff sizes. The total fell by {plain_bh}. The exploratory interval for the win-rate change was {plain_bi} percentage points. It includes zero, so sampling variation remains a possible explanation."
        ],
        "figure": "us500-timing-decomposition.svg",
        "alt": "Arithmetic contribution of win-frequency and average winning and losing sizes to the observed expectancy change",
        "caption": "The bars split the observed change into win frequency and payoff size effects. This is arithmetic on the original trades, not a causal estimate.",
        "sources": [
          "US5M"
        ]
      },
      {
        "heading": "What happened after entry?",
        "paragraphs": [
          "I grouped trades by whether price first moved {plain_bj} in their favour or against them. In later history, both groups hit their targets less often.",
          "The first-move mix contributed {plain_bk} percentage points to the win-rate change; lower target-hit rates within the groups contributed {plain_bl} points. Retests were rare. The later result remained negative when I restricted the analysis to trades with better quote coverage or changed how initial risk was measured. The coverage check uses information from the completed trades."
        ],
        "table": {
          "heading": [
            "First move",
            "Discovery",
            "Later history"
          ],
          "rows": [
            [
              "Favourable",
              "{timing_claim_x}",
              "{timing_claim_y}"
            ],
            [
              "Adverse",
              "{timing_claim_z}",
              "{timing_claim_aa}"
            ]
          ],
          "compact": true,
          "label": "Target hit rates by first price move"
        },
        "figure": "us500-timing-passage.svg",
        "alt": "Target-conversion rates after first favourable or adverse quarter-risk move",
        "caption": "Target-hit rates within each first-move group. Both intervals for the changes include zero.",
        "sources": [
          "US5M"
        ]
      },
      {
        "heading": "Was the market changing?",
        "paragraphs": [
          "I compared the next-hour move after each actual fill with the next-hour move starting at {plain_bm} New York time. On matched trade dates, both measures weakened in later history. The clock-based move weakened more, but the uncertainty interval for the difference between their declines includes zero.",
          "The strategy selected these dates, and fills occurred at different times from the clock benchmark. Neither the comparison nor the market-state analysis established why returns fell. Dropping {plain_br}, an unusually strong discovery year, reduced the decline without removing it. Some of the original edge may have been selection luck."
        ],
        "figure": "us500-timing-benchmark.svg",
        "alt": "Five exploratory 60-minute period-change estimates and date-block intervals for clock, fill and paired difference",
        "caption": "Changes in hour-ahead Bid/Ask moves, measured in opening-range widths, with exploratory uncertainty intervals. Some observations extend beyond trade exit; they compare price movement, not realised profit.",
        "sources": [
          "US5M"
        ]
      },
      {
        "heading": "Why I ended the research",
        "paragraphs": [
          "I considered a future observation study with the same strategy. I tested whether its proposed statistical method could reliably detect an edge under simulated market behaviour. In {plain_bt} fresh synthetic paths, {plain_bu} families passed both the {plain_bv} false-positive and {plain_bw} interval-coverage requirements.",
          "The last challenge modelled long, persistent regimes. It produced {plain_bx} false positives and {plain_by} coverage. The method needed every family to pass, so it remained unqualified. It also had poor power for small positive effects.",
          "I closed the branch on {plain_bz}. The historical result was weak and the cause was still unclear. A two-year data collection study would cost more time than I thought the question justified. I withdrew it before it began."
        ],
        "figure": "us500-timing-calibration.svg",
        "alt": "Synthetic false-positive and interval-coverage results across ten predeclared validation families with long-regime failure highlighted",
        "caption": "Synthetic stress tests on supported paths. A false positive means any registered null shift rejects; coverage requires all registered shifted truths to be covered. Exact simultaneous bounds determined qualification.",
        "sources": [
          "US5S"
        ]
      }
    ],
    "verification": [
      "Both datasets reproduce the charts and the displayed return calculations. The private quotes and daily return series are needed to rerun the original backtests and statistical tests.",
      "ORBINDEX is a separate study."
    ],
    "expanded": true,
    "reading_paths": [
      {
        "section": 1,
        "title": "Cash-open filters",
        "description": "The original setup, ATR and EMA filters, and the cost of trading."
      },
      {
        "section": 8,
        "title": "{us} timing search",
        "description": "Which opening times worked in discovery, and what happened later."
      }
    ],
    "extension_data": "data/us500-timing-public.json",
    "quick_read": [
      "The cash-open filters looked promising in discovery, but their later returns weakened. The small remaining profit was sensitive to costs.",
      "In the separate {us} timing study, I tested {plain_ad} configurations and froze {plain_ap} for later evaluation. None passed my statistical screen. Here, R measures returns in units of a trade's initial price risk. After a hypothetical {plain_av} cost per trade, the primary's total went from {plain_ax} in discovery to {plain_ay} later.",
      "The win rate fell from {plain_be} to {plain_bf}, but I couldn't establish why. The proposed future statistical test also failed a synthetic stress test. I closed the study rather than spend another two years collecting data."
    ]
  },
  "orbindex": {
    "name": "ORBINDEX",
    "title": "ORBINDEX: promising timings, later losses",
    "technical": "studies/orbindex.md",
    "cover": "orbindex-economics.svg",
    "cover_alt": "Fixed-volume EUR outcomes in discovery and the later historical comparison",
    "subtitle": "An opening-range timing search tested neighbouring configurations, cross-market robustness and portfolio interactions before a later economic comparison.",
    "decision": "None of the frozen portfolios was promoted. Each lost fixed-volume EUR in the later historical comparison before additional commission or financing.",
    "caveat": "The later period may already have been inspected in other German-index research, so it cannot be treated as a completely fresh independent test. Broker-net returns also remain unverified.",
    "facts": {
      "configurations": {
        "value": "3,456",
        "source": "IX1"
      },
      "period": {
        "value": "2024–July 2026",
        "source": "IX3"
      },
      "a_eur": {
        "value": "−€18.73",
        "source": "IX3"
      },
      "b_eur": {
        "value": "−€15.34",
        "source": "IX3"
      },
      "c_eur": {
        "value": "−€159.73",
        "source": "IX3"
      }
    },
    "sections": [
      {
        "heading": "Where the candidates came from",
        "paragraphs": [
          "The discovery searched {configurations} opening-range configurations across German, Japanese and UK index CFDs. Different start times, range lengths and trade directions overlapped, so the strongest result was not automatically the most convincing.",
          "On the German index, some favourable timings had nearby settings that also looked promising. That mattered more than a single isolated peak, but the evidence was sensitive to even modest additional costs."
        ],
        "figure": "orbindex-search.svg",
        "alt": "German-index timing heatmap showing results across the local trading day",
        "caption": "The verified German-index heatmap shows one slice of the discovery search, not net broker profit.",
        "sources": [
          "IX1"
        ]
      },
      {
        "heading": "Did the pattern hold across markets?",
        "paragraphs": [
          "Japan and the UK produced occasional positive configurations, but neither supplied a neighbourhood that passed the same robustness screen. The result applies to this particular rule and search, not to those markets generally."
        ],
        "figure": "orbindex-jp-uk-heatmaps.svg",
        "alt": "Japanese and UK index opening-range timing heatmaps across directions and range lengths",
        "caption": "The original cross-market heatmaps help distinguish isolated peaks from a supported region.",
        "sources": [
          "IX1"
        ]
      },
      {
        "heading": "From individual trades to portfolios",
        "paragraphs": [
          "The German candidates were combined into three frozen portfolios. A shared pending-order or position slot mattered: an earlier order could block a later opportunity, so simply adding standalone backtest returns would have been misleading.",
          "Each portfolio was evaluated under those same order-ownership rules before being carried into the later historical comparison."
        ],
        "sources": [
          "IX2"
        ]
      },
      {
        "heading": "Discovery versus later performance",
        "paragraphs": [
          "The discovery portfolios accumulated positive gross price R, but their later-period trajectories weakened considerably. Each sample restarts at zero, so these are not continuous account equity curves."
        ],
        "figure": "orbindex-curves.svg",
        "alt": "Cumulative gross price R lines for frozen German-index portfolios in discovery and the later historical test",
        "caption": "Quarter-end cumulative gross price R snapshots are connected by straight segments. They do not show intraperiod drawdowns, and the periods differ in length. This is not an annualized or broker-net comparison.",
        "sources": [
          "IX3"
        ]
      },
      {
        "heading": "What happened later",
        "paragraphs": [
          "Across the {period} historical scenario, all three portfolios lost money in fixed-volume euros with Bid/Ask spread already included. The comparison below is gross of additional commission and financing; it is not verified historical broker-net profit."
        ],
        "table": {
          "heading": [
            "Frozen portfolio",
            "Later gross EUR"
          ],
          "rows": [
            [
              "A",
              "{a_eur}"
            ],
            [
              "B",
              "{b_eur}"
            ],
            [
              "C",
              "{c_eur}"
            ]
          ]
        },
        "figure": "orbindex-economics.svg",
        "alt": "Discovery and later-period fixed-volume EUR results for three frozen German-index portfolios",
        "caption": "All three later monetary outcomes were negative before additional commission or financing.",
        "sources": [
          "IX3"
        ]
      },
      {
        "heading": "What the result means",
        "paragraphs": [
          "The subsequent review found that spread costs contributed to weaker results, but unfavourable midquote movement mattered too. Breakouts could briefly move in the expected direction and still fail to finish as winners.",
          "The frozen portfolios were closed, not retuned using already-seen history. The finding is about these specific portfolios, not proof that opening-range strategies cannot work elsewhere.",
          "The later test is informative but not a pristine independent holdout, because some of its history may have been inspected in earlier research."
        ],
        "sources": [
          "IX3",
          "IX4"
        ]
      }
    ],
    "data": "data/orbindex-public.json"
  },
  "macroimpulse": {
    "name": "News-Release Trading",
    "title": "News-Release Trading: poor live execution",
    "technical": "studies/news-research.md",
    "cover": "macro-mechanics.svg",
    "cover_alt": "Conceptual buy-stop and sell-stop triggers around an economic release",
    "subtitle": "A scheduled-news strategy tested historical momentum, then confronted the spreads, slippage and fills available around real releases.",
    "decision": "Shelved because live spreads, fills and slippage across brokers made the trading conditions unworkable.",
    "caveat": "This is a practical execution decision, not a verified broker-by-broker measurement of live trading costs. The historical tests used narrower cost assumptions.",
    "facts": {
      "period": {
        "value": "2023–2024",
        "source": "B09"
      },
      "trades": {
        "value": "1,396",
        "source": "B09"
      },
      "pnl": {
        "value": "+$4,250.48",
        "source": "B09"
      }
    },
    "sections": [
      {
        "heading": "Why I shelved this",
        "paragraphs": [
          "The problem was execution, not a lack of interesting historical signals. Around scheduled releases, spreads widened, orders filled away from intended prices and slippage consumed too much of the move. Those were the conditions faced across the brokers tried.",
          "That was enough to stop pursuing the strategy. It does not establish that every news-trading approach is unworkable, and there is no new verified broker-level slippage study behind this decision."
        ],
        "sources": [
          "B08"
        ]
      },
      {
        "heading": "What the strategy attempted",
        "paragraphs": [
          "Before a scheduled release, the strategy placed triggers on both sides of the market. A sharp move could activate one side; a stop-out could leave the opposite trigger available. Bid and Ask prices, order timing and broker fills are central to whether such a setup can be traded."
        ],
        "figure": "macro-mechanics.svg",
        "alt": "Fictional two-sided order triggers with protective and possible opposite-side exits",
        "caption": "Conceptual order mechanics, not a measured historical fill or price path.",
        "sources": [
          "B08"
        ]
      },
      {
        "heading": "What the backtest could, and couldn't, show",
        "paragraphs": [
          "The {period} high-impact baseline recorded {trades} trades and {pnl} under historical spread-only accounting, before commission. That justified further investigation; it did not prove that trades could be filled at those prices during live releases.",
          "A separate spread-filter comparison removed profitable trades rather than improving the historical result. The tested interventions did not solve the execution conditions that ultimately mattered."
        ],
        "figure": "macro-baseline.svg",
        "alt": "Historical FX news baseline trades and spread-only results by currency pair and year",
        "caption": "Historical spread-only outcomes must not be read as independently verified live profitability.",
        "sources": [
          "B09"
        ]
      }
    ],
    "data": "data/macro-public.json"
  }
}""")
