"""Figure 11.43.1. Signed spatial modes, a local exponent and eight residues."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from henon_dual_zero import FINE, FINE_RADIUS, certify
from henon_dual_cycle import scan

INK, GRAY, GRID = "#132f46", "#486075", "#d8e4ec"
GREEN, BLUE, ORANGE = "#007961", "#265f9f", "#b54520"


def label(fig, x, y, text, size=11, color=INK, bold=False):
    fig.text(x, y, text, va="center", ha="center", size=size, color=color,
             weight="bold" if bold else "normal")


def panel(fig, x, title, note, xlabel, comment):
    label(fig, x, .79, title, 14, bold=True)
    label(fig, x, .732, note, 11, GRAY)
    label(fig, x, .138, xlabel, 11, GRAY)
    label(fig, x, .066, comment, 11, bold=True)
    ax = fig.add_axes([x-.11, .236, .24, .411])
    ax.spines[["left", "top", "right"]].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(length=0, pad=7, colors=GRAY, labelsize=10)
    ax.grid(axis="y", color=GRID)
    ax.set_axisbelow(True)
    return ax


def main():
    family = next(font for font in ("Noto Sans CJK SC", "Source Han Sans SC",
                                   "Microsoft YaHei", "SimHei", "PingFang SC")
                  if font in {f.name for f in font_manager.fontManager.ttflist})
    plt.rcParams.update({"font.family": [family, "DejaVu Sans"], "font.size": 11,
                         "text.color": INK, "axes.unicode_minus": False})
    fig = plt.figure(figsize=(18, 6.35), facecolor="white")
    label(fig, .5, .918, "双谐波剪切能把哪些波动压到四次根以下？", 20, bold=True)
    for x in (.331, .665):
        fig.add_artist(Line2D([x, x], [.07, .836], transform=fig.transFigure, color=GRID))
    ax = panel(fig, .163, "单块的两个正向零点", r"大振幅实例，角阶一的系数模  $|C_r(1)|$",
               r"带符号的空间频率  $r$", "反向两项仍然存在。")
    coeff = certify(FINE, FINE_RADIUS)
    modes = [-2, -1, 1, 2]
    vals = [abs(float(coeff[r])) if r < 0 else 0 for r in modes]
    ax.bar(range(4), vals, width=.56, color=BLUE)
    ax.set(xticks=range(4), xticklabels=["−2", "−1", "+1", "+2"],
           xlim=(-.6, 3.55), ylim=(0, .525), yticks=[0,.1,.2,.3,.4,.5])
    for i, value in enumerate(vals):
        if not value:
            ax.scatter(i, 0, color=GREEN, s=40, zorder=4, clip_on=False)
        ax.text(i, value+.018, f"{value:.3f}" if value else "0", ha="center",
                weight="bold", color=BLUE if value else GREEN, size=10.5)

    ax = panel(fig, .497, "三块相移后的局部指数",
               r"指定角阶 $(1,1,2)$ 的均方根  $\asymp R^{\,1/6+4/(3d)}$",
               r"整数 $d$，组宽指数 $\alpha=1/(d+1)$", "只有这三项的合计在 d > 16 时低于四次根。")
    x = np.arange(8, 33)
    p = 1/6+4/(3*x)
    ax.axhline(.25, ls=(0,(4,3)), lw=1.5, color=ORANGE)
    ax.text(31.8,.255,"四次根",ha="right",color=ORANGE,size=10)
    ax.scatter(x,p,color=np.where(x<=16,BLUE,GREEN),s=21,zorder=3)
    ax.plot(x,p,color=GRAY,lw=1.0,alpha=.6)
    ax.scatter([18],[13/54],color=GREEN,s=75,edgecolor="white",zorder=4)
    ax.annotate(r"$d=18,\ 13/54$", xy=(18,13/54), xytext=(20,.285),
                arrowprops={"arrowstyle":"->","color":GREEN},color=GREEN,size=11)
    ax.set(xlim=(7,33),ylim=(.19,.35),xticks=[8,12,16,20,24,28,32],
           yticks=[.20,.225,.25,.275,.30,.325,.35])
    ax = panel(fig, .831, "换到八个余数类",
               r"每种命中数下，两支振幅的网格范围", r"探针命中次数  $c_X$",
               "两组振幅分离，完整谱保留四次根。")
    rows = scan()
    for j, (key, color, name) in enumerate([
        ("s12",BLUE,r"$s_{1,2}$"), ("s21",GREEN,r"$s_{2,1}$")]):
        for i in range(3):
            lo, hi = rows[i][key]
            ax.plot([i,i],[lo,hi],lw=6,solid_capstyle="round",color=color)
            ax.text(i+.077,(lo+hi)/2,name,ha="left",va="center",size=10.5,color=color)
    ax.axhspan(.184,.215,alpha=.12,color=ORANGE)
    ax.text(1,.1995,"理论间隔",va="center",ha="center",size=9.5,color=ORANGE)
    ax.set(xlim=(-.4,2.55),ylim=(.059,.453),xticks=[0,1,2],yticks=[.1,.2,.3,.4])
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=112)
    plt.close(fig)


if __name__ == "__main__":
    main()
