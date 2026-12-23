"""Curated, source-bound reading editions; complete research remains in studies/*.md."""

from __future__ import annotations

import json

STUDIES = json.loads(r"""{
  "ror-retest": {
    "name": "FX Opening Range Breakouts",
    "topic": "FX breakout comparison",
    "subtitle": "Both rules bought the US and Australian dollars against the yen. One waited for a breakout. The other bought on a schedule.",
    "decision": "Buying on schedule earned more, but the drawdown on closed trades was nearly four times as deep. The gap in rejected orders makes it hard to tell how much waiting helped.",
    "caveat": "I’d already seen the historical results when I chose the portfolios. Their ranking flipped in the short follow-up, which left me without a clear winner.",
    "sections": [
      {
        "heading": "When the entry price is already too high",
        "paragraphs": [
          "{valueaa}",
          "{valueab}",
          "I kept that entry test even when I changed the exit. Moving the target further away could otherwise let more trades qualify. Then I’d be testing two changes at once."
        ],
        "sources": [
          "RROR"
        ],
        "chapter": "The trade",
        "figure": "ror-retest-entry.svg",
        "alt": "A close above the range still has to pass a price test",
        "caption": "Illustrative prices. A wick above the range does not qualify. The close triggers the check and the ask determines whether there is room to enter."
      },
      {
        "heading": "Two portfolios chosen in hindsight",
        "paragraphs": [
          "The shaded dates came later, but I’d seen both periods when I chose the portfolios. The first comparison with the allocations fixed in advance comes at the end of this study.",
          "{valueac}"
        ],
        "sources": [
          "RROR"
        ],
        "chapter": "Performance",
        "detail": [
          "The line carries the earlier gains and losses across the split. I added the returns before rounding. The monthly points can hide a drawdown and recovery within the same month."
        ],
        "label": "Period totals and chart assumptions",
        "fold": true,
        "table": {
          "heading": [
            "Result in budget-R",
            "Discovery",
            "Retrospective comparison",
            "Total"
          ],
          "rows": [
            [
              "{valuead}",
              "{valueae}",
              "{valueaf}",
              "{valueag}"
            ],
            [
              "{valueah}",
              "{valueai}",
              "{valueaj}",
              "{valueak}"
            ]
          ]
        },
        "figure": "fx-history.svg",
        "alt": "FX opening ranges  /  Cumulative budget-R",
        "caption": "{valueal}"
      },
      {
        "heading": "Bigger targets meant longer losing streaks",
        "paragraphs": [
          "{valueam}"
        ],
        "sources": [
          "RROR"
        ],
        "chapter": "{valuean}",
        "detail": [
          "{valueao}",
          "{valueap}",
          "{valueaq}"
        ],
        "label": "{valuear}",
        "fold": false,
        "table": {
          "heading": [
            "Target",
            "Mean R per trade",
            "Closed drawdown",
            "Longest losing run"
          ],
          "rows": [
            [
              "{valueas}",
              "{valueat}",
              "{valueau}",
              "{valueav}"
            ],
            [
              "{valueaw}",
              "{valueax}",
              "{valueay}",
              "{valueaz}"
            ],
            [
              "{valueba}",
              "{valuebb}",
              "{valuebc}",
              "{valuebd}"
            ],
            [
              "{valuebe}",
              "{valuebf}",
              "{valuebg}",
              "{valuebh}"
            ]
          ]
        }
      },
      {
        "heading": "What went missing in the longer trades",
        "paragraphs": [
          "{valuebi}"
        ],
        "sources": [
          "RROR"
        ],
        "detail": [
          "{valuebj}",
          "{valuebk}"
        ],
        "label": "{valuebl}",
        "fold": false,
        "figure": "ror-retest-coverage.svg",
        "alt": "Complete price histories become scarce at distant targets",
        "caption": "Each bar counts rules I could follow from entry to exit, including the ones that lost money. Longer targets left fewer rules to compare."
      },
      {
        "heading": "Giving each trade more room",
        "paragraphs": [
          "{valuebm}"
        ],
        "sources": [
          "RROR"
        ],
        "chapter": "{valuebn}",
        "detail": [
          "{valuebo}",
          "{valuebp}",
          "I required evidence of improvement after accounting for five attempts. Every one-sided Bonferroni-adjusted lower bound was negative. All five wider stops also increased drawdown when open positions were marked to market. I kept the original stop."
        ],
        "label": "Five paired tests, uncertainty and prior exposure",
        "fold": true,
        "table": {
          "heading": [
            "New York start and exit",
            "Discovery Δ",
            "Later Δ",
            "Later lower bound"
          ],
          "rows": [
            [
              "{valuebq}",
              "{valuebr}",
              "{valuebs}",
              "{valuebt}"
            ],
            [
              "{valuebu}",
              "{valuebv}",
              "{valuebw}",
              "{valuebx}"
            ],
            [
              "{valueby}",
              "{valuebz}",
              "{valueca}",
              "{valuecb}"
            ],
            [
              "{valuecc}",
              "{valuecd}",
              "{valuece}",
              "{valuecf}"
            ],
            [
              "{valuecg}",
              "{valuech}",
              "{valueci}",
              "{valuecj}"
            ]
          ]
        }
      },
      {
        "heading": "Buying on the clock",
        "paragraphs": [
          "{valueck}"
        ],
        "sources": [
          "RROR"
        ],
        "detail": [
          "{valuecl}",
          "{valuecm}",
          "For the scheduled entry, the replay recorded {rejections} for the breakout rule. I measured drawdown using closed trades grouped by setup date. Waiting may have changed when capital was tied up, so I can’t say what caused the smaller drawdown."
        ],
        "label": "Entry times, position weights and rejected orders",
        "fold": false,
        "figure": "ror-retest-control.svg",
        "alt": "Buying without confirmation earned more",
        "caption": "Drawdown is shown as a positive loss magnitude. This calculation omits open losses. The marked drawdowns in the portfolio table use a different path."
      },
      {
        "heading": "Was it the direction or the hour?",
        "paragraphs": [
          "{valueco}"
        ],
        "sources": [
          "RROR"
        ],
        "chapter": "Robustness checks",
        "detail": [
          "{valuecp}",
          "{valuecq}"
        ],
        "label": "Placebo design and missing outcomes",
        "fold": true
      },
      {
        "heading": "Losing streaks and the cost of trading",
        "paragraphs": [
          "{valuecr}"
        ],
        "sources": [
          "RROR"
        ],
        "detail": [
          "{valuecs}",
          "{valuect}",
          "{valuecu}"
        ],
        "label": "Trade permutations, block bootstrap and Monte Carlo",
        "fold": true,
        "table": {
          "heading": [
            "Full historical sample",
            "{valuecv}",
            "{valuecw}"
          ],
          "rows": [
            [
              "Simulations ending below start",
              "{valuecx}",
              "{valuecy}"
            ],
            [
              "{valuecz}",
              "{valueda}",
              "{valuedb}"
            ],
            [
              "Result without ten best wins",
              "{valuedc}",
              "{valuedd}"
            ]
          ]
        }
      },
      {
        "heading": "Adding an earlier yen trade",
        "paragraphs": [
          "{valuede}"
        ],
        "sources": [
          "RROR"
        ],
        "chapter": "{valuedf}",
        "detail": [
          "{valuedg}",
          "{valuedh}",
          "{valuedi}"
        ],
        "label": "Exact allocations, sample dates and performance table",
        "fold": true,
        "table": {
          "heading": [
            "Comparison",
            "{valuedj}",
            "{valuedk}"
          ],
          "rows": [
            [
              "{valuedl}",
              "{valuedm}",
              "{valuedn}"
            ],
            [
              "{valuedo}",
              "{valuedp}",
              "{valuedq}"
            ],
            [
              "{valuedr}",
              "{valueds}",
              "{valuedt}"
            ],
            [
              "{valuedu}",
              "{valuedv}",
              "{valuedw}"
            ],
            [
              "{valuedx}",
              "{valuedy}",
              "{valuedz}"
            ],
            [
              "{valueea}",
              "{valueeb}",
              "{valueec}"
            ],
            [
              "{valueed}",
              "{valueee}",
              "{valueef}"
            ],
            [
              "{valueeg}",
              "{valueeh}",
              "{valueei}"
            ],
            [
              "{valueej}",
              "{valueek}",
              "{valueel}"
            ],
            [
              "{valueem}",
              "{valueen}",
              "{valueeo}"
            ],
            [
              "{valueep}",
              "{valueeq}",
              "{valueer}"
            ],
            [
              "{valuees}",
              "{valueet}",
              "{valueeu}"
            ],
            [
              "{valueev}",
              "{valueew}",
              "{valueex}"
            ],
            [
              "{valueey}",
              "{valueez}",
              "{valuefa}"
            ],
            [
              "Historical · reported marked drawdown (budget-R)",
              "{valuefb}",
              "{valuefc}"
            ],
            [
              "Later calendar · reported marked drawdown (budget-R)",
              "{valuefd}",
              "{valuefe}"
            ]
          ]
        },
        "primary_results": true,
        "figure": "ror-retest.svg",
        "alt": "Budget-R after 0.05R sleeve debit",
        "caption": "{valueff}"
      },
      {
        "heading": "September made the difference",
        "paragraphs": [
          "Most of the baseline’s lead came in September. In October the three-rule portfolio made money while the baseline lost it."
        ],
        "sources": [
          "RROR"
        ],
        "figure": "ror-retest-months.svg",
        "alt": "The lead narrowed in October",
        "caption": "Returns follow the date of the setup. November ends on the last date for which all four rules had comparable coverage."
      },
      {
        "heading": "The trade that changed the ranking",
        "paragraphs": [
          "{valuefg}"
        ],
        "sources": [
          "RROR"
        ],
        "figure": "ror-retest-attribution.svg",
        "alt": "One extra USDJPY trade explains most of the gap",
        "caption": "For the baseline, average the first and third rows. For the alternative, average the second, third and fourth. The portfolios share signals, so their results are related."
      },
      {
        "heading": "How often did the best portfolio fall behind?",
        "paragraphs": [
          "{valuefh}"
        ],
        "sources": [
          "RROR"
        ],
        "detail": [
          "{valuefi}",
          "{valuefj}"
        ],
        "label": "PBO and Deflated Sharpe Ratio for both portfolios",
        "fold": true,
        "table": {
          "heading": [
            "Marked daily returns",
            "{valuefk}",
            "{valuefl}"
          ],
          "rows": [
            [
              "{valuefm}",
              "{valuefn}",
              "{valuefo}"
            ],
            [
              "{valuefp}",
              "{valuefq}",
              "{valuefr}"
            ],
            [
              "{valuefs}",
              "{valueft}",
              "{valuefu}"
            ]
          ]
        }
      },
      {
        "heading": "Why I’m leaving the weights alone",
        "paragraphs": [
          "{valuefv}"
        ],
        "sources": [
          "RROR"
        ],
        "chapter": "Verdict",
        "detail": [
          "{blockcheck} Either portfolio could be ahead within that range. I’d need a longer run on unseen dates with the same weights and costs to tell them apart.",
          "The historical reconstruction supplies the target grid, paired stops and timing control. The portfolio review and matched extension supply the two allocation panels. Profit factor divides weighted gains by absolute weighted losses. The debit applies before weighting and is additional to bid and ask costs. Historical marked drawdowns come from saved reports. The later review checked peaks and troughs without rebuilding the entire tick path. None of these totals measures broker cash profit."
        ],
        "label": "Shorter-block sensitivity and accounting definitions",
        "fold": false
      }
    ],
    "title": "Did waiting for a breakout help?",
    "cover": "ror-retest.svg",
    "cover_alt": "Budget-R after 0.05R sleeve debit",
    "technical": "studies/ror-retest.md",
    "data": "data/ror-retest-public.json",
    "facts": {
      "valueaa": {
        "value": "Suppose a currency pair trades between 99 and 101. Once the range closes, the high becomes the trigger, the midpoint at 100 becomes the stop and a full range above the high gives a target of 103. The trade is long. I want a move that has begun, with enough distance left to pay for being wrong.",
        "source": "RROR"
      },
      "valueab": {
        "value": "For the next 120 minutes, wait for the first completed five-minute bid candle to close strictly above the high. On the next quote, buying at an ask of 101.40 risks 1.40 to make 1.60. The trade qualifies. Buying at 102 risks 2 to make 1. In that case the rule waits for a pullback to the high. If price runs away, I can miss the move.",
        "source": "RROR"
      },
      "valueac": {
        "value": "I applied the same weights to both periods, splitting risk between two rules in P0 and three in P3. After January 1, 2024, P0 added 43.25 budget-R and P3 added 52.06. One budget-R is the risk shared across the portfolio.",
        "source": "RROR"
      },
      "valuead": {
        "value": "Two-way baseline (P0)",
        "source": "RROR"
      },
      "valueae": {
        "value": "+36.24",
        "source": "RROR"
      },
      "valueaf": {
        "value": "+43.25",
        "source": "RROR"
      },
      "valueag": {
        "value": "+79.49",
        "source": "RROR"
      },
      "valueah": {
        "value": "Three-way challenger (P3)",
        "source": "RROR"
      },
      "valueai": {
        "value": "+83.46",
        "source": "RROR"
      },
      "valueaj": {
        "value": "+52.06",
        "source": "RROR"
      },
      "valueak": {
        "value": "+135.52",
        "source": "RROR"
      },
      "valueal": {
        "value": "February 2020 to July 2026. Returns follow the setup date after a 0.05R debit per close. The portfolios were assembled with hindsight, so the split is chronological. December 2023 allowed trades to settle. The later September to November comparison is shown separately.",
        "source": "RROR"
      },
      "valueam": {
        "value": "Across 40 starting rules and 12 range lengths, larger targets earned more per trade. The price was a longer wait between wins. At a 5R target, the typical longest losing streak reached 22 trades. One R is the initial risk per trade.",
        "source": "RROR"
      },
      "valuean": {
        "value": "In sample · 2020 to 2023",
        "source": "RROR"
      },
      "valueao": {
        "value": "I started with 40 timing and direction rules from earlier research. The discovery history contains 386.45 million ordered Exness bid and ask observations across seven currency pairs and the German equity index. I used February 1, 2020 through November 30, 2023 for new setups and left December for existing positions to finish.",
        "source": "RROR"
      },
      "valueap": {
        "value": "For each rule I tried 12 range lengths, from 5 to 60 minutes in five-minute steps. Each had the original exit and four fixed targets. This made 2,400 combinations. One R measures the distance from requested entry to initial stop. A worse fill can therefore lose more than one R.",
        "source": "RROR"
      },
      "valueaq": {
        "value": "The first pass had 478 valid combinations per fixed target. Moving the target from 2R to 5R increased the median return per trade. It also nearly doubled the typical longest losing streak. Each column below is a separate median across rules.",
        "source": "RROR"
      },
      "valuear": {
        "value": "How the 2,400 tests were built",
        "source": "RROR"
      },
      "valueas": {
        "value": "2R",
        "source": "RROR"
      },
      "valueat": {
        "value": "+0.081",
        "source": "RROR"
      },
      "valueau": {
        "value": "24.53R",
        "source": "RROR"
      },
      "valueav": {
        "value": "12",
        "source": "RROR"
      },
      "valueaw": {
        "value": "3R",
        "source": "RROR"
      },
      "valueax": {
        "value": "+0.108",
        "source": "RROR"
      },
      "valueay": {
        "value": "28.08R",
        "source": "RROR"
      },
      "valueaz": {
        "value": "16",
        "source": "RROR"
      },
      "valueba": {
        "value": "4R",
        "source": "RROR"
      },
      "valuebb": {
        "value": "+0.118",
        "source": "RROR"
      },
      "valuebc": {
        "value": "33.68R",
        "source": "RROR"
      },
      "valuebd": {
        "value": "19",
        "source": "RROR"
      },
      "valuebe": {
        "value": "5R",
        "source": "RROR"
      },
      "valuebf": {
        "value": "+0.131",
        "source": "RROR"
      },
      "valuebg": {
        "value": "36.24R",
        "source": "RROR"
      },
      "valuebh": {
        "value": "22",
        "source": "RROR"
      },
      "valuebi": {
        "value": "I tried targets as far away as 15R. A trade that stays open longer has more chances to hit a gap in the quotes. By 15R I could fully trace just four of the 480 rules.",
        "source": "RROR"
      },
      "valuebj": {
        "value": "I extended the grid to 15R, then required every position to have a traceable outcome. Longer trades have more opportunity to encounter a gap in the quote history. At 2R I could follow 233 of 480 policies completely. At 15R only four survived. Ranking those four against the earlier 233 would mix a target change with a change in who made it into the comparison.",
        "source": "RROR"
      },
      "valuebk": {
        "value": "Across all 7,200 combinations, 6,051 policies were censored, 72 reached the cutoff and 30 were invalid. The 1,047 complete policies included 289 original exits. I kept known days with no trade in daily averages. At added debits of zero, 0.05R and 0.10R per close, respectively 830, 659 and 425 complete policies had positive average daily returns. Many shared the same trades.",
        "source": "RROR"
      },
      "valuebl": {
        "value": "Coverage and costs across all 7,200 tests",
        "source": "RROR"
      },
      "valuebm": {
        "value": "I gave five promising rules 25% more room before stopping out. Two still earned more in the later period. All five suffered deeper losses while positions were open. I kept the original stops.",
        "source": "RROR"
      },
      "valuebn": {
        "value": "Retrospective comparison · January 2024 to July 2026",
        "source": "RROR"
      },
      "valuebo": {
        "value": "I carried 19 frozen rules into 943 New York calendar dates and allowed August for settlement. Fifteen paths were complete. Four had gaps. Related research had already touched these dates, so the split tests chronological persistence with limited independence.",
        "source": "RROR"
      },
      "valuebp": {
        "value": "Five comparisons widened the stop by 25% while keeping returns in the original risk unit. A fixed trail follows the best price by a set distance. A volatility trail adjusts that distance to recent movement. Each row subtracts the standard stop’s daily result from the wider stop’s result on matching dates after a 0.05R charge per close. All five differences were positive in discovery. Only two stayed positive.",
        "source": "RROR"
      },
      "valuebq": {
        "value": "USDJPY 07:00 range",
        "source": "RROR"
      },
      "valuebr": {
        "value": "+0.01308",
        "source": "RROR"
      },
      "valuebs": {
        "value": "−0.00391",
        "source": "RROR"
      },
      "valuebt": {
        "value": "−0.02802",
        "source": "RROR"
      },
      "valuebu": {
        "value": "USDJPY 00:30 range",
        "source": "RROR"
      },
      "valuebv": {
        "value": "+0.00620",
        "source": "RROR"
      },
      "valuebw": {
        "value": "−0.00661",
        "source": "RROR"
      },
      "valuebx": {
        "value": "−0.03499",
        "source": "RROR"
      },
      "valueby": {
        "value": "USDJPY 03:15 fixed trail",
        "source": "RROR"
      },
      "valuebz": {
        "value": "+0.02148",
        "source": "RROR"
      },
      "valueca": {
        "value": "+0.01346",
        "source": "RROR"
      },
      "valuecb": {
        "value": "−0.02538",
        "source": "RROR"
      },
      "valuecc": {
        "value": "USDJPY 03:15 volatility trail",
        "source": "RROR"
      },
      "valuecd": {
        "value": "+0.01958",
        "source": "RROR"
      },
      "valuece": {
        "value": "+0.00673",
        "source": "RROR"
      },
      "valuecf": {
        "value": "−0.02802",
        "source": "RROR"
      },
      "valuecg": {
        "value": "AUDJPY 21:45 volatility trail",
        "source": "RROR"
      },
      "valuech": {
        "value": "+0.00526",
        "source": "RROR"
      },
      "valueci": {
        "value": "−0.02157",
        "source": "RROR"
      },
      "valuecj": {
        "value": "−0.03506",
        "source": "RROR"
      },
      "valueck": {
        "value": "One budget-R is the total risk shared across the rules. The baseline buys USDJPY and AUDJPY, risking half the budget on each. I deduct 0.05R per closed trade before applying those weights. Dropping the breakout requirement earned an extra 7.31 budget-R, but drawdown rose from 8.94 to 34.74. The filter may help most by changing when I take risk.",
        "source": "RROR"
      },
      "valuecl": {
        "value": "The baseline puts half its risk in a 20-minute USDJPY range starting at 03:15 New York time and half in a 45-minute AUDJPY range starting at 21:45. Both buy only. Each uses the midpoint stop and range target. Unused risk stays idle. A 1R gain on one half contributes 0.5 budget-R before the extra debit.",
        "source": "RROR"
      },
      "valuecm": {
        "value": "I removed the need for breakout confirmation while keeping the clock. The control closed 679 trades against 671 and made 7.31 more budget-R. That undermines the simplest explanation for the profit. Buying the US and Australian dollars against the yen at those hours could already have captured much of the drift.",
        "source": "RROR"
      },
      "valuecn": {
        "value": "The paths differed. The control recorded 637 modeled rejections against 10. Its largest decline in cumulative realized returns, assigned to setup dates, grew from 8.94 to 34.74 budget-R. Waiting may change when capital is tied up. The comparison cannot isolate the cause of the smaller drawdown.",
        "source": "RROR"
      },
      "valueco": {
        "value": "The breakout beat 9,996 of 9,999 random direction rules. The entry hour was much harder to defend. More than half the alternative schedules had incomplete histories.",
        "source": "RROR"
      },
      "valuecp": {
        "value": "Both tests replayed orders on the historical quotes at an extra 0.05R per close. Against random directions the baseline gained an average 0.04452 budget-R per day. Its paired 28-day block interval was +0.02410 to +0.06543. Both baseline trades sell yen, so a long period of yen weakness could help both at once.",
        "source": "RROR"
      },
      "valuecq": {
        "value": "The timing placebo lost 5,206 of 9,999 paths to incomplete coverage. The baseline beat 4,784 of the 4,793 complete alternatives. Depending on the missing outcomes, its overall win fraction could be anywhere from 47.84% to 99.91%. On the first 109 shared dates the paired interval included zero. Prior selection prevents interpreting these ranks as formal p-values.",
        "source": "RROR"
      },
      "valuecr": {
        "value": "The baseline’s longest losing streak was seven trades. When I shuffled the same trades 10,000 times, the 95th percentile was 13. In a separate Monte Carlo test, doubling the cost per trade raised the share of simulated years ending in loss from 4.20% to 15.30%.",
        "source": "RROR"
      },
      "valuecs": {
        "value": "A permutation keeps every gain and loss but changes the order. The 95th percentile of closed-trade drawdown was 14.67 budget-R at the primary debit. Random ordering breaks real streaks, so I also kept neighboring days together.",
        "source": "RROR"
      },
      "valuect": {
        "value": "I resampled both pairs together in 28-day blocks. In 20,000 bootstrap draws the 95% interval for daily budget-R was +0.01330 to +0.07552 at the primary debit. Doubling costs widened the downside to −0.00436, with an upper bound of +0.05752.",
        "source": "RROR"
      },
      "valuecu": {
        "value": "A separate Monte Carlo exercise built 25,000 simulated 365-day paths per scenario. It sampled recorded daily profit and loss without rebuilding positions across block boundaries. Using only January to July 2026 raised the loss frequencies to 42.77% and 64.64%. That shorter window gave uneven weight to dates near the ends. None of these frequencies forecasts next year.",
        "source": "RROR"
      },
      "valuecv": {
        "value": "0.05R debit",
        "source": "RROR"
      },
      "valuecw": {
        "value": "0.10R debit",
        "source": "RROR"
      },
      "valuecx": {
        "value": "4.20%",
        "source": "RROR"
      },
      "valuecy": {
        "value": "15.30%",
        "source": "RROR"
      },
      "valuecz": {
        "value": "95th percentile of closed daily drawdown",
        "source": "RROR"
      },
      "valueda": {
        "value": "11.40R",
        "source": "RROR"
      },
      "valuedb": {
        "value": "14.37R",
        "source": "RROR"
      },
      "valuedc": {
        "value": "+33.15R",
        "source": "RROR"
      },
      "valuedd": {
        "value": "+16.62R",
        "source": "RROR"
      },
      "valuede": {
        "value": "The baseline (P0) splits risk equally across two rules. The challenger (P3) changes one target and adds an earlier USDJPY trade. Each of its three rules gets one third of the same risk budget. P3 led historically. P0 led in the later comparison.",
        "source": "RROR"
      },
      "valuedf": {
        "value": "Post-selection · September to November 2026",
        "source": "RROR"
      },
      "valuedg": {
        "value": "After seeing historical outcomes I compared the baseline (P0) with a second portfolio (P3). The new portfolio divides the same budget into thirds. It keeps AUDJPY, gives the original USDJPY signal a target of three average true ranges (ATR) and adds another USDJPY trade. ATR measures recent movement. The extra trade starts at 00:30, builds a 15-minute range and uses a 0.75 ATR stop with a 3 ATR target.",
        "source": "RROR"
      },
      "valuedh": {
        "value": "The new portfolio led historically by 8.82 budget-R using unrounded values. Its longest losing run was 22 trades against seven. The paired historical intervals included zero. Picking among 16 portfolios on overlapping history also gives a lucky combination more chances to surface.",
        "source": "RROR"
      },
      "valuedi": {
        "value": "I then kept both allocations unchanged from September 1 to November 29. The comparison includes 90 matched dates, 13 without opening quotes. One rule lacked a complete window on November 30. Its calendar marks still count for drawdown.",
        "source": "RROR"
      },
      "valuedj": {
        "value": "P0",
        "source": "RROR"
      },
      "valuedk": {
        "value": "P3",
        "source": "RROR"
      },
      "valuedl": {
        "value": "Jan 2024–Jul 2026 · closes",
        "source": "RROR"
      },
      "valuedm": {
        "value": "671",
        "source": "RROR"
      },
      "valuedn": {
        "value": "1043",
        "source": "RROR"
      },
      "valuedo": {
        "value": "Jan 2024–Jul 2026 · win rate (%)",
        "source": "RROR"
      },
      "valuedp": {
        "value": "46.05",
        "source": "RROR"
      },
      "valuedq": {
        "value": "31.35",
        "source": "RROR"
      },
      "valuedr": {
        "value": "Jan 2024–Jul 2026 · weighted PF",
        "source": "RROR"
      },
      "valueds": {
        "value": "1.226",
        "source": "RROR"
      },
      "valuedt": {
        "value": "1.206",
        "source": "RROR"
      },
      "valuedu": {
        "value": "Jan 2024–Jul 2026 · budget-R at 0.05R debit",
        "source": "RROR"
      },
      "valuedv": {
        "value": "+43.25",
        "source": "RROR"
      },
      "valuedw": {
        "value": "+52.06",
        "source": "RROR"
      },
      "valuedx": {
        "value": "Jan 2024–Jul 2026 · longest losing run",
        "source": "RROR"
      },
      "valuedy": {
        "value": "7",
        "source": "RROR"
      },
      "valuedz": {
        "value": "22",
        "source": "RROR"
      },
      "valueea": {
        "value": "Jan 2024–Jul 2026 · mean budget-R per close",
        "source": "RROR"
      },
      "valueeb": {
        "value": "+0.06445",
        "source": "RROR"
      },
      "valueec": {
        "value": "+0.04992",
        "source": "RROR"
      },
      "valueed": {
        "value": "Sep–Nov 2026 · closes",
        "source": "RROR"
      },
      "valueee": {
        "value": "67",
        "source": "RROR"
      },
      "valueef": {
        "value": "105",
        "source": "RROR"
      },
      "valueeg": {
        "value": "Sep–Nov 2026 · win rate (%)",
        "source": "RROR"
      },
      "valueeh": {
        "value": "52.24",
        "source": "RROR"
      },
      "valueei": {
        "value": "28.57",
        "source": "RROR"
      },
      "valueej": {
        "value": "Sep–Nov 2026 · weighted PF",
        "source": "RROR"
      },
      "valueek": {
        "value": "1.610",
        "source": "RROR"
      },
      "valueel": {
        "value": "1.075",
        "source": "RROR"
      },
      "valueem": {
        "value": "Sep–Nov 2026 · budget-R at 0.05R debit",
        "source": "RROR"
      },
      "valueen": {
        "value": "+10.25",
        "source": "RROR"
      },
      "valueeo": {
        "value": "+1.96",
        "source": "RROR"
      },
      "valueep": {
        "value": "Sep–Nov 2026 · longest losing run",
        "source": "RROR"
      },
      "valueeq": {
        "value": "5",
        "source": "RROR"
      },
      "valueer": {
        "value": "9",
        "source": "RROR"
      },
      "valuees": {
        "value": "Sep–Nov 2026 · mean budget-R per close",
        "source": "RROR"
      },
      "valueet": {
        "value": "+0.15295",
        "source": "RROR"
      },
      "valueeu": {
        "value": "+0.01871",
        "source": "RROR"
      },
      "valueev": {
        "value": "Historical · budget-R at 0.10R debit",
        "source": "RROR"
      },
      "valueew": {
        "value": "+26.47",
        "source": "RROR"
      },
      "valueex": {
        "value": "+34.68",
        "source": "RROR"
      },
      "valueey": {
        "value": "Later · budget-R at 0.10R debit",
        "source": "RROR"
      },
      "valueez": {
        "value": "+8.57",
        "source": "RROR"
      },
      "valuefa": {
        "value": "+0.21",
        "source": "RROR"
      },
      "valuefb": {
        "value": "9.77",
        "source": "RROR"
      },
      "valuefc": {
        "value": "9.58",
        "source": "RROR"
      },
      "valuefd": {
        "value": "4.87",
        "source": "RROR"
      },
      "valuefe": {
        "value": "4.33",
        "source": "RROR"
      },
      "valueff": {
        "value": "The three-way portfolio went from ahead by 8.82 to behind by 8.28 budget-R on unrounded returns. Compare portfolios within each window. The windows differ greatly in length.",
        "source": "RROR"
      },
      "valuefg": {
        "value": "Before weighting, the two versions of the 03:15 trade finished within half an R of each other. The additional 00:30 trade lost 15.09R. It also displaced some of the profitable positions because all three shared the same fixed budget. Deleting it now would create another strategy selected with hindsight.",
        "source": "RROR"
      },
      "valuefh": {
        "value": "I compared 16 portfolios after seeing earlier results. When I excluded days near the boundaries between training and test periods, the share of winners that fell below the median rose from 15% to 38%.",
        "source": "RROR"
      },
      "valuefi": {
        "value": "Probability of Backtest Overfitting (PBO) asks how often the training winner ranks poorly on the other half of the data. I divided setup dates into 12 blocks and tested all 924 overlapping half splits at the primary debit. Strict PBO counts a rank below the median. Ranking by mean gave 14.83%, rising to 37.99% with seven days stripped on either side of boundaries. Ranking by Sharpe gave 38.20% before stripping.",
        "source": "RROR"
      },
      "valuefj": {
        "value": "The Probabilistic Sharpe Ratio (PSR) scores evidence that average return per unit of volatility exceeds a benchmark, here zero. The Deflated Sharpe Ratio (DSR) raises the hurdle to account for trying multiple alternatives. I used 943 daily portfolio marks and assumed 16 trials. Neither primary DSR cleared the descriptive 95% reference. Earlier experiments make the full trial count unknown.",
        "source": "RROR"
      },
      "valuefk": {
        "value": "P0",
        "source": "RROR"
      },
      "valuefl": {
        "value": "P3",
        "source": "RROR"
      },
      "valuefm": {
        "value": "PSR against zero at 0.05R",
        "source": "RROR"
      },
      "valuefn": {
        "value": "99.56%",
        "source": "RROR"
      },
      "valuefo": {
        "value": "99.60%",
        "source": "RROR"
      },
      "valuefp": {
        "value": "DSR at 0.05R",
        "source": "RROR"
      },
      "valuefq": {
        "value": "93.08%",
        "source": "RROR"
      },
      "valuefr": {
        "value": "92.91%",
        "source": "RROR"
      },
      "valuefs": {
        "value": "DSR at 0.10R",
        "source": "RROR"
      },
      "valueft": {
        "value": "67.13%",
        "source": "RROR"
      },
      "valuefu": {
        "value": "70.98%",
        "source": "RROR"
      },
      "valuefv": {
        "value": "Neither portfolio has a convincing lead. The later period provided three complete 28-day blocks. The planned comparison needed four.",
        "source": "RROR"
      },
      "valuefw": {
        "value": "Three complete 28-day blocks were available. The planned interval required four. A sensitivity check with 14-day blocks placed the difference between the challenger and baseline at −0.245 to +0.136 budget-R per matched day. That range permits either ranking. A longer untouched comparison with the same weights and modeled costs is the next informative test.",
        "source": "RROR"
      },
      "rejections": {
        "value": "637 modeled rejections against 10",
        "source": "RROR"
      },
      "blockcheck": {
        "value": "A sensitivity check with 14-day blocks placed the difference between the challenger and baseline at −0.245 to +0.136 budget-R per matched day.",
        "source": "RROR"
      }
    },
    "verification": [
      "The first search and the stricter reconstruction differ in how they handle gaps in quotes. For the stop comparison, I paired each change with the original rule.",
      "The portfolio curves combine the original stop and volatility tests with later results for the same rules. I chose the portfolios after seeing historical returns. The placebo and resampling tests use that history too."
    ],
    "expanded": true,
    "market": "USDJPY and AUDJPY",
    "verdict": "No clear winner",
    "scope": "Retrospective portfolios",
    "primary": "I tested entry timing separately from portfolio choice. For the portfolio comparison I held the weights fixed and compared returns on the same dates.",
    "limits": "The follow-up was too short for the confidence interval I’d planned. Randomising directions, shuffling trades and resampling days can’t undo the advantage of choosing portfolios in hindsight."
  },
  "noise-band-momentum": {
    "name": "Noise Band Momentum",
    "topic": "Index momentum and sizing",
    "subtitle": "A move that looks unusual half an hour after the open might be ordinary by lunchtime. I let the threshold rise through the day and traded only when the Nasdaq crossed it.",
    "decision": "The rule made money on the dates I’d set aside. But across the full test, waiting just one second to enter cost about a third of the gain. I measure returns in R, the initial risk on a trade.",
    "caveat": "Some gaps in the quotes left me unable to tell how a trade ended. In the separate portfolio test, I restarted the account after each gap.",
    "sections": [
      {
        "heading": "Why the band widens",
        "paragraphs": [
          "{valuead}"
        ],
        "sources": [
          "NBM"
        ],
        "chapter": "The idea",
        "paper": true,
        "detail": [
          "{paper}",
          "Imagine independent half-hour moves of similar variance. After four steps the variance is four times as large, but the standard deviation only doubles. I use that square-root relationship as a starting point. Actual returns can be dependent, and average true range (ATR) is only a proxy for dispersion.",
          "{valueaf}"
        ],
        "label": "The paper’s rule and my square-root formula",
        "fold": false,
        "figure": "noise-band-momentum-entry.svg",
        "alt": "The same move matters more early in the day",
        "caption": "{valueag}"
      },
      {
        "heading": "From a half-hour close to a trade",
        "paragraphs": [
          "{valueah}"
        ],
        "sources": [
          "NBM"
        ],
        "detail": [
          "{valueai}",
          "{valueaj}"
        ],
        "label": "How to calculate ATR and a worked example",
        "fold": false,
        "table": {
          "heading": [
            "Decision",
            "Frozen rule"
          ],
          "rows": [
            [
              "Initial protection",
              "{valueak}"
            ],
            [
              "{valueal}",
              "Trail two ATR behind the best qualifying price"
            ],
            [
              "Stop updates",
              "{valueam}"
            ],
            [
              "Maximum hold",
              "{valuean}"
            ],
            [
              "Time exit",
              "{valueao}"
            ],
            [
              "Primary cost",
              "Recorded bid and ask plus one index point per round trip"
            ]
          ]
        }
      },
      {
        "heading": "What the Nasdaq rule earned",
        "paragraphs": [
          "{valueap}"
        ],
        "sources": [
          "NBM"
        ],
        "chapter": "Performance",
        "detail": [
          "The line carries the earlier gains and losses across the split. I added the returns before rounding. The monthly points can hide a drawdown and recovery within the same month."
        ],
        "label": "Period totals and chart assumptions",
        "fold": true,
        "table": {
          "heading": [
            "Result in R",
            "Discovery",
            "Originally reserved test",
            "Total"
          ],
          "rows": [
            [
              "{valueaq}",
              "{valuear}",
              "{valueas}",
              "{valueat}"
            ]
          ]
        },
        "figure": "nasdaq-history.svg",
        "alt": "Noise Band Momentum  /  Cumulative R",
        "caption": "{valueau}"
      },
      {
        "heading": "Why the first backtest barely traded",
        "paragraphs": [
          "{valueav}"
        ],
        "sources": [
          "NBM"
        ],
        "chapter": "{valueaw}",
        "detail": [
          "A bar could be present even when the earlier bars needed to calculate volatility were missing. I loaded the missing history before running the test again. Sometimes the platform also received a quote outside its configured trading hours. The corrected replay assumes trading was allowed throughout the research session.",
          "{valueay}",
          "The annual chart includes every trade with a known exit, even on a day I couldn’t reconstruct in full. That’s why the bars add up to more than the main result."
        ],
        "label": "Data repairs, missing quotes and exclusions",
        "fold": false,
        "figure": "noise-band-momentum-years.svg",
        "alt": "Two losing years in the original Nasdaq sample",
        "caption": "{valueaz}"
      },
      {
        "heading": "The win rate barely moved",
        "paragraphs": [
          "{valueba}"
        ],
        "sources": [
          "NBM"
        ],
        "chapter": "{valuebb}",
        "detail": [
          "The table shows why the average improved. Divide the sum of winning trades in R by the absolute sum of losing trades in R. That ratio, the profit factor, rose even though the share of trades that won barely changed.",
          "{valuebd}"
        ],
        "label": "Sample history, resolved trades and complete dates",
        "fold": true,
        "table": {
          "heading": [
            "{valuebe}",
            "Discovery",
            "Later"
          ],
          "rows": [
            [
              "Scheduled dates",
              "{valuebf}",
              "{valuebg}"
            ],
            [
              "Fully supported dates",
              "{valuebh}",
              "{valuebi}"
            ],
            [
              "Supported-date result",
              "{valuebj}",
              "{valuebk}"
            ],
            [
              "Mean per supported date",
              "{valuebl}",
              "{valuebm}"
            ],
            [
              "Resolved trades",
              "{valuebn}",
              "{valuebo}"
            ],
            [
              "Censored trades",
              "{valuebp}",
              "{valuebq}"
            ],
            [
              "Resolved-trade result",
              "{valuebr}",
              "{valuebs}"
            ],
            [
              "Profit factor per trade",
              "{valuebt}",
              "{valuebu}"
            ],
            [
              "Win rate",
              "{valuebv}",
              "{valuebw}"
            ]
          ]
        }
      },
      {
        "heading": "Why the same backtest has two totals",
        "paragraphs": [
          "{valuebx}"
        ],
        "sources": [
          "NBM"
        ],
        "detail": [
          "{valueby}",
          "I can sum returns across supported periods. I cannot tell how much an uninterrupted account would have lost during a gap. That is why a chart joining those periods into a continuous account balance would be misleading."
        ],
        "label": "Why incomplete days matter",
        "fold": false
      },
      {
        "heading": "Random directions and random entry times",
        "paragraphs": [
          "{valuebz}"
        ],
        "sources": [
          "NBM"
        ],
        "chapter": "After the split · Retrospective checks",
        "detail": [
          "{valueca}",
          "{valuecb}"
        ],
        "label": "Placebos, signal permutations and sign randomization",
        "fold": false
      },
      {
        "heading": "Changing the settings each year",
        "paragraphs": [
          "Each year I used the history available at the time to choose settings for the following year. Changing them beat leaving them alone twice in five tries. A one-second delay in placing orders made a much bigger difference."
        ],
        "sources": [
          "NBM"
        ],
        "detail": [
          "{valuecc}",
          "{valuecd}"
        ],
        "label": "Walk-forward design, parameters and cost assumptions",
        "fold": false,
        "figure": "noise-band-momentum-timing.svg",
        "alt": "Refitting and execution delay answer different questions",
        "caption": "The upper pair covers five walk-forward comparisons. The lower pair measures a one-second delay on the full matched replay. The two experiments use different support and costs."
      },
      {
        "heading": "How the scoring rule changed the winner",
        "paragraphs": [
          "{valuece}"
        ],
        "sources": [
          "NBM"
        ],
        "detail": [
          "{valuecf}",
          "{valuecg}",
          "{valuech}"
        ],
        "label": "PBO, DSR and a Monte Carlo test across nine settings",
        "fold": true,
        "table": {
          "heading": [
            "Added cost",
            "Annualized Sharpe",
            "DSR, nine settings",
            "Alternative DSR"
          ],
          "rows": [
            [
              "{valueci}",
              "{valuecj}",
              "{valueck}",
              "{valuecl}"
            ],
            [
              "{valuecm}",
              "{valuecn}",
              "{valueco}",
              "{valuecp}"
            ],
            [
              "{valuecq}",
              "{valuecr}",
              "{valuecs}",
              "{valuect}"
            ]
          ]
        }
      },
      {
        "heading": "Could a small account trade both indices?",
        "paragraphs": [
          "So far I’ve counted Nasdaq returns in units of risk. For the next test I had to work in dollars and respect minimum order sizes. The dates overlap the earlier test, and each break in the data starts a new account simulation.",
          "{valuecu}"
        ],
        "sources": [
          "NBM"
        ],
        "chapter": "Portfolio follow-up · Overlapping history",
        "detail": [
          "{valuecv}",
          "{valuecw}",
          "{valuecx}",
          "{valuecy}"
        ],
        "label": "Account resets, quote sources and full portfolio results",
        "fold": true,
        "table": {
          "heading": [
            "Comparison",
            "Vantage",
            "Exness quotes"
          ],
          "rows": [
            [
              "Period",
              "{valuecz}",
              "{valueda}"
            ],
            [
              "Supported / scheduled",
              "{valuedb}",
              "{valuedc}"
            ],
            [
              "Reset segments",
              "{valuedd}",
              "{valuede}"
            ],
            [
              "Reported maximum segment drawdown (marked)",
              "{valuedf}",
              "{valuedg}"
            ],
            [
              "Closes",
              "{valuedh}",
              "{valuedi}"
            ],
            [
              "Win rate (%)",
              "{valuedj}",
              "{valuedk}"
            ],
            [
              "Cash profit factor",
              "{valuedl}",
              "{valuedm}"
            ],
            [
              "Observed quotes · USD",
              "{valuedn}",
              "{valuedo}"
            ],
            [
              "Observed quotes · Sharpe",
              "{valuedp}",
              "{valuedq}"
            ],
            [
              "{valuedr}",
              "{valueds}",
              "{valuedt}"
            ],
            [
              "{valuedu}",
              "{valuedv}",
              "{valuedw}"
            ],
            [
              "{valuedx}",
              "{valuedy}",
              "{valuedz}"
            ],
            [
              "{valueea}",
              "{valueeb}",
              "{valueec}"
            ],
            [
              "{valueed}",
              "{valueee}",
              "{valueef}"
            ]
          ]
        },
        "primary_results": true,
        "figure": "noise-band-momentum.svg",
        "alt": "Modeled USD across reset segments",
        "caption": "{valueeg}"
      },
      {
        "heading": "The second after the signal",
        "paragraphs": [
          "I’d test the cost of waiting a second before placing an order. That delay mattered more in these tests than changing the settings each year."
        ],
        "sources": [
          "NBM"
        ],
        "chapter": "Verdict",
        "detail": [
          "The portfolio lost its entire simulated gain when I combined higher costs with missing a few large wins. For the next test I’d compare the price at each signal with the quote I could trade one second later, and keep the rejected orders in the record.",
          "{valueeh}"
        ],
        "label": "Return conventions and limits of the replay",
        "fold": false
      }
    ],
    "title": "When is a Nasdaq move big enough to follow?",
    "cover": "noise-band-momentum.svg",
    "cover_alt": "Modeled USD across reset segments",
    "technical": "studies/noise-band-momentum.md",
    "data": "data/noise-band-momentum-public.json",
    "facts": {
      "valueaa": {
        "value": "Zarattini, Aziz and Barbon (2024), Beat the Market: An Effective Intraday Momentum Strategy for S&P500 ETF (SPY), SSRN 4824172.",
        "source": "NBM"
      },
      "valueab": {
        "value": "Nasdaq technical record, revision 3. Corrected replay V003 and robustness study RB001 cover support, annual returns, controls, delays and walk-forward selection.",
        "source": "NBM"
      },
      "valueac": {
        "value": "D003 synchronized portfolio replays. Retained account ledgers supply cash outcomes. Segment reports supply marked drawdown. The nine-setting review supplies selection diagnostics. The supported-date ledger supplies the Nasdaq curve.",
        "source": "NBM"
      },
      "valuead": {
        "value": "Zarattini, Aziz and Barbon asked how far the S&P 500 ETF normally moves by each time of day. I adapted that idea for the Nasdaq-100. My threshold doubles when four times as much time has passed.",
        "source": "NBM"
      },
      "valueae": {
        "value": "Zarattini, Aziz and Barbon’s study of the S&P 500 ETF asked how far price usually travels by a given time of day. Their band uses absolute moves at the same clock time over the preceding 14 sessions and accounts for the overnight gap. I borrowed the question and tested a different volatility measure on a Nasdaq-100 contract for difference.",
        "source": "NBM"
      },
      "valueaf": {
        "value": "At checkpoint K, subtract the pre-open bid close from the latest completed bid close and divide by ATR. Buy above +1.4 × √K and sell below −1.4 × √K. Round the boundary to the nearest 0.05 ATR before comparing. A close exactly on the line does nothing.",
        "source": "NBM"
      },
      "valueag": {
        "value": "Illustration with a fixed reference and volatility. At checkpoint four the upper boundary is 2.80 ATR. The blue close at 3.10 qualifies. Later points illustrate the signal only.",
        "source": "NBM"
      },
      "valueah": {
        "value": "At each half-hour close, compare the move since before the open with recent volatility, measured by average true range (ATR). Buy above the band or sell below it. At the fourth check, the move must exceed 2.8 ATR.",
        "source": "NBM"
      },
      "valueai": {
        "value": "The regular New York cash session provides eleven decision points. At each one I count back K bars from the completed bar to obtain the reference. I use bars that actually exist, including overnight history when estimating volatility. True range is the largest of the high minus low and the absolute distances from each extreme to the previous close. ATR is the simple average of the last 14 completed true ranges.",
        "source": "NBM"
      },
      "valueaj": {
        "value": "For example, with a reference of 15,000 and ATR of 20 points, the fourth boundary sits 56 points away. A close of 15,062 qualifies. The buy pays the ask, so its initial 40-point risk is measured from the entry price. A short enters at the bid. I use the opposite side to exit.",
        "source": "NBM"
      },
      "valueak": {
        "value": "Two ATR, the raw distance defining 1R",
        "source": "NBM"
      },
      "valueal": {
        "value": "Once ahead by 1R",
        "source": "NBM"
      },
      "valueam": {
        "value": "At least 300 seconds apart",
        "source": "NBM"
      },
      "valuean": {
        "value": "20 actual half-hour bars",
        "source": "NBM"
      },
      "valueao": {
        "value": "90 seconds before the cash close, adjusted for short sessions",
        "source": "NBM"
      },
      "valueap": {
        "value": "The Nasdaq rule earned 67.78R in discovery. It added 31.69R from January 1, 2025 through July 2026, taking the total to 99.46R before rounding the separate periods.",
        "source": "NBM"
      },
      "valueaq": {
        "value": "Nasdaq-100, spread plus one point",
        "source": "NBM"
      },
      "valuear": {
        "value": "+67.78",
        "source": "NBM"
      },
      "valueas": {
        "value": "+31.69",
        "source": "NBM"
      },
      "valueat": {
        "value": "+99.46",
        "source": "NBM"
      },
      "valueau": {
        "value": "January 2020 to July 2026. The curve sums returns on 1,598 fully supported dates. It excludes unknown outcomes and keeps valid no-trade days at zero. This is the original signal test, separate from the two-index account replay.",
        "source": "NBM"
      },
      "valueav": {
        "value": "My first implementation had enough price history to calculate volatility at just four of 2,756 checkpoints in 2022. I corrected the history before evaluating the signal. Two discovery years still lost money.",
        "source": "NBM"
      },
      "valueaw": {
        "value": "In sample · 2020 to 2024",
        "source": "NBM"
      },
      "valueax": {
        "value": "In 2022 the initial reconstruction had a valid volatility estimate at only four of 2,756 checkpoints. The current bar could be present while the indicator lacked the preceding bars. I corrected the history used to warm the indicator. I also found instances where the platform received a quote but its configured session rejected trading. The corrected replay assumes permission during the research session.",
        "source": "NBM"
      },
      "valueay": {
        "value": "I read 79 monthly Exness USTEC2 archives containing about 198 million observations. I require an executable quote within five seconds at the cutoff. A gap over 60 seconds while exposed leaves the path unresolved. Of 1,653 scheduled dates across both periods, 18 predate the feed, 11 have no cash quotes and 26 are censored. A supported day with no trade adds zero. An unknown outcome stays unknown.",
        "source": "NBM"
      },
      "valueaz": {
        "value": "The feed begins on January 29, 2020. The year 2025 starts the later sample. Only the first seven months of 2026 are included.",
        "source": "NBM"
      },
      "valueba": {
        "value": "Average profit per usable day rose from 0.0559R to 0.0821R. The win rate hardly changed. The size of the wins relative to the losses made the difference.",
        "source": "NBM"
      },
      "valuebb": {
        "value": "Originally reserved test · January 2025 to July 2026",
        "source": "NBM"
      },
      "valuebc": {
        "value": "Yes, within this historical model. The mean rose from 0.0559R to 0.0821R per supported date. The win rate barely moved. The ratio of gross winning R to gross losing R improved, so the payoff distribution mattered more than the proportion of winners.",
        "source": "NBM"
      },
      "valuebd": {
        "value": "I originally reserved the later history. It was opened on November 16, 2026. I have since used it for diagnostics. A higher mean in the second column alone cannot establish that the underlying effect grew.",
        "source": "NBM"
      },
      "valuebe": {
        "value": "Nasdaq-100",
        "source": "NBM"
      },
      "valuebf": {
        "value": "1,258",
        "source": "NBM"
      },
      "valuebg": {
        "value": "395",
        "source": "NBM"
      },
      "valuebh": {
        "value": "1,212",
        "source": "NBM"
      },
      "valuebi": {
        "value": "386",
        "source": "NBM"
      },
      "valuebj": {
        "value": "+67.78R",
        "source": "NBM"
      },
      "valuebk": {
        "value": "+31.69R",
        "source": "NBM"
      },
      "valuebl": {
        "value": "+0.0559R",
        "source": "NBM"
      },
      "valuebm": {
        "value": "+0.0821R",
        "source": "NBM"
      },
      "valuebn": {
        "value": "857",
        "source": "NBM"
      },
      "valuebo": {
        "value": "282",
        "source": "NBM"
      },
      "valuebp": {
        "value": "25",
        "source": "NBM"
      },
      "valuebq": {
        "value": "1",
        "source": "NBM"
      },
      "valuebr": {
        "value": "+76.43R",
        "source": "NBM"
      },
      "valuebs": {
        "value": "+31.69R",
        "source": "NBM"
      },
      "valuebt": {
        "value": "1.203",
        "source": "NBM"
      },
      "valuebu": {
        "value": "1.299",
        "source": "NBM"
      },
      "valuebv": {
        "value": "51.11%",
        "source": "NBM"
      },
      "valuebw": {
        "value": "51.42%",
        "source": "NBM"
      },
      "valuebx": {
        "value": "Adding every known exit gives +108.11R. Restricting the calculation to days I can fully reconstruct gives +99.46R. I use the second figure to compare signals.",
        "source": "NBM"
      },
      "valueby": {
        "value": "Across all 1,139 completed trades the total was +108.11R. Known exits on days with an unresolved path contributed +8.65R. Leaving those days out gives +99.46R for the primary comparison, computed before rounding. The five best months contributed +49.98R. The other months together earned +49.48R.",
        "source": "NBM"
      },
      "valuebz": {
        "value": "The rule beat all 1,000 random direction controls and 999 of 1,000 random entry schedules. Moving the checkpoints gave no clear winner. Following the move looks more convincing than trading at these exact minutes.",
        "source": "NBM"
      },
      "valueca": {
        "value": "Each placebo used dates available to both rules. Reversing direction also hurt. The permutation test shuffled the order of signals. Only 74.16% of dates were usable across every shuffle, below the required 90%. The test was inconclusive.",
        "source": "NBM"
      },
      "valuecb": {
        "value": "I also flipped the signs of entire blocks of returns 40,000 times per block length. Under the assumption that either sign was equally likely, the one-sided tail fractions were 0.315% for five-date blocks and 0.275% for twenty. These checks use history already examined during development.",
        "source": "NBM"
      },
      "valuecc": {
        "value": "I tried nine combinations of band width and ATR length on an expanding training window. Each time I took the training winner into the following held year and scored it against the original rule on common dates. All five rounds chose a multiplier of 1.6 and a 12-bar ATR. The refitted version won only two of five rounds at the two-point cost.",
        "source": "NBM"
      },
      "valuecd": {
        "value": "Execution timing mattered more. In a separate one-point comparison on matching dates, waiting one second to enter reduced the result by 32.72R. A delayed order can pay a worse price precisely when a fast move triggers the signal.",
        "source": "NBM"
      },
      "valuece": {
        "value": "Using the original scoring rule, the best settings in one half of the data fell below the median in the other half about 70% of the time (PBO). Ranking by Sharpe cut that figure to 20%.",
        "source": "NBM"
      },
      "valuecf": {
        "value": "For the Probability of Backtest Overfitting (PBO) check I compared nine band and ATR combinations on 1,591 shared dates. Each of 924 splits used six of twelve blocks for selection and the other six for evaluation. With two extra points of cost, the original return score penalized lost dates. Its winner fell below the median in 644 splits (69.70%). Sharpe ranking gave 188 (20.35%). The splits overlap.",
        "source": "NBM"
      },
      "valuecg": {
        "value": "The Deflated Sharpe Ratio (DSR) compares the frozen signal with a hurdle for trying nine settings. Using the observed spread of Sharpe ratios gave 96.08% at two points. Assuming independent daily observations to estimate uncertainty gave 73.03%. The settings were highly correlated, and the original search may have been larger.",
        "source": "NBM"
      },
      "valuech": {
        "value": "For the Monte Carlo check I removed each setting’s mean return and sampled the same blocks across all nine. In 20,000 draws per block length, how often did the best simulated Sharpe reach the actual frozen rule’s Sharpe? Across 5, 20 and 60 sessions the frequencies ranged from 2.01% to 3.26% at two points and from 6.38% to 8.30% at three. These are results under a specified zero-mean model.",
        "source": "NBM"
      },
      "valueci": {
        "value": "1 point",
        "source": "NBM"
      },
      "valuecj": {
        "value": "1.002",
        "source": "NBM"
      },
      "valueck": {
        "value": "98.75%",
        "source": "NBM"
      },
      "valuecl": {
        "value": "84.98%",
        "source": "NBM"
      },
      "valuecm": {
        "value": "2 points",
        "source": "NBM"
      },
      "valuecn": {
        "value": "0.842",
        "source": "NBM"
      },
      "valueco": {
        "value": "96.08%",
        "source": "NBM"
      },
      "valuecp": {
        "value": "73.03%",
        "source": "NBM"
      },
      "valuecq": {
        "value": "3 points",
        "source": "NBM"
      },
      "valuecr": {
        "value": "0.682",
        "source": "NBM"
      },
      "valuecs": {
        "value": "90.05%",
        "source": "NBM"
      },
      "valuect": {
        "value": "57.82%",
        "source": "NBM"
      },
      "valuecu": {
        "value": "I then split risk equally between the S&P 500 and Nasdaq-100. After a 0.10R charge per close, missing the five best wins turned both quote histories negative. Each stretch restarted at $10,000. The Nasdaq curve above uses a single index.",
        "source": "NBM"
      },
      "valuecv": {
        "value": "I paired the S&P 500 and Nasdaq-100 with half the nominal risk assigned to each. This later experiment, D003, asks whether a portfolio can implement the signal with minimum lot sizes. It reuses earlier dates. Each supported stretch starts flat with USD 10,000 and targets 0.20% combined nominal risk. Rounding can leave the legs with different actual cash risk.",
        "source": "NBM"
      },
      "valuecw": {
        "value": "Vantage runs from March 28, 2022 to December 4, 2026. The Exness attempt runs from January 2, 2020 to October 23, 2026, with first support on January 30. The second replay projects Vantage monetary terms onto Exness quotes. The histories differ in length, and unusually frequent zero spreads on the S&P feed make the base costs uncertain.",
        "source": "NBM"
      },
      "valuecx": {
        "value": "S&P alone made the most modeled dollars among five allocations at observed prices. Equal weights produced a higher daily Sharpe than S&P alone on both feeds. On Vantage, the interval comparing a 70% S&P tilt with equal weights still included zero at the smaller stress.",
        "source": "NBM"
      },
      "valuecy": {
        "value": "In the separate five-allocation test at +0.05R, strict Sharpe PBO was 43.40% on Vantage and 35.71% on Exness quotes. The equal split’s five-trial DSR was 89.80% and 93.32%, respectively. The feeds share market history.",
        "source": "NBM"
      },
      "valuecz": {
        "value": "Mar 2022–Dec 2026",
        "source": "NBM"
      },
      "valueda": {
        "value": "Jan 2020–Oct 2026",
        "source": "NBM"
      },
      "valuedb": {
        "value": "1,142 / 1,178",
        "source": "NBM"
      },
      "valuedc": {
        "value": "1,598 / 1,712",
        "source": "NBM"
      },
      "valuedd": {
        "value": "34",
        "source": "NBM"
      },
      "valuede": {
        "value": "79",
        "source": "NBM"
      },
      "valuedf": {
        "value": "1.18%",
        "source": "NBM"
      },
      "valuedg": {
        "value": "1.51%",
        "source": "NBM"
      },
      "valuedh": {
        "value": "1,193",
        "source": "NBM"
      },
      "valuedi": {
        "value": "1,649",
        "source": "NBM"
      },
      "valuedj": {
        "value": "50.38",
        "source": "NBM"
      },
      "valuedk": {
        "value": "51.79",
        "source": "NBM"
      },
      "valuedl": {
        "value": "1.272",
        "source": "NBM"
      },
      "valuedm": {
        "value": "1.277",
        "source": "NBM"
      },
      "valuedn": {
        "value": "+1,156.41",
        "source": "NBM"
      },
      "valuedo": {
        "value": "+1,610.75",
        "source": "NBM"
      },
      "valuedp": {
        "value": "1.236",
        "source": "NBM"
      },
      "valuedq": {
        "value": "1.267",
        "source": "NBM"
      },
      "valuedr": {
        "value": "+0.05R · USD",
        "source": "NBM"
      },
      "valueds": {
        "value": "+653.13",
        "source": "NBM"
      },
      "valuedt": {
        "value": "+919.17",
        "source": "NBM"
      },
      "valuedu": {
        "value": "+0.05R · Sharpe",
        "source": "NBM"
      },
      "valuedv": {
        "value": "0.701",
        "source": "NBM"
      },
      "valuedw": {
        "value": "0.726",
        "source": "NBM"
      },
      "valuedx": {
        "value": "+0.10R · USD",
        "source": "NBM"
      },
      "valuedy": {
        "value": "+149.86",
        "source": "NBM"
      },
      "valuedz": {
        "value": "+227.59",
        "source": "NBM"
      },
      "valueea": {
        "value": "+0.10R · Sharpe",
        "source": "NBM"
      },
      "valueeb": {
        "value": "0.161",
        "source": "NBM"
      },
      "valueec": {
        "value": "0.181",
        "source": "NBM"
      },
      "valueed": {
        "value": "+0.10R · USD excluding top five stressed wins",
        "source": "NBM"
      },
      "valueee": {
        "value": "-81.49",
        "source": "NBM"
      },
      "valueef": {
        "value": "-25.28",
        "source": "NBM"
      },
      "valueeg": {
        "value": "Each extra debit is a fraction of initial dollar risk per close. Holding orders fixed, the 0.10R charge plus removal of the five largest remaining wins leaves both totals negative.",
        "source": "NBM"
      },
      "valueeh": {
        "value": "The standalone replay and walk-forward reports use normalized returns. The paired account ledgers use cash gains divided by absolute cash losses for profit factor. Daily Sharpe uses the mean divided by the sample standard deviation times √252. No additional commission is booked in the base case. Cash totals sum reset segments. Drawdown is the largest reported within-segment marked loss. The separate platform simulation uses different capital and risk settings.",
        "source": "NBM"
      },
      "paper": {
        "value": "Their band uses absolute moves at the same clock time over the preceding 14 sessions and accounts for the overnight gap. I borrowed the question and tested a different volatility measure on a Nasdaq-100 contract for difference.",
        "source": "NBM"
      }
    },
    "verification": [
      "{valueaa}",
      "{valueab}",
      "{valueac}"
    ],
    "expanded": true,
    "market": "Nasdaq and S&P indices",
    "verdict": "Sensitive to execution",
    "scope": "Originally reserved test",
    "primary": "I kept the Nasdaq rule fixed and counted only days I could reconstruct in full, including days when it stayed out of the market.",
    "limits": "I later reused those dates to test random alternatives and to see whether changing the settings each year helped. The two-index test asks a different question about what a small account could actually trade."
  },
  "usdjpy-london-orb": {
    "name": "London Breakout",
    "topic": "FX session timing",
    "subtitle": "I gave USDJPY an hour to break its morning range. After entry, I let the trade run until it hit the stop or reached the evening exit. There was no profit target.",
    "decision": "{valueaa}",
    "caveat": "{zerospread} I’d also used some of the later dates in related yen research.",
    "sections": [
      {
        "heading": "The entry window",
        "paragraphs": [
          "{valueac}",
          "{valuead}"
        ],
        "sources": [
          "LORB"
        ],
        "chapter": "The trade",
        "figure": "usdjpy-london-orb-entry.svg",
        "alt": "The morning range sets the risk on both sides",
        "caption": "Illustrative long trade. The trigger uses the first qualifying quote, without waiting for the candle to close. If neither edge breaks in the entry hour, the day finishes flat."
      },
      {
        "heading": "How much did trading costs take out?",
        "paragraphs": [
          "{valueae}"
        ],
        "sources": [
          "LORB"
        ],
        "chapter": "Performance",
        "detail": [
          "The line carries the earlier gains and losses across the split. I added the returns before rounding. The monthly points can hide a drawdown and recovery within the same month."
        ],
        "label": "Period totals and chart assumptions",
        "fold": true,
        "table": {
          "heading": [
            "Result in R",
            "Discovery",
            "Later test with prior exposure",
            "Total"
          ],
          "rows": [
            [
              "Recorded spread and commission",
              "{valueaf}",
              "{valueag}",
              "{valueah}"
            ],
            [
              "Fixed spread, commission and slippage",
              "{valueai}",
              "{valueaj}",
              "{valueak}"
            ]
          ]
        },
        "figure": "london-history.svg",
        "alt": "London Breakout  /  Cumulative R",
        "caption": "{valueal}"
      },
      {
        "heading": "Why I count days without a trade",
        "paragraphs": [
          "{valueam}"
        ],
        "sources": [
          "LORB"
        ],
        "chapter": "{valuean}",
        "detail": [
          "I start each London day with no open position. I include a date only if the Exness Raw Spread quotes let me reconstruct the range and apply the entry and exit rules. This leaves a gap in the evidence about positions an actual account might have held through an outage.",
          "{valueao}",
          "{valueap}"
        ],
        "label": "Coverage, commissions and the denominator",
        "fold": false
      },
      {
        "heading": "Most of the later profit came in the first year",
        "paragraphs": [
          "{valueaq}"
        ],
        "sources": [
          "LORB"
        ],
        "chapter": "{valuear}",
        "detail": [
          "{valueas}",
          "{valueat}"
        ],
        "label": "Dates, exposure and annual breakdown",
        "fold": false
      },
      {
        "heading": "What if the quoted spread was too optimistic?",
        "paragraphs": [
          "{valueau}"
        ],
        "sources": [
          "LORB"
        ],
        "detail": [
          "{valueav}",
          "{valueaw}"
        ],
        "label": "{valueax}",
        "fold": false,
        "table": {
          "heading": [
            "Cost model",
            "Discovery",
            "Later"
          ],
          "rows": [
            [
              "Recorded spread and commission",
              "{valueay}",
              "{valueaz}"
            ],
            [
              "Fixed spread and commission",
              "{valueba}",
              "{valuebb}"
            ],
            [
              "Fixed spread, commission and extra slippage",
              "{valuebc}",
              "{valuebd}"
            ]
          ]
        }
      },
      {
        "heading": "Missing the biggest wins",
        "paragraphs": [
          "{valuebe}",
          "I only know which trades were the biggest winners because I’ve already seen the results. Removing them tells me what missing a few moves could cost. Putting a cap on every win would change the exit rule and need a separate test."
        ],
        "sources": [
          "LORB"
        ],
        "figure": "usdjpy-london-orb-tail.svg",
        "alt": "The later result depends on a small number of trades",
        "caption": "{valuebf}"
      },
      {
        "heading": "What if I’d picked different hours?",
        "paragraphs": [
          "{valuebg}"
        ],
        "sources": [
          "LORB"
        ],
        "chapter": "After the split · Schedule sensitivity",
        "detail": [
          "{valuebh}",
          "{valuebi}",
          "{valuebj}"
        ],
        "label": "Probability of Backtest Overfitting (PBO) and split results",
        "fold": true,
        "table": {
          "heading": [
            "Training winner on complementary dates",
            "Recorded + commission",
            "Combined stress"
          ],
          "rows": [
            [
              "Median rank or worse",
              "{valuebk}",
              "{valuebl}"
            ],
            [
              "Negative mean R",
              "{valuebm}",
              "{valuebn}"
            ],
            [
              "Mean R per day in training",
              "{valuebo}",
              "{valuebp}"
            ],
            [
              "Mean R per day on remaining dates",
              "{valuebq}",
              "{valuebr}"
            ]
          ]
        }
      },
      {
        "heading": "How much confidence to put in the Sharpe ratio",
        "paragraphs": [
          "{valuebs}"
        ],
        "sources": [
          "LORB"
        ],
        "detail": [
          "The Probabilistic Sharpe Ratio (PSR) measures evidence that average return per unit of volatility exceeds zero. It accounts for skewness and unusually large moves. A few extreme wins can still make these estimates unstable.",
          "{valuebt}"
        ],
        "label": "PSR versus DSR and why the dates differ",
        "fold": true,
        "table": {
          "heading": [
            "Test and sample",
            "Recorded + commission",
            "Combined stress"
          ],
          "rows": [
            [
              "{valuebu}",
              "{valuebv}",
              "{valuebw}"
            ],
            [
              "{valuebx}",
              "{valueby}",
              "{valuebz}"
            ],
            [
              "{valueca}",
              "{valuecb}",
              "{valuecc}"
            ]
          ]
        }
      },
      {
        "heading": "Both samples at the original hours",
        "paragraphs": [
          "{valuecd}"
        ],
        "sources": [
          "LORB"
        ],
        "detail": [
          "The schedule comparison used only dates shared by all the rules. The schedules overlap and I don’t know the full number of earlier trials, so there’s little reason to switch to the top-ranked hour now.",
          "The table returns to the full eligible samples. Profit factor (PF) divides gains by absolute losses in net R. Drawdown (DD) measures declines in cumulative closed daily returns. Open-position losses can be larger."
        ],
        "label": "Full comparison and metric definitions",
        "fold": true,
        "table": {
          "heading": [
            "Comparison",
            "Discovery",
            "Later test"
          ],
          "rows": [
            [
              "Admitted / weekdays",
              "{valuecf}",
              "{valuecg}"
            ],
            [
              "Closes",
              "{valuech}",
              "{valueci}"
            ],
            [
              "Win rate (%)",
              "{valuecj}",
              "{valueck}"
            ],
            [
              "PF",
              "{valuecl}",
              "{valuecm}"
            ],
            [
              "Net R",
              "{valuecn}",
              "{valueco}"
            ],
            [
              "R per admitted day",
              "{valuecp}",
              "{valuecq}"
            ],
            [
              "Closed DD (R)",
              "{valuecr}",
              "{valuecs}"
            ],
            [
              "Net R excluding ten largest wins",
              "{valuect}",
              "{valuecu}"
            ],
            [
              "Combined stress · net R",
              "{valuecv}",
              "{valuecw}"
            ],
            [
              "Combined stress · PF",
              "{valuecx}",
              "{valuecy}"
            ],
            [
              "Combined stress · closed DD (R)",
              "{valuecz}",
              "{valueda}"
            ]
          ]
        },
        "primary_results": true,
        "figure": "usdjpy-london-orb.svg",
        "alt": "Modeled net R by historical sample",
        "caption": "The historical comparison and the winner-removal test answer different questions. The last pair uses base costs and excludes the top ten winners in each period."
      },
      {
        "heading": "What I’d record next",
        "paragraphs": [
          "On fresh dates I’d keep the clock fixed and record every rejected order, missed breakout and actual fill. With so much profit coming from a few trades, which ones get through matters."
        ],
        "sources": [
          "LORB"
        ],
        "chapter": "Verdict",
        "detail": [
          "The strategy finished ahead under both cost assumptions, but the middle year was weak and the interval for the average under higher costs included zero. I don’t yet have a completed test on new dates.",
          "I used daily trade records to rebuild the monthly curve, starting each day with no position. The intervals and the rankings for nearby schedules come from separate reports. I still can’t verify financing, account access or actual fills."
        ],
        "label": "What the historical records can establish",
        "fold": false
      }
    ],
    "title": "What if I missed the biggest London breakouts?",
    "cover": "usdjpy-london-orb.svg",
    "cover_alt": "Modeled net R by historical sample",
    "technical": "studies/usdjpy-london-orb.md",
    "data": "data/usdjpy-london-orb-public.json",
    "facts": {
      "valueaa": {
        "value": "Ten trades accounted for nearly all of the later profit. Without them, +59.74R fell to +0.91R.",
        "source": "LORB"
      },
      "valueab": {
        "value": "C001 discovery and C002 chronological evaluation. Monthly totals and winner-removal scenarios were recalculated from the later cost ledger.",
        "source": "LORB"
      },
      "valueac": {
        "value": "From 06:00 up to 09:00 London time, record the highest and lowest bid. From 09:00 up to 10:00 enter once on the first bid strictly outside that range. A touch does not trigger an entry. A break above buys at the ask. A break below sells at the bid. Historical London daylight saving determines both windows.",
        "source": "LORB"
      },
      "valuead": {
        "value": "The opposite edge is the stop. I accept the available exit price if the market jumps past it. If the trade survives, close on the first supported quote from 18:00. One R is the distance from the executable entry to the original stop. A small opening range can make an ordinary afternoon move worth several R.",
        "source": "LORB"
      },
      "valueae": {
        "value": "From January 1, 2024, the rule added 59.74R at recorded prices and 32.42R under higher costs. The two lines show how the cost gap widened over time.",
        "source": "LORB"
      },
      "valueaf": {
        "value": "+92.24",
        "source": "LORB"
      },
      "valueag": {
        "value": "+59.74",
        "source": "LORB"
      },
      "valueah": {
        "value": "+151.98",
        "source": "LORB"
      },
      "valueai": {
        "value": "+41.87",
        "source": "LORB"
      },
      "valueaj": {
        "value": "+32.42",
        "source": "LORB"
      },
      "valueak": {
        "value": "+74.29",
        "source": "LORB"
      },
      "valueal": {
        "value": "January 2020 to November 2026. Each eligible London day starts flat. Both lines include commission. The stress test uses a fixed 1.2-pip spread and one extra pip of round-trip slippage. The curve excludes open losses.",
        "source": "LORB"
      },
      "valueam": {
        "value": "I could evaluate 963 weekdays. On 386 the price stayed inside the range during the entry hour. Counting those days at zero, the rule made +0.09579R per day.",
        "source": "LORB"
      },
      "valuean": {
        "value": "In sample · January 2020 to December 2023",
        "source": "LORB"
      },
      "valueao": {
        "value": "From January 29, 2020 through December 29, 2023 I admitted 963 of 1,023 weekdays. On 386 of those days the market never broke the range in time. Those zeros belong in the average. The remaining 577 trades earned +92.24R after observed spreads and a modeled commission of USD 3.50 per 100,000 units per side.",
        "source": "LORB"
      },
      "valueap": {
        "value": "Dividing by trades gives about +0.160R per trade. Dividing by every admitted day gives +0.09579R. The second figure is the more useful one when comparing two schedules that trade at different frequencies.",
        "source": "LORB"
      },
      "valueaq": {
        "value": "The later test earned +59.74R. Nearly three quarters came in 2024. In 2025 the same rule earned just +1.55R and lost 5.91R under higher costs. Related USDJPY studies had already used some of this history.",
        "source": "LORB"
      },
      "valuear": {
        "value": "Later test with prior exposure · January 2024 to November 2026",
        "source": "LORB"
      },
      "valueas": {
        "value": "I froze the rule before evaluating January 1, 2024 through November 30, 2026. The first usable date was January 2. Of 761 weekdays, 749 qualified and 313 had no breakout. The win rate barely changed, but mean return fell to +0.07976R per admitted date. Other USDJPY work had already used related history. This is a chronological check with prior exposure.",
        "source": "LORB"
      },
      "valueat": {
        "value": "The path matters. In 2024 the rule made +44.09R. In 2025 it added only +1.55R at recorded prices and lost 5.91R under higher costs. The first eleven months of 2026 contributed +14.10R in the base case and +2.72R under stress.",
        "source": "LORB"
      },
      "valueau": {
        "value": "The recorded spread was zero at 432 of 436 entries. Charging a fixed spread and extra slippage still left a profit, but the range of plausible average returns included zero.",
        "source": "LORB"
      },
      "valueav": {
        "value": "In the later sample, 432 of 436 entry quotes showed zero spread. Observed prices enter the base model directly and assume zero latency. What if a trader consistently paid more? I replaced the recorded spread with a fixed 1.2 pips, kept commission, then added another pip of round-trip slippage.",
        "source": "LORB"
      },
      "valueaw": {
        "value": "Using 20,000 block draws, I varied the sign of centered daily returns together within 28-calendar-day blocks. This preserves some dependence between nearby dates. The conditional 95% intervals for base mean R per admitted day were [0.02807, 0.16418] in discovery and [0.00703, 0.15268] later. The reported later interval under combined stress includes zero. A positive stressed total alone cannot settle the question.",
        "source": "LORB"
      },
      "valueax": {
        "value": "20,000 block draws and uncertainty around the mean",
        "source": "LORB"
      },
      "valueay": {
        "value": "+92.24R",
        "source": "LORB"
      },
      "valueaz": {
        "value": "+59.74R",
        "source": "LORB"
      },
      "valueba": {
        "value": "+66.13R",
        "source": "LORB"
      },
      "valuebb": {
        "value": "+45.40R",
        "source": "LORB"
      },
      "valuebc": {
        "value": "+41.87R",
        "source": "LORB"
      },
      "valuebd": {
        "value": "+32.42R",
        "source": "LORB"
      },
      "valuebe": {
        "value": "I ranked the settled trades separately within each cost model and removed the largest gains without replacing them. Dropping a single winner left +46.29R in the base case. Dropping ten removed roughly 98.5% of the net gain. At higher costs, removing just five already pushed the total below zero.",
        "source": "LORB"
      },
      "valuebf": {
        "value": "The ten largest base-case wins contributed about 58.83R. Under stress, the remaining trades lost 23.88R.",
        "source": "LORB"
      },
      "valuebg": {
        "value": "I compared 27 nearby schedules. With higher costs, the schedule chosen on one half of the data lost money on the other half in roughly one split out of five.",
        "source": "LORB"
      },
      "valuebh": {
        "value": "I went back to discovery history and varied range start, range end and exit across 27 nearby schedules. Requiring usable quotes for every schedule left 929 common dates. I trimmed the last one to form 16 consecutive blocks of 58. Each of the 12,870 ways to choose eight blocks for training leaves eight for comparison.",
        "source": "LORB"
      },
      "valuebi": {
        "value": "Rank the schedules by average daily R on the training half. How often does the winner fall to the middle of the pack or worse on the other half? At recorded costs it happened in 39.21% of splits. Under stress the fraction rose only slightly, but the frequency of an outright loss in the other half changed sharply.",
        "source": "LORB"
      },
      "valuebj": {
        "value": "Here PBO counts a training winner that ranks at or below the median on the complementary dates. It rose from 39.21% to 41.52%. A poor rank and a loss are different outcomes. Several schedules can make money together.",
        "source": "LORB"
      },
      "valuebk": {
        "value": "39.21%",
        "source": "LORB"
      },
      "valuebl": {
        "value": "41.52%",
        "source": "LORB"
      },
      "valuebm": {
        "value": "1.06%",
        "source": "LORB"
      },
      "valuebn": {
        "value": "21.90%",
        "source": "LORB"
      },
      "valuebo": {
        "value": "+0.1346",
        "source": "LORB"
      },
      "valuebp": {
        "value": "+0.0711",
        "source": "LORB"
      },
      "valuebq": {
        "value": "+0.0956",
        "source": "LORB"
      },
      "valuebr": {
        "value": "+0.0355",
        "source": "LORB"
      },
      "valuebs": {
        "value": "On the later sample, the statistical score for a positive Sharpe ratio fell from 98.66% to 87.74% when trading costs rose. Adjusting for the choice of schedule also weakened the discovery result.",
        "source": "LORB"
      },
      "valuebt": {
        "value": "The Deflated Sharpe Ratio (DSR) raises the benchmark to allow for trying 27 schedules. This calculation uses 929 shared discovery dates. The PBO exercise needed equal blocks, so it used 928. Counting all 27 schedules as independent is an assumption. Their returns were correlated, and the full search history is unknown. These percentages do not give the probability of future profit.",
        "source": "LORB"
      },
      "valuebu": {
        "value": "PSR, 963 discovery days",
        "source": "LORB"
      },
      "valuebv": {
        "value": "99.77%",
        "source": "LORB"
      },
      "valuebw": {
        "value": "89.45%",
        "source": "LORB"
      },
      "valuebx": {
        "value": "PSR, 749 later days",
        "source": "LORB"
      },
      "valueby": {
        "value": "98.66%",
        "source": "LORB"
      },
      "valuebz": {
        "value": "87.74%",
        "source": "LORB"
      },
      "valueca": {
        "value": "DSR, 929 shared discovery days",
        "source": "LORB"
      },
      "valuecb": {
        "value": "99.30%",
        "source": "LORB"
      },
      "valuecc": {
        "value": "79.87%",
        "source": "LORB"
      },
      "valuecd": {
        "value": "The original schedule ranked sixth of 27 at recorded prices and second under stress. There was little reason to switch hours after seeing those results.",
        "source": "LORB"
      },
      "valuece": {
        "value": "The original schedule ranked sixth of 27 by mean on the common discovery panel and second under stress. The schedule test reuses overlapping dates and closely related rules. The full number of earlier trials is unknown.",
        "source": "LORB"
      },
      "valuecf": {
        "value": "963 / 1,023",
        "source": "LORB"
      },
      "valuecg": {
        "value": "749 / 761",
        "source": "LORB"
      },
      "valuech": {
        "value": "577",
        "source": "LORB"
      },
      "valueci": {
        "value": "436",
        "source": "LORB"
      },
      "valuecj": {
        "value": "46.79",
        "source": "LORB"
      },
      "valueck": {
        "value": "46.33",
        "source": "LORB"
      },
      "valuecl": {
        "value": "1.342",
        "source": "LORB"
      },
      "valuecm": {
        "value": "1.307",
        "source": "LORB"
      },
      "valuecn": {
        "value": "+92.24",
        "source": "LORB"
      },
      "valueco": {
        "value": "+59.74",
        "source": "LORB"
      },
      "valuecp": {
        "value": "+0.09579",
        "source": "LORB"
      },
      "valuecq": {
        "value": "+0.07976",
        "source": "LORB"
      },
      "valuecr": {
        "value": "13.07",
        "source": "LORB"
      },
      "valuecs": {
        "value": "11.00",
        "source": "LORB"
      },
      "valuect": {
        "value": "+25.52",
        "source": "LORB"
      },
      "valuecu": {
        "value": "+0.91",
        "source": "LORB"
      },
      "valuecv": {
        "value": "+41.87",
        "source": "LORB"
      },
      "valuecw": {
        "value": "+32.42",
        "source": "LORB"
      },
      "valuecx": {
        "value": "1.146",
        "source": "LORB"
      },
      "valuecy": {
        "value": "1.159",
        "source": "LORB"
      },
      "valuecz": {
        "value": "17.79",
        "source": "LORB"
      },
      "valueda": {
        "value": "17.12",
        "source": "LORB"
      },
      "zerospread": {
        "value": "The recorded spread was zero at 432 of 436 entries.",
        "source": "LORB"
      }
    },
    "verification": [
      "The USDJPY reconstruction uses the same London clock and execution rules in both periods.",
      "{valueab}",
      "The local schedule study uses discovery dates only. Its training and comparison splits overlap. The confidence intervals come from the archived evaluation."
    ],
    "expanded": true,
    "market": "USDJPY",
    "verdict": "Dependent on a few wins",
    "scope": "Prior exposure",
    "primary": "I kept the same London hours in both samples. The later trades still made money at higher costs, although the interval for their average daily return included zero.",
    "limits": "I tried nearby schedules and removed the biggest wins to see how much the result depended on them. To test the rule prospectively, I’d need new dates and a record of the prices I could actually trade."
  },
  "orb-setup-filters": {
    "name": "US Cash Open Breakouts",
    "title": "Which breakouts were worth taking at the New York open?",
    "technical": "studies/orb-setup-filters.md",
    "appendix": "studies/orb-setup-filters-appendix.md",
    "data": "data/orb-setup-filters-public.json",
    "cover": "orb-setup-filters-comparison.svg",
    "cover_alt": "The same four opening-range setups compared on average gross risk units per close in discovery and two later historical cohorts",
    "subtitle": "The first few minutes of trading set a high and a low. I wanted to know whether the size of that range or the direction of the trend could tell me which breakouts would last.",
    "decision": "Every buy-only rule lost money in both later tests. Trading in both directions with the volatility filter left a small profit after commission.",
    "caveat": "Only the S&P contract had enough evidence for the later comparison. I’d seen some of those dates in other research, and parts of the first test were missing quotes.",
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
      "chart_note_a": {
        "value": "The US500 primary earned +70.55R in discovery, then +4.69R and +2.22R. The gaps separate tests. The line sums verified closes, including a trade from an incompletely observed session.",
        "source": "ORBF1"
      }
    },
    "sections": [
      {
        "chapter": "Cash-open filters",
        "heading": "The first minutes of trading",
        "paragraphs": [
          "I started with historical Exness quotes for two US index contracts, {us} and {tech}. The simplest rule buys when the price breaks above the early high."
        ],
        "figure": "orb-setup-filters-setup-candles.svg",
        "alt": "Synthetic M15 candles show the opening range, completed breakout confirmation, next eligible Ask entry, stop at the range low, a 1.5R target and the optional EMA200 filter",
        "caption": "Illustrative candles. The breakout confirms at {confirmation}; the next eligible Ask quote is the entry. Prices and the EMA line are synthetic.",
        "sources": [
          "ORBF1"
        ],
        "label": "Why the opening range?",
        "detail": [
          "I measured the first {range} minutes from {open} and set a profit target of {target} times the initial price risk (R). I tried filtering trades by volatility using average true range (ATR), and by trend using an exponential moving average (EMA)."
        ],
        "fold": false
      },
      {
        "heading": "Where I entered and placed the stop",
        "paragraphs": [
          "I used the midpoint between bid and ask to detect a breakout. Buys used the ask and sells used the bid. I followed New York daylight saving time. I calculated the indicators from all available completed {timeframe} bars."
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
        ],
        "label": "Entry, exit and filter rules",
        "detail": [],
        "fold": true
      },
      {
        "heading": "Which dates counted",
        "paragraphs": [
          "I varied the length of the range, the direction of the trade and the two filters. That gave me {configurations} combinations across the two markets. I picked seven before checking their results on the later dates."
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
        ],
        "figure": "orb-cash-history.svg",
        "alt": "Cash-open gross R flattens after discovery.",
        "caption": "{chart_note_a}",
        "label": "Sample dates and coverage",
        "detail": [
          "Some of the history had already been used in related research. Here, out-of-sample (OOS) means later history under frozen rules. I excluded {excluded_month} after an engineering test exposed an outcome. Only {us} had qualified later results."
        ],
        "fold": true
      },
      {
        "heading": "The buy-only rules lost money",
        "paragraphs": [
          "All the {us} rules I took forward did worse. Every buy-only version lost money in both periods. The one that could also sell short kept a small gain with the ATR filter. I left the EMA filter off in all these later tests."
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
        ],
        "label": "Compare the selected setups",
        "detail": [
          "R expresses profit or loss relative to initial price risk. The figures include quoted spread and exclude account charges. Each entry in the table gives mean R per completed stop or target exit, followed by the number of closes."
        ],
        "fold": true
      },
      {
        "heading": "Did the trend filter help?",
        "paragraphs": [
          "I compared all {ema_pairs} matched pairs, switching EMA on or off while keeping everything else fixed."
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
        ],
        "label": "How the pairs were matched",
        "detail": [
          "On {tech}, profit factor (total winning R divided by total losing R in absolute value) often improved. Both markets traded less. A lower drawdown with fewer trades does not establish better expectancy.",
          "None of the {contrasts} fixed daily-return comparisons passed Holm's correction for multiple tests. The EMA-on {tech} candidate could not be evaluated on qualified later data."
        ],
        "fold": true
      },
      {
        "heading": "How much room was there for costs?",
        "paragraphs": [
          "With the assumed commission, the ATR rule that traded both ways earned about {scenario_total}R over {closes} completed trades in the later tests. That left just {scenario_mean}R per trade."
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
        },
        "label": "Cost assumptions and scorecard",
        "detail": [
          "Adding a hypothetical {extra_cost}R on each fill side changes the total to {stressed_total}R. Financing and actual execution costs are still unknown.",
          "Cohort B's daily mean was {daily_mean}R, with a {interval_level} block-bootstrap interval from {daily_lower} to {daily_upper}. Missing data in A prevented a complete primary test.",
          "The same setup is compared across the three separate runs. These metrics use observed natural closes and raw price R, which includes quoted spread but excludes other charges. The cost scenarios are discussed above; the complete metrics are in the research record."
        ],
        "fold": true
      },
      {
        "heading": "Why I stopped",
        "paragraphs": [
          "I couldn’t count on keeping costs low enough to preserve that margin. I left the rules unchanged and took none of them forward."
        ],
        "sources": [
          "ORBF1",
          "ORBF2"
        ],
        "label": "Execution and missing data",
        "detail": [
          "The trading platform rejected {off_grid} of {signals} signals for the two-way ATR rule in discovery because the stop or target fell between valid price increments. Only {admitted} signals became trades.",
          "In discovery I counted sessions with missing data as having no recorded trades. In the later test I left incomplete outcomes unknown. The appendix covers both conventions and the platform checks."
        ],
        "fold": false
      }
    ],
    "verification": [
      "The account replays start separately. Their dollar results cannot be added into one account history."
    ],
    "expanded": true,
    "reading_paths": [
      {
        "section": 1,
        "title": "The setup",
        "description": "Opening range, volatility and trend"
      },
      {
        "section": 5,
        "title": "The evidence",
        "description": "Filter comparisons and trading costs"
      }
    ],
    "quick_read": [
      "Every buy-only rule lost money in both later tests. Trading in both directions with the volatility filter left a small profit after commission.",
      "R measures returns in units of a trade’s initial price risk. A small extra charge on each fill wiped out the gain, so I stopped here."
    ],
    "market": "US equity indices",
    "verdict": "Rejected",
    "scope": "Partial historical coverage",
    "primary": "I kept the chosen settings fixed. What mattered was how much of the return survived costs in the two later periods.",
    "limits": "The filter comparisons share trades and dates. I can add up the trades with known exits, but the total tells me nothing about the missing ones."
  },
  "us500-breakout-timing": {
    "name": "US Index Breakout Timing",
    "title": "Is there a better hour to trade a breakout?",
    "technical": "studies/orb-setup-filters.md",
    "appendix": "studies/orb-setup-filters-appendix.md",
    "data": "data/us500-timing-public.json",
    "cover": "us500-timing-surface.svg",
    "cover_alt": "The same four opening-range setups compared on average gross risk units per close in discovery and two later historical cohorts",
    "subtitle": "The US cash open is an obvious place to start a range. I tried moving that window around the clock to see whether another hour worked better.",
    "decision": "None of the shortlisted rules passed the statistical test on later dates.",
    "caveat": "I ran the rules against historical quotes. I haven’t confirmed that the trading platform would execute them the same way. I also used the later dates to investigate why the results weakened.",
    "facts": {
      "us": {
        "value": "US500",
        "source": "ORBF1"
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
      "plain_br": {
        "value": "2021",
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
      "native_tester_name": {
        "value": "MT5",
        "source": "ORBN1"
      },
      "timing_revision": {
        "value": "R1",
        "source": "ORBN1"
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
      },
      "chart_note_b": {
        "value": "After the January 2024 split, the same trades made +12.49R gross and lost 3.51R with an extra 0.05R charged per close.",
        "source": "US5D"
      }
    },
    "sections": [
      {
        "chapter": "The strategy",
        "heading": "One rule, different start times",
        "paragraphs": [
          "I used bid prices to set the high and low. After a completed {plain_aa} bar confirmed the breakout, the rule had up to two hours from the end of the range to enter. The stop sat halfway across the range, with the target one range width beyond the break. A trade could stay open overnight."
        ],
        "sources": [
          "US5D",
          "US5O",
          "US5M"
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
        },
        "figure": "orb-timing-history.svg",
        "alt": "The gross line rises after the split while the cost-adjusted line falls.",
        "caption": "{chart_note_b}",
        "label": "Rules for the separate timing test",
        "detail": [
          "I tested {plain_ab} quarter-hour start times, {plain_ac} minute ranges, and long, short or both directions. That gives {plain_ad} configurations. Discovery covered {plain_ae}, with December for existing positions. The Python replay used {plain_af} ordered Exness quotes."
        ],
        "fold": true
      },
      {
        "heading": "Did nearby start times work too?",
        "paragraphs": [
          "Of {plain_ag} combinations, {plain_ah} passed the replay checks and {plain_ai} were invalid. Among the valid ones, {plain_aj} had no trades or opening quotes. Before the extra charge, {plain_ak} made money. At an extra {plain_am} per trade, only {plain_al} did."
        ],
        "figure": "us500-timing-surface.svg",
        "alt": "Three direction panels show the complete discovery grid; invalid and no-opening-quote states are distinct and the selected morning cell is outlined",
        "caption": "Discovery mean R per close. The outline marks the primary candidate. Grey cells are invalid; white cells have no opening quotes or trades. Colours are capped at the extremes.",
        "sources": [
          "US5D"
        ],
        "label": "Screening the timing grid",
        "detail": [
          "For each trade direction, I grouped three adjacent start times with two neighbouring range lengths. Although {plain_an} individual settings passed, none of the {plain_ao} groups passed in full."
        ],
        "fold": false
      },
      {
        "heading": "What I kept for the later test",
        "paragraphs": [
          "I froze {plain_ap} settings, including a control. My main rule, {plain_aq}, bought breakouts above the high of the hour starting at that time. The later test covered {plain_ar}. I left October for trades still open. Related studies had already used some of those dates."
        ],
        "figure": "us500-timing-transfer.svg",
        "alt": "All frozen candidates and the control plotted on their discovery and later mean R per trade; primary and stressed survivors highlighted",
        "caption": "Each dot is one frozen configuration. Below the diagonal, mean R per trade was lower in later history. The configurations share market data and trades.",
        "sources": [
          "US5O",
          "US5D"
        ],
        "label": "How the shortlist was frozen",
        "detail": [
          "All completed. {plain_as} had lower mean R per trade. Only {plain_at} had positive raw totals, and {plain_au} survived the extra {plain_av} per trade. None of the {plain_aw} configurations with sufficient data passed even the unadjusted positive-mean test at five percent. None passed after Holm's correction for testing multiple configurations."
        ],
        "fold": false
      },
      {
        "heading": "The gain disappeared after costs",
        "paragraphs": [
          "After the extra cost, the main rule earned {plain_ax} in discovery and {plain_ay} later. The two baskets lost money too ({plain_az} and {plain_ba}). I weighted the individual results and added them up. I didn’t simulate those trades sharing one account."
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
        ],
        "label": "See both periods side by side",
        "detail": [
          "The main rule averaged {plain_bb} per scheduled start date in the later test. The {plain_bc} interval, {plain_bd}, leaves room for both a gain and a loss. I couldn’t establish a positive average return.",
          "The table shows returns before the extra cost. I left out {native_tester_name} account figures because I couldn’t verify that the platform followed the frozen {timing_revision} rules."
        ],
        "fold": true
      },
      {
        "heading": "Fewer trades won",
        "paragraphs": [
          "The rule generated more signals and fills per calendar day. Average wins and losses barely changed. What changed was how often a trade won, down from {plain_be} to {plain_bf}."
        ],
        "figure": "us500-timing-decomposition.svg",
        "alt": "Arithmetic contribution of win-frequency and average winning and losing sizes to the observed expectancy change",
        "caption": "The bars split the observed change into win frequency and payoff size effects. This is arithmetic on the original trades, not a causal estimate.",
        "sources": [
          "US5M"
        ],
        "label": "Break down the change in returns",
        "detail": [
          "Breaking down the change in mean R per trade, the lower win frequency accounts for {plain_bg}, partly offset by small changes in payoff sizes. The total fell by {plain_bh}. The exploratory interval for the win-rate change was {plain_bi} percentage points. It includes zero, so sampling variation remains a possible explanation."
        ],
        "fold": false
      },
      {
        "heading": "The first move after entry",
        "paragraphs": [
          "I split the trades by which came first, a move of {plain_bj} in my favour or the same move against me. Both groups reached their targets less often in the later period."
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
        ],
        "label": "First moves after entry",
        "detail": [
          "The first-move mix contributed {plain_bk} percentage points to the win-rate change; lower target-hit rates within the groups contributed {plain_bl} points. Retests were rare. The later result remained negative when I restricted the analysis to trades with better quote coverage or changed how initial risk was measured. The coverage check uses information from the completed trades."
        ],
        "fold": true
      },
      {
        "heading": "What happened at the same hour without an entry?",
        "paragraphs": [
          "On the same trade dates, I measured the next hour’s move twice, once from the fill and once from {plain_bm} New York time. Both weakened. The fixed-time move fell further, although the interval for the difference between the two declines includes zero."
        ],
        "figure": "us500-timing-benchmark.svg",
        "alt": "Five exploratory 60-minute period-change estimates and date-block intervals for clock, fill and paired difference",
        "caption": "Changes in hour-ahead Bid/Ask moves, measured in opening-range widths, with exploratory uncertainty intervals. Some observations extend beyond trade exit; they compare price movement, not realised profit.",
        "sources": [
          "US5M"
        ],
        "label": "How the benchmark was constructed",
        "detail": [
          "The strategy selected these dates, and fills occurred at different times from the clock benchmark. Neither the comparison nor the market-state analysis established why returns fell. Dropping {plain_br}, an unusually strong discovery year, reduced the decline without removing it. Some of the original edge may have been selection luck."
        ],
        "fold": false
      },
      {
        "heading": "Why I decided against another two years of testing",
        "paragraphs": [
          "Before committing to another two years of observation, I tried the proposed test on {plain_bt} new simulated paths. Of the market scenarios I tested, {plain_bu} families met both requirements for false positives ({plain_bv}) and interval coverage ({plain_bw})."
        ],
        "figure": "us500-timing-calibration.svg",
        "alt": "Synthetic false-positive and interval-coverage results across ten predeclared validation families with long-regime failure highlighted",
        "caption": "Synthetic stress tests on supported paths. A false positive means any registered null shift rejects; coverage requires all registered shifted truths to be covered. Exact simultaneous bounds determined qualification.",
        "sources": [
          "US5S"
        ],
        "label": "How I tested the proposed follow-up",
        "detail": [
          "The test failed when market conditions persisted for long stretches. False positives reached {plain_bx} and coverage fell to {plain_by}. I’d required a pass in every family of simulations. The test also struggled to detect small gains.",
          "I closed the study on {plain_bz}. I still couldn’t explain the weak result, and two more years of observations seemed unlikely to settle it. I withdrew the follow-up before it started."
        ],
        "fold": false
      }
    ],
    "verification": [
      "The quote replay and the cash-open experiment use different entry rules and costs. The full research record covers both."
    ],
    "expanded": true,
    "reading_paths": [
      {
        "section": 1,
        "title": "The search",
        "description": "Start times and rule selection"
      },
      {
        "section": 4,
        "title": "The later test",
        "description": "Costs, trade outcomes and uncertainty"
      }
    ],
    "quick_read": [
      "I tested {plain_ad} combinations on {us} and kept {plain_ap} for the later test. None passed. With an extra {plain_av} per trade, the main rule went from {plain_ax} in discovery to {plain_ay} on the later dates. One R is a trade’s initial price risk.",
      "The win rate fell from {plain_be} to {plain_bf}. I couldn’t pin down why. When the test I’d planned for the next two years also failed in simulation, I stopped the study."
    ],
    "market": "S&P index",
    "verdict": "Rejected",
    "scope": "Frozen historical test",
    "primary": "I set the shortlist before the later test and checked for a positive average return after costs. I allowed for the number of rules I’d tried.",
    "limits": "Once I’d seen the results, I could use those trades to investigate the drop in win rate. I couldn’t use them again as independent evidence for a new rule."
  },
  "orbindex": {
    "name": "Global Index Breakouts",
    "title": "Why did gains in R turn into losses in euros?",
    "technical": "studies/orbindex.md",
    "cover": "orbindex-economics.svg",
    "cover_alt": "Fixed-volume EUR outcomes in discovery and the later historical comparison",
    "subtitle": "I tried opening range breakouts in Germany, Japan and the UK. Only the German index had a cluster of promising start times.",
    "decision": "Two portfolios gained in units of risk. All three lost euros when I traded a fixed number of contracts, even before commission and financing. None of the frozen portfolios was promoted.",
    "caveat": "I may have seen some dates in earlier German index research, so this cannot be treated as a completely fresh independent test. Actual broker costs remain unverified.",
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
      },
      "chart_note_a": {
        "value": "After the January 2024 split, A added 12.87R and B added 8.60R. C lost 7.66R. Each line carries its discovery total forward. Prior exposure limits the independence of the later test.",
        "source": "IX2"
      }
    },
    "sections": [
      {
        "heading": "Choosing the opening range",
        "paragraphs": [
          "I measured the high and low of quoted bids during an opening window. A completed five-minute bar outside that range signalled a breakout. The stop sat halfway across the range and the target one range width beyond the break."
        ],
        "figure": "orbindex-search.svg",
        "alt": "German-index timing heatmap showing results across the local trading day",
        "caption": "The verified German-index heatmap shows one slice of the discovery search, not net broker profit.",
        "sources": [
          "IX1",
          "IX2"
        ],
        "label": "Entry rules and timing search",
        "detail": [
          "I tested {configurations} combinations of start time, range length and trade direction on German, Japanese and UK index CFDs. Many captured the same price moves, so I looked at what worked around the best setting too.",
          "On the German index, some favourable timings had nearby settings that also looked promising. That mattered more than a single isolated peak, but the evidence was sensitive to even modest additional costs.",
          "The strategy had two hours to enter at market or on a retest. It bought at the Ask and sold at the Bid. Positions could stay open overnight."
        ],
        "fold": false
      },
      {
        "heading": "Japan and the UK",
        "paragraphs": [
          "A few settings made money in Japan and the UK. In neither market did nearby settings hold up well enough to pass the same test. That finding applies to the rules and times I tried here."
        ],
        "figure": "orbindex-jp-uk-heatmaps.svg",
        "alt": "Japanese and UK index opening-range timing heatmaps across directions and range lengths",
        "caption": "The original cross-market heatmaps help distinguish isolated peaks from a supported region.",
        "sources": [
          "IX1"
        ]
      },
      {
        "heading": "When one order blocks another",
        "paragraphs": [
          "Only one order or position could be active at a time. I built three German portfolios and replayed each with that limit. Adding the separate backtests would have counted trades I couldn’t take."
        ],
        "sources": [
          "IX2",
          "IX3"
        ],
        "figure": "orbindex-history.svg",
        "alt": "All three portfolios rose in discovery and gave back much of their later gains.",
        "caption": "{chart_note_a}",
        "label": "How portfolio orders interact",
        "detail": [
          "I froze each portfolio before the later test and kept the same rule for competing orders."
        ],
        "fold": false
      },
      {
        "heading": "Starting each period at zero",
        "paragraphs": [
          "I’ve redrawn the gross returns in R with each period starting at zero. That makes it easier to see how much of the later gain each portfolio gave back."
        ],
        "figure": "orbindex-curves.svg",
        "alt": "Cumulative gross price R lines for frozen German-index portfolios in discovery and the later historical test",
        "caption": "Quarter-end cumulative gross price R snapshots are connected by straight segments. They do not show intraperiod drawdowns, and the periods differ in length. This is not an annualized or broker-net comparison.",
        "sources": [
          "IX3"
        ]
      },
      {
        "heading": "From risk units to euros",
        "paragraphs": [
          "One R is the distance from entry to the initial stop. With a fixed number of contracts, a wider stop puts more euros at risk. A loss on a wide stop can outweigh several narrow-stop gains.",
          "For {period}, the fixed-size trades lost euros in every portfolio. The prices include the bid-ask spread. Commission and financing would come on top, so the figures don’t establish what a broker account would have earned."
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
        "heading": "Was the spread to blame?",
        "paragraphs": [
          "Spreads hurt. So did changes in the midpoint between bid and ask. Some breakouts went the right way at first, then reversed before the exit."
        ],
        "sources": [
          "IX3",
          "IX4"
        ],
        "label": "Decision and limits of the later test",
        "detail": [
          "I stopped testing these portfolios. Changing their settings to fit the losses would have meant using the same dates again. Other breakout rules could behave differently.",
          "The later test is informative but not a pristine independent holdout, because some of its history may have been inspected in earlier research."
        ],
        "fold": false
      }
    ],
    "data": "data/orbindex-public.json",
    "expanded": true,
    "market": "Germany, Japan and the UK",
    "verdict": "Rejected",
    "scope": "Possible prior exposure",
    "primary": "I used the same number of contracts for every trade. Did the portfolio earn money in euros?",
    "limits": "A wider stop puts more money at risk per contract. A loss on one trade can wipe out several smaller wins."
  },
  "macroimpulse": {
    "name": "Trading Economic News",
    "title": "Why I stopped trading the news",
    "technical": "studies/news-research.md",
    "cover": "macro-mechanics.svg",
    "cover_alt": "Conceptual buy-stop and sell-stop triggers around an economic release",
    "subtitle": "The strategy needed to catch the first move after an announcement. By the time my order filled, I’d often missed part of it.",
    "decision": "The backtest made money at quoted prices. Across the brokers I tried, wider spreads and slippage took too much of the move for me to keep trading it.",
    "caveat": "I don’t have a controlled, broker-by-broker measurement of live costs. The historical tests included fewer costs than I faced in practice.",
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
      },
      "chart_note_a": {
        "value": "The frozen spread filter was tested on 2021 and 2022, before the 2023 and 2024 baseline in calendar time. These are separate simulations.",
        "source": "B09"
      },
      "chart_note_b": {
        "value": "The filter earned +$2,733.57 in its own sample. The baseline earned +$4,250.48 in a different sample. Compare filters on matching dates below.",
        "source": "B09"
      },
      "chart_note_c": {
        "value": "The control earned $2,741.19 across 700 closes. The tighter rule earned $2,733.57 across 697 closes. Both include spread and exclude commission.",
        "source": "B09"
      },
      "chart_note_d": {
        "value": "The filter reduced profit by $7.62. Events that triggered both sides contributed the same amount under either rule.",
        "source": "B09"
      },
      "chart_note_e": {
        "value": "In all 139 double triggers examined, the first trade had stopped out before the second opened. The first trades lost $287.99. The reversals recovered $188.22.",
        "source": "B10"
      },
      "chart_note_f": {
        "value": "The two legs together lost $99.77 before commission.",
        "source": "B10"
      }
    },
    "sections": [
      {
        "heading": "Why I shelved this",
        "paragraphs": [
          "Just as the price started moving, the gap between bid and ask often widened. I had to buy at the ask or sell at the bid, sometimes well past the price that triggered my order."
        ],
        "sources": [
          "B08"
        ],
        "label": "What the execution evidence can support",
        "detail": [
          "I saw enough to drop this setup. I don’t have a verified estimate of slippage for each broker, and my experience says little about other ways of trading news."
        ],
        "fold": false
      },
      {
        "heading": "Two orders around an announcement",
        "paragraphs": [
          "Before each release, I set a buy trigger above the market and a sell trigger below it. If the first trade hit its stop, the other order could still open a position in the opposite direction."
        ],
        "figure": "macro-mechanics.svg",
        "alt": "Fictional two-sided order triggers with protective and possible opposite-side exits",
        "caption": "Conceptual order mechanics, not a measured historical fill or price path.",
        "sources": [
          "B08"
        ]
      },
      {
        "heading": "What the backtest assumed",
        "paragraphs": [
          "The high-impact releases in {period} produced {trades} trades and {pnl} after the spread, before commission. The open question was whether I could actually trade at those prices."
        ],
        "figure": "macro-baseline.svg",
        "alt": "Historical FX news baseline trades and spread-only results by currency pair and year",
        "caption": "The simulation includes the quoted spread. It doesn’t measure the price I received on a live order.",
        "sources": [
          "B09"
        ],
        "label": "Why the spread filter mattered",
        "detail": [
          "I also tried skipping entries when the spread was wide. That cut out winning trades and left the problem of execution during the announcement unresolved."
        ],
        "fold": false
      },
      {
        "heading": "Why the chart starts over",
        "paragraphs": [
          "{chart_note_a}"
        ],
        "label": "How to read the two lines",
        "detail": [
          "I grouped dollar results by exit month. The records don’t establish a common starting balance or risk unit. The filter ran on earlier dates, so this wasn’t a forward test."
        ],
        "sources": [
          "B09"
        ],
        "figure": "macro-history.svg",
        "alt": "Two cumulative dollar paths with a reset between the earlier test and the baseline.",
        "caption": "{chart_note_b}"
      },
      {
        "heading": "Which trades did the spread filter skip?",
        "paragraphs": [
          "Three trades dropped out under the tighter rule. All three had made money."
        ],
        "label": "Compare the rules on the same releases",
        "detail": [
          "{chart_note_c}"
        ],
        "sources": [
          "B09"
        ],
        "figure": "macro-spread-filter.svg",
        "alt": "Matched spread-filter comparison showing lost winners.",
        "caption": "{chart_note_d}"
      },
      {
        "heading": "When both sides triggered",
        "paragraphs": [
          "By the time the second order triggered, the first trade had already hit its stop. The reversal earned back some of that loss. Cancelling the second order would have left those events worse off."
        ],
        "label": "Inspect the order sequence",
        "detail": [
          "{chart_note_e}"
        ],
        "sources": [
          "B10"
        ],
        "figure": "macro-sequential.svg",
        "alt": "First losses and partial recovery from the opposite trades.",
        "caption": "{chart_note_f}"
      }
    ],
    "data": "data/macro-public.json",
    "expanded": true,
    "market": "Foreign exchange",
    "verdict": "Shelved",
    "scope": "Separate historical samples",
    "primary": "I needed to know whether I could get the prices the backtest assumed. My experience with live orders was enough to make me stop.",
    "limits": "The earlier spread test asked whether I could skip bad entries. It can’t tell me how far my own fills slipped during a release."
  }
}""")
