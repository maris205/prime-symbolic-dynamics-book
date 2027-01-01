"""Finite moving layer schedules and direct short-period phase sums."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from synchronous_focus import bundle, schedule, SIZES, POWERS

INK, GRAY, GRID = "#102e43", "#476074", "#d9e4ea"
RUST, TEAL = "#b84312", "#00705b"


def label(fig, x, y, msg, size=11, color=INK, bold=False):
    fig.text(x, y, msg, ha="center", va="center", size=size, color=color,
             weight="bold" if bold else "normal")


def axes(fig, center, titles, labels):
    title, note, axis, bottom = titles
    label(fig, center, .771, title, 14, bold=True)
    label(fig, center, .708, note, color=GRAY)
    label(fig, center, .126, axis, color=GRAY)
    label(fig, center, .051, bottom, bold=True)
    ax = fig.add_axes([center-.102, .224, .23, .401])
    ax.spines[["left", "top", "right"]].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(which="both", length=0, pad=7, colors=GRAY, labelsize=10)
    ax.grid(axis="y", color=GRID)
    ax.set_axisbelow(True)
    ax.set_xticks(np.arange(len(labels)), labels)
    ax.set_xlim(-.42, len(labels)-.58)
    return ax


def series(ax, x, y, color, shape="o"):
    ax.plot(x, y, shape+"-", color=color, lw=2, ms=7, markeredgecolor="white",
            markeredgewidth=.8)


def main():
    fonts = {f.name for f in font_manager.fontManager.ttflist}
    family = next((f for f in ("Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei",
                               "SimHei", "PingFang SC") if f in fonts), "DejaVu Sans")
    plt.rcParams.update({"font.family": [family, "DejaVu Sans"], "text.color": INK,
                         "font.size": 11, "axes.unicode_minus": False})
    fig = plt.figure(figsize=(17.5, 7), facecolor="white")
    label(fig, .5, .938, "同一个高度窗中，第一对波能被多少个后层同时抵消？", 19, bold=True)
    label(fig, .5, .869, "左图使用实际素数乘积安排接收层。中、右图另用小周期表逐列求和，检查相位与能量。", color=GRAY)
    for x in (.333, .667):
        fig.add_artist(Line2D([x, x], [.039, .818], transform=fig.transFigure, color=GRID))
    H, switches, *_ = np.array([schedule(p) for p in POWERS]).T
    ax = axes(fig, .165, ("全窗接收数与换层数", "相邻两层共享同一短周期",
              r"目标层号的对数 $\log_2 r$", "每次交接都保持总数不变。"), POWERS)
    x = np.arange(len(POWERS))
    ax.set(ylim=(0, 540), yticks=range(0, 501, 100))
    series(ax, x, H, TEAL)
    series(ax, x, switches, RUST, "s")
    ax.text(.1, 348, "同时接收", color=TEAL)
    ax.text(2.25, 31, "窗内换层", color=RUST)
    ax.text(4.93, 514, "484", color=TEAL, ha="center")
    ax.text(4.93, 274, "242", color=RUST, ha="center")

    residual, second, energy = np.array([bundle(n) for n in SIZES]).T
    ax = axes(fig, .5, ("两对角频率的偏差", "第一对与零比较，第二对与一比较",
              r"同时加入的短表数 $H$", "第一对接近零，第二对仍接近一。"), SIZES)
    ax.set(yscale="log", ylim=(1.e-7, 1.e-3))
    x = np.arange(len(SIZES))
    series(ax, x, residual, TEAL)
    series(ax, x, second, RUST, "s")
    ax.text(.05, 1.65e-4, r"$|Z_{+,1}|$", color=TEAL)
    ax.text(2.42, 4.2e-7, r"$|Z_{+,2}-1|$", color=RUST)

    ax = axes(fig, .833, ("邻近角阶的能量", r"只计 $0\leq l-K\leq H^2/4$ 和空间 $1/K$",
              r"同时加入的短表数 $H$", "合并前的邻近能量随表数增长。"), SIZES)
    ax.set(ylim=(0, 8), yticks=range(0, 9, 2))
    ax.bar(x, energy, width=.52, color=TEAL)
    for pos, val in zip(x, energy):
        ax.text(pos, val+.21, f"{val:.2f}", ha="center", color=INK)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=108)
    plt.close(fig)


if __name__ == "__main__":
    main()
