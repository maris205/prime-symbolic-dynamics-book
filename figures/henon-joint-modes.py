"""The mean spectrum of two joint modes and independent sampling noise."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from joint_modes import C, J, K, P, W, compute

INK, GRAY, GRID = "#123046", "#456177", "#dae5eb"
RUST, TEAL = "#b34418", "#006953"


def main():
    data = compute()
    z = data["z"]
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

    label(.5, .934, "同一列只抽一次相位，两个空间模能同时读出吗？", 19, bold=True)
    label(.5, .862, r"取 $G=769$，$C=11$，$K=(G+1)/C=70$，活动概率 $p=1/2$。前两图计算四类概率的均值，右图用独立抽样作对照。", 12, GRAY)
    for x in (.334, .674):
        fig.add_artist(Line2D([x, x], [.046, .783], color=GRID, transform=fig.transFigure))
    for x, title in [(.169, "两组匹配与两组错配"),
                     (.503, "两条频带共用一个包络"),
                     (.839, "均值为零的分数模仍有波动")]:
        label(x, .731, title, 14, bold=True)

    label(.169, .647, r"格中为均值的模 $|\mathrm{E}\,Z_{j,k}|$。", 11, TEAL)
    ax = box(.087, .246, .206, .335)
    for row, j in enumerate([C, 3*C, C+1, 3*C+1]):
        for col, k in enumerate([K, 3*K]):
            active = abs(z[j, k]) > 1.e-12
            ax.add_patch(plt.Rectangle((col-.482, row-.453), .964, .906, lw=0,
                                       color=TEAL if active else "#e5f2ef"))
            ax.text(col, row, r"$1/16$" if active else "0", ha="center", va="center",
                    fontsize=12, color="white" if active else TEAL)
    ax.set(xlim=(-.5, 1.5), ylim=(3.5, -.5), xticks=range(2),
           xticklabels=[r"$k=K$", r"$k=3K$"], yticks=range(4),
           yticklabels=[r"$j=C$", r"$j=3C$", r"$j=C+1$", r"$j=3C+1$"])
    label(.169, .141, r"末两行对应 $j/C=12/11$ 和 $34/11$。", 10.6, GRAY)
    label(.169, .064, r"双侧全表的最大核验误差小于 $10^{-12}$。", 10.8, TEAL, True)

    label(.503, .647, r"角阶偏移为 $v$ 和 $3v$，振幅相等。", 11, RUST)
    ax = box(.378, .246, .274, .335)
    v = np.arange(-W, W+1)
    for h, color, marker in [(3, RUST, "o"), (1, TEAL, "D")]:
        amp = abs(z[h*C, h*(K+v)])*8/P
        ax.vlines(h*v, 0, amp, lw=1.3, color=color, alpha=.55)
        ax.scatter(h*v, amp, marker=marker, s=44 if h == 3 else 21,
                   facecolor="white" if h == 3 else color, edgecolor=color, lw=1.2, zorder=3)
    ax.text(-25, .986, r"◆  $j=C$", color=TEAL, fontsize=11)
    ax.text(-25, .851, r"○  $j=3C$", color=RUST, fontsize=11)
    ax.grid(axis="y", color=GRID)
    ax.set(xlim=(-26, 26), xticks=range(-24, 25, 6), ylim=(-.035, 1.08),
           yticks=np.linspace(0, 1, 5))
    label(.503, .141, r"横轴为 $k-hK$，纵轴为 $8|\mathrm{E}\,Z_{hC,k}|/p$。", 10.6, GRAY)
    label(.503, .064, r"$j=3C$ 的正频带内，相邻非零谱线相差三个角阶。", 10.8, RUST, True)

    label(.839, .647, r"两个角阶共用每列的相位，独立重复 8 192 次。", 11, TEAL)
    ax = box(.715, .246, .253, .335)
    frac = J % C != 0
    ax.axhline(1000*data["theoretical"][0], color=INK, lw=1.5, ls="--")
    for row, color, marker in [(0, TEAL, "D"), (1, RUST, "o")]:
        ax.scatter(J[frac]/C, 1000*data["observed"][row, frac], marker=marker, s=24,
                   facecolor="white" if row else color, edgecolor=color, lw=1.05, zorder=3)
    ax.text(.12, .665, r"◆  $k=K$", color=TEAL, fontsize=11)
    ax.text(1.4, .665, r"○  $k=3K$", color=RUST, fontsize=11)
    ax.text(2.9, .665, "┄  理论值", color=INK, fontsize=11)
    ax.grid(axis="y", color=GRID)
    ax.set(xlim=(0, 4), xticks=range(5), ylim=(.61, .672), yticks=np.arange(.61, .671, .01))
    label(.839, .141, r"横轴为非整数 $j/C$，纵轴为 $10^3\mathrm{Var}(Z_{j,k})$。", 10.6, GRAY)
    label(.839, .064, r"独立抽样的逐线方差为 $(p-p^2/32)/G$。", 10.8, TEAL, True)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=110)
    plt.close(fig)


if __name__ == "__main__":
    main()
