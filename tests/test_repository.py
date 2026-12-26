import re
import sys
import zipfile
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import build_studies  # noqa: E402
import flow_study  # noqa: E402


def make_file(tmp_path, header=True, drop=None, flip=None, lag=0):
    """Synthetic trades: 60 bars of 20 trades; price follows the flow of `lag` bars ago."""
    rng = np.random.default_rng(3)
    flow = rng.normal(0, 1, 60)
    price, rows, n = 4000.0, [], 1
    for bar in range(60):
        price += flow[bar - lag] if bar >= lag else 0
        for k in range(20):
            rows.append([n, f"{price:.2f}", f"{abs(flow[bar]):.3f}", n, n, bar * 300_000 + k * 1000, str(flow[bar] < 0).lower()])
            n += 1
    if drop:
        del rows[drop]
    if flip:
        rows[flip][5] -= 5000
    lines = [",".join(map(str, r)) for r in rows]
    if header:
        lines.insert(0, "agg_trade_id,price,quantity,first_trade_id,last_trade_id,transact_time,is_buyer_maker")
    path = tmp_path / "XAUUSDT-aggTrades-2020-01.zip"
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("x.csv", "\n".join(lines) + "\n")
    return path


@pytest.mark.parametrize("header", [True, False])
def test_clean_file(tmp_path, header):
    quality, bars = flow_study.scan(make_file(tmp_path, header))
    assert quality == {"rows": 1200, "id_gaps": 0, "time_backwards": 0} and len(bars) == 60


def test_missing_trade_and_time_error_are_found(tmp_path):
    quality, _ = flow_study.scan(make_file(tmp_path, drop=500, flip=900))
    assert quality == {"rows": 1199, "id_gaps": 1, "time_backwards": 1}


def test_chunks_do_not_change_the_answer(tmp_path, monkeypatch):
    path = make_file(tmp_path, drop=500)
    whole = flow_study.scan(path)
    read = flow_study.read_chunks
    monkeypatch.setattr(flow_study, "read_chunks", lambda p: read(p, rows=37))
    parts = flow_study.scan(path)
    assert whole[0] == parts[0] and np.allclose(whole[1], parts[1])


def test_same_bar_and_next_bar_are_not_mixed_up(tmp_path):
    same, following = flow_study.correlations(flow_study.scan(make_file(tmp_path, lag=0))[1])
    assert same > 0.99 and abs(following) < 0.4
    same, following = flow_study.correlations(flow_study.scan(make_file(tmp_path, lag=1))[1])
    assert abs(same) < 0.4 and following > 0.99


def test_study_list_is_up_to_date():
    text = build_studies.render()
    assert (ROOT / "STUDIES.md").read_text(encoding="utf-8") == text
    count = re.search(r"(\d+) studies and checks", text).group(1)
    assert f"{count} studies and checks" in (ROOT / "README.md").read_text(encoding="utf-8")


def test_links_inside_the_repository_work():
    broken = []
    for page in ROOT.rglob("*.md"):
        for link in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
            target = link.split("#")[0]
            outside = link.startswith("http") or "actions/" in link or "backtest-luck-test" in link or "lost-reply-lab" in link
            if target and not outside and not (page.parent / target).exists():
                broken.append((page.name, link))
    assert not broken
