"""Draws every figure of the notes from the CSV files in data/."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INK, MUTED, GRID, GREY, BLUE = "#1a1a19", "#6b6a64", "#e8e6df", "#c0beb6", "#2a62c9"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK, "axes.edgecolor": GRID,
                     "xtick.color": MUTED, "ytick.color": MUTED, "axes.labelcolor": MUTED})


def table(name):
    return pd.read_csv(ROOT / "data" / f"{name}.csv")


def start(title, size=(9, 4.2)):
    fig, ax = plt.subplots(figsize=size)
    ax.set_title(title, loc="left", weight="bold", fontsize=13, pad=14)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(length=0)
    ax.set_axisbelow(True)
    return fig, ax


def save(fig, name):
    fig.tight_layout()
    fig.savefig(ROOT / "images" / f"{name}.png", dpi=150, facecolor="white")
    plt.close(fig)


def order_flow():
    d = table("flow_by_month")
    fig, ax = start("Order flow explains the move that is happening, not the next one")
    x = np.arange(len(d))
    ax.bar(x, d.same_bar, width=0.55, color=BLUE)
    ax.plot(x, d.next_bar, "o", ms=8, color=INK, mec="white", mew=1.5)
    ax.axhline(0, color=MUTED, lw=1)
    ax.set_xticks(x, ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct"])
    ax.set_ylabel("correlation with buy minus sell volume")
    ax.set_ylim(-0.1, 0.78)
    ax.grid(axis="y", color=GRID, lw=0.8)
    ax.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=BLUE), plt.Line2D([], [], marker="o", ls="", ms=8, color=INK)],
              labels=["same 5 minutes", "next 5 minutes"], frameon=False, loc="upper right", ncols=2)
    save(fig, "order_flow")


def cost():
    d = table("cost_by_horizon")
    fig, ax = start("The spread eats fast trades")
    bars = ax.bar(d.horizon, d.spread_share_of_move * 100, width=0.6, color=[BLUE if s >= 0.24 else GREY for s in d.spread_share_of_move])
    ax.bar_label(bars, fmt="%.0f%%", padding=4, color=INK, weight="bold")
    ax.set_yticks([])
    ax.set_ylim(0, 57)
    ax.set_xlabel("time the trade is held")
    ax.text(0.99, 0.9, "median spread as a share\nof the median price move", transform=ax.transAxes, ha="right", va="top", color=MUTED)
    save(fig, "cost")


def levels():
    d = table("price_levels")
    fig, ax = start("A level that “works 60% of the time” is not special", (9, 3.6))
    bars = ax.barh(d.level, d.bounced_small_pct, height=0.55, color=[BLUE, GREY, GREY, GREY])
    ax.bar_label(bars, fmt="%.1f%%", padding=5, color=INK, weight="bold")
    ax.invert_yaxis()
    ax.set_xlim(0, 70)
    ax.set_xticks([])
    ax.tick_params(axis="y", colors=INK)
    ax.set_xlabel("first touches where price turned back by about $0.70 before going through")
    save(fig, "levels")


def search():
    d = table("search_two_periods")
    top = d.nlargest(len(d) // 100, "t_first_period")
    fig, ax = start("The best 1% of a search, one period later", (9, 5))
    box = d[(d.t_first_period.abs() < 8) & (d.t_second_period.abs() < 8)]
    ax.scatter(box.t_first_period, box.t_second_period, s=7, color=GREY, alpha=0.5, lw=0)
    ax.scatter(top.t_first_period, top.t_second_period, s=26, color=BLUE, edgecolor="white", lw=0.6)
    ax.axhline(0, color=MUTED, lw=1)
    ax.plot([2.05, 3.3], [top.t_second_period.mean()] * 2, color=INK, lw=2)
    ax.annotate(f"best 1%: average t {top.t_first_period.mean():.1f} at first,\n{abs(top.t_second_period.mean()):.1f} one period later",
                (3.3, 0), xytext=(4.0, 3.2), color=INK, weight="bold", va="center",
                arrowprops=dict(arrowstyle="-", color=MUTED))
    ax.set_xlim(-6, 8)
    ax.set_ylim(-6, 5)
    ax.set_xlabel("t score in the first period (used to choose)")
    ax.set_ylabel("t score in the second period")
    save(fig, "search")


def power():
    d = table("power_by_trades").set_index("true_edge_R")
    fig, ax = start("How often my test accepts an edge that I planted myself")
    x = range(4)
    for edge, row in d.iterrows():
        real = edge > 0
        ax.plot(x, row, color=BLUE if real else GREY, lw=2.2, marker="o", ms=7, mec="white", mew=1.2)
        ax.text(3.08, row.iloc[-1], f"{edge:+.2f} R" + ("" if real else " (a loser)"), va="center", color=INK)
    ax.set_xticks(x, ["100", "200", "400", "1,000"])
    ax.set_xlim(-0.15, 3.75)
    ax.set_ylim(-4, 105)
    ax.set_xlabel("trades")
    ax.set_ylabel("accepted, % of 400 runs")
    ax.grid(axis="y", color=GRID, lw=0.8)
    save(fig, "power")


def demo():
    d = table("demo_vs_backtest_gaps")
    fig, ax = start("98 demo entries against the backtest: time difference", (9, 3))
    bars = ax.barh(d.gap, d.entries, height=0.55, color=[BLUE, GREY, GREY, GREY])
    ax.bar_label(bars, padding=5, color=INK, weight="bold")
    ax.invert_yaxis()
    ax.set_xticks([])
    ax.set_xlim(0, 92)
    ax.tick_params(axis="y", colors=INK)
    save(fig, "demo")


if __name__ == "__main__":
    for draw in (order_flow, cost, levels, search, power, demo):
        draw()
