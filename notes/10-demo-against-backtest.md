# 10 · Does the program do on a demo what it did in the backtest?

**Question.** Before trusting any backtest: does the running program take the same trades at the same time?

**What I did.** I paired every entry of two demo periods with the backtest of the same days, by direction and time.

![82 of 98 entries fall in the same second, 13 within 3 seconds, 3 within 7 seconds](../images/demo.png)

| | Result |
|---|---:|
| Demo entries found in the backtest | **98 of 98** |
| In the same second | 82 |
| Largest time difference | 7 seconds |
| Median price difference | $0.15 per ounce |
| Same volume | 93 of 98 |

**What I learned.** This is a test of the *software*, not of the strategy. It says that signals, timing and position size work the
same in both places. It says nothing about future profit. But without it, every other number in a backtest is
only a story.

**A related check.** Of 23 order requests between 14 and 22 December, 22 were filled and one was refused. The usual answer took less than half a
second, the slowest 6.6 seconds.

**Limits.** A demo account, not real money. Real fills can be worse. 98 entries on one symbol in about six weeks.

Data: [`demo_vs_backtest_gaps.csv`](../data/demo_vs_backtest_gaps.csv)
