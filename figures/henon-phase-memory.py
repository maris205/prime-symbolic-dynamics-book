"""Figure 11.35.1. Variance removed, the active depth, and sign reversals."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import PercentFormatter
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
import henon_phase_memory as tree
import henon_phase_cross as cross

INK, GRAY, GRID = "#133149", "#465e73", "#dbe5ec"
GREEN, BLUE, ORANGE = "#08775e", "#2a64a0", "#bb4b24"


def label(fig, x, y, s, size=11, color=INK, bold=False):
    fig.text(x, y, s, va="center", ha="center", color=color,
             size=size, weight="bold" if bold else "normal")


def panel(fig, x, title, unit, xlabel, conclusion):
    label(fig, x, .802, title, 14, bold=True)
    label(fig, x, .738, unit, 11.5, GRAY)
    label(fig, x, .145, xlabel, 11.5, GRAY)
    label(fig, x, .071, conclusion, 11.5, bold=True)
    ax = fig.add_axes([x-.121, .247, .255, .385])
    ax.spines[["left", "top", "right"]].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(length=0, pad=7, colors=GRAY, labelsize=10.5)
    ax.grid(axis="y", color=GRID)
    ax.set_axisbelow(True)
    return ax


def legend(ax):
    ax.legend(ncol=3, loc="lower center", bbox_to_anchor=(.5, .99),
              columnspacing=1.3, handlelength=1.7, frameon=False, fontsize=10.5)


def main():
    family = next(f for f in ("Noto Sans CJK SC", "Source Han Sans SC",
                             "Microsoft YaHei", "SimHei", "PingFang SC")
                  if f in {item.name for item in font_manager.fontManager.ttflist})
    plt.rcParams.update({"font.family": [family, "DejaVu Sans"], "font.size": 11,
                         "text.color": INK, "axes.unicode_minus": False})
    fig = plt.figure(figsize=(20.4, 6.85), facecolor="white")
    label(fig, .5, .922, "共用相位能抵消多少取整波动？", 22, bold=True)
    for x in (.336, .665):
        fig.add_artist(Line2D([x, x], [.068, .843], transform=fig.transFigure, color=GRID))
    data = tree.windows(samples=257)
    ax = panel(fig, .169, "各块内部逐层平分角格",
               "α = 1/3，相对独立取整的方差降幅",
               "高度窗起点   $\\log_2 R$", "相同速度列上，条件均值保持不变。")
    ps = list(data)
    saved = [100*(1-row["tree"]/row["ind"]) for row in data.values()]
    ax.bar(ps, saved, width=1.15, color=[BLUE]*5+[GREEN], zorder=3)
    for p, y in zip(ps, saved):
        ax.text(p, y+1.8, f"{y:.1f}%", ha="center", color=INK, weight="bold")
    ax.set(xticks=ps, ylim=(0, 61), yticks=[0, 20, 40, 60])
    ax.yaxis.set_major_formatter(PercentFormatter(100))

    ax = panel(fig, .5, "剩余波动集中在哪一层",
               "α = 1/3，$R=2^{20}$，单块各层的方差贡献",
               "父角格数   $D$", "组数翻倍时，最大贡献向下一层移动。")
    for m, color, marker in zip([16, 17, 18], [BLUE, GREEN, ORANGE], ["o", "s", "^"]):
        vals = data[20]["blocks"][1 << m][:7]
        ax.plot(range(7), vals, lw=2.3, color=color, marker=marker, ms=6,
                label=f"$B=2^{{{m}}}$")
        print("logB", m, "level contributions", vals.round(4))
    ax.set(xticks=range(7), xticklabels=[1 << d for d in range(7)],
           ylim=(0, 120), yticks=[0, 30, 60, 90, 120])
    legend(ax)

    ax = panel(fig, .831, "把相邻两块的方向也连起来",
               "α = 1/5，相对仅块内共享的两块方差降幅",
               "高度窗起点   $\\log_2 R$", "同一对块换一个高度窗，抵消可能变成放大。")
    pair = cross.windows(samples=257)
    ps = list(pair)
    ax.axhspan(-22, 0, color="#fdf0eb", zorder=0)
    ax.axhline(0, lw=1, color=GRAY)
    for lam, name, color, marker in ((.25, "1/4", BLUE, "^"), (.5, "1/2", GREEN, "s"),
                                      (1., "1", ORANGE, "o")):
        ys = [100*(1-row["joint"][lam]/row["base"]) for row in pair.values()]
        ax.plot(ps, ys, lw=2.2, marker=marker, ms=5.5, color=color, label=f"λ = {name}")
    ax.set(xticks=ps, ylim=(-22, 54), yticks=[-20, 0, 20, 40])
    ax.yaxis.set_major_formatter(PercentFormatter(100))
    legend(ax)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=124)
    plt.close(fig)


if __name__ == "__main__":
    main()
