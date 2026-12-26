"""Writes STUDIES.md from data/studies.csv."""
import csv
from itertools import groupby
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INTRO = """# Every study, failed ones included

{n} studies and checks, grouped by topic. One line can hold one test or millions of runs.

**Evidence** says what stands behind a line. *Result file*: a stored result file or report.
*Project log*: the result was written down during the work, but I have not checked it again against the raw output for this page.
"""


def render():
    with open(ROOT / "data" / "studies.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    out = [INTRO.format(n=len(rows))]
    for group, items in groupby(rows, key=lambda r: r["group"]):
        out += [f"\n## {group}\n", "| # | Study | Size | What came out | Decision | Evidence |", "|---:|---|---|---|---|---|"]
        for r in items:
            study = r["study"]
            if r["note"]:
                path = "MISTAKES.md" if r["note"].startswith("..") else f"notes/{r['note']}.md"
                study = f"[{study}]({path})"
            out.append(f"| {r['no']} | {study} | {r['scale'] or '–'} | {r['result']} | {r['decision']} | {r['evidence']} |")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    (ROOT / "STUDIES.md").write_text(render(), encoding="utf-8")
