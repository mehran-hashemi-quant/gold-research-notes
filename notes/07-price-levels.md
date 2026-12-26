# 07 · Price levels that "work 60% of the time"

**Question.** Price turned back at my levels in 59.8% of 7.8 million first touches. Is that good?

**What I did.** I measured the same thing at random prices, and on a random walk made by the computer.

![Bounce rate: behaviour levels 59.8%, same type 59.7%, random price 59.5%, random walk 49.8%](../images/levels.png)

| Turned back by about | My levels | Same type, no behaviour | Random price | Random walk |
|---|---:|---:|---:|---:|
| $0.70 | 59.8% | 59.7% | 59.5% | 49.8% |
| $1.80 | 54.0% | 53.9% | 53.9% | 50.1% |

**Decision.** Not useful. Gold gives back small moves at **every** price. The level adds 0.3 points. More than half of the bounce
happens in the first second, and entering one second later loses $0.13 to $0.14 per ounce after costs.

**What I learned.** A hit rate means nothing without the hit rate of a random price. Round numbers ($1, $5, $10), yesterday's high
and low, and the most-quoted price did not beat it either.

**The mistake on the way.** My first random prices were drawn from a range that was not yet known at that moment. That
leak produced a "discovery". The random walk showed the same "discovery", which is impossible, so I found the error, fixed it and
withdrew the result.

**Limits.** 47 days. The touches overlap, so the tests count days, not touches. A later study of volume at price
(12,593 touches) came to the same answer.

Data: [`price_levels.csv`](../data/price_levels.csv)
