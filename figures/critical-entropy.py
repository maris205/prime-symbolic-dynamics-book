"""Figure 6.14.1. Parameter accumulation and the two-step entropy deficit."""

from math import log
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.ticker import NullLocator
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from critical_entropy import LAMBDA, rows


INK = "#1e3848"
TEAL = "#047b70"
RUST = "#ab4b26"


def draw():
    available = {font.name for font in font_manager.fontManager.ttflist}
    preferred = ("Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei", "SimHei")
    chinese = next((name for name in preferred if name in available), None)
    if chinese:
        plt.rcParams["font.family"] = [chinese, "DejaVu Sans"]

    def label(zh, en):
        return zh if chinese else en

    data = rows()
    m = np.array([r.m for r in data])
    delta = np.array([float(r.delta) for r in data])
    deficit = np.array([float(r.deficit) for r in data])
    multiplier = float(LAMBDA)
    gamma = log(2) / log(multiplier)
    assert np.all(np.diff(delta) < 0) and np.all(np.diff(deficit) < 0)

    fig, (left, right) = plt.subplots(1, 2, figsize=(11.8, 5.65))
    fig.subplots_adjust(left=.085, right=.973, bottom=.15, top=.792, wspace=.275)
    fig.suptitle(label("带合并点附近的临界参数与拓扑熵",
                       "Critical parameters and topological entropy near the band merger"),
                 y=.971, fontsize=17, color=INK)
    for ax in (left, right):
        ax.set_yscale("log")
        ax.tick_params(colors=INK, length=3, labelsize=10)
        ax.set_axisbelow(True)
        ax.grid(color="#dde4e7", linewidth=.65)
        for name, spine in ax.spines.items():
            spine.set_visible(name in ("bottom", "left"))
            spine.set_color("#8fa2ab")
        ax.yaxis.set_minor_locator(NullLocator())

    left.set_title(label("两种尺度随层级的变化", "Two scales along the sequence"),
                   color=INK, pad=13, fontsize=12)
    left.set_xlabel(label("层级", "Level") + r" $m$", color=INK, labelpad=8)
    left.set_ylabel(label("参数距离与熵缺口", "Parameter distance and entropy deficit"),
                    color=INK, labelpad=5)
    left.set_xlim(.6, 41.2)
    left.set_ylim(1e-19, 1)
    left.set_xticks([2, 8, 16, 24, 32, 40])
    left.set_yticks(10.0**np.arange(0, -19, -3))
    for values, color, factor, marker, text, shift in (
        (deficit, RUST, 2, "o", r"$D_m / D_{m+1} \to 2$", 14),
        (delta, TEAL, multiplier, "s", r"$\delta_m / \delta_{m+1} \to \Lambda \approx 2.818$", -15),
    ):
        left.plot(m, values, color=color, marker=marker, markersize=3.5, linewidth=1.65)
        # Align the label with the theoretical slope, without fitting the data.
        i = 22
        start = (m[i], values[i])
        end = (m[i]+1, values[i]/factor)
        dx, dy = np.diff(left.transData.transform([start, end]), axis=0)[0]
        left.annotate(text, start, xytext=(0, shift), textcoords="offset points",
                      ha="center", va="center", color=color, fontsize=11,
                      rotation=np.degrees(np.arctan2(dy, dx)), rotation_mode="anchor")

    right.set_title(label("熵缺口与参数距离的幂律", "Power law for the entropy deficit"),
                    color=INK, pad=13, fontsize=12)
    right.set_xscale("log")
    # Reverse the parameter axis to keep m increasing from left to right.
    right.set_xlim(1, 1e-19)
    right.set_ylim(1e-13, 1)
    right.set_xticks(10.0**np.arange(0, -19, -3))
    right.set_yticks(10.0**np.arange(0, -13, -2))
    right.xaxis.set_minor_locator(NullLocator())
    right.set_xlabel(label("参数距离", "Parameter distance") + r" $\delta_m=c-v_m$",
                     color=TEAL, labelpad=8)
    right.set_ylabel(label("两步熵缺口", "Two-step deficit") + r" $D_m=\log(2/\beta_m)$",
                     color=RUST, labelpad=5)
    right.plot(delta, deficit, color=INK, lw=1.6, marker="o", markersize=3.4)
    for level in (2, 10, 20, 30, 40):
        i = int(np.flatnonzero(m == level)[0])
        point = delta[i], deficit[i]
        right.plot(*point, marker="o", ms=6.5, color="white", mec=INK, mew=1.5)
        shift = (-14, -2) if level == 40 else (10, 1)
        right.annotate(fr"$m={level}$", point, xytext=shift, textcoords="offset points",
                       ha="right" if level == 40 else "left", va="center",
                       color=INK, fontsize=9.5)
    right.text(.95, .83, label("理论指数", "Predicted exponent") +
               "\n" + fr"$\gamma=\log 2 / \log \Lambda \approx {gamma:.5f}$",
               transform=right.transAxes, ha="right", va="top", color=INK,
               linespacing=1.65, fontsize=11.5)

    fig.savefig(Path(__file__).with_suffix(".png"), dpi=170, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw()
