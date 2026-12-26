"""Figure 11.30.1. A decoded row, first-mask frequencies and count variance."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from henon_full import tri, decode
from henon_full_pairs import compare
from henon_full_energy import all_counts, layers

INK = "#15304a"
GRAY = "#465f73"
TEAL = "#007967"
ORANGE = "#b44c1f"
PALE = "#bad7e6"
GRID = "#dae5ea"


def frame(fig, left, width):
    ax = fig.add_axes([left, .236, width, .47])
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(length=0, pad=8)
    ax.grid(axis="y", color=GRID, lw=.85)
    ax.set_axisbelow(True)
    return ax


def ranks(fig):
    ax = fig.add_axes([.062, .226, .222, .49])
    ax.axis("off")
    ax.set_xlim(0, 8)
    ax.set_ylim(8, 0)
    word = decode(3, 5, 2)
    assert word == 5
    for u in range(8):
        for r in range(8):
            select = u == word and r == 2
            face = ORANGE if select else TEAL if u == word else "#e2ebf0" if r == 2 else "#f0f5f7"
            ax.add_patch(Rectangle((r, u), 1, 1, fc=face, ec="white", lw=1.7))
            ax.text(r+.5, u+.48, str(tri(3, u, r)), color="white" if u == word else INK,
                    weight="bold" if u == word else "normal", va="center", ha="center", size=12)
        ax.text(-.19, u+.48, f"{u:03b}", color=TEAL if u == word else GRAY,
                weight="bold" if u == word else "normal", ha="right", va="center")
        ax.text(u+.5, -.38, str(u+8), color=ORANGE if u == 2 else GRAY,
                weight="bold" if u == 2 else "normal", ha="center", va="center")


def frequencies(fig):
    ax = frame(fig, .365, .262)
    m = np.arange(6, 22, 3)
    data = np.array([compare(int(j)) for j in m])
    for i, color, marker in ((0, ORANGE, "o"), (1, TEAL, "D")):
        ax.plot(m, data[:, i], color=color, lw=2.35, marker=marker, markersize=6)
        ax.text(21.05, data[-1, i]+.048, f"{data[-1,i]:.3f}",
                ha="center", color=color, size=11, weight="bold")
    ax.set(xlim=(5.4, 22.3), ylim=(0, .75), xticks=m, yticks=[0,.2,.4,.6])
    ax.text(11, .560, "单个中间位", color=ORANGE, weight="bold")
    ax.text(11.4, .307, "位对与双命中", color=TEAL, weight="bold")


def variance(fig):
    Y = all_counts(2048)
    T = 2**np.arange(6, 12)
    rows = [layers(Y, int(t)) for t in T]
    x = np.arange(len(rows))
    first = np.array([float(r[0]) for r in rows])/np.sqrt(T)
    other = np.array([float(sum(r[1:])) for r in rows])/np.sqrt(T)
    ax = frame(fig, .705, .268)
    ax.bar(x, first, .64, color=TEAL)
    ax.bar(x, other, .64, bottom=first, color=PALE)
    for j, (f, o) in enumerate(zip(first, other)):
        ax.text(j, f+o+.032, f"{f/(f+o):.0%}", ha="center", color=TEAL, size=11, weight="bold")
    ax.set(ylim=(0, 1.35), yticks=[0, .3, .6, .9, 1.2])
    ax.set_xticks(x, labels=[str(t) for t in T])


if __name__ == "__main__":
    names = {f.name for f in font_manager.fontManager.ttflist}
    family = next(f for f in ("Noto Sans CJK SC", "Source Han Sans SC",
                  "Microsoft YaHei", "SimHei", "PingFang SC") if f in names)
    plt.rcParams.update({"font.family":[family,"DejaVu Sans"], "font.size":11,
                        "text.color":INK, "axes.labelcolor":INK, "xtick.color":GRAY,
                        "ytick.color":GRAY, "axes.unicode_minus":False})
    fig = plt.figure(figsize=(16.8, 6.5), facecolor="white")
    def label(x, y, text, size=11, color=GRAY, bold=False):
        fig.text(x, y, text, size=size, color=color, weight="bold" if bold else "normal", ha="center")
    label(.5, .914, "一条路径已经足够解码，计数为什么还会波动？", 21, INK, True)
    for x, title in ((.166, "从一个角秩读出全部八行"), (.494, "第一层掩码的最大 Fourier 系数"),
                     (.839, "各层对计数方差的贡献")):
        label(x, .802, title, 14, INK, True)
    ranks(fig)
    frequencies(fig)
    variance(fig)
    label(.166, .135, "列为行号，左侧为公共输入串")
    label(.494, .135, "块长的二进对数  m")
    label(.839, .135, "整数高度窗的起点  T")
    label(.166, .057, "第 10 行的角秩为 5，锁定输入 101。", 11.3, TEAL, True)
    label(.494, .057, "每块扫描全部离散频率，系数已除以块长。", 10.7)
    label(.839, .057, "方差除以 √T。深色与百分数表示第一层。", 10.7)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=120)
    plt.close(fig)
