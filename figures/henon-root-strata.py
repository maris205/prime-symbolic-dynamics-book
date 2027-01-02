"""Whole-root stratification and weighted variance on a finite cone."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import colors, font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from root_strata import P, J, V, compute, strata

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

    label(.5, .934, "根间分层后，降低的方差去了哪里？", 19, bold=True)
    label(.5, .862, r"每包 17 个根，共 240 包。固定列位置，比较 $1\leq j\leq9$、"
          r"$4080j\leq k^\prime\leq1.01\times4080j$ 内新增读数的加权条件方差。", 12, GRAY)
    for x in (.353, .688):
        fig.add_artist(Line2D([x, x], [.046, .783], color=GRID, transform=fig.transFigure))
    for x, title in [(.177, "同一筛除记录改变分位层的次序"),
                     (.52, "倍数阶下降，非倍数阶上升"),
                     (.844, "把两类角阶重新相加")]:
        label(x, .731, title, 14, bold=True)

    ax = box(.045, .25, .289, .294)
    palette = colors.LinearSegmentedColormap.from_list("groups", ["#e7f4ef", "#7bcbb4", "#006953"])
    table = np.stack([strata(c, 4) for c in range(3)])
    ax.pcolormesh(np.arange(P+1)-.5, np.arange(4)-.5, table, cmap=palette,
                  vmin=0, vmax=P-1, edgecolors="white", linewidth=1.)
    ax.set(xlim=(-.5, P-.5), ylim=(2.5, -.5), xticks=V, yticks=range(3),
           yticklabels=[rf"$c={c}$" for c in range(3)])
    for c in range(3):
        for v, s in enumerate(table[c]):
            ax.text(v, c, str(s), ha="center", va="center", color=INK if s < 11 else "white", size=9.5)
    label(.177, .64, r"固定平移 $\xi=4$，格内写出分位层编号", 11, TEAL)
    label(.177, .138, r"横轴为根编号 $v$，每行都读完全部 17 层。", 10.6, GRAY)
    label(.177, .06, "锁根时，整包共用一个分位点。", 11, TEAL, True)

    ax = box(.402, .213, .265, .366)
    ax.set_yscale("log")
    ax.set(xlim=(.75, 9.25), ylim=(2.e-7, 2.5e-2), xticks=range(1, 10),
           yticks=10.**np.arange(-6, -1))
    ax.grid(axis="y", color=GRID)
    for mode, marker, style in [("locked", "o", "--"), ("stratified", "s", "-")]:
        for channel, color in enumerate([TEAL, RUST]):
            ax.plot(np.arange(1, J), data[mode][:, channel], marker=marker, lw=1.8,
                    color=color, ls=style, ms=5, markerfacecolor="white" if mode == "locked" else color)
    label(.456, .642, "○  虚线为锁根", 10.8, GRAY)
    label(.593, .642, "■  实线为分层", 10.8, GRAY)
    label(.52, .138, r"横轴为空间指标 $j$，纵轴为分项方差（对数轴）。", 10.6, GRAY)
    label(.52, .06, "即使锁根，列位置不同也会留下非倍数波。", 11, TEAL, True)

    ax = box(.743, .231, .237, .343)
    ax.grid(axis="x", color=GRID)
    ax.set(xlim=(0, .0205), ylim=(-.56, 1.56), xticks=[0, .005, .010, .015, .020],
           xticklabels=["0", ".005", ".010", ".015", ".020"],
           yticks=[0, 1], yticklabels=["分层", "锁根"])
    for mode, y in [("locked", 1), ("stratified", 0)]:
        a, b = data[mode].sum(axis=0)
        ax.barh(y, a, .4, color=TEAL)
        ax.barh(y, b, .4, left=a, color=RUST)
        ax.text(a+b, y+.28, f"{a+b:.6f}", ha="right", color=INK, weight="bold")
    label(.786, .642, "■  倍数阶", 11, TEAL, True)
    label(.899, .642, "■  非倍数阶", 11, RUST, True)
    label(.844, .138, r"横轴为九行加权条件方差之和，已除以 $BC$。", 10.6, GRAY)
    share = data["stratified"][:, 1].sum()/data["stratified"].sum()
    label(.844, .06, f"分层后，非倍数阶占本窗口的 {share:.1%}。", 11, RUST, True)

    fig.savefig(Path(__file__).with_suffix(".png"), dpi=110)
    plt.close(fig)


if __name__ == "__main__":
    main()
