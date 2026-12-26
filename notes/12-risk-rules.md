# 12 · 32 smart risk rules that did not help

**Question.** [Note 06](06-size-not-direction.md) says the size of the next move can be forecast. Can that, or taking profit
earlier, make my own trading system safer?

**What I did.** I fixed the bar first: at the same growth, the largest loss from a peak must be at least 10% smaller in **both**
periods, 2019–2022 and 2023–2026. Then I tested 18 rules for position size and stops, and 14 rules that protect open profit.

| Example rule | Change of the largest loss, 2019–2022 | 2023–2026 |
|---|---:|---:|
| Smaller size when a strong hour is forecast | **18.5% better** | 13.5% worse |
| Skip the strongest tenth of entries | 13.8% better | 4.8% worse |
| Take half of the profit early | 12.4% better | 2.7% better |
| Wider stops (× 1.5) | 31.8% worse | 17.2% worse |

**Decision.** 0 of 32 pass. The system stayed as it was.

**Weights did not help either.** I tried 250,000 ways to divide the risk between the parts of the system. The best 1% of the first period scored
7.26 in the second. Equal weights scored 7.17.

**What I learned.** The first rule would have been a beautiful chart if I had stopped in 2022. Two periods and a bar that is set
*before* the result are cheap protection. "Leave it alone" is a valid research result.

**Limits.** One system, and a backtest. The score uses closed trades only, so it is optimistic; it compares weights, it
is not a forecast.
