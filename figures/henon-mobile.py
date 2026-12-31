"""Figure 11.44.1. Two selected angular orders, RMS law and limiting profile."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import NullLocator
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from henon_mobile_period import windows
from henon_mobile_limit import profile, PHASES

INK, GRAY, GRID = "#132f46", "#486075", "#d8e4ec"
GREEN, BLUE, ORANGE = "#007961", "#265f9f", "#b54520"


def label(fig, x, y, msg, size=11, color=INK, bold=False):
    fig.text(x, y, msg, va="center", ha="center", size=size, color=color,
             weight="bold" if bold else "normal")


def panel(fig, x, title, note, xlabel, takeaway):
    label(fig, x, .8, title, 14, bold=True)
    label(fig, x, .741, note, 11, GRAY)
    label(fig, x, .139, xlabel, 11, GRAY)
    label(fig, x, .063, takeaway, 11, bold=True)
    ax = fig.add_axes([x-.107, .233, .237, .427])
    ax.spines[["left", "top", "right"]].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(length=0, pad=6, colors=GRAY, labelsize=10)
    ax.grid(axis="y", color=GRID)
    ax.set_axisbelow(True)
    return ax


def main():
    family = next(font for font in ("Noto Sans CJK SC", "Source Han Sans SC",
                                    "Microsoft YaHei", "SimHei", "PingFang SC")
                  if font in {f.name for f in font_manager.fontManager.ttflist})
    plt.rcParams.update({"font.family": [family, "DejaVu Sans"], "font.size": 11,
                         "text.color": INK, "axes.unicode_minus": False})
    rows = windows()
    g = profile()
    fig = plt.figure(figsize=(18, 6.5), facecolor="white")
    label(fig, .5, .919, "新素数改变采样周期后，谱计数的波动去了哪里？", 19, bold=True)
    for x in (.331, .665):
        fig.add_artist(Line2D([x, x], [.07, .841], transform=fig.transFigure, color=GRID))

    ax = panel(fig, .163, "相邻两层的相关模", "格点实算，指定角阶 1 与 2，对数纵轴",
               r"层号 $r=\log_2 X$", "换用新素数后，两条波逐渐分离。")
    powers = tuple(rows)
    for key, name, col, marker in (("control", "沿用前一周期", BLUE, "s"),
                                   ("coherence", "换用新素数", GREEN, "o")):
        y = [rows[r][key] for r in powers]
        ax.semilogy(powers, y, color=col, marker=marker, lw=2, ms=5)
        ax.text(15.3, .062 if key=="control" else .0042, name, color=col, size=10.5)
    ax.annotate("0.000219", (18, rows[18]["coherence"]), xytext=(-43, -3),
                arrowprops={"arrowstyle":"-", "color":GREEN, "lw":.8},
                textcoords="offset points", color=GREEN, ha="center", size=10)
    ax.set(xticks=powers, xlim=(9.7,18.5), ylim=(.0001,.47),
           yticks=[.0001,.001,.01,.1], yticklabels=["0.0001","0.001","0.01","0.1"])
    ax.yaxis.set_minor_locator(NullLocator())

    ax = panel(fig, .497, "完整均方根的临界振幅",
               r"理论值，均方根量级 $R^{1/4}m^\beta$",
               r"振幅衰减指数 $s$，$\epsilon_r=M_r^{-s}$", "振幅减到周期的负三次方，回到四次根。")
    ax.plot([0,3,5], [.75,0,0], color=BLUE, lw=2.5)
    ax.axvline(3, ls=(0,(4,3)), color=ORANGE, lw=1.3)
    ax.text(3.15,.61,r"$s=3$",color=ORANGE,size=12)
    ax.text(.91,.65,r"$\beta=(3-s)/4$",size=11,color=BLUE)
    ax.text(3.54,.088,r"$\beta=0$",color=BLUE,size=11)
    ax.scatter([0,1,2,3,4,5],[.75,.5,.25,0,0,0],s=38,edgecolor="white",
               color=[BLUE]*3+[ORANGE,BLUE,BLUE],zorder=4)
    ax.set(xticks=range(6),xlim=(-.13,5.12),ylim=(-.04,.79),yticks=[0,.25,.5,.75])

    ax = panel(fig, .831, "重整化后的移动能量",
               r"极限积分的数值截断，$D=6$，$\alpha=1/7$",
               r"对数相位 $T=\log_2(Nm^{(1+s)/2})$", "探针和重复层共同给出长度为 12 的周期。")
    ax.set(xticks=range(0,13,2), xlim=(0,12), ylim=(.009,.0225),
           yticks=[.01,.0125,.015,.0175,.02])
    ax.fill_between(PHASES,.009,g,color=GREEN,alpha=.08)
    ax.plot(PHASES,g,color=GREEN,lw=2.2)
    for i, offset in ((g.argmin(),(0,-19)), (g.argmax(),(0,10))):
        ax.scatter([PHASES[i]], [g[i]], s=44, edgecolor="white", color=GREEN,zorder=4)
        ax.annotate(f"{g[i]:.5f}", (PHASES[i],g[i]), xytext=offset, bbox={"fc":"white", "alpha":.87, "ec":"none", "pad":.6},
                    textcoords="offset points",ha="center",size=10.5,color=GREEN)
    ax.text(2.9,.0187,r"$G_6(T)$",color=GREEN,size=11,ha="center")
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=112)
    plt.close(fig)


if __name__ == "__main__":
    main()
