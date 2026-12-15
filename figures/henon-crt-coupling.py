"""Figure 11.14.1. Free spectra only. Python 3.10+, NumPy and Matplotlib."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import numpy as np
from matplotlib import font_manager, pyplot as plt
from matplotlib.ticker import FuncFormatter, FixedLocator

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from henon_crt_coupling import sample, lines, windows, cluster
from henon_crt_variance import variance, HEIGHTS

INK, GREY, GRID = "#122E43", "#516477", "#DFE8ED"
TEAL, ORANGE, BLUE = "#00766B", "#BB4C27", "#3458A5"


def draw():
    available = {f.name for f in font_manager.fontManager.ttflist}
    zh = next((f for f in ("Noto Sans CJK SC", "Source Han Sans SC",
                          "Microsoft YaHei", "SimHei") if f in available), None)
    if zh:
        plt.rcParams["font.family"] = [zh, "DejaVu Sans"]
    plt.rcParams.update({"text.color": INK, "axes.labelcolor": INK,
                         "xtick.color": GREY, "ytick.color": GREY,
                         "font.size": 11, "axes.labelsize": 12})

    def label(cn, en):
        return cn if zh else en

    model = sample()
    fig, (left, mid, right) = plt.subplots(1, 3, figsize=(16, 6.65), facecolor="white")
    fig.subplots_adjust(left=.065, right=.975, bottom=.23, top=.72, wspace=.37)
    fig.text(.5, .91, label("跨距离耦合怎样改变频率计数", "Frequency counts with coupled distances"),
             ha="center", fontsize=20, weight="bold")
    fig.text(.5, .842, label("自由频率", "Free spectrum") + r"     $\varepsilon=c=1$"
             + label("　　　三点乘积截至 997", "       Triple factors up to 997"),
             ha="center", color=GREY, fontsize=12)
    for ax in (left, mid, right):
        ax.spines[["top", "right"]].set_visible(False)
        ax.spines[["bottom", "left"]].set_color("#A6BACA")
        ax.tick_params(pad=4)
        ax.set_axisbelow(True)
        ax.grid(axis="y", color=GRID, lw=.8)
    left.set_title(label("同一乘积的九条分支", "Nine branches with equal product"),
                   loc="left", fontsize=14, pad=16)
    p = 225
    d, before, after = cluster(p, model)
    x = np.arange(d.size)
    left.axhspan(1.e-9, 1/p, color="#F9EFE7")
    left.axhline(1/p, color=GREY, ls="--", lw=1.1)
    left.vlines(x, before, -after, lw=1.2, color="#AABCC8")
    left.scatter(x, before, color=ORANGE, s=35, zorder=3)
    left.scatter(x, -after, color=TEAL, s=35, marker="s", zorder=3)
    left.text(.035, .413, label("旧窄窗半宽", "Old half-width")+r"   $1/P$",
              transform=left.transAxes, fontsize=10, color=INK, backgroundcolor="white")
    left.set(yscale="log", ylim=(1e-9, 2e7), xlim=(-.5, 8.5), xticks=x, xticklabels=d)
    left.yaxis.set_major_locator(FixedLocator(10.**np.arange(-9, 8, 3)))
    left.set_ylabel(r"$|\omega-2\pi P^3|$", labelpad=4)
    left.set_xlabel(label("因子", "Divisor")+r"   $d\mid P,\quad P=225$", labelpad=8)

    mid.set_title(label("超过门槛的单位窗数", "Unit bins reaching each threshold"),
                  loc="left", fontsize=14, pad=16)
    k = np.arange(2, 23, 2)
    for freq, color, marker, name in zip(lines(10_000, model), (ORANGE, TEAL),
            ("o", "s"), (label("原模型", "Original"), label("耦合后", "Mixed"))):
        bins = windows(freq, 10_000)
        counts = np.array([np.count_nonzero(bins >= j) for j in k])
        hit = counts > 0
        mid.semilogy(k[hit], counts[hit], marker=marker, ms=6, lw=1.7,
                     color=color, label=name)
    mid.legend(fontsize=10, frameon=False, loc="upper right")
    mid.set(xticks=k[::2], ylim=(.65, 1.e4), xlim=(1, 23))
    mid.set_xlabel(label("窗内频率条数下限", "Minimum count per bin"), labelpad=8)
    mid.set_ylabel(label("窗口数", "Number of bins"), labelpad=6)

    right.set_title(label("累计计数的标准差", "Standard deviation of counts"),
                    loc="left", fontsize=14, pad=16)
    t = np.array(HEIGHTS)
    sd = np.sqrt([variance(j)[0] for j in t])
    right.loglog(t, t**.25*.3, "--", lw=1.4, color=GREY,
                 label=label("尺度参考", "Guide")+r"   $0.3\,T^{1/4}$")
    right.loglog(t, sd, "o", color=BLUE, mec="white", ms=8,
                 label=label("分段积分", "Integrated"))
    right.set(ylim=(2, 26), xlim=(6e3, 1.6e7))
    right.yaxis.set_major_locator(FixedLocator([2, 4, 8, 16]))
    right.yaxis.set_major_formatter(FuncFormatter(lambda y, _: f"{y:g}"))
    right.yaxis.set_minor_locator(FixedLocator([]))
    right.set_xlabel(label("频率上限", "Threshold")+r"   $T$", labelpad=8)
    right.legend(fontsize=10, frameon=False, loc="upper left")
    fig.text(.5, .048, label("左、中两图取同一组筛轮提升数码。右图对各行的连续分布积分，参考线仅用于比较增长速度。",
                             "The left and middle panels use one lift. The right panel integrates over continuous row amplitudes."),
             ha="center", fontsize=11, color=GREY)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=140)
    plt.close(fig)


if __name__ == "__main__":
    draw()
