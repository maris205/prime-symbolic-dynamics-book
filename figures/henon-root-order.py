"""One packet, finite nonmultiple energy, and the 12-shift response."""
from math import gcd
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from root_order import compute, shifts, TRIALS

INK, GRAY, GRID = "#123046", "#456177", "#dae5eb"
RUST, TEAL, SKY = "#b34418", "#006953", "#89aebe"


def main():
    rows = compute()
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

    label(.5, .934, "同一组根，换个顺序会改变哪些读数？", 19, bold=True)
    label(.5, .862, r"左、中两图用 $17H$ 个物理列，其中 $5H$ 个活动列分成五包。右图另行检验十二次平移的合并系数。", 12, GRAY)
    for x in (.334, .674):
        fig.add_artist(Line2D([x, x], [.046, .783], color=GRID, transform=fig.transFigure))
    for x, title in [(.169, "把相邻根递归分到两边"),
                     (.503, "非倍数角阶的原权重"),
                     (.839, "十二次平移的频率响应")]:
        label(x, .731, title, 14, bold=True)

    label(.169, .646, r"$H=23$ 的第一包，虚线表示顺排。", 11, TEAL)
    ax = box(.052, .246, .245, .335)
    example = rows[2]
    pos = np.arange(example["h"])
    ax.plot(pos, pos, color=GRAY, lw=1.8, ls="--")
    ax.axvspan(-.5, 11.5, color="#eaf4f0", lw=0)
    ax.scatter(pos, example["example"][0], s=49, color=TEAL, zorder=3)
    ax.set(xlim=(-.5, 22.5), ylim=(-.6, 22.6), xticks=[0, 5, 10, 15, 20, 22],
           yticks=[0, 5, 10, 15, 20, 22])
    ax.grid(axis="y", color=GRID)
    label(.169, .141, "横轴为包内活动列次序，纵轴为根编号。", 10.5, GRAY)
    label(.169, .064, "阴影内每对相邻根各占一个位置，余根 22 也在左侧。", 10.25, TEAL, True)

    label(.425, .646, "●   顺排", 10.8, RUST, True)
    label(.56, .646, f"●   递归分配的 {TRIALS} 次均值", 10.8, TEAL, True)
    ax = box(.392, .246, .25, .335)
    h = [r["h"] for r in rows]
    ax.loglog(h, [r["ordered"] for r in rows], color=RUST, lw=2.1, marker="o", ms=6)
    ax.loglog(h, [r["mean"] for r in rows], color=TEAL, lw=2.1, marker="o", ms=6)
    ax.tick_params(which="minor", labelbottom=False, labelleft=False)
    ax.set(xlim=(4.4, 205), ylim=(9, 1800), xticks=h, xticklabels=h,
           yticks=[10, 30, 100, 300, 1000], yticklabels=[10, 30, 100, 300, "1,000"])
    ax.grid(axis="y", color=GRID)
    label(.503, .141, r"横轴为 $H$，双对数坐标。只计 $1\leq k\leq 4H$ 且 $H\nmid k$。", 10.4, GRAY)
    last = rows[-1]
    label(.503, .064, rf"$H={last['h']}$ 时，顺排为 {last['ordered']:,.2f}，递归均值为 {last['mean']:.2f}。", 10.5, TEAL, True)

    label(.839, .646, r"取 $z=\exp(-2\pi\mathrm{i}j/30)$，纵轴为 $|P(z)|$。", 11, TEAL)
    ax = box(.718, .246, .25, .335)
    j = np.arange(16)
    y = abs(shifts()[:16])
    colors = [RUST if k == 0 else TEAL if gcd(k, 30) == 1 else SKY for k in j]
    ax.bar(j, y, width=.67, color=colors)
    ax.scatter(15, 0, s=46, edgecolor=INK, lw=1.6, facecolor="white", zorder=3)
    ax.grid(axis="y", color=GRID)
    ax.set(xlim=(-.6, 15.6), ylim=(-.55, 12.7), xticks=j, yticks=[0, 3, 6, 9, 12])
    ax.tick_params(axis="x", labelsize=9)
    ax.text(8.5, 10.7, r"$P(1)=12$", color=RUST, ha="center", fontsize=12)
    ax.text(8.5, 8.5, r"$P(-1)=0$", color=INK, ha="center", fontsize=12)
    label(.839, .141, r"横轴为 $j$，其余 14 个位置由共轭对称补齐。", 10.5, GRAY)
    label(.839, .064, r"绿色柱对应 30 次本原单位根，此时 $P(z)=1$。", 10.5, TEAL, True)

    fig.savefig(Path(__file__).with_suffix(".png"), dpi=110)
    plt.close(fig)


if __name__ == "__main__":
    main()
