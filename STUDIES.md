# Every study, failed ones included

72 studies and checks, grouped by topic. One line can hold one test or millions of runs.

**Evidence** says what stands behind a line. *Result file*: a stored result file or report.
*Project log*: the result was written down during the work, but I have not checked it again against the raw output for this page.


## Large searches before the tick work

| # | Study | Size | What came out | Decision | Evidence |
|---:|---|---|---|---|---|
| 1 | Discovery search for a trading engine | 14,000+ versions | Only 3 profitable in both halves of the data | mostly rejected | project log |
| 2 | Overfitting check of an early eight-part system | about 312,000 experiments, 3.4 million runs | Estimated probability of overfitting 0.165 | report | project log |
| 3 | Largest search for a single entry idea | 24.1 million runs, 6.7 million unique | One version kept; it became the weakest part of the system | kept, weak | project log |
| 4 | An indicator as an extra entry filter | about 4,200 runs | None better than no filter; the best past setting collapsed on later data | rejected | project log |
| 5 | A complete three-part system | 2,820 seven-year runs | 14% profitable in both periods; the apparent edge came from a statistical bug | rejected | project log |
| 6 | A complete momentum-style system | 1,633 runs | Good for two years, weak over seven | rejected | project log |
| 7 | A new part that looked better alone | full-system backtests | Better alone, but the whole system lost more from its peak | rejected | project log |
| 8 | Three 'improvements' after one bad Friday | seven-year backtests | All three made the seven years worse | rejected | project log |
| 9 | [A cap on total open risk](notes/12-risk-rules.md) | 3 levels | Cost 15% to 47% of the profit and did not reduce the largest loss | rejected | project log |

## Structured gold research

| # | Study | Size | What came out | Decision | Evidence |
|---:|---|---|---|---|---|
| 10 | [Structure study with 13 methods](notes/03-how-many-trades.md) | 15,660 hypotheses | 11,280 rejected, 4,380 undecided, 0 accepted | none accepted | result file |
| 11 | Event sequences | 1,506 tests | Nothing left after correction for the number of tests | rejected | result file |
| 12 | Other markets as predictors of gold | – | No added information | rejected | result file |
| 13 | Exit design | 104 tests | No exit accepted | none accepted | result file |
| 14 | Weights for a set of saved methods | 78,125 combinations | Report only, no decision | report | result file |
| 15 | Level study with a plan fixed in advance, second design | – | Report only, no decision | report | result file |
| 16 | Published discretionary entry models | – | Report only, no decision | report | result file |
| 17 | Level scan with many methods | – | Report only, no decision | report | result file |
| 18 | Removing entry conditions one at a time | – | Report only, no decision | report | result file |
| 19 | Independent validation of two frozen candidates | 2 candidates | Too little data to decide | not enough data | result file |
| 20 | Review of a five-year tester run | – | Report only, no decision | report | result file |
| 21 | Direction methods on ticks | – | No method accepted | none accepted | result file |
| 22 | Tick methods combined with entries | 15 combinations | Failed or undecided | none accepted | result file |
| 23 | Seven-year validation of two tick methods | 2 methods | Both failed | rejected | result file |
| 24 | [What data does the broker really send?](notes/04-order-book.md) | – | Quotes only: no traded volume and no trade side | completed | result file |
| 25 | Risk and volume study | – | Completed | completed | result file |

## Data and engineering

| # | Study | Size | What came out | Decision | Evidence |
|---:|---|---|---|---|---|
| 26 | [How the broker builds its quotes](notes/04-order-book.md) | 37.5 million ticks, 68 days | At most about 13 quotes a second | completed | result file |
| 27 | [Which speeds can be traded at all?](notes/05-cost-and-speed.md) | 8 holding times | Below 30 seconds the spread is a quarter or more of the move | completed | result file |
| 28 | Lead and lag between markets | – | Exploratory only | report | result file |
| 29 | Return to short-term price gaps | – | No edge | rejected | result file |
| 30 | 24 hours of live ticks against stored ticks | 503,667 ticks | All live ticks found in the history | completed | result file |
| 31 | Forensic check of a corruption alarm | 6,682 differences | False alarm: almost all were one status flag, not prices | completed | result file |
| 32 | Price jumps against official news times | 251 jumps | 77 matched to rate decisions, jobs and inflation releases | completed | project log |
| 33 | [Integrity of the development data](notes/04-order-book.md) | 48 days | Spread is capped at 90 points by the feed | completed | result file |
| 34 | [Can the broker order book be used?](notes/04-order-book.md) | 13,280 snapshots | No: volumes are a fixed ladder | rejected | result file |
| 35 | [Live recorder against server history](MISTAKES.md) | 26,123 ticks in one hour | 26,121 recorded, 2 lost at reconnects: a defect found | defect found | result file |
| 36 | [C++ engine against MetaTrader 5](notes/09-cpp-engine.md) | 340 deals | 340 of 340 paired | completed | result file |
| 37 | [Search for better portfolio weights](notes/12-risk-rules.md) | 250,000 combinations | Best past weights 7.26, equal weights 7.17 | none accepted | result file |

## MicroLab: microstructure of gold

| # | Study | Size | What came out | Decision | Evidence |
|---:|---|---|---|---|---|
| 38 | X1 · Pressure from one-sided quotes | 48 tick days | No use after costs | rejected | result file |
| 39 | [X2 · Quote-flow features](notes/05-cost-and-speed.md) | 3.9 million seconds | Real beyond momentum, worth about $0.01, spread $0.12 | rejected | result file |
| 40 | X3b · Gold against silver | 48 tick days | No edge | rejected | result file |
| 41 | [X4 · Forecast of the next range](notes/06-size-not-direction.md) | 48 tick days | Out-of-sample R² 0.43 at 5 minutes, both halves | **accepted** (size only) | result file |
| 42 | [X5 · Behaviour of price gaps](MISTAKES.md) | 48 tick days | No effect; my first control group was wrong | rejected | result file |
| 43 | X6 · Short-term settings | 768 settings | None after correction; 2 taken to validation | exploratory | result file |
| 44 | C1/C2 · Validation of the two | 2018–2025 | Gross edge smaller than the commission | rejected | result file |
| 45 | [X7 · Second settings search](notes/02-look-ahead.md) | 3,840 settings | Five winners disappeared after two look-ahead fixes | rejected | result file |
| 46 | [X8 · Re-examination of X1–X7 and daily ideas](MISTAKES.md) | 8 hypotheses | 0 of 8; seven earlier statements corrected | rejected | result file |
| 47 | [X9 · Direction when the market is wild](notes/06-size-not-direction.md) | 4,833 entries | No usable direction | rejected | result file |
| 48 | [X10 · Quotes before large moves](notes/05-cost-and-speed.md) | 1,170 tests | 111 pass, but worth less than the cost | not useful after costs | result file |
| 49 | [X11 · What comes before strong moves](notes/06-size-not-direction.md) | 90,914 bursts, 234 features | Quote activity helps to forecast size; direction 47–51% | size **accepted**, direction rejected | result file |
| 50 | [X12 · Levels from quote behaviour](notes/07-price-levels.md) | 7.8 million touches, 2,600 tests | 59.8% against 59.5% at random prices | not useful | result file |
| 51 | X13 · Sequences, regimes, limit orders | 110 + 389 tests, 144 combinations | 0 pass | rejected | result file |
| 52 | [X14 · Position size from the forecast](notes/12-risk-rules.md) | 18 rules | 0 pass in both periods | rejected | result file |
| 53 | [X15 · Protecting open profit](notes/12-risk-rules.md) | 14 rules | 0 pass in both periods | rejected | result file |
| 54 | [X16 · Exchange order flow and direction](notes/08-order-flow.md) | 99.1 million trades, 105 tests | 0 confirmed | rejected | result file |
| 55 | [X17 · Complete strategies from order flow](notes/08-order-flow.md) | 10,080 generated, 8,208 evaluated | 14 pass two stages, luck gives 6.8 (up to 11) | 0 accepted, 1 candidate | result file |
| 56 | X19 · Traps, patience and flow exits | 160 settings | 0 pass; two ideas had too few trades | 0 accepted | result file |
| 57 | X20 · Value areas | 20 settings | 16 rejected, 4 undecided | 0 accepted | result file |
| 58 | [X21 · Volume at price](notes/07-price-levels.md) | 12,593 touches | Bounce rate 50.6% to 53.9%, not significant | rejected | result file |
| 59 | X22 · Order flow at a level | 32,148 touches | A good first look at 379 cases disappeared | rejected | result file |
| 60 | X23 · Imbalance levels | 4,459 returns | 49.4% against 49.9% at moved levels | rejected | result file |
| 61 | [X24 · A combined condition](notes/03-how-many-trades.md) | 95 trades | Positive, but far too few trades | not enough data, 1 candidate | result file |
| 62 | [X25 · Better settings for the two candidates](notes/01-rejecting-the-best.md) | 487,296 settings | Random levels did as well in 48% and 45% of the runs | tuned versions rejected | result file |

## Checks of my own trading system

| # | Study | Size | What came out | Decision | Evidence |
|---:|---|---|---|---|---|
| 63 | [Demo entries against the backtest](notes/10-demo-against-backtest.md) | 98 entries | 98 found, 82 in the same second | pass | result file |
| 64 | [Lost broker replies in a seven-year simulated run](notes/11-lost-replies.md) | 1,287 replies | All recovered, 0 duplicate orders | pass | result file |
| 65 | [Old release against new release](notes/11-lost-replies.md) | 16,985 deal records | Byte for byte identical | pass | result file |
| 66 | [Automated checks](notes/11-lost-replies.md) | 160 checks | 160 pass | pass | result file |
| 67 | [C++ engine over seven years](notes/09-cpp-engine.md) | 2 settings | 99.7% and 97.9% of entries found; gaps on the way up to 12% | pass with limits | result file |
| 68 | [Earlier C++ engine on a third-party archive](notes/09-cpp-engine.md) | 405 million ticks, 247 trades | 247 of 247 trades matched | pass | project log |
| 69 | Does the end date of a test change the past? | 351 trades | 351 identical | pass | project log |
| 70 | [Order requests on the demo](notes/10-demo-against-backtest.md) | 23 requests | 22 filled, 1 refused; slowest answer 6.6 s | pass | result file |
| 71 | Does the start date matter? | 464 rolling starts, 84 single months | Yes, a lot; one good period proves little | report | result file |
| 72 | Exit settings on nine sets of trades | 128,460 settings | Shows the size of the search, not an edge | report | result file |
