# 05 · Costs decide how fast you can trade

**Question.** Before testing any fast idea: at which speed is a profit possible at all?

**What I did.** I compared the median spread ($0.12 per ounce) with the median price move over 48 days of ticks.

![The spread is 50% of a 5-second move and 2% of a 60-minute move](../images/cost.png)

The commission adds $0.07, so a real round trip costs about $0.19. My orders also need 0.2 to 0.7 seconds to be filled.

**Decision.** I put the effort into holding times of 1 to 15 minutes and longer.

**It paid off.** Later studies did find small, repeatable effects at 5 to 60 seconds. In one of them, 111 of 1,170 tests passed in
both halves, and nearly all pointed to a small reversal worth $0.05 to $0.10. Real, and still below the cost. To break even at
30 seconds the direction had to be right 58.4% of the time. The best model reached 52.2%.

**What I learned.** "Statistically significant" and "worth trading" are different questions. The second one needs the cost table.

**Limits.** One account type at one broker. Gold moved a lot in 2026; the cost share of a 5-minute move was 63%
in 2017 and 10.5% in 2026, so old results at fixed cost are misleading too.

Data: [`cost_by_horizon.csv`](../data/cost_by_horizon.csv)
