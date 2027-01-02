"""Finite odd row: deleted lines, a signed witness, and center accounting."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from odd_scale import G, SHIFTS, compute, power, witness

INK, GRAY, GRID = "#123046", "#456177", "#dae5eb"
RUST, TEAL, SKY = "#b34418", "#006953", "#82a7bc"


def main():
    _, stages = compute()
    sample = witness(stages)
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

    label(.5, .934, "两轮接收能消去多少条原有旁瓣？", 19, bold=True)
    label(.5, .862, r"同一条奇数空间行 $Z=65$ 上，两个前缀各占一半振幅。先将同频项精确相加，再统计非零项与平方和。", 12, GRAY)
    for x in (.334, .674):
        fig.add_artist(Line2D([x, x], [.046, .783], color=GRID, transform=fig.transFigure))
    for x, title in [(.169, "逐轮减少的旁瓣数"),
                     (.503, "一条原有频率怎样消失"),
                     (.839, "中心怎样影响平方和")]:
        label(x, .731, title, 14, bold=True)

    label(.169, .646, r"先接入分母 11、13，再接入 5、7。", 11, TEAL)
    ax = box(.073, .246, .244, .335)
    ax.grid(axis="x", color=GRID)
    counts = [len(row["residual"]) for row in stages]
    for i, count in enumerate(counts):
        ax.barh(i, counts[0], height=.55, color="#eaf1f4")
        ax.barh(i, count, height=.55, color=TEAL)
        ax.text(count+4, i, str(count), color=TEAL, ha="left", va="center",
                fontsize=13, weight="bold")
    ax.set(xlim=(0, 186), xticks=range(0, 161, 40), ylim=(2.55, -.55),
           yticks=range(3), yticklabels=["原表", "第一轮后", "第二轮后"])
    label(.169, .141, r"横轴为非中心频率数，浅色条标出初始规模。", 10.5, GRAY)
    label(.169, .064, "两轮分别消去 108 条和 36 条，未引入新频率。", 10.5, TEAL, True)

    label(.503, .646, rf"取 $Y=1+{SHIFTS[G][-1]}/{G}$，分母 11 可以命中。", 11, TEAL)
    ax = box(.38, .246, .268, .335)
    ax.grid(axis="y", color=GRID)
    ax.axhline(0, lw=1.1, color=INK)
    for i, key in enumerate(("before", "addition", "after")):
        value = float(sample[key])
        color = (RUST, TEAL, INK)[i]
        ax.bar(i, value, width=.5, color=color)
        if not value:
            ax.scatter(i, 0, facecolor="white", edgecolor=color, s=56, lw=2, zorder=3)
        ax.text(i, value+(.026 if value >= 0 else -.026), ["−1/4", "+1/4", "0"][i],
                ha="center", va="bottom" if value >= 0 else "top",
                weight="bold", size=12, color=color)
    ax.set(xlim=(-.56, 2.56), ylim=(-.362, .362), yticks=[-.25, 0, .25],
           xticks=range(3), xticklabels=["原振幅", "接收端", "合并后"])
    label(.503, .141, rf"接收端的角阶为 {sample['k']:,}，空间指标为 {sample['j']}。", 10.5, GRAY)
    label(.503, .064, "把该读数提升到较长周期，仍能精确抵消。", 10.5, TEAL, True)

    label(.782, .646, "■   分组含中心", 10.7, GRAY, True)
    label(.908, .646, "■   合并去中心", 10.7, TEAL, True)
    ax = box(.713, .246, .263, .335)
    ax.grid(axis="y", color=GRID)
    for i, stage in enumerate(stages):
        for dx, value, color in [(-.204, stage["separate"], SKY),
                                 (.204, power(stage["residual"]), TEAL)]:
            value = float(value)
            ax.bar(i+dx, value, color=color, width=.383)
            ax.text(i+dx, value+.095, f"{value:.2f}", ha="center", va="bottom",
                    size=10.5, color=TEAL if color == TEAL else GRAY)
    ax.set(xlim=(-.53, 2.53), ylim=(0, 3.96), yticks=range(4),
           xticks=range(3), xticklabels=["原表", "第一轮后", "第二轮后"])
    label(.839, .141, "每组保留中心时，未加权平方和每轮乘 2/3。", 10.5, GRAY)
    label(.839, .064, "去掉中心后，旁瓣总量不按固定比例递减。", 10.5, TEAL, True)

    fig.savefig(Path(__file__).with_suffix(".png"), dpi=110)
    plt.close(fig)


if __name__ == "__main__":
    main()
