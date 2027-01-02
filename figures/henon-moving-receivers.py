"""Position, signed Fourier amplitudes, and energy of two moving receivers."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from moving_receivers import OFFSETS, compute

INK, GRAY, GRID = "#123046", "#456177", "#dae5eb"
RUST, TEAL = "#b34418", "#006953"


def main():
    data = compute()
    a, b = data["a"], data["b"]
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

    label(.5, .934, "两个不同筛层的接收端，怎样逐频抵消？", 19, bold=True)
    label(.5, .862, r"有限半格表上，A 读取空间模 1，B 读取空间模 8。两端的五条频率逐一相同，空间比均为 $8/11$。", 12, GRAY)
    for x in (.334, .674):
        fig.add_artist(Line2D([x, x], [.046, .783], color=GRID, transform=fig.transFigure))
    for x, title in [(.169, "同一位置，两个层对"),
                     (.503, "五条频率上的反号振幅"),
                     (.839, "改变符号关系后的能量")]:
        label(x, .731, title, 14, bold=True)

    label(.169, .646, r"每条线段从 $t=1$ 延伸至 $t=2$。", 11, TEAL)
    ax = box(.049, .246, .26, .335)
    ax.axvspan(1, 2, color="#eff6f7", lw=0)
    for offset, (start, stop) in zip(OFFSETS, a["u"]):
        ax.plot([start, stop], [offset, offset], color=TEAL, lw=2.6)
        ax.scatter(start, offset, color=TEAL, s=46, zorder=3)
        ax.scatter(stop, offset, color="white", edgecolor=TEAL, linewidth=1.8, s=46, zorder=3)
    ax.set(xlim=(.98, 2.02), xticks=np.linspace(1, 2, 6), ylim=(-2.55, 2.55),
           yticks=OFFSETS, yticklabels=[f"$v={v}$" for v in OFFSETS])
    ax.grid(axis="x", color=GRID)
    label(.169, .141, r"横轴为共同位置 $u$。所有区间都在 $(1,2)$ 内。", 10.6, GRAY)
    label(.169, .064, rf"A 在第 $r+{a['first']}$、$r+{a['first']+1}$ 层，B 在第 $r+{b['first']}$、$r+{b['first']+1}$ 层。", 10.6, TEAL, True)

    label(.434, .646, "■   A 端正号", 11, TEAL, True)
    label(.567, .646, "■   B 端反号", 11, RUST, True)
    ax = box(.382, .246, .264, .335)
    ax.bar(OFFSETS, 48*a["z"][0, 0].real, color=TEAL, width=.52)
    ax.bar(OFFSETS, 48*b["z"][1, 0].real, color=RUST, width=.52)
    ax.axhline(0, lw=1.05, color=INK)
    ax.set(xlim=(-2.55, 2.55), ylim=(-6.6, 6.6), xticks=OFFSETS,
           xticklabels=[f"{omega:,}" for omega in a["omega"]], yticks=np.arange(-6, 7, 2))
    ax.grid(axis="y", color=GRID)
    label(.503, .141, r"横轴为角频率 $\omega$，纵轴为 $48\,\mathrm{Re}\, Z$。", 10.6, GRAY)
    label(.503, .064, r"正、负角侧分别检验，反号残差都小于 $10^{-12}$。", 10.4, TEAL, True)

    label(.839, .646, r"以单端五条线的加权能量为 1。", 11, TEAL)
    ax = box(.713, .246, .25, .335)
    ax.grid(axis="y", color=GRID)
    ax.axhline(1, color=GRAY, ls="--", lw=1.1)
    for pos, (ratio, color) in enumerate(zip(data["ratios"], [RUST, GRAY, TEAL])):
        ax.bar(pos, ratio, width=.53, color=color)
        if ratio < 1.e-12:
            ax.scatter(pos, 0, s=54, facecolor="white", edgecolor=color, linewidth=2, zorder=3)
        ax.text(pos, ratio+.16, f"{ratio:.0f}", color=color, fontsize=13, weight="bold",
                ha="center", va="bottom")
    ax.set(xlim=(-.53, 2.53), ylim=(-.2, 4.75), xticks=[0, 1, 2],
           xticklabels=["同号", "独立", "反号"], yticks=np.arange(5))
    label(.839, .141, r"每条线先相加再取模方，乘权重 $\delta^{-3/2}$。", 10.6, GRAY)
    label(.839, .064, "这里只核算五条线的条件均值，未计入抽样方差。", 10.4, TEAL, True)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=110)
    plt.close(fig)


if __name__ == "__main__":
    main()
