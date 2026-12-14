"""Section 6.12. Widths from one, two and three successive quadratic contacts."""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.ticker import NullLocator
import numpy as np


INK = "#1e3848"
TEAL = "#047b70"
RUST = "#ab4b26"


def widths(t):
    """Invert F(x) = x²(2-x²) on [0,1] without subtracting near-equal numbers."""
    target = t / (1 + t)
    current = target
    for r in range(1, 4):
        current = np.sqrt(current / (1 + np.sqrt(1 - current)))
        # Independently check the defining equation F^r(w_r) = t/(1+t).
        value = current
        for _ in range(r):
            value = value**2 * (2 - value**2)
        np.testing.assert_allclose(value, target, rtol=1e-14, atol=0)
        yield r, current


def draw():
    available = {font.name for font in font_manager.fontManager.ttflist}
    preferred = ("Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei", "SimHei")
    chinese = next((name for name in preferred if name in available), None)
    if chinese:
        plt.rcParams["font.family"] = [chinese, "DejaVu Sans"]
    title = "重复经过二次临界点时的词宽度" if chinese else "Word widths at repeated quadratic contacts"
    slope = "渐近斜率" if chinese else "asymptotic slope"
    fig, ax = plt.subplots(figsize=(9.4, 5.3))
    fig.subplots_adjust(left=.107, right=.959, bottom=.144, top=.861)
    fig.suptitle(title, y=.96, color=INK, fontsize=17)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(1e-16, 1e-3)
    ax.set_ylim(3e-9, 1)
    ax.set_xticks(10.0**np.array([-16, -14, -12, -10, -8, -6, -4, -3]))
    ax.set_yticks(10.0**np.arange(-8, 1))
    ax.xaxis.set_minor_locator(NullLocator())
    ax.yaxis.set_minor_locator(NullLocator())
    ax.set_xlabel(r"参数增量 $t$" if chinese else r"Parameter increment $t$", color=INK, labelpad=8)
    ax.set_ylabel(r"单侧宽度 $w_r(t)$" if chinese else r"One-sided width $w_r(t)$",
                  color=INK, labelpad=9)
    ax.tick_params(colors=INK, length=3, labelsize=10)
    ax.set_axisbelow(True)
    ax.grid(color="#dde4e7", linewidth=.7)
    for name, spine in ax.spines.items():
        spine.set_visible(name in ("bottom", "left"))
        spine.set_color("#8fa2ab")

    t = np.geomspace(1e-16, 1e-3, 651)
    for (r, width), color in zip(widths(t), (RUST, INK, TEAL)):
        ax.plot(t, width, color=color, linewidth=2.3)
        # Label the theoretical slope 2^-r on log axes, without a regression.
        anchor = (t[110], width[110])
        next_decade = (10 * anchor[0], anchor[1] * 10**(1 / 2**r))
        start, end = ax.transData.transform([anchor, next_decade])
        dx, dy = end - start
        angle = np.degrees(np.arctan2(dy, dx))
        ax.annotate(fr"$r={r}$    {slope} $1/{2**r}$", anchor, xytext=(0, 10),
                    textcoords="offset points", ha="center", va="bottom",
                    rotation=angle, rotation_mode="anchor", color=color, fontsize=11)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=170, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw()
