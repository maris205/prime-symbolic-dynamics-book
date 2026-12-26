"""Figure 11.31.1. Sieve gate choices, certified worst case, and finite counts."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from henon_grouped import GROUPED, all_counts, multiplicity, rank, stats
from henon_grouped_certificate import certify, UNIT

INK, GRAY = "#142f47", "#455f71"
COLORS = ["#087963", "#3363ab", "#b85422"]
GRID = "#dce6eb"


def label(fig, x, y, s, size=11, color=GRAY, bold=False):
    fig.text(x, y, s, color=color, fontsize=size, weight="bold" if bold else "normal", ha="center")


def gates(fig):
    ax = fig.add_axes([.016, .344, .295, .407])
    ax.set(xlim=(-2.46, 4.1), ylim=(3.1, -.86))
    ax.axis("off")
    counts = [multiplicity(6, 4*i, 1) for i in range(15)]
    for k in range(4):
        ax.text(k+.5, -.43, f"{k:02b}", va="center", ha="center", color=GRAY)
    ax.text(-1.26, -.43, "命中数    首位", va="center", ha="center", color=GRAY)
    for c, (s, color) in enumerate(zip(("u", "v", "u ⊕ v"), COLORS)):
        r = 4*counts.index(c)
        ax.text(-1.97, c+.5, str(c), color=color, va="center", ha="center", size=14, weight="bold")
        ax.text(-.8, c+.5, s, color=color, ha="center", va="center", size=13, weight="bold")
        for k in range(4):
            word = rank(6, k << 4, r) >> 4
            ax.add_patch(Rectangle((k, c), 1, 1, fc=color, alpha=1 if word >= 2 else .11,
                                   ec="white", lw=2))
            ax.text(k+.5, c+.5, f"{word:02b}", color="white" if word >= 2 else color,
                    va="center", ha="center", size=14, weight="bold")
    label(fig, .169, .28, "从第 64 行开始，每个色格代表四行", 10.7)
    bx = fig.add_axes([.036, .193, .263, .058])
    bx.axis("off")
    bx.set(xlim=(0,15), ylim=(0,1))
    for i, c in enumerate(counts):
        bx.add_patch(Rectangle((i, 0), 1, 1, fc=COLORS[c], ec="white"))
        bx.text(i+.5, .5, str(c), color="white", weight="bold", ha="center", va="center", size=10.8)
    label(fig, .166, .066, "每轮 15 个位置块，三类各有 8、6、1 个。", 11, INK, True)


def frame(ax):
    ax.set_axisbelow(True)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(length=0, pad=7)


def spectrum(fig):
    groups = certify()
    ax = fig.add_axes([.364, .243, .274, .469])
    frame(ax)
    ax.set(xscale="log", xlim=(.005, 1.95), ylim=(.47, 3.61), yticks=[1,2,3])
    ax.set_xticks([.008,.03,.1,.3,1], labels=["0.008","0.03","0.1","0.3","1"])
    ax.minorticks_off()
    ax.grid(axis="x", color=GRID, lw=.9)
    ax.axvline(.008, lw=1.7, ls=(0,(3,2)), color=GRAY)
    ax.text(.0098, 3.22, "扰动上界", ha="left", color=GRAY, size=10.6)
    for d, rows in groups.items():
        vals = np.array([a/UNIT for a, *_ in rows])
        y = d
        color = COLORS[d-1]
        ax.plot([min(vals),max(vals)], [y,y], color=color, lw=2, alpha=.55)
        ax.scatter(vals, np.full(len(vals), y), color=color, alpha=.15, s=29, lw=0)
        ax.scatter(min(vals), y, s=68, marker="D", color=color, ec="white", lw=.65, zorder=4)
        ax.text(min(vals), y+.17, f"{min(vals):.4f}", ha="center", color=color, weight="bold")
    label(fig, .501, .131, "最大投影的模（对数轴）", 11)
    label(fig, .501, .066, "菱形标出各类最小值，均高于扰动上界。", 11, INK, True)


def energies(fig):
    table = all_counts(2048, (GROUPED,))[GROUPED]
    T = 2**np.arange(6, 12)
    cols = np.array([list(map(float, stats(table, t))) for t in T]).T
    total, first, second, joint, group = cols
    ax = fig.add_axes([.712, .243, .255, .469])
    frame(ax)
    ax.set_ylim(0, 1.34)
    ax.set_yticks([0, .3,.6,.9,1.2])
    ax.grid(axis="y", color=GRID)
    ax.set_xticks(range(len(T)), labels=T)
    bottom = np.zeros(len(T))
    for arr, color in zip((first,second,joint,total-group), [*COLORS, "#cbdbe4"]):
        top = arr/np.sqrt(T)
        ax.bar(range(len(T)), top, width=.67, bottom=bottom, color=color)
        bottom += top
    for i, z in enumerate(group/total):
        ax.text(i,bottom[i]+.04, f"{100*z:.1f}%", ha="center", size=10, color=INK, weight="bold")
    label(fig, .839, .131, "整数高度窗起点 T，方差除以 √T", 11)
    label(fig, .839, .066, "彩色部分合计为首组贡献，灰色为其余方差。", 11, INK, True)


if __name__ == "__main__":
    names = {f.name for f in font_manager.fontManager.ttflist}
    family = next(f for f in ("Noto Sans CJK SC","Source Han Sans SC",
                              "Microsoft YaHei","SimHei","PingFang SC") if f in names)
    plt.rcParams.update({"font.family":[family,"DejaVu Sans"], "font.size":11,
                        "text.color":INK, "axes.labelcolor":INK, "xtick.color":GRAY,
                        "ytick.color":GRAY, "axes.unicode_minus":False})
    fig = plt.figure(figsize=(17.6, 6.2), facecolor="white")
    label(fig,.5,.902,"筛除重数改变了首位，三个方向还留下多少波动？",21,INK,True)
    for x, heading in zip((.166,.497,.838),
                          ("四个输入字，三种可逆读法", "按首位方向数分成三类", "循环规则的分层方差")):
        label(fig,x,.786,heading,14,INK,True)
    gates(fig)
    spectrum(fig)
    energies(fig)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=118)
    plt.close(fig)
