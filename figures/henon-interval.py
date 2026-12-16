"""Figure 11.21.1. Agreement at cubes, and variances over shorter windows."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from henon_interval import experiment, X, MAX_M


def draw():
    counts, peak, variance = experiment()
    fonts = {f.name for f in font_manager.fontManager.ttflist}
    font = next((f for f in ("Noto Sans CJK SC", "Source Han Sans SC",
                             "Microsoft YaHei", "SimHei") if f in fonts), None)
    if font:
        plt.rcParams["font.family"] = [font, "DejaVu Sans"]

    def tr(cn, en):
        return cn if font else en

    ink, grey, grid = "#102E45", "#50687A", "#D8E2E8"
    blue, coral, teal = "#3359A5", "#BE481F", "#00756B"
    plt.rcParams.update({"font.size": 11, "text.color": ink, "axes.labelcolor": ink,
                         "xtick.color": grey, "ytick.color": grey, "axes.titlecolor": ink,
                         "axes.unicode_minus": False})
    fig = plt.figure(figsize=(13, 6.6), facecolor="white")
    fig.text(.5, .916, tr("立方数处计数相同，区间内部呢？",
                          "Equal counts at cubes. What happens in between?"),
             size=21, weight="bold", ha="center")
    fig.lines.append(Line2D([.575, .575], [.087, .841], lw=1, color=grid,
                            transform=fig.transFigure))
    fig.text(.297, .813, tr("两族共用反馈 · 两种方案的计数误差",
                           "Linked exchanges · Two count errors"),
             size=14, weight="bold", ha="center")
    fig.text(.783, .813, tr("各族独立交换 · 区间计数方差",
                           "Unlinked exchanges · Window variance"),
             size=14, weight="bold", ha="center")

    left = fig.add_axes([.066, .276, .476, .46])
    right = fig.add_axes([.638, .276, .315, .46])
    for ax in (left, right):
        ax.grid(axis="y", color=grid, lw=.85)
        ax.set_axisbelow(True)
        for s in ax.spines.values():
            s.set_visible(False)
        ax.tick_params(length=0, pad=6)

    x = X[64:]
    main = x*(np.log(x) + np.euler_gamma + np.log(2) - 1)
    error = counts[:, x]-main
    left.set(xlim=(63, 126), ylim=(-8, 8))
    left.set_yticks(np.arange(-8, 9, 4))
    left.set_xticks([64, 72, 80, 88, 96, 104, 112, 120, 125])
    left.set_xlabel(tr("整数高度 x", "Integer height x"), labelpad=5)
    left.set_ylabel(r"$E^0(x)$", labelpad=6)
    left.axhline(0, color="#9BB1BF", lw=1)
    left.axvspan(peak-.7, peak+.7, color="#DCEEE9", lw=0)
    for i, (color, label) in enumerate([(blue, tr("方案 A", "Plan A")),
                                        (coral, tr("方案 B", "Plan B"))]):
        left.plot(x, error[i], ".-", lw=1.55, ms=4.3, color=color, label=label)
        left.plot(x[[0, -1]], error[i, [0, -1]], "o", color=color, mew=1.8,
                  ms=8 if i == 0 else 3, mfc="white" if i == 0 else color, zorder=4)
    bottom, top = np.sort(error[:, peak-64])
    gap = int(abs(counts[0, peak]-counts[1, peak]))
    left.annotate("", xy=(peak, top), xytext=(peak, bottom),
                  arrowprops={"arrowstyle": "<->", "lw": 1.5, "color": teal})
    left.annotate(tr(f"x = {peak}，相差 {gap} 条", f"x = {peak}, gap = {gap}"),
                  xy=(peak, top+.2), xytext=(peak-4, 6.45), color=teal,
                  weight="bold", ha="center",
                  arrowprops={"arrowstyle": "-", "lw": .9, "color": teal})

    widths, exchange, independent = variance
    right.set(xlim=(-.25, len(widths)-.75), ylim=(0, 18))
    right.set_yticks(np.arange(0, 19, 3))
    ticks = np.arange(len(widths))
    right.set_xticks(ticks, widths)
    right.set_xlabel(tr(r"区间 $(64,64+h]$ 的长度 $h$", r"Width $h$ of $(64,64+h]$"),
                     labelpad=5)
    right.set_ylabel(tr("计数方差", "Variance"), labelpad=6)
    for data, color, label, style in [(independent, blue, tr("独立中点", "Independent"), "o-"),
                                       (exchange, coral, tr("公平交换", "Fair exchanges"), "s--")]:
        right.plot(ticks, data/MAX_M**2, style, color=color, ms=7 if color == blue else 5.6,
                   mfc="white" if color == blue else color, mew=1.5 if color == blue else 0,
                   lw=2 if color == blue else 1.7, label=label)
    for ax in (left, right):
        ax.legend(loc="upper center", bbox_to_anchor=(.5, -.268), ncol=2, frameon=False,
                  handlelength=1.85, handletextpad=.55, columnspacing=2)
    fig.text(.3, .062, tr("只在整数高度取样。两端的共同计数为 282 和 640。",
                           "Integer samples only. Endpoint counts are 282 and 640."),
             ha="center", size=10.5, color=grey)
    fig.text(.789, .062, tr("每次交换同时用于两个端点，横轴按所选长度等距排列。",
                            "The same exchanges apply at both ends. Widths shown as categories."),
             ha="center", size=10.1, color=grey)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=145)
    plt.close(fig)


if __name__ == "__main__":
    draw()
