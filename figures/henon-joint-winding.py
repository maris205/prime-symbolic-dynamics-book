"""Figure 11.46.1. Sign tables, projected energies and a two-column test."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyBboxPatch
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from henon_joint_winding import windows

INK, GRAY, GRID = "#142f47", "#496478", "#d7e2e9"
TEAL, BLUE, RUST = "#00755d", "#255e9e", "#ae451f"


def label(fig, x, y, s, size=11, color=INK, bold=False):
    fig.text(x, y, s, size=size, color=color, weight="bold" if bold else "normal",
             ha="center", va="center")


def plot_frame(fig, x):
    ax = fig.add_axes([x-.108, .26, .238, .395])
    ax.spines[["left", "top", "right"]].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(length=0, pad=7, colors=GRAY, labelsize=10)
    ax.grid(axis="y", color=GRID)
    ax.set_axisbelow(True)
    return ax


def diagram(fig):
    # Omit n=1, where the two parities already cancel.
    xs = np.linspace(.093, .276, 4)
    for x, level, q in zip(xs, ("r-1", "r", "r+1", "r+2"), (8, 4, 2, 1)):
        label(fig, x, .656, "$"+level+"$", 12)
        label(fig, x, .594, "$"+str(q)+"g$", 11, GRAY)
    label(fig, .038, .656, "层号", 10, GRAY)
    label(fig, .038, .594, "绕数", 10, GRAY)
    for delta, y, expect in ((2, .461, [1, -1]), (8, .314, [-1, 1, 1, -1])):
        label(fig, .038, y, rf"$\delta={delta}$", 12, bold=True)
        signs = []
        for i, q in enumerate((8, 4, 2, 1)):
            k = (4 if delta == 2 else 8)//q
            if not k or k > delta:
                continue
            n = 2*delta//k
            sign = (-1)**(n//2+k*int(i == 0))
            signs.append(sign)
            color, fill = (TEAL, "#e3f4f0") if sign == 1 else (RUST, "#fcece5")
            box = FancyBboxPatch((xs[i]-.023, y-.048), .046, .096,
                                 boxstyle="round,pad=.003,rounding_size=.008",
                                 color=fill, transform=fig.transFigure)
            fig.add_artist(box)
            label(fig, xs[i], y, "+" if sign == 1 else "−", 21, color, True)
        assert signs == expect and sum(signs) == 0
    label(fig, .165, .15, "每行提出相同的角波，余下符号之和为零。", 11, GRAY)


def main():
    fonts = {f.name for f in font_manager.fontManager.ttflist}
    family = next(f for f in ("Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei",
                              "SimHei", "PingFang SC") if f in fonts)
    plt.rcParams.update({"font.family": [family, "DejaVu Sans"], "text.color": INK,
                         "font.size": 11, "axes.unicode_minus": False})
    fig = plt.figure(figsize=(18, 6.5), facecolor="white")
    label(fig, .5, .922, "基频和倍角同时相消后，波动留在哪里？", 19, bold=True)
    for x in (.333, .667):
        fig.add_artist(Line2D([x, x], [.064, .84], transform=fig.transFigure, color=GRID))
    for x, title, note, takeaway in (
        (.165, "四层共用一次筛除记录", "四层方案，普通项的符号", "基频两层相消，倍角由四层相消。"),
        (.497, "给奇数列再加半圈", "两层方案，普通项的归一化能量", "第四频带变弱，第二频带仍有能量。"),
        (.831, "两批素数分别读出和与差", "同绕数、零剪切、忽略宽度修正的示例", "两列可以反相，和与差无法同时消失。")):
        label(fig, x, .796, title, 14, bold=True)
        label(fig, x, .738, note, 11, GRAY)
        label(fig, x, .067, takeaway, 11, bold=True)
    diagram(fig)
    ax = plot_frame(fig, .497)
    rows = windows()
    r = list(rows)
    for d, c in ((2, BLUE), (4, RUST)):
        ax.plot(r, [rows[i]["energy"][d] for i in r], lw=2, color=c, marker="o",
                ms=5.3, markeredgecolor="white", markeredgewidth=.8)
    ax.set(yscale="log", ylim=(1e-40, 1e2), xlim=(6, 118),
           yticks=[10.**i for i in range(0, -41, -10)], xticks=[8, 32, 56, 80, 104, 116])
    ax.text(67, 4e-5, r"$\delta=2$  约为 $1/2$", color=BLUE)
    ax.text(20, 1.e-22, r"$\delta=4$", color=RUST)
    ax.annotate(r"$6.91\times10^{-38}$", (116, rows[116]["energy"][4]),
                xytext=(-16, 34), textcoords="offset points", ha="right", color=RUST,
                arrowprops={"arrowstyle": "-", "color": RUST})
    label(fig, .497, .15, r"组数层 $r$（纵轴为对数刻度）", 11, GRAY)

    ax = plot_frame(fig, .831)
    angle = np.linspace(0, 1, 401)
    wave = np.cos(2*np.pi*angle)
    ax.plot(angle, (1+wave)/4, color=BLUE, lw=2.5)
    ax.plot(angle, (1-wave)/4, color=TEAL, lw=2.5)
    ax.set(xticks=[0, .25, .5, .75, 1], xlim=(0, 1), ylim=(-.04, .56),
           yticks=[0, .125, .25, .375, .5])
    ax.text(.5, .394, r"差的能量 $\|D\|^2$", ha="center", color=TEAL, size=10.5)
    ax.text(.5, .071, r"和的能量 $\|S\|^2$", ha="center", color=BLUE, size=10.5)
    label(fig, .831, .15, "奇偶两列的相位差（圈）", 11, GRAY)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=112)
    plt.close(fig)


if __name__ == "__main__":
    main()
