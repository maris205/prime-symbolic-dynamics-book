"""Figure 11.7.1. Singular-value statistics of finite endpoint matrices.

Only the marked finite sections are computed. Both dashed lines indicate
theoretical limits for the power-2 schedule. For the other two schedules
the left statistic diverges and the right one tends to zero.
"""

from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.ticker import NullLocator
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from endpoint_spectrum import matrices


INK = "#1e3848"
TEAL = "#047b70"
RUST = "#ab4b26"
SIZES = (16, 24, 32, 48, 64, 96, 128, 192, 256)


def statistics(power):
    """Build the largest block once, and use its leading principal sections."""
    s, _ = matrices(power, SIZES[-1])
    results = []
    for n in SIZES:
        sigma = np.linalg.svd(s[:n, :n], compute_uv=False)
        assert np.all(sigma > 0)
        results.append((n * sigma[-1], 4 * np.sum(sigma**-2) / n**2))
    return np.asarray(results).T


def draw():
    available = {font.name for font in font_manager.fontManager.ttflist}
    preferred = ("Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei", "SimHei")
    chinese = next((name for name in preferred if name in available), None)
    if chinese:
        plt.rcParams["font.family"] = [chinese, "DejaVu Sans"]

    def label(zh, en):
        return zh if chinese else en

    fig, (left, right) = plt.subplots(1, 2, figsize=(11.8, 5.8))
    fig.subplots_adjust(left=.08, right=.977, bottom=.146, top=.736, wspace=.27)
    fig.suptitle(label("临界端点矩阵的两种奇异值读数",
                       "Singular values of the critical endpoint matrices"),
                 y=.975, fontsize=17, color=INK)
    for ax in (left, right):
        ax.set_xscale("log", base=2)
        ax.set_xlim(14.5, 282)
        ticks = (16, 32, 64, 128, 256)
        ax.set_xticks(ticks, [str(n) for n in ticks])
        ax.xaxis.set_minor_locator(NullLocator())
        ax.set_xlabel(label("截断维数", "Section size") + r" $N$", color=INK, labelpad=8)
        ax.tick_params(colors=INK, length=3, labelsize=10)
        ax.set_axisbelow(True)
        ax.grid(color="#dde4e7", linewidth=.65)
        for name, spine in ax.spines.items():
            spine.set_visible(name in ("bottom", "left"))
            spine.set_color("#8fa2ab")

    left.set_title(label("归一化最小奇异值", "Scaled smallest singular value"),
                   color=INK, pad=11, fontsize=12)
    left.set_ylabel(r"$N\,\sigma_{\min}(S_N(1/2))$", color=INK, labelpad=6, fontsize=12)
    left.set_yscale("log")
    left.set_ylim(2.48, 36)
    ticks = (3, 4, 5, 6, 8, 12, 16, 24, 32)
    left.set_yticks(ticks, [str(n) for n in ticks])
    left.yaxis.set_minor_locator(NullLocator())
    right.set_title(label("逆奇异值的归一化平方和", "Scaled sum of inverse squares"),
                    color=INK, pad=11, fontsize=12)
    right.set_ylabel(r"$J_N=\frac{4}{N^2}\sum_j\sigma_j^{-2}$",
                     color=INK, labelpad=6, fontsize=12)
    right.set_ylim(0, .7)
    right.set_yticks(np.arange(0, .71, .1))

    for ax, limit, text, offset in ((left, np.pi, r"$\pi$", -6),
                                    (right, .5, r"$1/2$", 6)):
        ref = ax.axhline(limit, color=TEAL, ls=(0, (4, 3)), lw=1.25)
        ax.annotate(text, (256, limit), xytext=(0, offset), textcoords="offset points",
                    ha="right", va="top" if offset < 0 else "bottom",
                    color=TEAL, fontsize=11)

    handles = []
    for power, color, marker, title in (
        (0, RUST, "o", label("原对数漂移", "Logarithmic drift")),
        (1, INK, "^", r"$\alpha=1$"),
        (2, TEAL, "s", r"$\alpha=2$"),
    ):
        minimum, inverse = statistics(power)
        for ax, values in ((left, minimum), (right, inverse)):
            line, = ax.plot(SIZES, values, color=color, marker=marker,
                            ms=5.6, mec="white", mew=.75, lw=1.85, label=title)
        handles.append(line)
    ref.set_label(label(r"$\alpha=2$ 的理论极限", r"Limit for $\alpha=2$"))
    fig.legend(handles=handles + [ref], loc="upper center", bbox_to_anchor=(.5, .901),
               frameon=False, ncol=4, labelcolor=INK, fontsize=10.5, columnspacing=2.8)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=170, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw()
