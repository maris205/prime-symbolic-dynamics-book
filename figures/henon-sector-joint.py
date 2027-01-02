"""Cyclic arc discrepancy and all-positive-frequency proxies for §11.68."""
from argparse import ArgumentParser
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyBboxPatch
import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from sector_joint import C, H, COLORS, labels, arc_curve, compute, check

INK, GRAY, GRID = "#123046", "#456177", "#d9e4ec"
TEAL, RUST = "#006953", "#b34418"


def draw(rows):
    faces = {font.name for font in font_manager.fontManager.ttflist}
    face = next((s for s in ["Noto Sans CJK SC", "Source Han Sans SC",
                             "Microsoft YaHei", "SimHei", "PingFang SC"]
                 if s in faces), "DejaVu Sans")
    plt.rcParams.update({"font.family": [face, "DejaVu Sans"], "text.color": INK,
                         "font.size": 11, "axes.unicode_minus": False})
    fig = plt.figure(figsize=(17.6, 7.1), facecolor="white")

    def label(x, y, msg, size=11, color=INK, bold=False):
        fig.text(x, y, msg, ha="center", va="center", fontsize=size,
                 color=color, weight="bold" if bold else "normal")

    def box(x, width, height=.373):
        ax = fig.add_axes([x, .238, width, height])
        ax.spines[:].set_visible(False)
        ax.tick_params(which="both", colors=GRAY, length=0, pad=6, labelsize=10)
        ax.grid(axis="y", color=GRID, lw=.9)
        ax.set_axisbelow(True)
        return ax

    label(.5, .931, "共用基础角时，扇区怎样排才省代价？", 19, bold=True)
    label(.5, .858,
          rf"$H=3C={H}$，$C={C}$。同色扇区复用同一张表。图中代价按全部正空间频率计算，只用于比较着色方案。", 12, GRAY)
    for x in (.329, .66):
        fig.add_artist(Line2D([x, x], [.049, .79], color=GRID, transform=fig.transFigure))
    for x, title in [(.165, "五色轮排的短弧偏差"), (.494, "整数行与分数行的代价"),
                     (.831, "色数和各色份额相同，次序不同")]:
        label(x, .737, title, 14, bold=True)

    # Show the first 20 actual sectors.  The arc averages use all H starts.
    palette = [TEAL, "#e5923b", "#2879a0", "#735198", "#bc4f39"]
    for h in range(20):
        fig.add_artist(FancyBboxPatch((.041 + h*.01245, .649), .0111, .031,
                                     boxstyle="round,pad=0,rounding_size=0.002",
                                     linewidth=0, facecolor=palette[h % 5],
                                     transform=fig.transFigure))
    ax = box(.054, .24, .354)
    t = np.arange(21)
    arc = arc_curve(labels(5))[t]
    ax.plot(t, arc, color=TEAL, marker="o", ms=5.4, lw=2.1)
    ax.scatter(t[::5], arc[::5], edgecolor=TEAL, facecolor="white", lw=1.7, s=45, zorder=3)
    ax.set(xlim=(-.65, 20.65), ylim=(-.06, 1.37), xticks=t[::5],
           yticks=[0, .4, .8, 1.2])
    label(.165, .14, r"横轴为弧长 $t$，纵轴为各色计数偏差平方和的起点均值。", 10.35, GRAY)
    label(.165, .067, rf"接缝使五格弧仍有微小偏差，均值为 {arc[5]:.5f}。", 10.55, TEAL, True)

    label(.425, .66, r"●   $C\mid j$ 的代价", 11, TEAL, True)
    label(.56, .66, r"◆   $C\nmid j$ 的代价", 11, RUST, True)
    ax = box(.382, .252)
    x = np.arange(len(rows))
    ax.set_yscale("log")
    ax.plot(x, [r["I"] for r in rows], color=TEAL, marker="o", ms=6, lw=2.1)
    ax.plot(x[1:], [r["F"] for r in rows[1:]], color=RUST, marker="D", ms=5.6, lw=2.1)
    ax.text(.06, 36, "单色时分数行代价为零", color=RUST, fontsize=10)
    ticks = [.05, .2, 1, 5, 20, 80]
    ax.set(xlim=(-.4, 7.4), ylim=(.032, 110), xticks=x, xticklabels=COLORS,
           yticks=ticks, yticklabels=ticks)
    label(.494, .14, r"横轴为轮排色数 $L$，纵轴取对数。", 10.55, GRAY)
    label(.494, .067, f"37 色时，两项代价分别为 {rows[-1]['I']:.4f} 和 {rows[-1]['F']:.2f}。",
          10.55, TEAL, True)

    label(.763, .66, "●   逐个轮排", 11, TEAL, True)
    label(.899, .66, "◆   同色相连", 11, RUST, True)
    ax = box(.72, .249)
    ax.set_yscale("log")
    x = x[1:]
    lo = [r["B"] for r in rows[1:]]
    hi = [r["runs"] for r in rows[1:]]
    ax.vlines(x, lo, hi, lw=3.1, color="#bfd4dc")
    ax.scatter(x, lo, marker="o", s=48, color=TEAL, zorder=3)
    ax.scatter(x, hi, marker="D", s=43, color=RUST, zorder=3)
    ticks = 10.**np.arange(0, 7, 2)
    ax.set(xlim=(.6, 7.4), ylim=(.85, 4.2e6), xticks=x, xticklabels=COLORS[1:],
           yticks=ticks, yticklabels=["1", "100", "1 万", "100 万"])
    label(.831, .14, r"横轴为色数 $L$，纵轴为两项之和，取对数。", 10.55, GRAY)
    label(.831, .067, f"五色时，同色相连的代价约为轮排的 {hi[1]/lo[1]/1e4:.1f} 万倍。",
          10.55, TEAL, True)

    fig.savefig(Path(__file__).with_suffix(".png"), dpi=120)
    plt.close(fig)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check and not __debug__:
        parser.error("run --check without -O")
    data = compute()
    if args.check:
        check(data)
    draw(data)
