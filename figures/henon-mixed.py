"""Figure 11.18.1. Fixed twists and independent uniform twists."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from henon_mixed import all_holes, decode, ROOTS
from henon_mixed_average import stats


def draw():
    fonts = {f.name for f in font_manager.fontManager.ttflist}
    font = next((f for f in ("Noto Sans CJK SC", "Source Han Sans SC",
                             "Microsoft YaHei", "SimHei") if f in fonts), None)
    if font:
        plt.rcParams["font.family"] = [font, "DejaVu Sans"]

    def tr(cn, en):
        return cn if font else en

    ink, grey, grid = "#102E45", "#50687A", "#D8E2E8"
    teal, blue, coral = "#00756B", "#3359A5", "#BE481F"
    plt.rcParams.update({"font.size": 11, "text.color": ink, "axes.labelcolor": ink,
                         "xtick.color": grey, "ytick.color": grey, "axes.titlecolor": ink,
                         "axes.unicode_minus": False})
    fig = plt.figure(figsize=(13, 6.6), facecolor="white")
    fig.text(.5, .917, tr("交换返回后，谱里留下了什么？",
                          "What survives the two-channel exchange?"),
             size=21, weight="bold", ha="center")
    fig.lines.append(Line2D([.483, .483], [.098, .839], lw=1, color=grid,
                            transform=fig.transFigure))
    fig.text(.24, .813, tr("固定扭角 · 从方向读出交汇位置",
                          "Fixed twist · reading the residue"),
             size=14, weight="bold", ha="center")
    fig.text(.73, .813, tr("独立抽角 · 平均误差和计数波动",
                          "Independent twists · mean error and spread"),
             size=14, weight="bold", ha="center")

    ax = fig.add_axes([.028, .135, .417, .634])
    pts = 1e8*all_holes()
    assert [decode(z) for z in pts] == list(range(15))
    radius = abs(pts).mean()
    ax.set_aspect("equal")
    ax.set(xlim=(-1.85, 1.85), ylim=(-1.82, 1.82))
    ax.axis("off")
    ax.add_patch(plt.Circle((0, 0), radius, ec=grid, fill=False, lw=1))
    ax.axvline(0, color=grid, lw=.85)
    for j, (u, z) in enumerate(zip(ROOTS, pts)):
        color = coral if j == 7 else teal
        ax.plot([0, z.real], [0, z.imag], lw=2.7 if j == 7 else .92,
                color=color if j == 7 else "#ACCDC9")
        ax.scatter(z.real, z.imag, color=color, ec="white", lw=1,
                   s=102 if j == 7 else 57, zorder=5)
        ax.text(1.57*u.real, 1.57*u.imag, str(j), ha="center", va="center",
                size=12, weight="bold" if j == 7 else "normal",
                color=coral if j == 7 else ink)
    ax.scatter([0], [0], s=23, color=ink, zorder=6)
    ax.annotate(tr("原点筛孔", "Origin"), xy=(pts[7].real, pts[7].imag),
                xytext=(-1.7, -.53), va="bottom", ha="center",
                weight="bold", color=coral, size=10.3)
    ax.text(.18, -.04, r"$\rm Re$", size=9, va="top", color=grey)
    ax.text(.04, .54, r"$\rm Im$", size=9, va="center", color=grey)
    fig.text(.238, .077, tr("只接 3 和 5，圆周数字为交汇距离模 15。",
                             "Only 3 and 5. Labels give the joint hit modulo 15."),
             ha="center", size=10.7, color=grey)

    ax = fig.add_axes([.561, .22, .385, .51])
    exponents = np.arange(8, 21, 2)
    err, _, sd = np.array([stats(2**int(j)) for j in exponents]).T
    ax.set_yscale("log")
    ax.minorticks_off()
    ax.set(xlim=(7.6, 20.5), ylim=(.00032, 520.))
    ax.set_xticks(exponents, [rf"$2^{{{j}}}$" for j in exponents])
    ax.set_yticks([.001, .01, .1, 1., 10., 100.],
                  ["0.001", "0.01", "0.1", "1", "10", "100"])
    ax.grid(axis="y", color=grid, lw=.85)
    ax.set_xlabel(tr("计数阈值 X", "Threshold X"), labelpad=5)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(axis="both", length=0, pad=6)
    ax.plot(exponents, sd, "o-", ms=7, mec="white", color=blue, lw=2.2)
    ax.plot(exponents, abs(err), "s-", ms=7, mec="white", color=teal, lw=2.2)
    ax.text(8.1, 12, tr("计数标准差", "Standard deviation"), color=blue, weight="bold")
    ax.text(9.6, .0041, tr("均值与主部之差的绝对值", "Absolute mean error"),
            color=teal, weight="bold", size=10.2)
    ax.text(20.1, sd[-1]*1.5, f"{sd[-1]:.2f}", ha="right", color=blue)
    ax.text(20.1, abs(err[-1])*4.6, f"{abs(err[-1]):.6f}", ha="right", color=teal)
    fig.text(.746, .077, tr("整数速度，按角度积分。纵轴为对数刻度。",
                             "Integer speeds, integrated over twists. Log scale."),
             ha="center", size=10.7, color=grey)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=145)
    plt.close(fig)


if __name__ == "__main__":
    draw()
