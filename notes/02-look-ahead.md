# 02 · Two look-ahead errors that survived three rounds of testing

**Question.** A search over 3,840 settings left five versions of one strategy. They passed discovery (2018–2021),
confirmation (2022–2025), and the best one also passed on 2026. Real?

**What I did.** I rebuilt the strategy separately in MetaTrader 5 and compared the two signal lists one by one.
They did not match: **60 of my 400 signals in 2026 did not exist** in MT5.

**Error 1.** My code used the high and low of a trading session *before that session had finished*.
The 340 signals that both sides shared were identical, so only this rule was wrong.

**Error 2.** The first find made me read the whole code again. A filter compared the spread with the median spread
of the *full day*, including hours that had not happened yet. The MT5 comparison had not shown this one.

| | Before | Error 1 fixed | Both fixed |
|---|---:|---:|---:|
| Pass discovery | 31 | 24 | 17 |
| Pass confirmation | 5 | 0 | **0** |

After the first fix the two programs agreed: 148 against 146 trades, win rate 31.8% against 32.9%.

**Decision.** Rejected.

**What I learned.** Out-of-sample periods do not catch look-ahead, because the error cheats in every period.
A second, independent implementation does. Now I compare trade by trade *before* I look at profit, and I add
a random walk as a control: if a random walk shows an "edge", the code is wrong. That check later caught a third
leak, in one of my own control groups.

**Limits.** Matching MT5 proves that two programs agree. It does not prove that both are right.
