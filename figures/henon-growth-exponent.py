"""Two circle lifts, the missing spatial modes, and formal growth powers."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import colors, font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from growth_exponent import G, M, PREFIX, EXTRA, Q, compute, factors, powers

INK, GRAY, GRID = "#123046", "#456177", "#dae5eb"
RUST, TEAL = "#b34418", "#006953"


def main():
    data = compute()
    faces = {f.name for f in font_manager.fontManager.ttflist}
    face = next((s for s in ["Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei",
                             "SimHei", "PingFang SC"] if s in faces), "DejaVu Sans")
    plt.rcParams.update({"font.family": [face, "DejaVu Sans"], "text.color": INK,
                         "font.size": 11, "axes.unicode_minus": False})
    fig = plt.figure(figsize=(17.6, 6.8), facecolor="white")

    def label(x, y, msg, size=11, color=INK, bold=False):
        fig.text(x, y, msg, ha="center", va="center", size=size,
                 color=color, weight="bold" if bold else "normal")

    def box(left, bottom, width, height):
        ax = fig.add_axes([left, bottom, width, height])
        ax.spines[:].set_visible(False)
        ax.tick_params(which="both", length=0, pad=6, colors=GRAY, labelsize=10)
        ax.set_axisbelow(True)
        return ax

    label(.5, .934, "只看整数空间模，会漏掉多少能量？", 19, bold=True)
    label(.5, .862, r"左、中两图核对三层有限表，右图比较层数随组距增长时的两个下界尺度。", 12, GRAY)
    for x in (.319, .671):
        fig.add_artist(Line2D([x, x], [.046, .783], color=GRID, transform=fig.transFigure))
    for x, title in [(.16, "把两条圆周同时展开"),
                     (.495, "射线上整数行相同，分数行不同"),
                     (.836, "两条下界在何处失去增长？")]:
        label(x, .731, title, 14, bold=True)

    label(.16, .646, r"空间取 $Q/D_\ell$ 个根，角度取 $P/P_\ell$ 个根", 11, TEAL)
    ax = box(.022, .225, .274, .354)
    ax.set_axis_off()
    ax.set(xlim=(0, 1), ylim=(0, 1))
    columns = [.13, .402, .638, .88]
    for x, title in zip(columns, ["物理列数", "空间根", "角度根", "原子数"]):
        ax.text(x, .927, title, color=GRAY, ha="center", va="center")
    for level, y in enumerate((.72, .449, .178)):
        ax.axhspan(y-.114, y+.114, color="#eef5f7" if level != 1 else "#e3f2ee", lw=0)
        values = [G*PREFIX[level]*EXTRA[level], *factors(level), Q*M]
        for x, value in zip(columns, values):
            ax.text(x, y, f"{value:,}", color=TEAL if x == columns[-1] else INK,
                    fontsize=13, weight="bold" if x == columns[-1] else "normal",
                    ha="center", va="center")
        for x, symbol in zip([.277, .52, .742], ["×", "×", "="]):
            ax.text(x, y, symbol, ha="center", va="center", color=GRAY)
    label(.16, .141, r"三层的物理周期分别是 13、286 和 6,006。", 10.6, GRAY)
    label(.16, .064, "展开后，每个原子的质量都是 1/6,006。", 11, TEAL, True)

    label(.418, .646, "■  重复短表", 11, TEAL, True)
    label(.565, .646, "■  完整物理表", 11, RUST, True)
    ax = box(.351, .244, .295, .332)
    j = data["j"]
    for value in (6, 12, 18):
        ax.axvspan(value-.54, value+.54, color="#e5eef3", lw=0)
    ax.bar(j-.193, abs(data["short"])**2, width=.374, color=TEAL)
    ax.bar(j+.193, abs(data["physical"])**2, width=.374, color=RUST)
    ax.set(xticks=j, yticks=[0, 1, 2, 3, 4], ylim=(0, 4.35), xlim=(.33, 18.74))
    ax.grid(axis="y", color=GRID)
    ax.tick_params(axis="x", labelsize=9)
    label(.495, .141, r"横轴为 $j$，纵轴为 $|Z(7j,j)|^2$。阴影标出 $6\mid j$。", 10.6, GRAY)
    energy = data["weight"]*abs(data["physical"])**2
    share = energy[j % Q != 0].sum()/energy.sum()
    label(.495, .064, f"完整表在这段射线上的加权能量有 {share:.1%} 来自分数行。", 10.5, RUST, True)

    label(.836, .646, r"取 $d\asymp D\asymp(\log b)^\beta$，纵轴是 $\log b$ 的幂次。", 11, TEAL)
    ax = box(.722, .238, .244, .345)
    beta = np.linspace(0, 1, 201)
    old, new = powers(beta)
    ax.axvspan(1/3, .5, color="#ecf6f3", lw=0)
    ax.axhline(0, color="#8199a8", lw=1)
    ax.plot(beta, old, color=RUST, lw=2.3, ls="--")
    ax.plot(beta, new, color=TEAL, lw=2.3)
    ax.scatter([1/3, .5], [0, 0], s=44, color=[RUST, TEAL], zorder=3)
    ax.text(.75, .26, r"$S/d\ \to\ 1-2\beta$", color=TEAL, ha="center", fontsize=12)
    ax.text(.425, -1.35, r"$S/d^2\ \to\ 1-3\beta$", color=RUST, ha="center", fontsize=12)
    ax.grid(axis="y", color=GRID)
    ax.set(xlim=(0, 1), ylim=(-2.05, 1.09), xticks=[0, 1/3, .5, 1],
           xticklabels=[0, r"$1/3$", r"$1/2$", 1], yticks=[-2, -1, 0, 1])
    label(.836, .141, r"横轴为 $\beta$。这里略去常数与对数平方因子。", 10.6, GRAY)
    label(.836, .064, "曲线只比较下界的形式，未给出可达到的方差。", 10.8, TEAL, True)

    fig.savefig(Path(__file__).with_suffix(".png"), dpi=110)
    plt.close(fig)


if __name__ == "__main__":
    main()
