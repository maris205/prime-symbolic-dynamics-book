"""Figure 11.19.1. Midpoint ranks and finite reference count errors."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from henon_deterministic import experiment, M, ROWS, X


def draw():
    data = experiment()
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
    fig.text(.5, .916, tr("两级选角怎样改变参考计数？",
                          "How does two-stage selection change the reference count?"),
             size=21, weight="bold", ha="center")
    fig.lines.append(Line2D([.463, .463], [.087, .841], lw=1, color=grid,
                            transform=fig.transFigure))
    fig.text(.233, .813, tr("位置与中点秩", "Position and midpoint rank"),
             size=14, weight="bold", ha="center")
    fig.text(.73, .813, tr("绝对误差达到给定值的次数", "Threshold counts by error size"),
             size=14, weight="bold", ha="center")

    left = fig.add_axes([.087, .208, .303, .537])
    left.set(xlim=(14.5, 29.5), ylim=(-.5, 14.5), aspect="equal")
    left.set_xticks(ROWS)
    left.set_yticks(np.arange(M))
    left.set_xlabel(tr("位置 n", "Position n"))
    left.set_ylabel(tr("角格中点秩 r", "Midpoint rank r"))
    left.tick_params(length=0, labelsize=9)
    for j in range(M+1):
        left.axvline(14.5+j, color="#97B3C4" if j % 3 == 0 else grid,
                     lw=1.25 if j % 3 == 0 else .55)
        left.axhline(j-.5, color="#97B3C4" if j % 5 == 0 else grid,
                     lw=1.25 if j % 5 == 0 else .55)
    for s in left.spines.values():
        s.set_color("#97B3C4")
    left.scatter(ROWS, data["CRT"][0], s=134, ec=blue, fc="white", lw=1.9,
                 zorder=3, label=tr("零移位 CRT", "Zero-shift CRT"))
    left.scatter(ROWS, data["selected"][0], s=46, color=coral, lw=0,
                 zorder=4, label=tr("逐层选取", "Stagewise"))
    left.legend(loc="upper center", bbox_to_anchor=(.5, -.154), ncol=2,
                frameon=False, handletextpad=.36, columnspacing=2.2)

    right = fig.add_axes([.555, .33, .387, .403])
    thresholds = np.arange(1, 7)
    right.set_yscale("log")
    right.set(xlim=(.72, 6.28), ylim=(1, 60000))
    right.set_xticks(thresholds)
    right.set_yticks([1, 10, 100, 1000, 10000], ["1", "10", "100", "1,000", "10,000"])
    right.minorticks_off()
    right.set_xlabel(r"$|S_2 - S_0| \geq t$", labelpad=4)
    right.set_ylabel(tr("整数 X 的个数", "Number of integer X"))
    right.grid(axis="y", color=grid, lw=.85)
    for s in right.spines.values():
        s.set_visible(False)
    right.tick_params(length=0, pad=6)
    for i, (key, color) in enumerate([("CRT", blue), ("selected", coral)]):
        err = data[key][1]
        tail = [np.count_nonzero(abs(err) >= M*t) for t in thresholds]
        right.plot(thresholds, tail, "o-" if i == 0 else "o--", color=color,
                   lw=2 if i == 0 else 1, ms=9 if i == 0 else 4,
                   mfc="white" if i == 0 else color, mew=1.6 if i == 0 else 0)
        y = .184 - i*.041
        fig.text(.54, y, [tr("零移位 CRT", "Zero-shift CRT"), tr("逐层选取", "Stagewise")][i],
                 ha="right", color=color, size=10)
        for x, count in zip(thresholds, tail):
            xpos = fig.transFigure.inverted().transform(right.transData.transform((x, 1)))[0]
            fig.text(xpos, y, f"{count:,}", ha="center", color=color, size=10.4)
    fig.text(.73, .065, tr(f"共 {len(X):,} 个整数阈值，纵轴为对数刻度。两条曲线几乎重合。",
                            f"{len(X):,} thresholds, log scale. The curves nearly coincide."),
             ha="center", size=10.6, color=grey)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=145)
    plt.close(fig)


if __name__ == "__main__":
    draw()
