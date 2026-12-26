"""Figure 11.29.1. One CRT double hit and the exact finite rule comparison."""
from itertools import product
from math import isqrt
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from henon_align import wheel
from henon_align_certificate import MODES, SIEVE, blend

INK, GRAY = "#152C46", "#45617A"
GREEN, BLUE, RED = "#006D61", "#214DA3", "#AF4224"
GRID = "#D9E4E9"


def style(ax):
    ax.set_axisbelow(True)
    ax.tick_params(length=0, pad=7)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.grid(color=GRID, lw=.8)


def example(fig):
    d, I, u = 128, 2614, 17
    M, X = d**3, 4*d**4
    n, a = M+4*d*I, 4*u
    assert wheel(M, u) == 2 and SIEVE[2] == (1, -1, -1)
    offsets = np.arange(-4*d, 2*d)
    v = d*np.sqrt((X/(n+offsets))**2-4) % (2*d)
    assert v.max() < d
    ax = fig.add_axes([.067, .252, .402, .483])
    ax.set(xlim=(-4.04, 2.04), ylim=(67.62, 70.43),
           xticks=range(-4, 3), yticks=[68, 69, 69.5, 70],
           yticklabels=["68", "69", "69.5", "70"])
    style(ax)
    ax.set_xlabel("相对位置（以一段 128 行为单位）", labelpad=8)
    ax.set_ylabel("放大后的角坐标", labelpad=7)
    for x, y, w, h, col, label in (
            (0, 68, 2, 1, BLUE, "源格"),
            (-4, 69, 4, .5, GREEN, "目标 0"),
            (-4, 69.5, 4, .5, GREEN, "目标 1")):
        ax.add_patch(Rectangle((x, y), w, h, edgecolor=col, facecolor=col+"16", lw=1.4))
        ax.text(x+.15 if x else x+w-.13, y+h/2, label, color=col, weight="bold",
                ha="left" if x else "right", va="center", size=12)
    ax.plot(offsets/d, v, color=INK, lw=2.1)
    for h, t, dx, color in ((-110, 1, .13, GREEN), (-68, 0, .13, GREEN),
                             (0, -1, .12, BLUE)):
        k = 2*(a+1)+t if t >= 0 else 2*a
        z = n+h
        rad = (2*d)**2*(X**2-4*z*z)
        k += (isqrt(rad)//z//(4*d))*(4*d)
        assert (k*z)**2 < rad < ((k+(1 if t >= 0 else 2))*z)**2
        val = v[4*d+h]
        ax.scatter([h/d], [val], c=color, s=80, zorder=5, edgecolors="white", lw=1.2)
        ax.text(h/d+(dx if not h else -dx), val+.015, f"{z:,}", color=color,
                ha="left" if not h else "right", size=10.8, va="center", weight="bold")
    ax.text(-3.93, 68.5, "前一位置块", color=GRAY, size=11)
    ax.text(1.0, 69.52, "原位置块", color=GRAY, size=11, ha="center")
    fig.text(.27, .097, "同一条跳点曲线穿过三个格", ha="center", color=INK,
             weight="bold", size=13)
    fig.text(.27, .038, "标号模 15 余 7，两个筛孔都命中。圆点标出行号。", ha="center", color=GRAY, size=11)


def compare(fig):
    ax = fig.add_axes([.567, .252, .381, .483])
    style(ax)
    ax.set(xlim=(-.04, .755), ylim=(-.22, 3.66),
           xticks=[0, .2, .4, .6], yticks=range(4))
    ax.set_xlabel("单点方差降幅（%）", labelpad=8)
    ax.set_ylabel("长窗积分方差降幅（%）", labelpad=8)
    points = [[], []]
    for rule in product(MODES, repeat=3):
        rows = blend(rule)
        x, y = (float(sum(row).mid())*100 for row in rows)
        if min(x, y) <= 0:
            continue
        cross = all(sum(row[:2]).lo > 0 for row in rows)
        points[int(cross)].append((x, y))
        if rule == SIEVE:
            selected = (x, y)
    assert list(map(len, points)) == [25, 40]
    for ps, col, marker in zip(points, ("#91A4B5", GREEN), ("o", "D")):
        ax.scatter(*zip(*ps), s=42, c=col, edgecolors="white", lw=.65, marker=marker)
    xx, yy = selected
    ax.scatter(xx, yy, s=155, c=RED, lw=1.4, edgecolor="white", zorder=4, marker="D")
    ax.annotate("主例\n0.429% · 0.604%", xy=selected, xytext=(.495, 1.98),
                arrowprops=dict(arrowstyle="-", lw=1.3, color=RED, shrinkB=10),
                fontsize=11, color=RED, weight="bold")
    ax.text(.719, 3.36, "◆  跨层两项也下降", color=GREEN, ha="right", fontsize=11)
    ax.text(.719, 3.08, "●  跨层未同时下降", color=GRAY, ha="right", fontsize=11)
    fig.text(.757, .097, "512 种规则中有 65 种同时降低两项总方差", color=INK,
             size=13, weight="bold", ha="center")
    fig.text(.757, .038, "其中 40 种的跨层贡献也同时降低两项，主例取较小降幅最大者。", color=GRAY, size=10.9, ha="center")


if __name__ == "__main__":
    names = {f.name for f in font_manager.fontManager.ttflist}
    family = next(f for f in ("Noto Sans CJK SC", "Source Han Sans SC",
                  "Microsoft YaHei", "SimHei", "PingFang SC") if f in names)
    plt.rcParams.update({"font.family":[family,"DejaVu Sans"], "font.size":11,
                        "text.color":INK, "axes.labelcolor":INK, "xtick.color":GRAY,
                        "ytick.color":GRAY, "axes.unicode_minus":False})
    fig = plt.figure(figsize=(15.7, 6.85), facecolor="white")
    fig.text(.5, .91, "跳点对齐之后，跨层相关能抵消多少波动？", size=21, weight="bold", ha="center")
    fig.text(.27, .805, "双重命中把两个目标送到前一块", size=14, weight="bold", ha="center")
    fig.text(.757, .805, "单点和长窗积分都改善的规则", size=14, weight="bold", ha="center")
    example(fig)
    compare(fig)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=125)
    plt.close(fig)
