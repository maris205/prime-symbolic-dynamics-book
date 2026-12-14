"""Figure 11.8.1. The same limiting profile with two different slope samples.

The two finite curves come from the quadratic pulse experiment.  For
R=N/n the level is R^2 J_N and the grid slope is R g_N.  Thus g_N
is compared with f(R)/R away from the atom, where f=F'_+.
"""

from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from atomic_spectral_profile import sample


INK, TEAL, RUST = "#1e3848", "#047b70", "#ab4b26"
N = 2**18


def draw(after, before):
    available = {font.name for font in font_manager.fontManager.ttflist}
    preferred = ("Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei", "SimHei")
    chinese = next((name for name in preferred if name in available), None)
    if chinese:
        plt.rcParams["font.family"] = [chinese, "DejaVu Sans"]

    def label(zh, en):
        return zh if chinese else en

    fig, (left, right) = plt.subplots(1, 2, figsize=(12.4, 5.9))
    fig.subplots_adjust(left=.077, right=.975, bottom=.147, top=.733, wspace=.257)
    fig.suptitle(label("同一极限谱和曲线在原子两侧的斜率",
                       "One limiting spectral sum, two slopes at the atom"),
                 y=.971, color=INK, fontsize=17)
    for ax in (left, right):
        ax.set_axisbelow(True)
        ax.grid(color="#dde4e7", linewidth=.65)
        ax.tick_params(colors=INK, length=3, labelsize=10)
        for key, spine in ax.spines.items():
            spine.set_visible(key in ("left", "bottom"))
            spine.set_color("#8fa2ab")

    left.set_title(label("归一化谱和", "Normalized spectral sum") + r"  $n=2^{18}$",
                   color=INK, fontsize=12, pad=11)
    left.set_xlabel(label("尺度", "Scale") + r"  $R=N/n$", color=INK, fontsize=11, labelpad=6)
    left.set_ylabel(r"$F_n(R)=R^2J_N$", color=INK, fontsize=12, labelpad=6)
    left.set_xlim(.837, 1.163)
    left.set_xticks([.84, .92, 1, 1.08, 1.16])
    left.set_ylim(.17, .356)
    left.set_yticks([.18, .22, .26, .30, .34])
    right.set_title(label("放大原子附近的相邻谱和读数",
                          "Adjacent statistic near the atom"),
                    color=INK, fontsize=12, pad=11)
    right.set_xlabel(label("尺寸偏移", "Section offset") + r"  $N-n$",
                     color=INK, fontsize=11, labelpad=6)
    right.set_ylabel(r"$g_N$", color=INK, fontsize=12, labelpad=6)
    right.set_xlim(-1540, 1540)
    right.set_xticks(np.arange(-1500, 1501, 500))
    right.set_ylim(.26, .74)
    right.set_yticks(np.arange(.30, .71, .1))
    right.axvline(0, color="#8fa2ab", lw=1)

    sizes = np.arange(round(.837*N), round(1.163*N)+1)
    r = sizes/N
    offsets = np.arange(-1540, 1541)
    handles = []
    for (moment, adjacent), color, title, dy in [
        (after, TEAL, label(r"脉冲位于 $2^k$ 之后", r"Pulses after $2^k$"), 16),
        (before, RUST, label(r"脉冲位于 $2^k$ 之前", r"Pulses before $2^k$"), -17),
    ]:
        curve, = left.plot(r, r*r*moment[sizes-1], color=color, lw=2, label=title)
        handles.append(curve)
        right.plot(offsets, adjacent[N+offsets-1], color=color, lw=1.9)
        value = adjacent[N-1]
        right.plot(0, value, "o", color=color, ms=7, mec="white", mew=1, zorder=5)
        right.annotate(r"$g_n=" + f"{value:.5f}" + "$", (0, value),
                       xytext=(0, dy), textcoords="offset points",
                       ha="center", va="center", color=color, fontsize=11,
                       bbox=dict(facecolor="white", edgecolor="none", pad=1.4))

    # On the neighboring dyadic intervals F''=1. Plot the two
    # branches separately so no vertical line joins the two limits.
    for side, slope in ((-1, 2/3), (1, 1/3)):
        delta = np.linspace(0, side*.163, 301)
        ref, = left.plot(1+delta, 5/18+slope*delta+delta**2/2,
                         ls=(0, (4, 3)), color=INK, lw=1.6)
        d = np.linspace(0, side*1540, 101)
        right.plot(d, (slope+d/N)/(1+d/N),
                   ls=(0, (4, 3)), color=INK, lw=1.6)
    ref.set_label(label("理论极限", "Limiting curves") + r"  $F(R),\; f(R)/R$")
    handles.append(ref)
    left.plot(1, 5/18, "o", color=INK, ms=6.8, mec="white", mew=1, zorder=5)
    left.annotate(r"$F(1)=5/18$", (1, 5/18), xytext=(.929, .316),
                  arrowprops=dict(arrowstyle="-", color=INK, lw=.9),
                  ha="center", va="center", fontsize=11, color=INK)
    left.text(.906, .203, r"$F'(1^-)=2/3$", ha="left", color=INK, fontsize=11)
    left.text(1.059, .271, r"$F'(1^+)=1/3$", ha="left", color=INK, fontsize=11)
    fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(.522, .896),
               frameon=False, ncol=3, labelcolor=INK, fontsize=10.5, columnspacing=2.3)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=165, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw(sample(19, 1), sample(19, -1))
