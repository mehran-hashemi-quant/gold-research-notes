# 03 · Why 200 trades are not enough

**Question.** If a strategy really has an edge, how often does my own test accept it?

**What I did.** I planted a known edge in synthetic trades and ran my complete acceptance test 400 times
for each case. R is the money at risk in one trade.

![Share of planted edges that my test accepts, by number of trades](../images/power.png)

| True edge | 100 trades | 200 | 400 | 1,000 |
|---:|---:|---:|---:|---:|
| −0.04 R (a loser) | 0% | 0.5% | 0.3% | 0% |
| +0.09 R | 0% | 6% | 13% | 35% |
| +0.16 R | 1% | 19% | 37% | 80% |
| +0.25 R | 2% | 46% | 79% | 99.5% |

**What I learned.** The test almost never accepts a loser, and that has a price: with 200 trades it misses
a good edge of +0.16 R four times out of five. So every study here has two different negative answers:
**rejected** (enough data, no edge) and **not enough data**. Of 15,660 early hypotheses, 11,280 were rejected and
4,380 were undecided. None was accepted.

**Limits.** The numbers belong to my test with its several conditions. A single simple test accepts more often,
and it is also fooled more often. The [power table](https://github.com/mehran-hashemi-quant/backtest-luck-test#how-many-trades-are-enough)
in the other repository shows a simple test.

Data: [`power_by_trades.csv`](../data/power_by_trades.csv), [`hypotheses_by_timeframe.csv`](../data/hypotheses_by_timeframe.csv)
