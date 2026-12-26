# 01 · Why I rejected the best of 487,296 settings

**Question.** Two candidate ideas had survived earlier tests. Could better settings make them stronger?

**What I did.** I fixed the plan first: choose on January to June, check on July to October. Then I ran 487,296 settings
(207,360 for one idea, 279,936 for the other). I also ran the *same search* 40 times on meaningless price levels,
to see what luck alone finds.

| Ten best settings of each idea | January to June, when chosen | July to October |
|---|---:|---:|
| Candidate A | +0.44 to +0.78 R per trade | −0.20 to +0.14 R |
| Candidate B | +0.42 to +0.56 R per trade | −0.47 to −0.02 R |

The random levels produced a best score as good as the real one in **48%** of the runs for A and **45%** for B.

**Decision.** All tuned versions rejected. The two original versions stay frozen and unproven: each gets one
final test on a market I have not used, and no more tuning.

**The same pattern in a larger group.** In an earlier study I evaluated 7,776 market-entry settings. The best 1% had an average t score of 2.5 in the
first period. One period later the same settings had 0.0.

![The best 1% of a search falls back to zero one period later](../images/search.png)

*Each grey point is one setting; a few extreme losers lie outside the frame. 14 settings passed both stages.
Shifted data, where nothing real is left, passed 6.8 on average and 11 at most. None was accepted.*

**What I learned.** "Best of many" is a statement about the size of the search. That is why I wrote
[backtest-luck-test](https://github.com/mehran-hashemi-quant/backtest-luck-test).

**Limits.** Ten months of one market. Other rules, or more data, could give another answer.

Data: [`search_two_periods.csv`](../data/search_two_periods.csv)
