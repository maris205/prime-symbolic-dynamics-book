"""Figure 11.36.1. Six-group census, actual windows and local products."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from henon_winding_six import windows, census
from henon_winding_product import finite_product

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
    ax = fig.add_axes([x-.121, .247, .255, .385])
    ax.spines[["left", "top", "right"]].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(length=0, pad=7, colors=GRAY, labelsize=10.5)
    ax.grid(axis="y", color=GRID)
    ax.set_axisbelow(True)
    return ax


def legend(ax):
    ax.legend(ncol=3, loc="lower center", bbox_to_anchor=(.5, .99), columnspacing=1.3,
              handlelength=1.7, frameon=False, fontsize=10.5)


def main():
    family = next(f for f in ("Noto Sans CJK SC", "Source Han Sans SC",
                             "Microsoft YaHei", "SimHei", "PingFang SC")
                  if f in {item.name for item in font_manager.fontManager.ttflist})
    plt.rcParams.update({"font.family": [family, "DejaVu Sans"], "font.size": 11,
                         "text.color": INK, "axes.unicode_minus": False})
    fig = plt.figure(figsize=(20.4, 6.85), facecolor="white")
    label(fig, .5, .922, "跨阶共振消掉了低阶，剩下的波动在哪里？", 21, bold=True)
    for x in (.336, .665):
        fig.add_artist(Line2D([x, x], [.068, .843], transform=fig.transFigure, color=GRID))
    ax = panel(fig, .169, "奇次项同样归零，方差却不同",
               "六组平移穷举，纵轴为每个极限值的方案数",
               "六组总方差的极限", "10,125 种平移中，有 60 种达到最小值。")
    hist = census()
    xs = np.array([float(v) for v in hist])
    ys = np.array(list(hist.values()))
    print("Below 1:", sum(ys[xs < 1]))
    ax.vlines(xs, 0, ys, lw=2.7, color=np.where(xs < 1, GREEN, ORANGE))
    ax.scatter(xs, ys, s=23, c=np.where(xs < 1, GREEN, ORANGE))
    ax.axvline(1, ymax=.874, color=GRAY, linestyle=":", lw=1.6)
    ax.text(1, 1080, "独立基准 1", color=GRAY, ha="center")
    ax.set(xticks=[.5, 1, 1.5, 2], yticks=[0, 250, 500, 750, 1000],
           xlim=(.33, 2.13), ylim=(0, 1180))
    ax = panel(fig, .5, "实际速度下慢慢分开的两条曲线",
               "六组窗方差，$N=2^r$，$R=N^2$",
               "组数指数   $r$", "两种方案分别趋于 13/30 与 61/30。")
    data = windows()
    ps = list(data)
    for key, color, name in (("best", GREEN, "优选"), ("ind", BLUE, "独立"),
                              ("plain", ORANGE, "朴素")):
        ax.plot(ps, [row[key] for row in data.values()], lw=2.1, marker="o",
                ms=4.8, color=color, label=name)
    for value, color in ((13/30, GREEN), (61/30, ORANGE)):
        ax.axhline(value, ls=":", lw=1.4, color=color)
    ax.set(xticks=ps[::2], yticks=[0, .5, 1, 1.5, 2], ylim=(0, 2.2))
    legend(ax)
    ax = panel(fig, .831, "筛轮乘积把振幅推向第三阶",
               "模数 $J=3$，未命中时的振幅系数",
               "筛轮中素数的上限", "前两阶衰减，第三阶的局部因子全部同向。")
    p, values = finite_product()
    for j, color, name in ((0, BLUE, "第一阶"), (1, GREEN, "第二阶"), (2, ORANGE, "第三阶")):
        ax.plot(np.log10(p), values[:, j], lw=2.35, color=color, label=name)
        ax.text(6.09, values[-1, j], f"{values[-1, j]:.3f}", va="center", color=color,
                weight="bold", size=10.5)
    ax.set(xticks=range(1, 7), xticklabels=[f"$10^{d}$" for d in range(1, 7)],
           xlim=(1, 6.87), ylim=(0, 2), yticks=[0, .5, 1, 1.5, 2])
    legend(ax)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=124)
    plt.close(fig)


if __name__ == "__main__":
    main()
