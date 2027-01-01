"""Figure 11.55.1. Shared grids, optimal centre shares and per-harmonic costs."""
from fractions import Fraction as F
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import PercentFormatter
import numpy as np


INK, GRAY, GRID = "#123046", "#456177", "#dae5eb"
RUST, TEAL, BLUE, PLUM = "#b34418", "#006953", "#265599", "#825396"
EDGES = ((1, 2), (2, 6), (3, 6), (1, 3))
COLORS = (BLUE, RUST, PLUM, TEAL)
ORDERS = range(1, 7)


def capacity(c, e, n, allow):
    assert e % c == 0
    if n % e == 0:
        return F(e)
    if n % c == 0:
        return F(c*e, e-c) if allow else F(c)
    return F(0)


def solution(n, allow=True):
    weights = [capacity(c, e, n, allow) for c, e in EDGES]
    cost = 1 / sum(weights)
    shares = [w*cost for w in weights]
    # Verify each optimum by evaluating the physical divisibility masks.
    value = F(0)
    for (c, e), share in zip(EDGES, shares):
        low = share if n % e else F(0)
        high = share if not n % e else (-low if allow else F(0))
        wave = [low*(m % c == 0) + high*(m % e == 0) for m in range(e)]
        assert wave[n % e] == share
        value += sum(x*x for x in wave) / e
    assert sum(shares) == 1 and value == cost
    return shares, cost


def main():
    shares, optimal = zip(*(solution(n) for n in ORDERS))
    direct = [solution(n, False)[1] for n in ORDERS]
    assert optimal == (F(2, 7), F(2, 13), F(1, 11), F(2, 13), F(2, 7), F(1, 17))
    assert direct == [F(1, d) for d in (2, 5, 7, 5, 2, 17)]
    for n, row, before, after in zip(ORDERS, shares, direct, optimal):
        print(n, "shares", *map(str, row), "direct", before, "mixed", after)
    for values in (direct, optimal):
        value = sum(v/n**3 for n, v in zip(ORDERS, values))
        print("sum Q_n/n^3", value, float(value))

    names = {f.name for f in font_manager.fontManager.ttflist}
    face = next((s for s in ["Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei",
                              "SimHei", "PingFang SC"] if s in names), "DejaVu Sans")
    plt.rcParams.update({"font.family": [face, "DejaVu Sans"], "text.color": INK,
                         "font.size": 11, "axes.unicode_minus": False})
    fig = plt.figure(figsize=(17.6, 6.8), facecolor="white")

    def label(x, y, msg, size=11, color=INK, bold=False):
        fig.text(x, y, msg, ha="center", va="center", size=size,
                 color=color, weight="bold" if bold else "normal")

    def plot_box(rect):
        v = fig.add_axes(rect)
        v.spines[:].set_visible(False)
        v.tick_params(which="both", length=0, pad=7, colors=GRAY, labelsize=10)
        v.grid(axis="y", color=GRID)
        v.set_axisbelow(True)
        v.set_xticks(list(ORDERS))
        return v

    label(.5, .934, "各层怎样在不同的公共网格上协同抵消？", 19, bold=True)
    label(.5, .861, "每条边连接两个物理顶点。先在各自的网格上合并邻波，再把单位中心振幅分配给四条边。", 12, GRAY)
    for x in (.295, .629):
        fig.add_artist(Line2D([x, x], [.046, .783], color=GRID, transform=fig.transFigure))
    for x, title in [(.15, "四条边，四张公共网格"), (.462, "每条边分得的中心振幅"), (.814, "交叉补偿降低单阶代价")]:
        label(x, .73, title, 14, bold=True)
    label(.15, .651, r"圆点标记分母 $C$，颜色标记网格 $G_e$", color=GRAY)
    ax = fig.add_axes([.026, .178, .248, .424])
    ax.set(xlim=(-1.65, 1.65), ylim=(-1.58, 1.58))
    ax.axis("off")
    vertices = {1: (0, 1.04), 2: (-1.15, 0), 6: (0, -1.04), 3: (1.15, 0)}
    for j, ((c, e), color) in enumerate(zip(EDGES, COLORS), 1):
        x, y = vertices[c]
        xx, yy = vertices[e]
        ax.plot([x, xx], [y, yy], color=color, lw=3.2, zorder=0)
        ax.text((x+xx)*.656, (y+yy)*.752, rf"$G_{j}$", ha="center", va="center",
                color=color, size=15)
    for c, (x, y) in vertices.items():
        ax.scatter(x, y, s=2220, c=INK, zorder=2)
        ax.text(x, y, rf"$C={c}$", color="white", va="center", ha="center", size=12)
    label(.15, .122, r"例如 $C=2$ 的两条边分别使用 $G_1$ 和 $G_2$。", color=GRAY)
    label(.15, .054, "每个顶点都参与两张网格。", 11, TEAL, True)

    ax = plot_box([.344, .221, .264, .369])
    n = np.array(ORDERS)
    bottom = np.zeros(len(n))
    for j, (row, color) in enumerate(zip(zip(*shares), COLORS), 1):
        height = np.array(row, dtype=float)
        ax.bar(n, height, .69, bottom=bottom, color=color, edgecolor="white", linewidth=.85,
               label=rf"$G_{j}$")
        for x, y, v in zip(n, bottom + height/2, row):
            if v:
                ax.text(x, y, str(v), size=10, va="center", ha="center", color="white")
        bottom += height
    ax.set(ylim=(0, 1), yticks=np.arange(0, 1.01, .25))
    ax.yaxis.set_major_formatter(PercentFormatter(xmax=1, decimals=0))
    ax.legend(loc="lower center", bbox_to_anchor=(.5, 1.015), ncols=4, frameon=False,
              handlelength=1.35, columnspacing=1.25, handletextpad=.55)
    label(.462, .122, r"谐波阶数 $n$，每列的份额之和为 1", color=GRAY)
    label(.462, .054, r"第一阶由 $G_1$ 和 $G_4$ 分别承担 $4/7$ 和 $3/7$。", 11, TEAL, True)

    ax = plot_box([.676, .221, .298, .369])
    for delta, values, color, name in [(-.19, direct, GRAY, "只用命中中心的通道"),
                                       (.19, optimal, TEAL, "允许邻波补偿")]:
        ax.bar(n + delta, np.array(values, dtype=float), .35, color=color, label=name)
        for x, val in zip(n + delta, values):
            ax.text(x, float(val)+.009, str(val), ha="center", va="bottom", size=9.5, color=color)
    ax.set(ylim=(0, .554), yticks=np.arange(0, .51, .1))
    ax.legend(loc="lower center", bbox_to_anchor=(.5, 1.015), ncols=2, frameon=False,
              handlelength=1.35, columnspacing=1.65, handletextpad=.55)
    label(.814, .122, r"谐波阶数 $n$，纵轴为归一化系数 $Q_n$", color=GRAY)
    label(.814, .054, r"第三阶从 $1/7$ 降到 $1/11$，第六阶保持 $1/17$。", 11, TEAL, True)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=110)
    plt.close(fig)


if __name__ == "__main__":
    main()
