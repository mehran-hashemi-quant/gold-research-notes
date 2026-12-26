# 04 · The order book that was not an order book

**Question.** My broker shows twelve levels of market depth. Can it be used for order-flow research?

**What I did.** I recorded it live for 30 minutes: 13,280 changed snapshots.

| Check | Result |
|---|---|
| Volumes at the six levels of each side | 100 / 150 / 250 / 500 / 1,000 / 18,000 |
| Same ladder on both sides | 98.3% of snapshots |
| Buy volume against sell volume | exactly balanced in every snapshot |

**Decision.** Not usable. The volumes are a fixed ladder, not waiting orders. Any "imbalance indicator" on this feed would
show nothing but its own formula.

**What I did instead.** Real order flow needs real trades, so I moved to public exchange data: 99,143,519 gold trades
that show which side was aggressive. See [note 08](08-order-flow.md).

**What I learned.** Half an hour of checking the data saved weeks of modelling it. Two more facts about the
same feed came from the same habit: it never sends more than about 13 quotes a second, and its spread stops at exactly
90 points. Both would look like market behaviour if you did not know.

**Limits.** One window of 30 minutes on one broker feed. The level *prices* were uneven in 64% of the snapshots. I found no useful
signal in them, but half an hour cannot exclude a small one.
