# How a study works here

| Step | Rule | Why |
|---|---|---|
| 1. Data | Count rows, gaps, duplicates and time order. Store a checksum | [Note 04](notes/04-order-book.md): the order book was not real |
| 2. Cost | Work out what the idea must earn before testing it | [Note 05](notes/05-cost-and-speed.md) |
| 3. Plan | Write the question, the periods and the pass rule before the result. In the later studies the plan was stored with a checksum | The result must not choose the rule |
| 4. Search | Count every variant, also the failed ones | [Note 01](notes/01-rejecting-the-best.md) |
| 5. Controls | Random prices, shifted days, a random walk, or the same search on noise | [Note 07](notes/07-price-levels.md) |
| 6. Second period | Choose on the first period, check once on the next | [Note 12](notes/12-risk-rules.md) |
| 7. Second program | Repeat the key calculation with separate code and compare case by case | [Note 02](notes/02-look-ahead.md) |
| 8. Power | Plant a known edge and see whether the test finds it | [Note 03](notes/03-how-many-trades.md) |
| 9. Decision | **Accepted**, **rejected** or **not enough data**. The last two are never mixed | |
| 10. Lock | Twenty of the 68 tick days are still unopened, for one final test | You can only be surprised once |

Early studies did not follow all ten steps. The steps were added as [mistakes](MISTAKES.md) showed that they were needed.

## Data

| Source | Size | Published here? |
|---|---|---|
| Broker quotes for gold (XAUUSD) | 37,525,697 ticks, 68 days, checksum per day | No, broker data |
| One-minute bars | about 9.4 years | No, broker data |
| Exchange trades (Binance XAUUSDT) | 99,143,519 trades, ten months | Public: [script and row counts](notes/08-order-flow.md) |

**R** means profit divided by the money at risk in that trade. **t** measures how far an average is from zero compared with its noise;
errors are counted by day where trades overlap.
