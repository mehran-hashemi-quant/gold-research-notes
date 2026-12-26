# Mistakes I found in my own work

A research project without this page has either been lucky or has not looked. Each line is a real error, how it was caught, and what
changed because of it.

| # | What was wrong | How I found it | Effect | What I do now |
|---:|---|---|---|---|
| 1 | A session high and low was used before the session was over | Signal-by-signal comparison with MetaTrader 5: 60 of 400 signals existed only in my code | Five "confirmed" strategies disappeared | Compare trade by trade before looking at profit |
| 2 | A filter used the median spread of the full day, including the future | Reading the whole code again because of error 1 | Discovery passes fell from 24 to 17 | One error found means the whole file is read again |
| 3 | My "random price" control knew the range in advance | A computer-made random walk also showed the effect | A discovery was withdrawn | Every level study includes a random walk |
| 4 | Commission was assumed to be zero | Checking the account type | True cost $0.19, not $0.12. The rejected ideas stayed rejected | Costs are checked first |
| 5 | A control group contained the move that it was compared with | Re-examination of all early studies | "Worse than random" was wrong; the truth is "no effect" | Controls are tested like strategies |
| 6 | One feature had outliers up to 570 million | The same re-examination | Recalculated with ranks; the conclusion stayed | Look at the extremes of every feature |
| 7 | Exchange volume grew five times during the year, and my forecast treated it as constant | The added data made the forecast *worse* | Volume is now measured against its own recent average. The gain is small and needs new data to confirm | Changes made after a result are labelled as such |
| 8 | An audit note said that all code had been checked, but only one study had been run again | Reading my own note critically | The note was replaced and the code was read | "Checked" must say what was checked, and how |
| 9 | Two summary runs included twelve days that were meant to stay locked | The re-examination | The decisions had used earlier years only, and the affected 2026 test was repeated without those days | The date limit is in the code, not in my memory |
| 10 | The live recorder lost 2 of 26,123 ticks in one hour | Comparison with the server history | Both were lost while reconnecting | A recorder is not called complete until it is compared |
| 11 | A finished order number could be reused with another volume ([lost-reply-lab](https://github.com/mehran-hashemi-quant/lost-reply-lab)) | A test written for this repository | Fixed before publication | Tests also try wrong use |

## How the method changed

```mermaid
flowchart LR
    A["Large searches<br/>14,000+ versions"] --> B["Corrected for the<br/>number of tests<br/>15,660 hypotheses"]
    B --> C["Plan and pass rule<br/>fixed before results"]
    C --> D["Second implementation<br/>finds look-ahead"]
    D --> E["Random prices and<br/>random walk as controls"]
    E --> F["Planted edges:<br/>can the test see one?"]
    F --> G["The whole search is<br/>repeated on noise"]
```

Every step was added because something had gone wrong without it.
