# 06 · I can forecast how far gold moves, not where

**Question.** What about the next few minutes can be predicted?

**Size: yes.** This is the only forecast in this repository that I accepted.

| Test | Out-of-sample R² |
|---|---|
| Ticks, 48 days, next 5 minutes | 0.43 in both halves |
| Ticks, 48 days, next 15 minutes | 0.37 and 0.39 |
| Separate one-minute-bar model, refitted every year on past years only, next 15 minutes | 0.41 to 0.57, positive in 9 of 9 years |
| The same yearly model, next 60 minutes | 0.27 to 0.49, positive in 9 of 9 years |

In the calmest fifth of forecasts the average 5-minute range was $2.6. In the wildest fifth it was $6.4.

**Direction: no.** I gave a model 234 signed features and told it that a strong move *was* coming. It named the right
side 47% to 51% of the time.

**The one that almost worked.** Sudden bursts tend to leave a range on the side where the price already stands: 59% on
ticks, and 55% on 90,914 bursts in independent data. It is a real effect, but it exists only if you know that a burst is coming.
Without that knowledge the price goes outward first only 47% to 49% of the time.

**Decision.** Size accepted, direction rejected. A size forecast is useful for risk, not for choosing a side. It did not
improve my own system either: see [note 12](12-risk-rules.md).

**What I learned.** Most of the forecast is simple: active markets stay active, and the hour matters. Quote activity adds a little,
0.02 to 0.03 of R².

**Limits.** 48 tick days from one year. The two models use different data and must not be mixed.
