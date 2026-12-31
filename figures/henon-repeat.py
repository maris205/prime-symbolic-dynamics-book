"""Figure 11.42.1. Four phases, finite sums, and the two taper laws."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from henon_repeat_lock import template, windows, RATIOS

INK, GRAY, GRID = "#133149", "#465e73", "#dae4ec"
GREEN, BLUE, AMBER = "#08775e", "#306aa1", "#b64622"


def label(fig, x, y, s, size=11, color=INK, bold=False):
    fig.text(x, y, s, ha="center", va="center", color=color,
             fontsize=size, weight="bold" if bold else "normal")


def axis(fig, center):
    ax = fig.add_axes([center-.112, .225, .246, .435])
    ax.grid(axis="y", color=GRID)
    ax.tick_params(colors=GRAY, length=0, labelsize=10, pad=7)
    ax.set_axisbelow(True)
    ax.spines[["left", "right", "top"]].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    return ax


def main():
    family = next(f for f in ("Noto Sans CJK SC", "Source Han Sans SC",
                             "Microsoft YaHei", "SimHei", "PingFang SC")
                  if f in {item.name for item in font_manager.fontManager.ttflist})
    plt.rcParams.update({"font.family": [family, "DejaVu Sans"], "font.size": 11,
                         "text.color": INK, "axes.unicode_minus": False})
    fig = plt.figure(figsize=(18, 6.6), facecolor="white")
    label(fig, .5, .924, "重复筛层的四个相位，能消去哪几组波？", 20, bold=True)
    for x in (.325, .661):
        fig.add_artist(Line2D([x, x], [.07, .84], transform=fig.transFigure, color=GRID))
    a, b, c = .162, .49, .825
    for x, title, note in [
        (a, "同一位置，四个角相位", "每个箭头表示一项的正角指数因子"),
        (b, "真实格点求和", r"$\alpha=1/19,\ X=2^{18}$    方差比（%，对数刻度）"),
        (c, "固定组宽指数的驻相近似", r"$\alpha=1/7$    第一组方差比（对数刻度）")]:
        label(fig, x, .805, title, 14, bold=True)
        label(fig, x, .74, note, 11.2, GRAY)
    ax = fig.add_axes([.015, .177, .295, .508])
    ax.set(xlim=(-1.04, 4.75), ylim=(-.56, 4.22))
    ax.axis("off")
    for i, text in enumerate([r"$X$", r"$X$", r"$2X$", r"$4X$", "合计"]):
        ax.text(i, 3.87, text, ha="center", va="center", color=GRAY)
    for k in range(1, 5):
        y = 4-k
        col = GREEN if k < 4 else AMBER
        ax.text(-.74, y, rf"$k={k}$", ha="center", va="center", color=GRAY)
        for j, z in enumerate([1, (-1)**k, 1j**k, (-1j)**k]):
            dx, dy = .238*z.real, .246*z.imag
            ax.annotate("", (j+dx, y+dy), (j-dx, y-dy), arrowprops={
                "arrowstyle": "-|>", "lw": 2.35, "mutation_scale": 16,
                "shrinkA": 0, "shrinkB": 0, "color": col})
        ax.text(4, y, str(4 if k == 4 else 0), ha="center", va="center",
                color=col, weight="bold", fontsize=14)
        if k < 4:
            ax.axhline(y-.5, .06, .94, color=GRID, lw=.85)
    label(fig, a, .138, r"对应角阶分别为 $k,\ k,\ 2k,\ 4k$", 11.5, GRAY)
    label(fig, a, .070, "前三组主项相消，第四组同向叠加。", 11.5, bold=True)
    raw = [windows([(18, 1)], matched=flag)[18, 1] for flag in [False, True]]
    ax = axis(fig, b)
    ax.set_yscale("log")
    for j, key in enumerate(RATIOS):
        vals = np.array([row[key]*100 for row in raw])
        ax.plot([j, j], vals, color=GRID, lw=4, zorder=1)
        for v, col in zip(vals, [BLUE, GREEN]):
            ax.scatter(j, v, s=65, color=col, edgecolor="white", lw=.7, zorder=3)
        if j <= 1:
            ax.text(j, vals[0]*1.4, f"{vals[0]:.2f}", ha="center", color=BLUE, fontsize=10)
            ax.text(j, vals[1]*.42, f"{vals[1]:.3g}", ha="center", color=GREEN, fontsize=10)
    ax.set(xlim=(-.45, 3.45), ylim=(.003, 560), yticks=[.01,.1,1,10,100],
           yticklabels=["0.01","0.1","1","10","100"], xticks=np.arange(4),
           xticklabels=["层内一阶", "第一组", "第二组", "第四组"])
    ax.minorticks_off()
    ax.axhline(100, ls=":", color=GRAY, lw=1)
    label(fig, b, .119, "蓝色为原端部，绿色为统一端部", 11, GRAY)
    label(fig, b, .062, "分母只含参与该组的独立方差。", 11.5, bold=True)
    ax = axis(fig, c)
    jj = np.arange(4, 21, 4)
    ax.set_yscale("log")
    for match, col, name in [(False, BLUE, "原端部"), (True, GREEN, "统一端部")]:
        vals = [template(6, int(j), matched=match)["first"] for j in jj]
        ax.plot(jj, vals, "o-", lw=2.2, ms=5.5, label=name, color=col)
    ax.set(xlim=(3.5,20.5), ylim=(4.e-11,3.), xticks=jj,
           yticks=[10.**(-2*i) for i in range(6)])
    ax.legend(loc="lower left", frameon=False, fontsize=10)
    ax.text(16, .022, r"$X^{-1/24}$", color=BLUE, fontsize=12)
    ax.text(15, 1.e-5, r"$X^{-1/3}$", color=GREEN, fontsize=12)
    label(fig, c, .131, r"第 $j$ 次重复，$X=2^{6j}$", 11.5, GRAY)
    label(fig, c, .062, "另有未配对的低阶波，全谱仍有下界。", 11.5, bold=True)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=112)
    plt.close(fig)


if __name__ == "__main__":
    main()
