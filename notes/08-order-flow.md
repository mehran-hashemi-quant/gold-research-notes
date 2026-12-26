# 08 · Order flow explains this move, not the next one

**You can run this one yourself.** The data is public and the script is [here](../tools/flow_study.py).

**Question.** On an exchange we can see who was aggressive, buyers or sellers. Does that show where gold goes next?

**What I did.** I used all 99,143,519 trades of the XAUUSDT gold contract on Binance, January to October 2026. First the files:
no missing trade numbers, no time running backwards, all ten checksums correct. Then I compared the buy-minus-sell volume of every 5 minutes
with the price change.

![Correlation with the same 5 minutes is 0.33 to 0.58; with the next 5 minutes it is about zero](../images/order_flow.png)

In the same five minutes the correlation is 0.33 to 0.58. For the next five minutes it is between −0.04 and +0.02.

**The full study** went further: 105 tests with large orders, absorption, divergence and imbalance, from 5 minutes to
4 hours. One passed the first period and turned negative in the second. **0 of 105 confirmed.**
Then 10,080 complete strategies: 14 passed two stages, when luck alone gives 6.8 on average and up to 11.

**Decision.** Rejected as a direction signal. One strategy from the large search is still a candidate, but it has only 63 trades
in data that was not used to choose it (t 0.77). That is not enough.

**What I learned.** Footprint charts look convincing because the volume and the move appear together. The question
is what you knew *before* the move.

**Limits.** This contract is not COMEX futures. At 1 to 4 hours the data is too short to exclude a moderate effect.
At one second, the broker price moved with this exchange or slightly before it, so there was no lead to use.

### Reproduce

1. Download the ten monthly files from [data.binance.vision](https://data.binance.vision/?prefix=data/futures/um/monthly/aggTrades/XAUUSDT/) (free, no account).
2. `pip install numpy pandas`
3. `python tools/flow_study.py path/to/folder` (about 80 seconds for all ten)

The script prints whether your row counts match mine: [`exchange_files.csv`](../data/exchange_files.csv).
Results: [`flow_by_month.csv`](../data/flow_by_month.csv)
