"""Expected energy of the sparse rotating phase table at the critical weight."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt, ticker
from matplotlib.lines import Line2D
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from henon_critical_focus import windows


INK, GRAY, GRID = "#102e43", "#476074", "#d9e4ea"
RUST, TEAL = "#b84312", "#00705b"


def label(fig, x, y, text, size=11, color=INK, bold=False):
    fig.text(x, y, text, ha="center", va="center", size=size, color=color,
             weight="bold" if bold else "normal")


def axes(fig, center, prime=True):
    ax = fig.add_axes([center-.109, .224, .237, .401])
    ax.spines[["left", "top", "right"]].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(which="both", length=0, pad=7, colors=GRAY, labelsize=10)
    ax.grid(axis="y", color=GRID)
    ax.set_axisbelow(True)
    if prime:
        ax.set(xscale="log", xlim=(19, 3.2e6), xticks=[10.**i for i in range(2, 7)])
    return ax


def total(ax, rows):
    p = list(rows)
    ax.set(ylim=(.048, .114), yticks=[.05, .06, .07, .08, .09, .10, .11])
    ax.axhline(1/16, color=GRAY, lw=1.3, ls=(0, (4, 3)))
    ax.plot(p, [r["total"] for r in rows.values()], "s-", ms=7, lw=1.9,
            color=RUST, markeredgecolor="white", markeredgewidth=.7)
    ax.plot(p, [r["joint"] for r in rows.values()], "o-", ms=5, lw=1.4,
            color=TEAL, markeredgecolor="white", markeredgewidth=.7)
    ax.text(58, .103, "全部角阶", color=RUST)
    ax.text(1.3e5, .054, r"单项 $(K,1)$", color=TEAL, ha="right")
    ax.text(1.7e6, .077, r"共同极限 $1/16=0.0625$", color=GRAY, ha="right")


def spill(ax, rows):
    p = list(rows)
    ax.set(yscale="log", ylim=(3.e-10, 1.6), yticks=[10.**(-i) for i in range(0, 10, 2)])
    ratio = [1-r["share"] for r in rows.values()]
    ax.plot(p, ratio, "o-", color=TEAL, ms=6.4, lw=1.9,
            markeredgecolor="white", markeredgewidth=.8)
    ax.text(1.6e6, 3.e-3, r"$K=16$ 时约 $5.26\times 10^{-5}$", color=GRAY, ha="right")
    ax.text(42, 4.e-9, r"$K=128$ 时约 $1.60\times 10^{-9}$", color=GRAY)


def orders(ax, row):
    K = row["K"]
    x = np.arange(1, 2*K+1)
    values = row["weights"][:len(x)]
    ax.set(yscale="log", xlim=(0, 2*K+1), xticks=[1, 8, 16, 24, 32],
           ylim=(1.e-8, .35), yticks=[10.**(-i) for i in (1, 3, 5, 7)])
    ax.vlines(x, 1.e-8, values, colors=np.where(x == K, TEAL, RUST), lw=2)
    for selected, color in ((x != K, RUST), (x == K, TEAL)):
        ax.plot(x[selected], values[selected], "o", color=color, ms=5.5,
                markeredgecolor="white", markeredgewidth=.6)
    ax.text(K+1.2, .031, f"{values[K-1]:.6f}", color=TEAL)
    ax.text(K-1.5, 3.e-5, r"$k=K=16$", color=TEAL, ha="right")


def main():
    fonts = {f.name for f in font_manager.fontManager.ttflist}
    family = next((f for f in ("Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei",
                               "SimHei", "PingFang SC") if f in fonts), "DejaVu Sans")
    plt.rcParams.update({"font.family": [family, "DejaVu Sans"], "text.color": INK,
                         "font.size": 11, "axes.unicode_minus": False})
    rows = windows()
    fig = plt.figure(figsize=(18, 7.2), facecolor="white")
    label(fig, .5, .937, "原始谱权重下，低频能量能集中到一个高角阶吗？", 19, bold=True)
    label(fig, .5, .865, r"七个连续筛孔决定周期 $bP$，在 $s=bt$ 处改变相位。"
          r"各图给出相位表平均后的块内能量，角阶权重为 $k^{-3/2}$。", color=GRAY)
    for x in (.333, .667):
        fig.add_artist(Line2D([x, x], [.049, .813], transform=fig.transFigure, color=GRID))
    for x, title, note, caption, conclusion in (
        (.165, "总量与单项", r"虚线标出极限，角阶 $K$ 取最近整数",
         r"最新素数 $p_r$（对数轴）", "单个空间指标逐渐占据全部低频能量。"),
        (.497, "其余项占总量的比例", r"去掉角阶 $K$、空间指标 1 的贡献",
         r"最新素数 $p_r$（双对数图）", r"单项占比趋于 1，频带 $K/(bP)$ 趋于零。"),
        (.831, "固定一块看各个角阶", r"$p_r=4093$，纵轴为 $k^{-3/2}E_{B,k}$",
         r"角阶 $k$（纵轴取对数）", "本例中相邻两阶的贡献均小于千万分之一。")):
        label(fig, x, .765, title, 14, bold=True)
        label(fig, x, .703, note, size=11, color=GRAY)
        label(fig, x, .121, caption, size=11, color=GRAY)
        label(fig, x, .053, conclusion, size=11, bold=True)
    total(axes(fig, .165), rows)
    spill(axes(fig, .497), rows)
    orders(axes(fig, .831, prime=False), rows[4093])
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=112)
    plt.close(fig)


if __name__ == "__main__":
    main()
