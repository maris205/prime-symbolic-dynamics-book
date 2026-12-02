"""Draw the certified conditional-return intervals in Chapter 6, Section 6.10."""

from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.patches import Patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from gap12_inverse_certificate import Box, UNIT, geometry, point


COLORS = {1: "#087f75", -1: "#b7542b", 0: "#e1e5e7"}
INK = "#233a46"


def midpoint(bounds):
    return (bounds.lo + bounds.hi) / (2 * UNIT)


def draw():
    fonts = {f.name for f in font_manager.fontManager.ttflist}
    preferred = ("Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei", "SimHei")
    chinese = next((font for font in preferred if font in fonts), None)
    if chinese:
        plt.rcParams["font.family"] = [chinese, "DejaVu Sans"]
    plt.rcParams["axes.unicode_minus"] = False
    labels = (
        ("轻漂移窗内", "临界参数", "条件区间内的六步与十二步返回", "均匀取样的差值",
         "归一化起点", "只在第十二步命中", "只在第六步命中", "两个读数相同", "个百分点")
        if chinese else
        ("Drift window", "Critical value", "Six- and twelve-step conditional returns",
         "Uniform contrast", "Normalized start", "Twelve only", "Six only", "Same outcome", "pp")
    )
    window, critical, title, contrast, axis_label, twelve, six, same, unit_label = labels
    reference = [
        (point(1_539_428_069_000), window, r"$u=1.539428069$"),
        (Box(1_543_689_012_690, 1_543_689_012_700), critical, r"$u=u_c$"),
    ]
    fig, ax = plt.subplots(figsize=(9.7, 3.45))
    fig.subplots_adjust(left=0.17, right=0.82, bottom=0.33, top=0.74)
    for i, (u, name, parameter) in enumerate(reference):
        row = geometry(u)
        t = midpoint(row.condition)
        order = [midpoint(edge) / t for edge in row.edges]
        y = 1 - i
        for left, right, sign in zip(order, order[1:], row.cells):
            ax.broken_barh([(left, right - left)], (y - 0.19, 0.38),
                           facecolors=COLORS[sign], edgecolors="none")
        ax.text(-0.023, y, f"{name}\n{parameter}", ha="right", va="center",
                color=INK, fontsize=10, linespacing=1.5)
        delta = 100 * midpoint(row.excess)
        ax.text(1.025, y, f"{delta:+.2f} {unit_label}", ha="left", va="center",
                color=COLORS[1 if delta > 0 else -1], fontsize=11)
    ax.text(1.025, 1.43, contrast, fontsize=9, color=INK)
    fig.suptitle(title, x=0.5, y=0.94, fontsize=17, color=INK)
    ax.set(xlim=(0, 1), ylim=(-0.46, 1.52), yticks=[],
           xlabel=axis_label + r"  $s=-x_0/t$")
    ax.xaxis.label.set(color=INK, size=10)
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1], ["0", "0.25", "0.5", "0.75", "1"])
    ax.tick_params(axis="x", labelsize=9, colors=INK, length=3)
    for key in ("left", "right", "top"):
        ax.spines[key].set_visible(False)
    ax.spines["bottom"].set_color("#91a1a6")
    handles = [Patch(facecolor=COLORS[s], label=label) for s, label in
               [(1, twelve), (-1, six), (0, same)]]
    fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, 0.028),
               ncol=3, frameon=False, fontsize=10, handlelength=1.2, labelcolor=INK)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=160, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw()
