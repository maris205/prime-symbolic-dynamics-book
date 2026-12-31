"""Frozen low modes, spatial sums and limiting reductions for two chains."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt, ticker
from matplotlib.lines import Line2D
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from henon_cross_chain import ALT, Z, gains, windows


INK, GRAY, GRID = "#102e43", "#476074", "#d9e4ea"
RUST, TEAL = "#b84312", "#00705b"


def label(fig, x, y, text, size=11, color=INK, bold=False):
    fig.text(x, y, text, ha="center", va="center", size=size, color=color,
             weight="bold" if bold else "normal")


def axes(fig, center, spatial=True):
    ax = fig.add_axes([center-.108, .224, .237, .402])
    ax.spines[["left", "top", "right"]].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(which="both", length=0, pad=7, colors=GRAY, labelsize=10)
    ax.grid(axis="y", color=GRID)
    ax.set_axisbelow(True)
    if spatial:
        ax.set(xscale="log", xlim=(24, 9.e5), xticks=[100, 1000, 10000, 100000])
    return ax


def line(ax, x, y, color, every=1):
    ax.plot(x, y, color=color, lw=1.9, marker="o" if color == TEAL else "s",
            ms=6.6, markevery=every, markeredgecolor="white", markeredgewidth=.9)


def bands(ax, rows):
    b = list(rows)
    single, paired = np.array([rows[v]["low"] for v in b]).T
    ax.set(yscale="log", ylim=(1.e-17, 4.e1),
           yticks=[10.**(-i) for i in range(0, 17, 4)])
    line(ax, b, single, RUST)
    line(ax, b, paired, TEAL)
    ax.text(4.e5, .055, r"末层单项 $\delta=1/b$", ha="right", color=RUST)
    ax.text(1.5e3, 1.6e-6, r"两层合计 $\delta=2/b$", color=TEAL)
    ax.text(85, 4.e-11, r"余量 $\sim\,\pi^4/(4b^3)$", color=GRAY)


def spatial_sums(ax, rows):
    ax.set(ylim=(-3.9, 9.5), yticks=[-3, 0, 3, 6, 9])
    ax.axhline(0, color="#95adba", lw=1.1)
    for h, color, limit in ((0, RUST, 3*Z), (1, TEAL, -3*ALT)):
        ax.axhline(limit, color=color, ls=(0, (3, 3)), lw=1.3, alpha=.7)
        line(ax, list(rows), [v["total"][h] for v in rows.values()], color)
    ax.text(4.e5, 4.35, rf"对角项 $S_0\to {3*Z:.3f}$", ha="right", color=RUST)
    ax.text(4.e5, .92, rf"相邻层 $S_1\to {-3*ALT:.3f}$", ha="right", color=TEAL)


def reductions(ax):
    D = np.arange(2, 129)
    ax.set_xscale("log", base=2)
    ticks = [2, 4, 8, 16, 32, 64, 128]
    ax.set(xlim=(1.76, 151), xticks=ticks, xticklabels=ticks,
           ylim=(0, 32.5), yticks=np.arange(0, 31, 5))
    ax.yaxis.set_major_formatter(ticker.PercentFormatter(100, decimals=0))
    data = np.array([gains(d) for d in D]).T
    for values, limit, color in zip(data, gains(), (TEAL, RUST)):
        ax.axhline(limit, color=color, ls=(0, (3, 3)), lw=1.3, alpha=.7)
        line(ax, D, values, color, [n-2 for n in ticks])
    par, ind = gains()
    ax.text(3.1, 30.8, f"相对逐层独立    {ind:.2f}%", color=RUST)
    ax.text(124, 11.9, f"相对奇偶分链    {par:.2f}%", ha="right", color=TEAL)


def main():
    fonts = {f.name for f in font_manager.fontManager.ttflist}
    family = next(f for f in ("Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei",
                              "SimHei", "PingFang SC") if f in fonts)
    plt.rcParams.update({"font.family": [family, "DejaVu Sans"], "text.color": INK,
                         "font.size": 11, "axes.unicode_minus": False})
    rows = windows(h_max=1)
    fig = plt.figure(figsize=(18, 7.2), facecolor="white")
    label(fig, .5, .937, "奇偶两条链共用一次平移，能减少多少波动？", 19, bold=True)
    label(fig, .5, .865, r"$\alpha=1/7$，稀疏标签占据最靠近中心的 $m$ 个位置，"
          r"$m$ 取最接近 $b^{1/4}$ 的奇数。虚线标出极限。", color=GRAY)
    for x in (.333, .667):
        fig.add_artist(Line2D([x, x], [.049, .813], transform=fig.transFigure, color=GRID))
    for x, title, note, caption, conclusion in (
        (.165, "末两层的低频抵消", r"冻结宽度相位，振幅平方乘以 $b^{3/2}$",
         r"共用模数 $b$（双对数图）", "两层的余量趋零，末层单项仍趋于 1。"),
        (.497, "全部正频率的空间和", "固定共用模数，计入每个频率的全部整数平移",
         r"共用模数 $b$（对数轴）", "相邻层的负相关在极限中保留下来。"),
        (.831, "整段共用后的相对降幅", r"先令 $b\to\infty$，比较归一化方差的对数均值",
         r"每段的层数 $D$（对数轴）", f"相对奇偶分链，极限降幅为 {gains()[0]:.2f}%。")):
        label(fig, x, .765, title, 14, bold=True)
        label(fig, x, .703, note, size=11, color=GRAY)
        label(fig, x, .121, caption, size=11, color=GRAY)
        label(fig, x, .053, conclusion, size=11, bold=True)
    bands(axes(fig, .165), rows)
    spatial_sums(axes(fig, .497), rows)
    reductions(axes(fig, .831, spatial=False))
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=112)
    plt.close(fig)


if __name__ == "__main__":
    main()
