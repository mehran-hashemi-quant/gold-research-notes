# 11 · When the broker does not answer

**Problem.** The program sends an order and no answer comes. Send again, and the position may be doubled. Do nothing, and
an unknown position may be open.

**What I did.** The program treats silence as "unknown". It never sends again until it has searched the broker's records. To test this,
I hid broker replies on purpose during a simulated run of seven years.

| | Result |
|---|---:|
| Hidden replies | 1,287 |
| Order found without sending again | **1,287** |
| Duplicate orders | **0** |

| Before every release | Result |
|---|---:|
| Seven-year run, old version against new version | 16,985 deal records, byte for byte identical |
| Automated checks of order state, storage, matching, database, log and alerts | 160 of 160 pass |

**Try the idea yourself.** [lost-reply-lab](https://github.com/mehran-hashemi-quant/lost-reply-lab) is a small public version, written from scratch: a fake broker with six kinds of
faults, crashes at any step, and three clients. The naive one buys too much in 2,346 of 20,000 orders. The safe one never does.

**What I learned.** Error handling cannot be tested by waiting for errors. You have to cause them.

**Limits.** Simulated faults in a tester, not a real outage. A broker that executes *very* late can still defeat any client;
the lab shows exactly when.
