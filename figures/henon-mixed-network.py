"""Figure 11.54.1. Divisor overlaps and the normalized leading coefficient."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from mixed_cycles import sweep, LIMITS
from mixed_selberg import general_weights

INK, GRAY, GRID = "#123046", "#456177", "#dae5eb"
RUST, TEAL, BLUE = "#b34418", "#006953", "#265599"


def label(fig, x, y, msg, size=11, color=INK, bold=False):
    fig.text(x, y, msg, ha="center", va="center", size=size,
             color=color, weight="bold" if bold else "normal")


def main():
    names = {f.name for f in font_manager.fontManager.ttflist}
    face = next((s for s in ["Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei",
                              "SimHei", "PingFang SC"] if s in names), "DejaVu Sans")
    plt.rcParams.update({"font.family": [face, "DejaVu Sans"], "text.color": INK,
                         "font.size": 11, "axes.unicode_minus": False})
    fig = plt.figure(figsize=(17.6, 6.8), facecolor="white")
    label(fig, .5, .934, "整倍数与非整倍数怎样共同抵消？", 19, bold=True)
    label(fig, .5, .861, "左图表示整除关系，中图展示同一批支路对两个谐波的分工，右图比较完整方差主项。", 12, GRAY)
    for x in (.295, .605):
        fig.add_artist(Line2D([x, x], [.046, .783], color=GRID, transform=fig.transFigure))
    for x, title in [(.15, "交集上多加一次"), (.45, "倍角改变最优权重"), (.8, "删去交叉项后重新优化")]:
        label(fig, x, .73, title, 14, bold=True)
    label(fig, .15, .651, r"以 $6\mid m$ 为例，取容斥符号", color=GRAY)
    ax = fig.add_axes([.026, .178, .248, .424])
    ax.set(xlim=(-1.65, 1.65), ylim=(-1.58, 1.58))
    ax.axis("off")
    pts = [(0, 1.04, 1), (-1.15, 0, 2), (0, -1.04, 6), (1.15, 0, 3)]
    for (x, y, _), (xx, yy, _) in zip(pts, pts[1:]+pts[:1]):
        ax.plot([x, xx], [y, yy], color="#8ba8b7", lw=2.8, zorder=0)
    for x, y, c in pts:
        positive = c in (1, 6)
        ax.scatter(x, y, s=2380, c=TEAL if positive else RUST, zorder=2)
        ax.text(x, y+.12, f"C = {c}", color="white", va="center", ha="center", size=11)
        ax.text(x, y-.13, "+1" if positive else "−1", color="white", va="center", ha="center",
                size=13, weight="bold")
    ax.text(0, 0, r"$1-1-1+1=0$", size=14, color=INK, va="center", ha="center")
    label(fig, .15, .122, "分母 2 和 3 同时命中", color=GRAY)
    label(fig, .15, .054, "少了分母 6 的补偿，振幅就会变成 −1。", 11, TEAL, True)

    def plot_box(rect):
        v = fig.add_axes(rect)
        v.spines[:].set_visible(False)
        v.tick_params(which="both", length=0, pad=7, colors=GRAY, labelsize=10)
        v.grid(axis="y", color=GRID)
        v.set_axisbelow(True)
        return v

    ax = plot_box([.34, .221, .24, .369])
    cs = np.arange(1, 7)
    for n, color in [(1, BLUE), (2, TEAL)]:
        w = general_weights(6, n)
        ax.bar(cs+(n-1.5)*.35, [float(w[c]) for c in cs], .32, color=color, label=rf"$n={n}$")
    ax.axhline(0, lw=1.1, color=GRAY)
    ax.set(ylim=(-1.1, 1.12), yticks=np.arange(-1, 1.1, .5), xticks=cs)
    ax.legend(loc="lower center", bbox_to_anchor=(.5, 1.01), ncols=2, frameon=False)
    label(fig, .45, .122, r"分母 $C$，上限 $D=6$", color=GRAY)
    label(fig, .45, .054, r"第二阶的中心读数由 $1/21+20/21$ 给出。", 11, TEAL, True)

    ax = plot_box([.651, .221, .311, .369])
    plain, mix, deleted, restored = np.array([sweep(d) for d in LIMITS]).T
    for data, color, marker, msg in [(deleted, RUST, "s", "只删项"),
                                    (restored, BLUE, "^", "重新优化"), (mix, TEAL, "o", "完整混合")]:
        ax.plot(LIMITS, data, marker+"-", lw=2, ms=7, color=color,
                markeredgecolor="white", markeredgewidth=.7, label=msg)
    ax.set(xscale="log", ylim=(.1, .51), yticks=np.arange(.1, .51, .1))
    ax.set_xticks(LIMITS, [str(d) for d in LIMITS])
    ax.set_xticks([], minor=True)
    ax.legend(loc="lower center", bbox_to_anchor=(.5, 1.012), ncols=3, fontsize=10,
              frameon=False, handlelength=1.6, columnspacing=1.2)
    label(fig, .8, .122, r"上限 $D$，纵轴为 $\sum_{n\leq D}Q_n/n^3$", color=GRAY)
    label(fig, .8, .054, "只关掉分母 6 的第一阶系数，保留其余倍角。", 11, TEAL, True)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=110)
    plt.close(fig)


if __name__ == "__main__":
    main()
