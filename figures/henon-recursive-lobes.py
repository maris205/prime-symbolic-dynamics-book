"""Exact local coefficients and residuals in the five-stage recursion."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from recursive_lobes import GROUPS, M, S, compute

INK, GRAY, GRID = "#123046", "#456177", "#dae5eb"
RUST, TEAL, BLUE = "#b34418", "#006953", "#265599"


def main():
    first, residuals, _ = compute()
    names = {f.name for f in font_manager.fontManager.ttflist}
    face = next((s for s in ["Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei",
                             "SimHei", "PingFang SC"] if s in names), "DejaVu Sans")
    plt.rcParams.update({"font.family": [face, "DejaVu Sans"], "text.color": INK,
                         "font.size": 11, "axes.unicode_minus": False})
    fig = plt.figure(figsize=(17.6, 6.8), facecolor="white")

    def label(x, y, msg, size=11, color=INK, bold=False):
        fig.text(x, y, msg, ha="center", va="center", size=size,
                 color=color, weight="bold" if bold else "normal")

    def box(left, width):
        ax = fig.add_axes([left, .218, width, .374])
        ax.spines[:].set_visible(False)
        ax.tick_params(which="both", length=0, pad=7, colors=GRAY, labelsize=10)
        ax.grid(axis="y", color=GRID)
        ax.set_axisbelow(True)
        return ax

    label(.5, .934, "逐层消去旁瓣后，哪些频率还在？", 19, bold=True)
    label(.5, .862, rf"每组使用 {S} 对素数分母，核的参数 $m={M}$。"
          r"前两图保留中心，右图加入原目标 $-1$，只计局部窗的剩余能量。", color=GRAY, size=12)
    for x in (.331, .654):
        fig.add_artist(Line2D([x, x], [.046, .783], color=GRID, transform=fig.transFigure))
    for x, title in [(.165, "最后一对支路消去哪几条波？"), (.492, "五轮合并后的单组能量"),
                     (.826, "多组分担中心补偿")]:
        label(x, .731, title, 14, bold=True)

    ax = box(.052, .255)
    x, before, added = np.array(first["sample"], dtype=float).T
    keep = added == 0
    ax.axhline(0, color=GRAY, lw=.9)
    for selected, y, color, name in ((keep, before, BLUE, "保留"), (~keep, before, RUST, "待消"),
                                     (~keep, added, TEAL, "新支路")):
        ax.vlines(x[selected], 0, y[selected], color=color, lw=2.4)
        ax.scatter(x[selected], y[selected], color=color, s=38, label=name, zorder=3)
    ax.set(xlim=(-2.55, 2.55), xticks=range(-2, 3), ylim=(-.64, 1.13),
           yticks=[-.5, 0, .5, 1])
    ax.legend(loc="lower center", bbox_to_anchor=(.5, 1.013), ncols=3, frameon=False,
              handletextpad=.3, columnspacing=1.25)
    label(.165, .123, r"第一组的偏移 $n/P$ 与合并前的振幅", 10.6, GRAY)
    label(.165, .054, r"两侧成对抵消，$n=jP$ 上的波保留。", 11, TEAL, True)

    ax = box(.386, .246)
    rounds = np.arange(S+1)
    y = np.array(first["energies"], dtype=float)
    ax.bar(rounds, y, width=.57, color=[BLUE]*S+[TEAL])
    for i, value in zip(rounds, y):
        ax.text(i, value+2.3, f"{value:.2f}", ha="center", va="bottom", size=10.3,
                color=BLUE if i < S else TEAL)
    ax.set(ylim=(0, 150), yticks=[0, 40, 80, 120], xticks=rounds)
    label(.492, .65, r"含中心的能量 $\|W R_\ell\|_2^2$", 11, BLUE)
    label(.492, .123, r"已合并的层数 $s-\ell$", 10.6, GRAY)
    label(.492, .054, r"每轮保留上轮能量的 $2/3$。", 11, TEAL, True)

    ax = box(.717, .255)
    groups = np.arange(1, GROUPS+1)
    values = np.array(list(residuals.values()), dtype=float)
    ax.set_xscale("log", base=2)
    ax.set_yscale("log", base=2)
    ax.axhline(1, color=GRAY, lw=1.3, ls=(0, (3, 3)))
    ax.plot(groups, values, color=TEAL, lw=2.3, marker="o", markersize=5.4,
            markeredgecolor="white", markeredgewidth=.7)
    ax.scatter(17, values[16], color=RUST, edgecolor="white", s=64, zorder=4)
    ax.annotate(r"$N=17$", xy=(17, values[16]), xytext=(17, 2.55), color=RUST,
                ha="center", arrowprops=dict(arrowstyle="-", color=RUST, lw=1))
    ax.text(1.15, .61, "原目标能量为 1", color=GRAY, size=10.5)
    ticks = [1, 2, 4, 8, 16, 32]
    ax.set(xlim=(.88, 37), xticks=ticks, xticklabels=ticks, ylim=(.4, 22),
           yticks=[.5, 1, 2, 4, 8, 16], yticklabels=["0.5", "1", "2", "4", "8", "16"])
    label(.826, .65, r"旁瓣能量 $(\|W\|_2^2-1)/N$", 11, TEAL)
    label(.826, .123, r"共享组数 $N$，各组振幅为 $1/N$（双对数图）", 10.6, GRAY)
    label(.826, .054, f"第 17 组加入后首次低于 1，32 组时为 {values[-1]:.4f}。", 11, TEAL, True)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=110)
    plt.close(fig)


if __name__ == "__main__":
    main()
