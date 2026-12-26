"""Figure 11.27.1. Staggered return times and variance reductions by delay."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from henon_memory_certificate import gains, total

INK, GRAY, GRID = "#132F48", "#506479", "#D9E4EC"
BLUE, ORANGE, GREEN, VIOLET = "#254B95", "#B34A18", "#007467", "#814388"


def clean(ax):
    for edge in ax.spines.values():
        edge.set_visible(False)
    ax.tick_params(which="both", length=0, pad=7)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color=GRID)


def clocks(fig):
    ax = fig.add_axes([.075, .292, .395, .423])
    clean(ax)
    ax.set(xlim=(-.65, 15.65), ylim=(4.4, -.43), xticks=range(16),
           yticks=range(5), yticklabels=[r"$\ell$"]+[rf"$\ell+{k}$" for k in range(1,5)])
    ax.set_xlabel(r"源位置块编号 $p$", labelpad=8)
    ax.tick_params(axis="x", labelsize=10)
    palette = [GRAY, BLUE, GREEN, ORANGE, VIOLET]
    for p in range(16):
        k = ((p+1) & -(p+1)).bit_length()
        col = palette[k] if k < 5 else "#B6C3D0"
        ax.scatter(p, 0, color=col, s=47, zorder=4, linewidths=0)
        if k > 4:
            continue
        ax.plot([p,p], [0,k], lw=1.55, c=col)
        ax.scatter(p, k, color=col, s=87, zorder=4, marker="D", linewidths=0)
    fig.text(.272, .175, r"$k=1+v_2(p+1)$     ·     还剩四层可供复用",
             ha="center", size=12, color=INK)
    fig.text(.272, .095, "圆点为首次使用，菱形为同一交汇再次出现的层号。", size=11,
             ha="center", color=GRAY)
    fig.text(.272, .048, "横轴始终指源位置，末位等待五层，超出本块。", size=11,
             ha="center", color=GRAY)


def decay(fig):
    ks = range(1, 11)
    point, area = np.array([[100*float(z.mid()) for z in gains(k, True)] for k in ks]).T
    ax = fig.add_axes([.57, .292, .384, .423])
    clean(ax)
    ax.set_yscale("log")
    ax.set(xticks=list(ks), xlim=(.65, 10.35), ylim=(3e-8, 12))
    ax.set_yticks([10.**t for t in (0,-2,-4,-6)])
    ax.set_ylabel("方差首项降幅（%，对数轴）", labelpad=8)
    ax.set_xlabel(r"延迟层数 $k$", labelpad=8)
    for series, label, color, marker in ((point,"单点计数",BLUE,"o"),(area,"长窗积分",ORANGE,"s")):
        ax.plot(ks,series,marker=marker,color=color,lw=2.3,ms=6)
    ax.text(2.85, .0036, "单点计数", ha="right", va="top", color=BLUE, size=12, weight="bold")
    ax.text(6.8, .034, "长窗积分", ha="left", va="bottom", color=ORANGE, size=12, weight="bold")
    x, y = [100*float(z.mid()) for z in total(True)]
    fig.text(.754, .175, rf"全部延迟合计      单点  {x:.6f}%       长窗  {y:.6f}%",
             ha="center", size=12, color=INK)
    fig.text(.754, .095, r"单点各项按 $2^{-5k/2}$ 的量级衰减，长窗按 $2^{-3k/2}$ 衰减。",
             ha="center", size=11, color=GRAY)
    fig.text(.754, .048, "降幅以独立交换的对应方差首项为基准。", ha="center", size=11, color=GRAY)


def draw():
    fonts = {f.name for f in font_manager.fontManager.ttflist}
    font = next((f for f in ("Noto Sans CJK SC", "Source Han Sans SC",
                 "Microsoft YaHei", "PingFang SC", "SimHei") if f in fonts), None)
    if font is None:
        raise RuntimeError("需要中文字体")
    plt.rcParams.update({"font.family": [font, "DejaVu Sans"], "font.size": 11,
                         "text.color": INK, "axes.labelcolor": INK, "xtick.color": GRAY,
                         "ytick.color": GRAY, "axes.unicode_minus": False})
    fig = plt.figure(figsize=(15.4, 6.7), facecolor="white")
    fig.text(.5, .912, "同一次交汇在不同层返回，负相关能累积多少？",
             size=21, weight="bold", ha="center")
    fig.text(.272, .803, "等待层数由源位置决定", size=15, weight="bold", ha="center")
    fig.text(.754, .803, "前块反向复用的逐项降幅", size=15, weight="bold", ha="center")
    clocks(fig)
    decay(fig)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=138)
    plt.close(fig)


if __name__ == "__main__":
    draw()
