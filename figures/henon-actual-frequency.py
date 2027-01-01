"""Figure 11.56.1. Exact grid intersections and a two-point frequency test."""
from math import fsum
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import NullLocator
import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from actual_frequency import compute

INK, GRAY, GRID = "#123046", "#456177", "#dae5eb"
RUST, TEAL, BLUE = "#b34418", "#006953", "#265599"


def main():
    rows = compute()
    h = np.array([r.h for r in rows])
    base = np.array([r.energy for r in rows])
    ctrl = np.array([r.control for r in rows])
    filt = np.array([r.filtered for r in rows])
    residual = fsum(filt)/fsum(base)
    count = sum(r.count for r in rows)
    assert 6.14e-8 < residual < 6.16e-8

    names = {f.name for f in font_manager.fontManager.ttflist}
    face = next((s for s in ["Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei",
                              "SimHei", "PingFang SC"] if s in names), "DejaVu Sans")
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
        ax.set_xticks(h)
        return ax

    label(.5, .934, "两个平移取值能筛去多少实际邻波？", 19, bold=True)
    label(.5, .862, rf"八个不同素数分母，共 {count:,} 个第一阶频率。"
                      r"左图检验两支路相消，中图和右图只计算其中一支的加权能量。", color=GRAY, size=12)
    for x in (.331, .654):
        fig.add_artist(Line2D([x, x], [.046, .783], color=GRID, transform=fig.transFigure))
    for x, title in [(.165, "同一频率上的两条支路"), (.492, "每层都带来新的能量"),
                     (.826, "平移筛选后的剩余比例")]:
        label(x, .731, title, 14, bold=True)

    ax = box(.054, .253)
    x, v, opp = np.array(rows[0].profile).T
    ax.axhline(0, color=GRAY, lw=.9)
    for y, color, name in [(opp, TEAL, "整倍数支路"), (v, RUST, "素数分母支路")]:
        ax.vlines(x, 0, y, color=color, lw=2.7, alpha=.75)
        ax.scatter(x, y, color=color, s=39, zorder=3, label=name)
    ax.set(xlim=(-1.06, 1.06), xticks=[-1, -.5, 0, .5, 1],
           ylim=(-.024, .024), yticks=[-.02, -.01, 0, .01, .02])
    ax.legend(loc="lower center", bbox_to_anchor=(.5, 1.013), ncols=2, frameon=False,
              handletextpad=.3, columnspacing=1.6)
    label(.165, .123, r"$h=9$，横轴为 $(y-1)/\rho$，纵轴为加权振幅实部", 10.6, GRAY)
    label(.165, .054, "两支路的复振幅逐点相消。", 11, TEAL, True)

    ax = box(.396, .236)
    cum = np.cumsum(base)
    ax.fill_between(h, 0, cum, color=BLUE, alpha=.085)
    ax.plot(h, cum, color=BLUE, lw=2.5, marker="o", markersize=7)
    ax.set(xlim=(8.8, 16.25), ylim=(0, .023), yticks=np.arange(5)*.005)
    ax.text(15.45, cum[-1]+.00015, f"{cum[-1]:.6f}", va="bottom", ha="right",
            weight="bold", color=BLUE, size=11, transform=ax.transData)
    label(.492, .65, r"单支路累计能量 $\sum W^2|Z|^2$", 11, BLUE)
    label(.492, .123, r"层距 $h$，从 $h=9$ 累加至当前层", 10.6, GRAY)
    label(.492, .054, "各层贡献均约为 0.0026。", 11, TEAL, True)

    ax = box(.719, .254)
    ax.set_yscale("log")
    for values, color, name in [(ctrl, GRAY, r"$L=1/2$"), (filt, TEAL, r"$L=2^{16}+2/5$")]:
        ax.plot(h, values/base, lw=2.3, marker="o", markersize=6.7, color=color, label=name)
    ax.set(xlim=(8.8, 16.2), ylim=(1.e-15, 6.), yticks=[10.**(-i) for i in range(0, 16, 3)])
    ax.yaxis.set_minor_locator(NullLocator())
    ax.legend(loc="lower center", bbox_to_anchor=(.5, 1.013), ncols=2, frameon=False,
              handlelength=1.75, columnspacing=1.4, handletextpad=.52)
    label(.826, .123, r"层距 $h$，纵轴为各层剩余能量与原能量之比", 10.6, GRAY)
    label(.826, .054, "八层合计剩余比例为 $" + f"{residual*1e8:.2f}" + r"\times 10^{-8}$。", 11, TEAL, True)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=110)
    plt.close(fig)


if __name__ == "__main__":
    main()
