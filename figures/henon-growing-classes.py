"""Figure 11.47.1. Two finite DFT summaries and the full limiting gain."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt, ticker
from matplotlib.lines import Line2D
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from henon_growing_classes import windows
from henon_growing_profile import profile

INK, GRAY, GRID = "#102e43", "#476074", "#d9e4ea"
TEAL, BLUE, RUST, VIOLET = "#00705b", "#215f9f", "#b84312", "#7244a0"


def label(fig, x, y, text, size=11, color=INK, bold=False):
    fig.text(x, y, text, ha="center", va="center", size=size, color=color,
             weight="bold" if bold else "normal")


def axes(fig, x):
    ax = fig.add_axes([x-.104, .239, .236, .403])
    ax.spines[["left", "top", "right"]].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(which="both", length=0, pad=7, colors=GRAY, labelsize=10)
    ax.grid(axis="y", color=GRID)
    ax.set_axisbelow(True)
    return ax


def projection(ax, data, low=False):
    x = list(data)
    ax.set(xscale="log", yscale="log", xlim=(19, 190000),
           ylim=(.023 if low else .73, 780), xticks=[1.e2, 1.e3, 1.e4, 1.e5],
           yticks=[.1, 1, 10, 100] if low else [1, 10, 100])
    ax.yaxis.set_major_formatter(ticker.FormatStrFormatter("%g"))
    for col, color in (("distinct", BLUE), ("shuffle", RUST), ("sieve", TEAL)):
        key = ("low_" if low else "") + col
        y = [data[k][key] for k in x]
        ax.plot(x, y, color=color, lw=2., ms=6, marker="o",
                markeredgecolor="white", markeredgewidth=.8)
        if col == "sieve":
            ax.annotate(f"{y[-1]:.3f}", (x[-1], y[-1]), xytext=(-5, 12),
                        ha="right", color=color, fontsize=10.5, textcoords="offset points")
    ax.text(50, 168 if low else 55, "绕数全异", size=11, color=BLUE)
    ax.text(5500, 19 if not low else 13, "打乱筛序", size=11, color=RUST, ha="center")
    ax.text(110, 3.4 if not low else .046, "原筛序", size=11, color=TEAL)


def main():
    fonts = {f.name for f in font_manager.fontManager.ttflist}
    family = next(f for f in ("Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei",
                              "SimHei", "PingFang SC") if f in fonts)
    plt.rcParams.update({"font.family": [family, "DejaVu Sans"], "text.color": INK,
                         "font.size": 11, "axes.unicode_minus": False})
    fig = plt.figure(figsize=(18, 6.8), facecolor="white")
    label(fig, .5, .921, "余数类越来越多，筛除顺序怎样改变谱能量？", 19, bold=True)
    for x in (.333, .667):
        fig.add_artist(Line2D([x, x], [.06, .842], transform=fig.transFigure, color=GRID))
    for x, title, note, caption, conclusion in (
        (.165, "首周期的加权能量", r"第一角阶，$1\leq j\leq M$",
         r"新素数 $M=p_r$（双对数）", "原筛序趋于常数，打乱后随类数增长。"),
        (.497, "最低一段的加权能量", r"第一角阶，$1\leq j\leq\lfloor\sqrt{M}\rfloor$",
         r"新素数 $M=p_r$（双对数）", "按连续命中深度复用角度，低频能量趋零。"),
        (.831, "跨层复用相位的方差降幅", r"完整谱极限公式，$\alpha=1/7$，$\nu=1$",
         r"对数高度 $z=\log_2\sqrt{R}$", "绝对收益恒定，相对降幅的最小周期为六。")):
        label(fig, x, .794, title, 14, bold=True)
        label(fig, x, .733, note, 11, GRAY)
        label(fig, x, .136, caption, 11, GRAY)
        label(fig, x, .061, conclusion, 11, INK, True)
    data = windows()
    projection(axes(fig, .165), data)
    projection(axes(fig, .497), data, True)
    ax = axes(fig, .831)
    z, gain, _ = profile()
    ax.set(xlim=(0, 6), ylim=(1.455, 1.743), xticks=range(7),
           yticks=np.arange(1.5, 1.71, .05))
    ax.yaxis.set_major_formatter(ticker.FormatStrFormatter("%.2f%%"))
    ax.fill_between(z, 1.455, gain, color=VIOLET, alpha=.07)
    ax.plot(z, gain, color=VIOLET, lw=2.4)
    for i, delta in ((gain.argmin(), (-7, -15)), (gain.argmax(), (4, 11))):
        ax.scatter([z[i]], [gain[i]], s=42, color=VIOLET, edgecolor="white", zorder=4)
        ax.annotate(f"{gain[i]:.3f}%", (z[i], gain[i]), xytext=delta,
                    color=VIOLET, fontsize=10.5, textcoords="offset points",
                    ha="center" if delta[1]>0 else "right")
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=112)
    plt.close(fig)


if __name__ == "__main__":
    main()
