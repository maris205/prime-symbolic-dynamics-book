"""Recompute Wang's archived Figure 8 experiment and render the book comparison.

Reference: fig8-twin_prime_density_logistic.ipynb, stored beside this script
in notebooks/. Keep the original floating-point recurrence and sample schedule.
"""

from pathlib import Path
import platform

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.ticker import MaxNLocator
import numpy as np


U = 1.543689012692076
WARMUP = 10_000
STEPS = 5_000_000
ARCHIVED_TRIPLES = 518_285


def measure():
    x = 0.1
    for _ in range(WARMUP):
        x = 1 - U * x**2

    checkpoints = np.linspace(1000, STEPS, 100).astype(int)
    samples = []
    older = previous = None
    negatives = triples = zeros = 0
    for n in range(1, STEPS + 1):
        x = 1 - U * x**2
        negative = x < 0
        negatives += negative
        zeros += x == 0
        # Notebook convention: the middle R includes zero.
        if older is True and previous is False and negative:
            triples += 1
        older, previous = previous, negative
        if n == checkpoints[len(samples)]:
            samples.append(triples / n)
    return checkpoints, np.array(samples), triples, negatives, zeros


def draw(checkpoints, frequencies):
    for name in ("Microsoft YaHei", "Noto Sans CJK SC", "Source Han Sans SC", "SimHei"):
        if any(font.name == name for font in font_manager.fontManager.ttflist):
            plt.rcParams["font.family"] = name
            break
    plt.rcParams["axes.unicode_minus"] = False
    data_color, record_color = "#166a70", "#a34920"
    fig, (whole, detail) = plt.subplots(1, 2, figsize=(10.0, 4.0), layout="constrained")
    for ax in (whole, detail):
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="y", color="#dbe2e2", linewidth=0.8)
        ax.set_axisbelow(True)
        ax.tick_params(labelsize=9)
    pct = 100 * frequencies
    whole.set_title("全程的 100 个观测时刻", loc="left", fontsize=12)
    whole.set_xscale("log")
    whole.scatter(checkpoints, pct, s=9, color=data_color)
    whole.set_xlabel("预热后步数 $N$（对数刻度）")
    whole.set_ylabel("$LRL$ 次数占总步数的百分比")
    whole.annotate(f"{pct[0]:.2f}%", (checkpoints[0], pct[0]),
                   xytext=(5, -10), textcoords="offset points", fontsize=9)

    detail.set_title("最后四百万步的累计频率", loc="left", fontsize=12)
    mask = checkpoints >= 1_000_000
    detail.plot(checkpoints[mask] / 1_000_000, pct[mask], color=data_color,
                label="本机逐步复算", linewidth=1.6)
    detail.scatter([5], [pct[-1]], color=data_color, s=22, zorder=3)
    archive_pct = 100 * ARCHIVED_TRIPLES / STEPS
    detail.scatter([5], [archive_pct], marker="D", s=37, facecolors="white",
                   edgecolors=record_color, linewidth=1.4,
                   label="归档笔记本保存的末值", zorder=4)
    for y, color in ((pct[-1], data_color), (archive_pct, record_color)):
        detail.annotate(f"{y:.5f}%", (5, y), xytext=(6, 0),
                        va="center", textcoords="offset points", fontsize=8,
                        annotation_clip=False, color=color)
    detail.set_xlim(0.9, 6.24)
    detail.set_xticks([1, 2, 3, 4, 5])
    detail.set_xlabel("预热后步数 $N$（百万）")
    detail.yaxis.set_major_locator(MaxNLocator(nbins=6))
    detail.yaxis.get_major_formatter().set_useOffset(False)
    detail.legend(frameon=False, loc="upper left", fontsize=8)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    points, frequencies, lrl, left, zero = measure()
    print(f"Python {platform.python_version()} | {platform.system()} {platform.machine()}")
    print(f"N={STEPS}, L={left}, LRL={lrl}, zero={zero}, frequency={lrl/STEPS:.7f}")
    print(f"archived notebook | LRL={ARCHIVED_TRIPLES}, frequency={ARCHIVED_TRIPLES/STEPS:.7f}")
    draw(points, frequencies)
