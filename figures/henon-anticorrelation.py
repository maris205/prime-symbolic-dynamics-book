"""Figure 11.20.1. Natural-origin ranks and two exact variance comparisons."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from henon_anticorrelation import LEVELS, X, origin_blocks, variance_experiment


def draw():
    ordered, plain = origin_blocks(16)[16]
    exchange, independent = variance_experiment()
    change = (exchange-independent).sum(axis=0)
    chosen = [change.argmin(), change.argmax()]
    fonts = {f.name for f in font_manager.fontManager.ttflist}
    font = next((f for f in ("Noto Sans CJK SC", "Source Han Sans SC",
                             "Microsoft YaHei", "SimHei") if f in fonts), None)
    if font:
        plt.rcParams["font.family"] = [font, "DejaVu Sans"]

    def tr(cn, en):
        return cn if font else en

    ink, grey, grid = "#102E45", "#50687A", "#D8E2E8"
    blue, coral = "#3359A5", "#BE481F"
    plt.rcParams.update({"font.size": 11, "text.color": ink, "axes.labelcolor": ink,
                         "xtick.color": grey, "ytick.color": grey, "axes.titlecolor": ink,
                         "axes.unicode_minus": False})
    fig = plt.figure(figsize=(13, 6.6), facecolor="white")
    fig.text(.5, .916, tr("二元交换怎样改变角格和计数方差？",
                          "How do binary exchanges affect ranks and count variance?"),
             size=21, weight="bold", ha="center")
    fig.lines.append(Line2D([.454, .454], [.087, .841], lw=1, color=grid,
                            transform=fig.transFigure))
    fig.text(.232, .813, tr("自然原点 · 16 行的两种排序",
                           "Natural origin · Two orderings of 16 rows"),
             size=14, weight="bold", ha="center")
    fig.text(.735, .813, tr("公平交换 · 8 行计数的分层方差",
                           "Fair exchanges · Variance by level for 8 rows"),
             size=14, weight="bold", ha="center")

    left = fig.add_axes([.081, .208, .302, .537])
    left.set(xlim=(15.5, 31.5), ylim=(-.5, 15.5), aspect="equal")
    rows = np.arange(16, 32)
    left.set_xticks(rows)
    left.set_yticks(np.arange(16))
    left.set_xlabel(tr("位置 n", "Position n"))
    left.set_ylabel(tr("角格中点秩 r", "Midpoint rank r"))
    left.tick_params(length=0, labelsize=9)
    for j in range(17):
        color, lw = ("#97B3C4", 1.25) if j % 4 == 0 else (grid, .55)
        left.axvline(15.5+j, color=color, lw=lw)
        left.axhline(j-.5, color=color, lw=lw)
    for s in left.spines.values():
        s.set_color("#97B3C4")
    left.scatter(rows, plain, s=125, ec=blue, fc="white", lw=1.85,
                 zorder=3, label=tr("按 n 排序", "By n"))
    left.scatter(rows, ordered, s=44, color=coral, lw=0,
                 zorder=4, label=tr(r"按 $(-\eta_n,n)$ 排序", r"By $(-\eta_n,n)$"))
    left.legend(loc="upper center", bbox_to_anchor=(.5, -.154), ncol=2,
                frameon=False, handletextpad=.36, columnspacing=2)

    right = fig.add_axes([.524, .249, .422, .39])
    right.set(xlim=(-.6, 6.6), ylim=(0, 200))
    right.set_yticks(np.arange(0, 201, 50))
    right.set_ylabel(tr("64 × 该层方差", "64 × level variance"), labelpad=8)
    right.set_axisbelow(True)
    right.grid(axis="y", color=grid, lw=.85)
    right.axvline(3, color=grid, lw=1)
    for s in right.spines.values():
        s.set_visible(False)
    right.tick_params(length=0, pad=6)
    ticks = np.array([0, 1, 2, 4, 5, 6])
    right.set_xticks(ticks, [rf"$D={d}$" for d in LEVELS]*2)
    for values, offset, color, label in (
            (independent, -.186, blue, tr("独立中点", "Independent midpoints")),
            (exchange, .186, coral, tr("公平交换", "Fair exchanges"))):
        heights = values[:, chosen].T.ravel()
        bars = right.bar(ticks+offset, heights, width=.33, color=color, label=label)
        right.bar_label(bars, padding=3, size=10, color=color)
    for i, t in enumerate(chosen):
        xpos = (1.6 + 4*i)/7.2
        right.text(xpos, 1.235, rf"$X={X[t]}$", transform=right.transAxes,
                   ha="center", fontsize=13)
        before, after = independent[:, t].sum(), exchange[:, t].sum()
        right.text(xpos, 1.104, tr("总方差  ", "Variance  ") +
                   rf"$ {before}/64\;\to\;{after}/64$", transform=right.transAxes,
                   ha="center", fontsize=11, color=grey)
    right.legend(loc="upper center", bbox_to_anchor=(.5, -.205), ncol=2,
                 frameon=False, handlelength=1.2, handletextpad=.55, columnspacing=2)
    fig.text(.735, .065, tr("枚举 4,096 种交换方案，取总方差下降和上升最多的两个阈值。",
                            "All 4,096 assignments. Largest decrease and increase in total variance."),
             ha="center", size=10.3, color=grey)

    fig.savefig(Path(__file__).with_suffix(".png"), dpi=145)
    plt.close(fig)


if __name__ == "__main__":
    draw()
