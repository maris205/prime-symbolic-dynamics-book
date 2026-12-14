"""Draw the CRT experiment with Python 3.10+, NumPy and Matplotlib."""

from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import FormatStrFormatter
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from henon_pair_scaling import DEPTHS, LIMIT2, SAMPLES, limit8, sample, stats


INK, GRAY, RULE = "#152F45", "#506579", "#DDE6EB"
COLORS = ("#C95329", "#A069B9", "#3566AC", "#007E72")
DASH = (0, (5, 3))


def draw():
    installed = {f.name for f in font_manager.fontManager.ttflist}
    choices = ("Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei", "SimHei")
    zh = next((name for name in choices if name in installed), None)
    if zh:
        plt.rcParams["font.family"] = [zh, "DejaVu Sans"]
    plt.rcParams.update({"text.color": INK, "axes.labelcolor": INK,
                         "xtick.color": GRAY, "ytick.color": GRAY,
                         "font.size": 11, "axes.labelsize": 12})

    def label(chinese, english):
        return chinese if zh else english

    rows = [sample(z) for z in DEPTHS]
    fig, (a, b) = plt.subplots(1, 2, figsize=(13.5, 7.1), facecolor="white",
                               gridspec_kw={"width_ratios": [1.3, 1]})
    fig.subplots_adjust(left=.067, right=.968, bottom=.242, top=.722, wspace=.21)
    fig.text(.5, .925, label("筛轮随机平移下的两相位扩张差",
                             "Two-phase expansion differences under uniform sieve translations"),
             ha="center", fontsize=18, weight="bold")
    for ax in (a, b):
        ax.spines[["top", "right"]].set_visible(False)
        ax.spines[["bottom", "left"]].set_color("#ACBCCB")
        ax.tick_params(length=3.5, pad=5)
        ax.grid(axis="y", color=RULE, lw=.85)
        ax.set_axisbelow(True)
    a.set(xlim=(0, 28), ylim=(-.165, 1.045), xticks=np.arange(0, 29, 4))
    b.set(xlim=(-.52, 3.55), ylim=(.036, .105), yticks=np.arange(.04, .101, .01))
    b.yaxis.set_major_formatter(FormatStrFormatter("%.2f"))
    a.set_title(label("特征函数的实部", "Real part of the characteristic function")
                + r"   $\langle\cos(tX)\rangle$", fontsize=13, color=INK, loc="left", pad=13)
    b.set_title(label("几何读数与窗内间隙和的二阶矩", "Second moments of both readings"),
                fontsize=13, color=INK, loc="left", pad=13)
    a.set_xlabel(label("特征函数参数", "Argument") + r"   $t$", labelpad=10)
    b.set_xlabel(label("最大筛素数", "Last prime") + r"  $z$"
                 + label("   /   窗长", "   /   window") + r"  $H$", labelpad=9)
    a.axhline(0, color="#94AAB5", lw=1)
    t = np.linspace(0, 28, 281)
    a.plot(t, limit8(t), color=INK, lw=2.2, ls=DASH, zorder=5)
    b.axhline(LIMIT2, color=INK, lw=1.8, ls=DASH)
    labels = []
    for i, (r, color) in enumerate(zip(rows, COLORS)):
        y = [np.cos(x*r.x).mean() for x in t]
        a.plot(t, y, color=color, lw=2.1 if i == 3 else 1.85)
        # Error bars are marginal uncertainties. Both readings use the same row.
        for shift, values, mark, hue in [(-.09, r.x, "o", color), (.09, r.gaps, "D", GRAY)]:
            mean, se = stats(values**2)
            b.errorbar(i+shift, mean, yerr=2*se, fmt=mark, ms=6.5 if shift < 0 else 5.7,
                       capsize=4.0, color=hue, lw=1.55, capthick=1.55,
                       mfc=hue if shift < 0 else "white", mew=1.45)
        labels.append(Line2D([], [], label=rf"$z={r.z}$", lw=2.4, color=color))
    labels.append(Line2D([], [], label=label("八项极限参照", "Eight-term limit reference"),
                         ls=DASH, lw=2.1, color=INK))
    fig.legend(handles=labels, loc="upper center", bbox_to_anchor=(.5, .889),
               frameon=False, ncol=5, handlelength=2.35, columnspacing=2.0, fontsize=11.4)
    b.set_xticks(range(len(rows)), [f"{r.z} / {r.H}" for r in rows], fontsize=10.5)
    b.legend(handles=[
        Line2D([], [], marker="o", color=INK, ls="", ms=6.8,
               label=label("直接迭代", "Geometry")+r"  $X$"),
        Line2D([], [], marker="D", color=GRAY, ls="", mfc="white", mew=1.45, ms=6,
               label=label("八项间隙和", "Gap sum")+r"  $Y_8$")],
        frameon=False, loc="upper right", handletextpad=.35, fontsize=10.7)
    fig.add_artist(Line2D([.058, .975], [.118, .118], transform=fig.transFigure,
                          color=RULE, lw=1))
    line1 = label(f"每层独立抽取 {SAMPLES:,} 个整轮起点，",
                  f"{SAMPLES:,} independent wheel translations per depth, ")
    line1 += r"$H\approx1/\rho_z^2$" + label("。右图误差棒为上下各两个抽样标准误。",
                                             ". Bars are ±2 Monte Carlo standard errors.")
    line2 = label("虚线只取前八个间隙系数。最大筛深的几何二阶矩为 ",
                  "The dashed reference uses eight coefficients. At the largest depth the second moment is ")
    line2 += f"{np.mean(rows[-1].x**2):.4f}" + label("，仍高于参照值 ", ", above ")
    line2 += f"{LIMIT2:.4f}" + label("。", ".")
    for y, line in [(.077, line1), (.029, line2)]:
        fig.text(.5, y, line, ha="center", color=GRAY, fontsize=10.8)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=165, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw()
