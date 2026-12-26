"""Does order flow show the NEXT move of gold? Runs on Binance's public trade files.

Get the monthly files (free, no account) from data.binance.vision:
    data/futures/um/monthly/aggTrades/XAUUSDT/XAUUSDT-aggTrades-2026-01.zip ... 2026-10.zip
Then:
    python tools/flow_study.py path/to/folder

For each month the script checks the file (row count, missing trade numbers, time running
backwards) and compares the buy-minus-sell volume of each 5-minute bar with
  * the price change of the SAME bar, and
  * the price change of the NEXT bar.
"""
import csv
import sys
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

BAR_MS = 5 * 60 * 1000
NAMES = ["id", "price", "qty", "first", "last", "time", "seller"]
EXPECTED = Path(__file__).resolve().parents[1] / "data" / "exchange_files.csv"


def read_chunks(source, rows=2_000_000):
    """Yield id, price, quantity, time and side. Works with and without a header line."""
    with zipfile.ZipFile(source) as z, z.open(z.namelist()[0]) as f:
        header = 0 if f.peek(20)[:1].isalpha() else None
        yield from pd.read_csv(f, names=NAMES, header=header, usecols=[0, 1, 2, 5, 6], chunksize=rows)


def scan(source):
    """One pass over a file: quality counts and 5-minute bars."""
    count = gaps = backwards = 0
    last_id = last_time = None
    parts = []
    for c in read_chunks(source):
        ids, times = c["id"].to_numpy(), c["time"].to_numpy()
        if last_id is not None:
            ids, times = np.r_[last_id, ids], np.r_[last_time, times]
        gaps += int((np.diff(ids) != 1).sum())
        backwards += int((np.diff(times) < 0).sum())
        count, last_id, last_time = count + len(c), ids[-1], times[-1]
        # "seller" is true when the buyer was waiting, so the seller was the aggressive side
        signed = np.where(c["seller"].astype(str).str.lower() == "true", -c["qty"], c["qty"])
        g = pd.DataFrame({"bar": c["time"] // BAR_MS, "flow": signed, "price": c["price"]}).groupby("bar")
        parts.append(pd.DataFrame({"flow": g["flow"].sum(), "close": g["price"].last()}))
    bars = pd.concat(parts).groupby(level=0).agg({"flow": "sum", "close": "last"})
    return {"rows": count, "id_gaps": gaps, "time_backwards": backwards}, bars


def correlations(bars):
    """Correlation of flow with the move of the same bar and of the next bar."""
    full = bars.reindex(range(bars.index[0], bars.index[-1] + 1))
    flow, move = full["flow"], full["close"].diff()
    return flow.corr(move), flow.corr(move.shift(-1))


def main(folder):
    with open(EXPECTED, newline="") as f:
        expected = {r["month"]: int(r["rows"]) for r in csv.DictReader(f)}
    files = sorted(Path(folder).glob("XAUUSDT-aggTrades-*.zip"))
    if not files:
        raise SystemExit(__doc__)
    print("month        rows  as in the notes  id gaps  time back  same bar  next bar")
    for path in files:
        month = path.stem[-7:]
        q, bars = scan(path)
        same, following = correlations(bars)
        ok = {True: "yes", False: "NO"}[q["rows"] == expected[month]] if month in expected else "-"
        print(f"{month} {q['rows']:>12,}  {ok:>15}  {q['id_gaps']:>7}  {q['time_backwards']:>9}"
              f"  {same:>+8.2f}  {following:>+8.2f}", flush=True)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
