"""Scaled correlations and absolute-frequency distributions of odd sieve wheels.

Run with Python 3, NumPy and Matplotlib. Recompute the complete wheels and
their spectra with examples/primorial_phase.py. No input files are needed.
"""

from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MultipleLocator
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from primorial_phase import profiles


INK, GRAY, RULE = "#142F44", "#4F6776", "#DCE5EB"
COLORS = {105: "#C65B2E", 15015: "#7175C7", 4849845: "#007C72"}
MARKERS = ("^", "s", "o")
DASH = (0, (5, 3))
X_MAX = 10.0


def cdf_points(r):
    """Thin only the rendering of dense stairs, with vertical error <= 1/10000."""
    if len(r.cdf) <= 10000:
        k = np.arange(len(r.cdf))
    else:
        hits = np.searchsorted(r.cdf, np.arange(10000)/10000)
        k = np.unique(np.append(hits, len(r.cdf)-1))
    return np.append(k*r.spacing, X_MAX), np.append(r.cdf[k], r.cdf[-1])


def draw():
    fonts = {f.name for f in font_manager.fontManager.ttflist}
    choices = ("Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei", "SimHei")
    zh = next((name for name in choices if name in fonts), None)
    if zh:
        plt.rcParams["font.family"] = [zh, "DejaVu Sans"]
    plt.rcParams.update({"text.color": INK, "axes.labelcolor": INK,
                         "xtick.color": GRAY, "ytick.color": GRAY,
                         "font.size": 11, "axes.labelsize": 12})

    def label(chinese, english):
        return chinese if zh else english

    rows = [r for r in profiles() if r.M in COLORS]
    fig, (a, b) = plt.subplots(1, 2, figsize=(13.0, 6.8), facecolor="white")
    fig.subplots_adjust(left=.074, right=.965, bottom=.235, top=.727, wspace=.205)
    fig.text(.5, .926, label("奇素数筛轮的相位自相关与功率谱",
                             "Phase autocorrelation and power spectrum of odd sieve wheels"),
             ha="center", fontsize=18, weight="bold")

    for ax in (a, b):
        ax.spines[["top", "right"]].set_visible(False)
        ax.spines[["bottom", "left"]].set_color("#AEC1CB")
        ax.tick_params(length=3.2, pad=5)
        ax.grid(axis="y", color=RULE, lw=.85)
        ax.set_axisbelow(True)
        ax.yaxis.set_major_locator(MultipleLocator(.2))
    a.set(xlim=(-.035, 3), ylim=(-.32, 1.07))
    b.set(xlim=(0, X_MAX), ylim=(0, 1.055))
    a.set_title(label("整格相位自相关", "Cyclic phase autocorrelation") + r"   $C_M(h)$",
                fontsize=13, color=INK, loc="left", pad=12)
    b.set_title(label("绝对频率的累积谱质量", "Cumulative mass of absolute frequency")
                + r"   $F_M(x)$", fontsize=13, color=INK, loc="left", pad=12)
    a.set_xlabel(label("缩放滞后", "Scaled lag") + r"   $s=\rho_M h$", labelpad=9)
    b.set_xlabel(label("绝对角频率上限", "Absolute angular frequency threshold")
                 + r"   $x$", labelpad=9)
    a.axhline(0, color="#94AAB5", lw=1)
    s = np.linspace(0, 3, 500)
    x = np.linspace(0, X_MAX, 600)
    a.plot(s, np.exp(-2*s), color=INK, lw=2, ls=DASH, zorder=5)
    b.plot(x, (2/np.pi)*np.arctan(x/2), color=INK, lw=2, ls=DASH, zorder=5)
    a.text(1.65, .41, r"$\exp(-2|s|)$", fontsize=13)
    a.annotate("", xy=(.91, np.exp(-2*.91)), xytext=(1.61, .42),
               arrowprops={"arrowstyle": "-", "color": GRAY, "lw": .9})
    b.text(5.75, .53, r"$\frac{2}{\pi}\arctan(x/2)$", fontsize=14)
    b.annotate("", xy=(6.8, (2/np.pi)*np.arctan(6.8/2)), xytext=(6.8, .625),
               arrowprops={"arrowstyle": "-", "color": GRAY, "lw": .9})

    legend = []
    for r, marker in zip(rows, MARKERS):
        color = COLORS[r.M]
        a.plot(r.rho*np.arange(len(r.correlations)), r.correlations/r.M,
               color=color, lw=1.55, marker=marker, ms=6.5, markeredgewidth=.9,
               markeredgecolor="white", clip_on=False)
        b.step(*cdf_points(r), where="post", lw=1.75, color=color)
        # A wheel of odd length has no atom exactly at its Nyquist bound.
        b.plot(np.pi/r.rho, 1, color=color, marker=marker, ms=7, mec="white", zorder=6)
        legend.append(Line2D([], [], label=f"$M={r.M:,}$".replace(",", r"\,"),
                             marker=marker, ms=6, lw=1.9, color=color))
    legend.append(Line2D([], [], label=label("极限", "Limit"), ls=DASH, lw=2, color=INK))
    fig.legend(handles=legend, loc="upper center", bbox_to_anchor=(.5, .892),
               frameon=False, ncol=4, handlelength=2.6, columnspacing=2.75, fontsize=11.5)

    fig.add_artist(Line2D([.063, .97], [.117, .117], transform=fig.transFigure,
                          color=RULE, lw=1))
    note = label("左图连线仅作引导。右图顶部标记为各轮的奈奎斯特界",
                 "Left lines guide the eye. Top markers show each Nyquist bound")
    fig.text(.5, .075, note + r"  $\pi/\rho_M$" + label("，实际最高频率略低。", "."),
             ha="center", fontsize=10.7, color=GRAY)
    last = rows[-1]
    fig.text(.5, .027, label("最大一轮仍有明显偏差，", "The largest wheel still differs substantially, ")
             + rf"$F_{{{last.M}}}(2)={last.mass(2):.4f}$"
             + label("，极限值为 ", ", versus the limit ") + r"$0.5$" + label("。", "."),
             ha="center", fontsize=10.7, color=GRAY)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=165, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw()
