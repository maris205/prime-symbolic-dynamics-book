"""Figure 11.13.1. Python 3.10+, NumPy, Matplotlib. Eight distances, no fit."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import numpy as np
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from henon_return_spectrum import B, EPS, LIMIT, measure, prediction

INK, GREY, GRID = "#152F45", "#506579", "#DEE6EA"
TEAL, ORANGE, BLUE = "#007569", "#BA4621", "#3657AB"


def draw():
    available = {f.name for f in font_manager.fontManager.ttflist}
    zh = next((f for f in ("Noto Sans CJK SC", "Source Han Sans SC",
                          "Microsoft YaHei", "SimHei") if f in available), None)
    if zh:
        plt.rcParams["font.family"] = [zh, "DejaVu Sans"]
    plt.rcParams.update({"text.color": INK, "axes.labelcolor": INK,
                         "xtick.color": GREY, "ytick.color": GREY,
                         "font.size": 11, "axes.labelsize": 12})

    def label(chinese, english):
        return chinese if zh else english

    fig, (left, right) = plt.subplots(1, 2, figsize=(13.6, 6.65), facecolor="white")
    fig.subplots_adjust(left=.075, right=.963, bottom=.23, top=.735, wspace=.235)
    fig.text(.5, .915, label("从离散谱回到连续谱", "From discrete lines to a continuous spectrum"),
             ha="center", fontsize=20, weight="bold")
    fig.text(.5, .85, label("Hénon 邻对日程　前八种间距", "Hénon adjacent pairs, first eight distances")
             + r"       $u=\tau=c=1$" + label("　　能量单位", "      Energy scale")
             + r"   $B=e^\gamma$", ha="center", fontsize=12, color=GREY)
    for ax in (left, right):
        ax.spines[["top", "right"]].set_visible(False)
        ax.spines[["bottom", "left"]].set_color("#A6BACA")
        ax.tick_params(pad=5)
        ax.set_axisbelow(True)
        ax.grid(axis="y", color=GRID, lw=.8)
    left.set_title(label("乘子差的累计谱质量", "Cumulative spectral mass"),
                   fontsize=14, loc="left", pad=16)
    right.set_title(label("两种返回规则的相关缺口", "Correlation deficit under two returns"),
                    fontsize=14, loc="left", pad=16)
    scale = np.array(EPS)
    colors = {0: ORANGE, 1: BLUE, 3: TEAL}
    for flip, n, color, marker, name in [
            (True, 512, TEAL, "o", label("翻号返回", "Sign flip")),
            (False, 511, ORANGE, "s", label("原样返回", "Periodic"))]:
        gaps = []
        for i, eps in enumerate(EPS):
            energy, mass = measure(eps, n)
            gaps.append(LIMIT - mass @ np.exp(-energy))
            if flip and i in colors:
                z = energy/B
                ok = z <= 1.22
                left.step(np.r_[0, z[ok], 1.22], np.r_[0, mass[ok].cumsum(),
                          mass[ok].sum()], where="post", lw=1.65, color=colors[i],
                          label=rf"$\varepsilon=10^{{-{i+2}}}$")
        coeff = prediction(flip=flip)
        right.loglog(scale, np.sqrt(scale)*coeff, "--", color=color, lw=1.7)
        right.loglog(scale, gaps, ls="none", marker=marker, ms=7.2, mec="white",
                     mew=.9, color=color, label=name+"   $"+f"{coeff:.4f}"+r"\sqrt{\varepsilon}$")
    left.plot([0, 1, 1.22], [0, 1, 1], color=INK, lw=1.55, ls=(0, (4, 3)),
              label=label("连续极限", "Limit"))
    left.set(xlim=(0, 1.22), ylim=(0, 1.04), xticks=np.arange(0, 1.21, .2))
    left.set_xlabel(label("能量", "Energy")+r"   $E/B$", labelpad=8)
    left.set_ylabel(label("累计质量", "Cumulative mass"), labelpad=8)
    left.legend(loc="upper left", frameon=True, edgecolor="none", fontsize=10)
    right.set(xlim=(1.55e-2, .66e-6), ylim=(2.8e-4, .46))
    right.set_xticks(scale)
    right.set_xlabel(label("耦合强度", "Coupling")+r"   $\varepsilon$", labelpad=8)
    right.set_ylabel(r"$C_0(1)-C_\varepsilon(1)$", labelpad=7)
    lines, names = right.get_legend_handles_labels()
    lines.append(Line2D([0], [0], color=GREY, lw=1.45, ls="--"))
    names.append(label("理论首项", "Leading term"))
    right.legend(lines, names, loc="lower left", frameon=True, edgecolor="none", fontsize=10)
    fig.text(.5, .052, label("左图采用翻号返回。右图各点由 Fourier 矩阵计算，虚线系数来自边界公式。",
                              "Fourier samples are compared with the boundary formulas. The left panel uses sign flips."),
             ha="center", color=GREY, fontsize=11)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    draw()
