"""Anchored sieve time at tau=1. The signs at left are illustrative.

The right panel plots the limiting correlations, using the eight-term
coefficients of henon_pair_scaling (accurate beyond plotted precision).
Run with Python 3.10+, NumPy and Matplotlib.
"""

from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from henon_pair_scaling import K, LIMIT2, SIGMA


INK, GREY, LINE = "#152F45", "#506579", "#DDE6EB"
TEAL, ORANGE, BLUE = "#00786C", "#C24A22", "#285EAC"
V = LIMIT2
C4 = float(np.sum(SIGMA*K**4))
PLATEAU = C4/(C4+2*V**2)


def correlations(t):
    """Return C(t)/V and Corr(X(0)^2,X(t)^2) on the unit window."""
    a = np.exp(np.euler_gamma)*np.asarray(t, dtype=float)
    assert np.all(a >= 0)
    first = np.divide(-np.expm1(-a), a, out=np.ones_like(a), where=a > 0)
    # I_1(a) = 2(a-1+exp(-a))/a^2. Use a series at the removable singularity.
    small = a < 1.e-3
    integral = np.divide(2*(1-first), a, out=np.ones_like(a), where=~small)
    integral = np.where(small, 1-a/3+a**2/12-a**3/60+a**4/360, integral)
    return first, PLATEAU+(1-PLATEAU)*integral


def draw():
    installed = {f.name for f in font_manager.fontManager.ttflist}
    choices = ("Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei", "SimHei")
    zh = next((name for name in choices if name in installed), None)
    if zh:
        plt.rcParams["font.family"] = [zh, "DejaVu Sans"]
    plt.rcParams.update({"text.color": INK, "axes.labelcolor": INK,
                         "xtick.color": GREY, "ytick.color": GREY,
                         "font.size": 11, "axes.labelsize": 12})

    def label(chinese, english):
        return chinese if zh else english

    fig, (left, right) = plt.subplots(1, 2, figsize=(14, 6.95), facecolor="white",
                                      gridspec_kw={"width_ratios": [1, 1.1]})
    fig.subplots_adjust(left=.079, right=.968, bottom=.235, top=.725, wspace=.215)
    fig.text(.5, .918, label("固定窗口入口后的符号翻转与时间相关",
                             "Sign flips and temporal correlations with a fixed entrance phase"),
             ha="center", fontsize=19, weight="bold")
    fig.text(.5, .853, label("邻对日程", "Adjacent-pair schedule") + r"    $u=1$"
             + label("　　　 临界窗", "         Critical window") + r"    $\tau=1$"
             + label("　　　 筛层时间", "         Sieve time") + r"    $t=\log(v/z)$",
             ha="center", fontsize=12, color=GREY)
    for ax in (left, right):
        ax.spines[["top", "right"]].set_visible(False)
        ax.spines[["bottom", "left"]].set_color("#ACBCCB")
        ax.tick_params(length=3.5, pad=6)
        ax.set_axisbelow(True)
    left.set_title(label("一次删除怎样改变点对符号（示意）",
                         "One deletion changes pair signs (schematic)"),
                   fontsize=13, loc="left", pad=14)
    left.set(xlim=(0, 1), ylim=(0, 1.04), xticks=np.linspace(0, 1, 6))
    left.set_xlabel(label("点对左端的缩放位置", "Scaled left endpoint of each pair")
                    + r"   $x$", labelpad=10)
    left.spines["left"].set_visible(False)
    left.tick_params(axis="y", length=0, colors=INK)
    top, bottom = .695, .245
    left.set_yticks([top, bottom], [label("删除前", "Before"), label("删除后", "After")])
    cut = .445
    left.axvspan(0, cut, color="#F0F5F9", lw=0)
    left.axvspan(cut, 1, color="#FFF3E9", lw=0)
    left.axvline(cut, ls=(0, (3, 3)), color=ORANGE, lw=1.4)
    left.text(cut/2, .93, label("左侧不变", "Left signs persist"), ha="center",
              color=BLUE, fontsize=12, weight="bold")
    left.text((1+cut)/2, .93, label("右侧全部翻转", "Right signs reverse"), ha="center",
              color=ORANGE, fontsize=12, weight="bold")
    xs = np.array([.071, .183, .319, .563, .673, .797, .926])
    initial = np.array([1, -1, -1, 1, -1, 1, 1])
    updated = initial*np.where(xs < cut, 1, -1)
    for y, signs in [(top, initial), (bottom, updated)]:
        left.axhline(y, lw=1.3, color="#A5B8C6")
        for x, s in zip(xs, signs):
            color = BLUE if s > 0 else ORANGE
            left.scatter(x, y, s=440, c=color, edgecolors="white", lw=1.25, zorder=3)
            left.text(x, y, r"$+$" if s > 0 else r"$-$", ha="center", va="center",
                      fontsize=16, color="white", zorder=4)
    for x in xs:
        left.annotate("", (x, bottom+.063), (x, top-.063),
                      arrowprops=dict(arrowstyle="-|>", lw=1.35, mutation_scale=13,
                                      color="#93AABD" if x < cut else "#D78B64"))
    left.scatter(cut, top, marker="x", s=85, color=ORANGE, lw=2.25, zorder=4)
    left.text(cut, .47, label("删点", "Cut"), ha="center", va="center", fontsize=11,
              bbox=dict(boxstyle="round,pad=0.24", facecolor="white", edgecolor=ORANGE))

    right.set_title(label("锚定读数与平方读数的极限自相关",
                          "Limiting autocorrelations of the reading and its square"),
                    fontsize=13, loc="left", pad=14)
    right.set(xlim=(0, 10), ylim=(0, 1.04), xticks=np.arange(0, 11, 2),
              yticks=np.linspace(0, 1, 6))
    right.set_xlabel(label("筛层时间", "Sieve time") + r"   $t$", labelpad=10)
    right.grid(axis="y", color=LINE, lw=.85)
    time = np.linspace(0, 10, 1001)
    raw, square = correlations(time)
    assert raw[0] == square[0] == 1.
    assert np.all(np.diff(raw) < 0) and np.all(np.diff(square) < 0)
    assert np.all(square[1:] > raw[1:]) and square[-1] > PLATEAU > 0
    right.plot(time, raw, lw=2.7, color=BLUE)
    right.plot(time, square, lw=2.7, color=TEAL)
    right.axhline(PLATEAU, lw=1.4, color=GREY, ls=(0, (5, 3)))
    right.text(9.65, .54, label("中心化平方", "Centered square") + r"   $X^2 - V$",
               color=TEAL, ha="right", fontsize=12)
    right.text(9.65, .32, label("平方相关平台", "Plateau") + f"   {PLATEAU:.4f}",
               color=GREY, ha="right", fontsize=11.5)
    right.text(9.65, .153, label("锚定读数", "Anchored reading") + r"   $X$",
               color=BLUE, ha="right", fontsize=12)
    t = np.log(10)
    r, s = correlations(t)
    right.vlines(t, 0, .875, color="#90A3B5", lw=1, ls=(0, (2, 3)))
    right.text(t+.18, .86, r"$v=10z$", color=GREY, fontsize=11.5)
    for val, color in [(r, BLUE), (s, TEAL)]:
        right.scatter(t, val, s=53, c=color, edgecolor="white", linewidth=1, zorder=3)
        right.text(t+.19, val+.032, f"{val:.3f}", fontsize=11, color=color)
    fig.add_artist(Line2D([.057, .975], [.115, .115], transform=fig.transFigure,
                          color=LINE, lw=1))
    fig.text(.5, .067, label("左图固定入口符号，叉号表示删去一个普通幸存点。右图给出极限公式，虚线为平方相关的平台",
                             "One ordinary survivor is deleted at left. The dashed line at right is the plateau")
             + r"   $c_4/(c_4+2V^2)$" + label("。", "."),
             color=GREY, fontsize=11, ha="center", va="center")
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=155, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw()
