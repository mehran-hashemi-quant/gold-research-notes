# Gold research notes

[![tests](https://github.com/mehran-hashemi-quant/gold-research-notes/actions/workflows/tests.yml/badge.svg)](https://github.com/mehran-hashemi-quant/gold-research-notes/actions/workflows/tests.yml)

**What I tested on gold, what I rejected, and why.** 72 studies and checks, 99 million exchange trades, 37.5 million quotes.
One forecast accepted, two candidates still unproven, almost everything else rejected.

![Order flow is correlated with the move of the same five minutes, but not with the next five minutes](images/order_flow.png)

*Ten months of public exchange data. [Run it yourself](notes/08-order-flow.md#reproduce) in about 80 seconds.*

## What I tested, what I rejected, why

| Question | Answer | Decision | Note |
|---|---|---|---|
| Can better settings improve two promising ideas? | The same search on random levels does as well in 48% and 45% of the runs | 487,296 settings rejected | [01](notes/01-rejecting-the-best.md) |
| Five strategies passed two periods. Are they real? | No. My code knew the future in two places | Rejected | [02](notes/02-look-ahead.md) |
| Are 200 trades enough? | A good edge is missed four times out of five | "Rejected" and "not enough data" kept apart | [03](notes/03-how-many-trades.md) |
| Can the broker's order book be used? | It is a fixed ladder, not real orders | Moved to exchange data | [04](notes/04-order-book.md) |
| How fast can I trade? | At 5 seconds the spread is half of the move | Minutes, not seconds | [05](notes/05-cost-and-speed.md) |
| Can the next minutes be forecast? | How far: yes (R² 0.43). Which way: no | **Size accepted**, direction rejected | [06](notes/06-size-not-direction.md) |
| Is a level that works 60% of the time good? | Random prices also give 60% | Rejected | [07](notes/07-price-levels.md) |
| Does order flow show the next move? | It explains the current one | Rejected, 0 of 105 | [08](notes/08-order-flow.md) |
| Can I trust my own simulator? | 340 of 340 deals match MetaTrader 5 | Used, with limits | [09](notes/09-cpp-engine.md) |
| Does the program do on a demo what the backtest did? | 98 of 98 entries found | Pass | [10](notes/10-demo-against-backtest.md) |
| What if the broker does not answer? | 1,287 lost replies, 0 duplicate orders (simulated) | Pass | [11](notes/11-lost-replies.md) |
| Do smart risk rules make the system safer? | 0 of 32 help in both periods | System left alone | [12](notes/12-risk-rules.md) |

## Where to look

| You have | Read |
|---|---|
| 1 minute | The table above |
| 5 minutes | [Two look-ahead errors that survived three rounds of testing](notes/02-look-ahead.md) and [my own mistakes](MISTAKES.md) |
| 30 minutes | [Every study](STUDIES.md), [the method](METHOD.md), and run the [order-flow study](notes/08-order-flow.md#reproduce) |

## What you can check, and what you cannot

| Part | Where |
|---|---|
| Fully reproducible from public data | [Note 08](notes/08-order-flow.md): file checks and the correlation chart |
| Aggregated results included | Every chart, from the files in [`data/`](data) |
| Related public code | [backtest-luck-test](https://github.com/mehran-hashemi-quant/backtest-luck-test) (statistics), [lost-reply-lab](https://github.com/mehran-hashemi-quant/lost-reply-lab) (execution) |
| Not public | Trading rules and settings, broker data, and the code that contains them |

There is **no profit claim here**: no live account, no return figures, and nothing audited by a third party.

## About

I have worked on trading strategies for about five years. Over the last three I built and tested many rule-based methods of my own,
and in April 2025 I began to select the strongest ones for a single system. That early work was not documented, so it is not counted here.
The 72 studies and checks on this page come from my written records of October to December 2026.

I set the goals, the limits and the final decisions. Much of the code and analysis was produced with AI assistance (Claude),
which is one more reason for the second implementations and controls.

Mehran Hashemi · [LinkedIn](https://www.linkedin.com/in/mehran-hashemi-algo) · Text and code under the MIT licence. Not financial advice.
