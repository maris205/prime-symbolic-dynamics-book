"""Figure 11.39.1. Two selected harmonics and the full leading variance."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from henon_joint_windows import windows, limit
from henon_joint_profile import profile

INK, GRAY, GRID = "#133149", "#465e73", "#dbe5ec"
GREEN, BLUE, ORANGE = "#08775e", "#2a64a0", "#bb4b24"


def label(fig, x, y, s, size=11, color=INK, bold=False):
    fig.text(x, y, s, va="center", ha="center", color=color,
             size=size, weight="bold" if bold else "normal")


def panel(fig, x, title, unit, xlabel, conclusion):
    label(fig, x, .802, title, 14, bold=True)
    label(fig, x, .738, unit, 11.5, GRAY)
    label(fig, x, .145, xlabel, 11.5, GRAY)
    label(fig, x, .071, conclusion, 11.5, bold=True)
    ax = fig.add_axes([x-.113, .247, .246, .413])
    ax.spines[["left", "top", "right"]].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(length=0, pad=7, colors=GRAY, labelsize=10.5)
    ax.grid(axis="y", color=GRID)
    ax.set_axisbelow(True)
    return ax


def main():
    family = next(f for f in ("Noto Sans CJK SC", "Source Han Sans SC",
                             "Microsoft YaHei", "SimHei", "PingFang SC")
                  if f in {item.name for item in font_manager.fontManager.ttflist})
    plt.rcParams.update({"font.family": [family, "DejaVu Sans"], "font.size": 11,
                         "text.color": INK, "axes.unicode_minus": False})
    fig = plt.figure(figsize=(19, 6.6), facecolor="white")
    label(fig, .5, .922, "让后块的第二谐波追上前块的第一谐波，能抵消多少？", 21, bold=True)
    for x in (.336, .665):
        fig.add_artist(Line2D([x, x], [.068, .843], transform=fig.transFigure, color=GRID))

    rows = list(windows().values())
    loc = np.arange(len(rows))
    xlabels = [r"$2^{%d}$" % (3*b+1) for b in range(1, 6)]
    ax = panel(fig, .169, "同一高度频带的振幅",
               r"$d=2$ 投影的剩余比例（%）", r"前块组数   $X$",
               "最小窗几乎同向，最大窗只剩约一成。")
    probe = [100*r["probe2"] for r in rows]
    ax.bar(loc, probe, width=.57, color=BLUE)
    for i, v in enumerate(probe):
        ax.text(i, v+2.5, f"{v:.1f}", ha="center", color=INK, weight="bold")
    ax.set(xticks=loc, xticklabels=xlabels, yticks=[0, 25, 50, 75, 100], ylim=(0, 113))

    ax = panel(fig, .5, "所选两阶的合计方差",
               "相对于两阶独立时的方差（%）", r"前块组数   $X$",
               "跨阶相关由正转负，仍有其他高度频带。")
    ratio = [100*r["ratio"] for r in rows]
    pred = 100*limit()["ratio"]
    ax.axhline(100, color=GRAY, lw=1.2)
    ax.axhline(pred, color=GREEN, lw=1.6, ls="--")
    ax.plot(loc, ratio, color=BLUE, lw=2, marker="o", markersize=6)
    for i, v in enumerate(ratio):
        ax.text(i, v+5, f"{v:.1f}", ha="center", color=INK, weight="bold")
    ax.text(-.12, pred-9, f"极限 {pred:.2f}%", color=GREEN, size=10.5, va="center")
    ax.set(xticks=loc, xticklabels=xlabels, xlim=(-.32, 4.32),
           yticks=[40, 60, 80, 100, 120, 140, 160], ylim=(36, 163))

    ax = panel(fig, .831, "全谱方差首项的相对降幅",
               r"$\alpha=1/4$，双和截到 $k,j\leq 8192$（%）",
               r"对数高度   $x=\log_4(R/4)$", "实线为截断估计，虚线为已证的保守下界。")
    x = np.linspace(0, 6, 241)
    _, _, gain = profile(x)
    ax.fill_between(x, 0, gain, color=GREEN, alpha=.09)
    ax.plot(x, gain, lw=2.4, color=GREEN)
    ax.axhline(1, color=ORANGE, lw=1.7, ls="--")
    ax.text(.19, 1.56, "1%", color=ORANGE, size=10.5, weight="bold")
    ax.set(xlim=(0, 6), xticks=np.arange(7), yticks=[0, 3, 6, 9, 12, 15], ylim=(0, 15))
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=124)
    plt.close(fig)


if __name__ == "__main__":
    main()
