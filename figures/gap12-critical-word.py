"""Plot the central threshold and the conditional contrast from the §6.11 bounds."""

from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from gap12_critical_word import SWITCH, WORD_SPLIT, calendar_blocks, critical_data, tenth_edge
from gap12_inverse_certificate import UNIT, ZERO, geometry


INK = "#1e3848"
TEAL = "#047b70"
RUST = "#ab4b26"
SLATE = "#657b88"


def midpoint(box):
    return (box.lo + box.hi) / (2 * UNIT)


def curves():
    records = []
    width = 2500
    for n, u, data, split in calendar_blocks(width):
        shape = geometry(u)
        minimum, _ = critical_data(ZERO, u)
        records.append(((n + width / 2) / 1e4, midpoint(minimum), midpoint(shape.edges[15]),
                        midpoint(tenth_edge(u)),
                        100 * midpoint(data.contrast), 100 * midpoint(split[2]),
                        100 * midpoint(shape.excess)))
    return np.asarray(records).T


def draw():
    available = {f.name for f in font_manager.fontManager.ttflist}
    preferred = ("Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei", "SimHei")
    font = next((name for name in preferred if name in available), None)
    if font:
        plt.rcParams["font.family"] = [font, "DejaVu Sans"]
    x, center, edge, split, overall, outside, fresh = curves()
    fig, (upper, lower) = plt.subplots(2, 1, figsize=(9.4, 5.95), sharex=True)
    fig.subplots_adjust(left=.104, right=.964, bottom=.122, top=.86, hspace=.25)
    title = "四个正号限定的起点与十二步返回" if font else "Four positive signs and a twelve-step return"
    fig.suptitle(title, y=.968, color=INK, fontsize=17)
    switch = SWITCH / 1e4
    second = WORD_SPLIT / 1e4
    for ax in (upper, lower):
        ax.set_xlim(400, 500)
        ax.set_xticks([400, 425, 450, 475, 500])
        ax.tick_params(colors=INK, length=3, labelsize=9.5)
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#dde4e7", linewidth=.7)
        ax.axvline(switch, color=SLATE, linewidth=1, linestyle=(0, (3, 3)))
        for key, spine in ax.spines.items():
            spine.set_visible(key in ("bottom", "left"))
            spine.set_color("#8fa2ab")
    upper.annotate(r"$n=4\,250\,736$", (switch, 1.025), xycoords=("data", "axes fraction"),
                   ha="center", va="bottom", color=INK, fontsize=10)
    upper.axvline(second, color=SLATE, linewidth=1, linestyle=(0, (3, 3)))
    upper.annotate(r"$n=4\,672\,435$", (second, 1.025), xycoords=("data", "axes fraction"),
                   ha="center", va="bottom", color=INK, fontsize=10)
    upper.set_ylim(.286, .31)
    upper.set_yticks([.29, .295, .30, .305, .31])
    upper.set_ylabel(r"$y=-x_n$", color=INK, labelpad=9)
    upper.fill_between(x, center, edge, where=edge > center, interpolate=True, color="#c1e8df")
    upper.fill_between(x, center, split, where=split > center, interpolate=True, color="#f7d19f")
    upper.plot(x, center, color=INK, lw=2.0)
    upper.plot(x, edge, color=RUST, lw=1.8)
    upper.plot(x, split, color="#98601e", lw=1.3, linestyle=(0, (5, 3)))
    upper.text(497, .303, "十二步变号边界" if font else "Twelve-step boundary",
               ha="right", color=RUST, fontsize=10)
    upper.text(403, .2952, "十步变号边界" if font else "Ten-step boundary",
               color="#845015", fontsize=10)
    upper.text(405, .2874, "临界轨道给出的下界" if font else "Critical-orbit minimum",
               color=INK, fontsize=10)
    upper.annotate("", xy=(457, np.interp(457, x, center)), xytext=(423, .2888),
                   arrowprops=dict(arrowstyle="->", color=INK, lw=1))
    upper.text(481, .2972, r"$x_{n+10}<0$", color=TEAL, ha="center", fontsize=10)
    upper.text(492, .2912, r"$x_{n+10}>0$", color="#764307", ha="center", fontsize=9.5)
    lower.set_ylim(5.2, 12.25)
    lower.set_yticks([6, 8, 10, 12])
    lower.set_ylabel("概率差（百分点）" if font else "Contrast (pp)", color=INK, labelpad=11)
    lower.set_xlabel(r"观测时刻 $n$（万）" if font else r"Observation time $n\,/\,10^4$",
                     color=INK, labelpad=7)
    lower.plot(x, overall, color=TEAL, lw=2.4)
    lower.plot(x, outside, color=INK, lw=1.9)
    lower.plot(x, fresh, color=SLATE, lw=1.6, linestyle=(0, (4, 3)))
    lower.text(405, 9.25, "均匀初值前推十二步" if font else "Twelve-step history",
               color=TEAL, fontsize=10)
    lower.text(497, 6.94, "剔除四正号分支" if font else "Outside the branch",
               color=INK, ha="right", fontsize=10)
    lower.text(403, 5.36, "条件区间均匀基准" if font else "Uniform conditional interval",
               color=SLATE, fontsize=9.5)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=170, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw()
