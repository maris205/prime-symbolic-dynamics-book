"""Redraw Figure 3 of Liang Wang (2026), doi:10.1080/27684830.2026.2684334.

The experiment follows fig3-logistic_map.ipynb in the legacy
1-prime_logistic collection. The book uses a separate symbol C at zero.
Run this script with Python 3, NumPy, and Matplotlib to generate the PNG.
"""

from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.lines import Line2D


def sample_orbits():
    parameters = np.linspace(0.5, 2.0, 1000)
    states = np.empty((len(parameters), 100))
    # Preserve the notebook's scalar binary64 expression and iteration order.
    for i, u in enumerate(parameters):
        x = 0.5
        for _ in range(100):
            x = 1 - u * x**2
        for j in range(100):
            x = 1 - u * x**2
            states[i, j] = x
    return parameters, states


def critical_parameter():
    left, right = 1.0, 2.0
    for _ in range(53):
        mid = (left + right) / 2
        if ((mid - 2) * mid + 2) * mid - 2 < 0:
            left = mid
        else:
            right = mid
    return (left + right) / 2


def draw():
    installed = {font.name for font in font_manager.fontManager.ttflist}
    candidates = ["Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei",
                  "PingFang SC", "SimHei", "WenQuanYi Zen Hei"]
    chinese_font = next((name for name in candidates if name in installed), None)
    if chinese_font is None:
        raise RuntimeError("A Chinese font is required, e.g. Noto Sans CJK SC.")
    plt.rcParams.update({"font.family": [chinese_font, "DejaVu Sans"],
                         "font.size": 11, "axes.unicode_minus": False,
                         "mathtext.fontset": "dejavusans"})

    parameters, states = sample_orbits()
    u_grid = np.broadcast_to(parameters[:, None], states.shape)
    zeros = states == 0
    # At u=1 the computed orbit alternates between 0 and 1 after rounding.
    # In exact arithmetic f_1 maps (0,1) into (0,1), so x_0=1/2 never hits zero.
    assert np.count_nonzero(zeros) == 50 and np.all(u_grid[zeros] == 1)
    assert np.all(states[-1] == 0.5)

    blue, rust, ochre, ink = "#235e87", "#ad4735", "#ac7400", "#26343c"
    fig, ax = plt.subplots(figsize=(8.4, 4.55))
    fig.subplots_adjust(left=0.105, right=0.97, bottom=0.16, top=0.84)
    for mask, color in [(states > 0, blue), (states < 0, rust)]:
        ax.scatter(u_grid[mask], states[mask], s=0.75, linewidths=0,
                   color=color, alpha=0.53, zorder=2)
    # Repeated visits to the same coordinate share one marker.
    ax.scatter([1], [0], marker="D", s=30, facecolor=ochre,
               edgecolor="white", linewidth=0.6, zorder=5)
    ax.axhline(0, color=ink, linewidth=0.8, linestyle=(0, (5, 4)), zorder=1)
    uc = critical_parameter()
    ax.axvline(uc, color="#687784", linestyle=(0, (2, 4)), linewidth=0.9,
               zorder=1)
    ax.annotate(r"$u_c$", xy=(uc, -0.95), xytext=(5, 2),
                textcoords="offset points", color=ink)

    ax.set_xlim(0.5, 2)
    ax.set_ylim(-1.035, 1.035)
    ax.set_xticks([0.5, 0.75, 1, 1.25, 1.5, 1.75, 2],
                  ["0.5", "0.75", "1", "1.25", "1.5", "1.75", "2"])
    ax.set_yticks([-1, -0.5, 0, 0.5, 1])
    ax.set_xlabel(r"参数 $u$", color=ink)
    ax.set_ylabel(r"轨道近似值 $x_n$", color=ink)
    for side, spine in ax.spines.items():
        spine.set_visible(side in {"left", "bottom"})
        spine.set_color("#87939b")
    ax.tick_params(length=3, color="#87939b", labelcolor=ink)
    handles = [Line2D([], [], linestyle="none", marker=marker, markersize=6,
                      color=color, label=text)
               for marker, color, text in [
                   ("o", blue, r"$R\quad x_n>0$"),
                   ("o", rust, r"$L\quad x_n<0$"),
                   ("D", ochre, r"$C$   浮点零")]]
    ax.legend(handles=handles, loc="lower right", bbox_to_anchor=(1, 1.02),
              ncol=3, frameon=False, handletextpad=0.3, columnspacing=1.2)
    ax.text(0, 1.065, r"$x_{n+1}=1-u x_n^2$", transform=ax.transAxes,
            ha="left", va="center", color=ink, fontsize=13)
    fig.savefig(Path(__file__).with_name("bifurcation.png"), dpi=220,
                facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw()
