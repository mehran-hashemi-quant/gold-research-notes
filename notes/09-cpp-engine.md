# 09 · Rebuilding the MT5 strategy tester in C++

**Problem.** One seven-year test in MetaTrader 5 takes long, and I needed hundreds. A faster simulator is only worth having if it
gives the same trades.

**What I did.** I wrote the tester's rules again in C++, ran the same trading program on the same broker ticks in both, and paired
every deal: same direction, at most 60 seconds apart.

| Ten weeks on real broker ticks (27.8 million) | Result |
|---|---:|
| Deals paired | **340 of 340** |
| In the same second | 335 |
| Same price to the cent | 334 |
| Difference of the closed balance | 0.047% |

All six price differences fall on one day with a feed outage. The largest is $0.81 per ounce.

| Seven years on generated ticks, two settings | First | Second |
|---|---:|---:|
| MT5 entries found by the C++ version | 99.7% | 97.9% |
| Difference of the final balance | 0.14% | 0.11% |
| Largest gap *during* the run | up to 5% | up to 12% |

**What I learned.** The final balance can hide a lot: 0.11% at the end, 12% on the way. So I report both, and I use
the engine to compare settings, never as the final word. Any choice that matters goes back to MT5.

**Limits.** I adjusted the rules for the generated ticks on these same two seven-year reports, so those numbers are not an independent test.
The ten-week comparison took commission and swap rates from the MT5 report; nothing else was fitted.

*The simulator itself contains private strategy code and is not published.*
