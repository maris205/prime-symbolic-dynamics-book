"""Figure 11.45.1. Two projected waves and the extra shared-band gain."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from henon_shared_edge import templates, windows
from henon_shared_gain import gains, PHASES

INK, GRAY, GRID = "#132f46", "#486075", "#d8e4ec"
GREEN, BLUE, ORANGE = "#007961", "#265f9f", "#b54520"


def label(fig, x, y, msg, size=11, color=INK, bold=False):
    fig.text(x, y, msg, va="center", ha="center", size=size, color=color,
             weight="bold" if bold else "normal")


def panel(fig, x, title, note, xlabel, takeaway):
    label(fig, x, .795, title, 14, bold=True)
    label(fig, x, .735, note, 11, GRAY)
    label(fig, x, .14, xlabel, 11, GRAY)
    label(fig, x, .065, takeaway, 11, bold=True)
    ax = fig.add_axes([x-.112, .237, .241, .404])
    ax.spines[["left", "top", "right"]].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(length=0, pad=7, colors=GRAY, labelsize=10)
    ax.grid(axis="y", color=GRID)
    ax.set_axisbelow(True)
    return ax


def lines(ax, rows):
    x = list(rows)
    for key, color in (("raw",BLUE),("aligned",GREEN)):
        ax.plot(x, [abs(rows[i][key]) for i in x], color=color, lw=2.1, marker="o",
                markeredgecolor="white", markeredgewidth=.7, ms=6.4 if len(x)<10 else 4.8)


def main():
    family = next(font for font in ("Noto Sans CJK SC", "Source Han Sans SC",
                                    "Microsoft YaHei", "SimHei", "PingFang SC")
                  if font in {f.name for f in font_manager.fontManager.ttflist})
    plt.rcParams.update({"font.family": [family, "DejaVu Sans"], "font.size": 11,
                         "text.color": INK, "axes.unicode_minus": False})
    product, pairs, g = templates(), windows(), 1e6*gains()
    fig = plt.figure(figsize=(18, 6.5), facecolor="white")
    label(fig, .5, .919, "共享一个筛孔，能让相邻两层相消吗？", 19, bold=True)
    for x in (.331, .665):
        fig.add_artist(Line2D([x, x], [.07, .841], transform=fig.transFigure, color=GRID))

    ax = panel(fig, .163, "乘积周期下的相位对齐", "驻相模板，指定两条波的相关模",
               r"层号 $r=\log_2 X$", "组宽带来的相位差随层号增大而减弱。")
    lines(ax, product)
    ax.set(xticks=[40,48,56,64,72,80], xlim=(39,81), ylim=(.15,1.07),
           yticks=[.2,.4,.6,.8,1.])
    ax.text(61,.89,"对齐慢相位",color=GREEN,size=10.5)
    ax.text(60,.56,"原慢相位",color=BLUE,size=10.5)

    ax = panel(fig, .497, "奇数读新孔，偶数读旧孔", "真实格点，指定两条波的相关模",
               r"层号 $r=\log_2 X$", "相关模接近一时，仍需选择相消的符号。")
    lines(ax, pairs)
    ax.set(xticks=list(pairs),xlim=(9.7,18.3),ylim=(.735,1.032),
           yticks=[.75,.8,.85,.9,.95,1.])
    ax.text(10.4,.907,"对齐慢相位",color=GREEN,size=10.5)
    ax.text(12.2,.752,"原慢相位",color=BLUE,size=10.5)
    ax.annotate(f"{abs(pairs[16]['aligned']):.6f}", (16,abs(pairs[16]['aligned'])),
                xytext=(-45,-4), textcoords="offset points", ha="right",
                color=GREEN, size=10.5, arrowprops={"arrowstyle":"-", "color":GREEN})

    ax = panel(fig, .831, "共享频带额外减少的方差",
               r"极限积分，纵轴为 $10^6\,\mathcal{H}(T)$",
               r"对数相位 $T=\log_2(Nm^2)$", "保持角度配对不变，空间耦合仍有正收益。")
    ax.set(xticks=range(5), xlim=(0,4), ylim=(1.22,1.59),
           yticks=[1.25,1.30,1.35,1.40,1.45,1.50,1.55])
    ax.fill_between(PHASES,1.22,g,color=ORANGE,alpha=.07)
    ax.plot(PHASES,g,color=ORANGE,lw=2.25)
    for i, offset in ((g.argmin(),(0,-18)), (g.argmax(),(0,9))):
        ax.scatter([PHASES[i]], [g[i]], s=44, edgecolor="white", color=ORANGE,zorder=4)
        ax.annotate(f"{g[i]:.4f}", (PHASES[i],g[i]), xytext=offset,
                    bbox={"fc":"white", "alpha":.87, "ec":"none", "pad":.6},
                    textcoords="offset points",ha="center",size=10.5,color=ORANGE)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=112)
    plt.close(fig)


if __name__ == "__main__":
    main()
