"""An ideal translation notch, a lower resonance and the Fejer sum."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt, ticker
from matplotlib.lines import Line2D
import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from shared_denominator import C, J0, L, M, U, X, compute, envelope, fejer

INK, GRAY, GRID = "#123046", "#456177", "#dae5eb"
RUST, TEAL, BLUE = "#b34418", "#006953", "#265599"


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

    def box(left, width):
        ax = fig.add_axes([left, .218, width, .374])
        ax.spines[:].set_visible(False)
        ax.tick_params(which="both", length=0, pad=7, colors=GRAY, labelsize=10)
        ax.grid(axis="y", color=GRID)
        ax.set_axisbelow(True)
        return ax

    label(.5, .934, "共用分母后，三叉平移能同时压低两个频段吗？", 19, bold=True)
    label(.5, .862, rf"$C={C}$，$x=j/C$，$X=1/1024$。前两图取理想振幅乘子的模，"
          "右图核对不同平移之间的加权平方和。", color=GRAY, size=12)
    for x in (.331, .654):
        fig.add_artist(Line2D([x, x], [.046, .783], color=GRID, transform=fig.transFigure))
    for x, title in [(.165, "目标频段内的一步抵消"), (.492, "更低频段出现放大"),
                     (.826, "正核给出的能量下界")]:
        label(x, .731, title, 14, bold=True)

    ax = box(.061, .244)
    zero = 1/float(U*X)
    ratio = np.sort(np.r_[np.linspace(1, 1.01, 501), zero])
    ax.plot(ratio, envelope(ratio), color=GRAY, lw=2, label="连续包络")
    ax.scatter(data["target"]/(C*float(X)), data["t"], s=21, color=TEAL, zorder=3,
               edgecolors="white", linewidths=.45, label="整数网格")
    ax.set(xlim=(.99975, 1.01025), xticks=np.linspace(1, 1.01, 6), ylim=(-.0009, .021),
           yticks=np.arange(5)*.005)
    ax.xaxis.set_major_formatter(ticker.FormatStrFormatter("%.3f"))
    ax.text(zero, .0136, "连续零点", ha="center", color=GRAY)
    ax.text(zero, .0115, f"{zero:.6f}", ha="center", color=GRAY)
    ax.legend(loc="lower center", bbox_to_anchor=(.5, 1.013), ncols=2, frameon=False,
              handletextpad=.3, columnspacing=1.5)
    label(.165, .123, r"横轴为 $x/X$，纵轴为 $L=1$ 时的振幅倍率", 10.6, GRAY)
    label(.165, .054, f"连续包络小于 0.02，{len(data['target'])} 个网格点均在界内。", 11, TEAL, True)

    ax = box(.392, .24)
    ax.set_yscale("log")
    ax.set(xlim=(-.2, L+.25), xticks=data["levels"], ylim=(1.e-15, 3.e5),
           yticks=[1.e-14, 1.e-10, 1.e-6, 1.e-2, 1.e2])
    ax.yaxis.set_minor_locator(ticker.NullLocator())
    ax.axhline(1, color=GRAY, lw=1.15, ls=(0, (3, 3)))
    for values, color, mark in ((data["minimum"], RUST, "s"), (data["maximum"], TEAL, "o")):
        ax.plot(data["levels"], values, color=color, lw=2.2, marker=mark, markersize=6.5,
                markeredgecolor="white", markeredgewidth=.8)
    ax.text(.12, 1700, r"$X/8$ 附近的最小值", color=RUST, size=10.5)
    ax.text(8, .019, r"$j=C$ 保持为 1", color=GRAY, ha="right", size=10.5)
    ax.text(.45, 3.e-9, r"$X$ 附近的最大值", color=TEAL, size=10.5)
    label(.492, .65, "两个频段都取整数网格上的振幅倍率", 11, BLUE)
    label(.492, .123, r"三叉递归次数 $L$（纵轴取对数）", 10.6, GRAY)
    label(.492, .054, rf"第 {L} 轮，低频段的倍率超过 {int(data['minimum'][-1]):,}。", 11, RUST, True)

    ax = box(.719, .253)
    upper = np.unique(np.r_[np.geomspace(512, 131072, 501).astype(int), J0])
    T = fejer(upper, data["counts"])
    assert np.all(T >= data["floor"])
    ax.set_xscale("log", base=2)
    ax.set(xlim=(430, 156000), xticks=[2**i for i in range(9, 18, 2)],
           ylim=(-.035, 1.06), yticks=np.arange(6)/5)
    ax.plot(upper, T, color=BLUE, lw=2.4)
    ax.axhline(data["floor"], color=RUST, lw=1.2, ls=(0, (3, 3)))
    v = fejer(J0, data["counts"])
    ax.scatter([J0], [v], s=58, color=BLUE, zorder=4, edgecolors="white")
    ax.text(J0*1.18, .515, f"$J={J0}$", color=BLUE)
    ax.text(J0*1.18, .42, f"$T_J={v:.4f}$", color=BLUE)
    ax.text(580, .265, f"下界 {data['floor']:.4f}", color=RUST, size=10.5)
    label(.826, .65, rf"$L={L}$ 时的归一化三角权和 $T_J$", 11, BLUE)
    label(.826, .123, r"三角核宽度 $J$（横轴取对数）", 10.6, GRAY)
    label(.826, .054, f"{M:,} 份读数只有 {2*L+1} 个不同平移，重复提高了下界。", 11, TEAL, True)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=110)
    plt.close(fig)


if __name__ == "__main__":
    main()
