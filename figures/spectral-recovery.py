"""Figure 11.7.2. Compare endpoint spectra to the independent critical profile.

The default run constructs a band of 48 upper diagonals, to dimension
2^18. The adjacently differenced spectral sums are obtained by a rolling
Gram calculation, not by forming a dense matrix of that size.
"""

from math import log
from pathlib import Path
import runpy
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from critical_entropy import LAMBDA
from critical_spectral_window import evaluate, exponent


INK, TEAL, RUST = "#1e3848", "#047b70", "#ab4b26"


def reference():
    """Independent reference from the critical map only, choosing kappa=K."""
    theory = runpy.run_path(str(Path(__file__).with_name("entropy-profile.py")))
    d, (phase, height) = theory["sample"](72, 40, 48, 8192)
    gamma = log(2) / log(float(LAMBDA))
    a = d**gamma * height / 4
    zeta = np.sum((a[1:]+a[:-1])*np.diff(phase)/2)
    print(f"Reference mean {zeta:.10f}")
    return phase, a


def recover(adjacent, level, intervals):
    sizes = np.rint(2**(level+np.linspace(0., 1., intervals+1))).astype(int)
    phase = np.log2(sizes) - level
    g = adjacent[sizes-1]
    # d/d(log N) = (1/log(2)) d/d(phase). Use actual, rounded sizes.
    derivative = np.gradient(g, np.log(sizes), edge_order=2)
    return phase, g, 0.5*((1-derivative)/g-1)


def draw(moment, adjacent):
    theta, reference_a = reference()
    for intervals in (64, 128, 256, 512, 1024):
        x, _, estimate = recover(adjacent, 17, intervals)
        error = np.abs(estimate-np.interp(x, theta, reference_a))
        print(f"{intervals} intervals: mean {error.mean():.7g}, max {error.max():.7g}"
              f" at phase {x[np.argmax(error)]:.7g}")
    phase, g, a = recover(adjacent, 17, 256)
    start = 2**17
    print("Spectral estimate of the mean:", exponent(adjacent, start))
    print("Last octave, range of J:", moment[start-1:].min(), moment[start-1:].max())

    available = {font.name for font in font_manager.fontManager.ttflist}
    preferred = ("Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei", "SimHei")
    chinese = next((name for name in preferred if name in available), None)
    if chinese:
        plt.rcParams["font.family"] = [chinese, "DejaVu Sans"]

    def label(zh, en):
        return zh if chinese else en

    fig, (top, bottom) = plt.subplots(2, 1, figsize=(10.1, 6.8), sharex=True,
                                      gridspec_kw={"height_ratios": [1., 1.6]})
    fig.subplots_adjust(left=.125, right=.967, bottom=.115, top=.865, hspace=.23)
    fig.suptitle(label("由相邻尺寸的奇异值读回临界轮廓",
                       "Recovering the critical profile from adjacent sections"),
                 fontsize=17, color=INK, y=.975)
    for ax in (top, bottom):
        ax.set_axisbelow(True)
        ax.grid(color="#dde4e7", linewidth=.65)
        ax.tick_params(colors=INK, length=3, labelsize=10)
        for key, s in ax.spines.items():
            s.set_visible(key in ("left", "bottom"))
            s.set_color("#8fa2ab")
        ax.set_xlim(-.008, 1.008)
    top.plot(phase, g, color=INK, lw=2)
    top.set_ylabel(label("相邻谱和读数", "Adjacent statistic") + r" $g_N$", color=INK, fontsize=11)
    top.set_ylim(.66395, .66618)
    top.set_yticks([.664, .6645, .665, .6655, .666])
    top.text(.985, .1, r"$2^{17}\leq N\leq 2^{18}$", transform=top.transAxes,
             color=INK, ha="right", fontsize=11)
    bottom.plot(theta, reference_a, color=TEAL, lw=2.3,
                label=label("极限映射给出的轮廓", "From the limiting map"))
    bottom.plot(phase, a, ls="none", marker="o", ms=3, mec=RUST, mfc="white", mew=.85,
                label=label("由谱和反演的样点", "Inverted spectral samples"))
    bottom.set_ylim(.241, .260)
    bottom.set_yticks([.242, .246, .250, .254, .258])
    bottom.set_ylabel(label("临界系数", "Coefficient") + r" $a(\theta)$", color=INK, fontsize=11)
    bottom.set_xlabel(label("对数相位", "Logarithmic phase") + r" $\theta=\log_2 N-17$",
                      color=INK, fontsize=11, labelpad=8)
    bottom.set_xticks(np.linspace(0,1,6))
    bottom.legend(ncol=2, loc="lower left", fontsize=9.5, frameon=False, labelcolor=INK)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=165, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw(*evaluate())
