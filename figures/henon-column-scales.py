"""Routing of old phase bins and two conditional cross responses."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import colors, font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from column_scales import A, N, R, T, centres, compute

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

    def box(left, width, grid=True):
        ax = fig.add_axes([left, .218, width, .374])
        ax.spines[:].set_visible(False)
        ax.tick_params(which="both", length=0, pad=7, colors=GRAY, labelsize=10)
        if grid:
            ax.grid(axis="y", color=GRID)
            ax.axhline(0, color="#8199a8", lw=1)
        ax.set_axisbelow(True)
        return ax

    label(.5, .934, "由筛除重数分配尺度，哪些角阶能得到负响应？", 19, bold=True)
    label(.5, .862, rf"$r={R}$，$N={N}$，$T={T}$，$a={A}$。"
          r"固定旧表，$H(k)$ 表示新旧交叉项的条件均值除以旧振幅的模方。", color=GRAY, size=12)
    for x in (.331, .654):
        fig.add_artist(Line2D([x, x], [.046, .783], color=GRID, transform=fig.transFigure))
    for x, title in [(.165, "同一列怎样读完六个尺度？"), (.492, "等距中心覆盖连续角阶"),
                     (.826, "倍增中心留下间隙")]:
        label(x, .731, title, 14, bold=True)

    ax = box(.044, .264, grid=False)
    palette = colors.ListedColormap(["#e0f1ed", "#aedfd2", "#72bfad", "#268979", "#086758", "#123e48"])
    ax.pcolormesh(np.arange(16)-.5, np.arange(N+1)-.5, data["table"], cmap=palette,
                  vmin=.5, vmax=N+.5, edgecolors="white", linewidth=.8)
    ax.set(xlim=(-.5, 14.5), ylim=(N-.5, -1.23), xticks=range(15), yticks=[-1, *range(N)],
           yticklabels=[r"$c_\ell$", *range(N)])
    for ell, c in enumerate(data["classes"]):
        ax.text(ell, -1, str(c), color=RUST if c else GRAY, size=10, ha="center", va="center")
        for h in range(N):
            d = data["table"][h, ell]
            ax.text(ell, h, str(d), color=INK if d < 4 else "white",
                    ha="center", va="center", size=10)
    label(.165, .654, r"上排是筛除重数，色格内是尺度编号 $d$", 11, TEAL)
    label(.165, .123, r"横轴为旧相位区间 $\ell$，纵轴为层对 $h$", 10.6, GRAY)
    label(.165, .054, "重数改变顺序，每列把六个尺度各读一次。", 11, TEAL, True)

    ax = box(.381, .253)
    k = data["k"]
    select = (k >= T//2) & (k <= 8*T)
    x = k[select]/T
    y = data["consecutive"][select]
    ax.fill_between(x, 0, np.minimum(0, y), color=TEAL, alpha=.14)
    ax.fill_between(x, 0, np.maximum(0, y), color=RUST, alpha=.15)
    ax.plot(x[x <= 1], y[x <= 1], color=RUST, lw=2.3)
    ax.plot(x[x >= 1], y[x >= 1], color=TEAL, lw=2.3)
    ax.scatter(.5, y[0], color=RUST, s=48, zorder=3)
    ax.scatter([2, 7], data["consecutive"][[2*T, 7*T]], color=TEAL, s=42, zorder=3)
    ax.set(xlim=(.2, 8.2), ylim=(-1.55, 6.65), xticks=range(1, 9), yticks=[-1, 0, 2, 4, 6])
    ax.text(.99, 5.07, r"$H(T/2)\approx 6$", color=RUST)
    ax.text(4.5, 1.02, r"$2T\leq k\leq7T$，$H(k)\approx-1$", color=TEAL, ha="center")
    label(.492, .654, r"$K_d=(d+1)T$", 12, TEAL)
    label(.492, .123, r"横轴为 $k/T$，纵轴为 $H(k)$", 10.6, GRAY)
    label(.492, .054, "这 161 个连续角阶的响应都接近 −1。", 11, TEAL, True)

    ax = box(.712, .264)
    select = k >= T
    x = k[select]/T
    y = data["dyadic"][select]
    ax.set_xscale("log", base=2)
    ax.fill_between(x, 0, y, color=BLUE, alpha=.12)
    ax.plot(x, y, color=BLUE, lw=1.8)
    idx = centres("dyadic")
    ax.scatter(idx/T, data["dyadic"][idx], color=BLUE, s=45, zorder=3)
    ticks = [1, 2, 4, 8, 16, 32, 64]
    ax.set(xlim=(.94, 74), ylim=(-1.18, .17), xticks=ticks, xticklabels=ticks,
           yticks=[-1, -.75, -.5, -.25, 0])
    label(.826, .654, r"$K_d=2^d T$，每个频段的半宽仍为 $T$", 11, BLUE)
    label(.826, .123, r"横轴为 $k/T$（对数轴），纵轴为 $H(k)$", 10.6, GRAY)
    label(.826, .054, "六个中心的响应都接近 −1，间隙内为零。", 11, BLUE, True)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=110)
    plt.close(fig)


if __name__ == "__main__":
    main()
