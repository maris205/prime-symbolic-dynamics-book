"""图 11.22.1 共享方向对单点与长窗积分方差首项的影响。

在仓库根目录运行 python figures/henon-sharing.py，输出同名 PNG。
只用 §§12.91、12.92、12.95 的矩公式和真值表，图中百分比为相对下降量。
"""
from itertools import product
from math import comb, fsum, isclose, sqrt
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle


K0 = 16 * (5 * sqrt(2) - 6) / 225
A0 = 64 * (17 * sqrt(2) - 12) / 11025
J1 = 8 * (9 * sqrt(6) - 7 * sqrt(2) - 12) / 15
J3 = 16 / 105 * fsum((-1)**k * comb(4, k) * (k / 2)**3.5 for k in range(5))


def history_gains(a, b):
    """§12.92 式 (6)，返回百分数 (g,h)。"""
    u, v = (a + b) / 2, (b - a) / 2
    d1 = J1 * (2 * sqrt(2) - 1) * (1 - 1 / sqrt(2)) / 15
    d2 = J1**2 / 32
    e1 = J3 / 3 * (1 - 2**-1.5) * 8 * (4 * sqrt(2) - 1) / 35
    e2 = J3**2 / 4
    return 100 * (u * d1 + v * d2) / K0, 100 * (-u * e1 + v * e2) / A0


def position_gains(balanced, dispersed):
    """给定两个十六位掩码，高位对应 0000。这里只计算给定规则，不搜索最优解。"""
    def delta(t, k, mask, bits, is_balanced):
        def moment(j):
            return ((j + 1)**(t + 2) - 2 * j**(t + 2) + (j - 1)**(t + 2)) / (
                (t + 1) * (t + 2) * 4**t)

        p0, p1, q0, q1 = (2 * i + bit for i, bit in enumerate(bits))
        across = (moment(q0 - p0) + moment(q1 - p1) if is_balanced else
                  moment(q0 - p1) + moment(q1 - p0))
        sign = 2 * ((mask >> (15 - k)) & 1) - 1
        return sign * (across - moment(p1 - p0) - moment(q1 - q0))

    def average(t):
        return fsum(delta(t, k, mask, bits, is_balanced)
                    for is_balanced, mask in ((True, balanced), (False, dispersed))
                    for k, bits in enumerate(product((0, 1), repeat=4))) / 32

    return 100 * J1 * average(.5) / (16 * K0), -100 * J3 * average(1.5) / (6 * A0)


def draw():
    groups = {(a, b): history_gains(a, b) for a, b in product((-1, 0, 1), repeat=2)}
    star = groups[-1, 1]
    opt = position_gains(0xAAFA, 0x20B2)
    # 用常值掩码复核两类距离、符号和百分比。
    for a, b in product((-1, 1), repeat=2):
        via_cells = position_gains(0xFFFF if b > 0 else 0, 0xFFFF if a > 0 else 0)
        assert all(isclose(x, y, abs_tol=1e-11) for x, y in zip(via_cells, groups[a, b]))
    assert [ab for ab, point in groups.items() if min(point) > 0] == [(-1, 1)]
    assert min(opt) > min(star)
    for name, (g, h) in (("*", star), ("opt", opt)):
        print(f"{name}  g={g:.11f}%  h={h:.11f}%  min={min(g,h):.11f}%")

    fonts = {f.name for f in font_manager.fontManager.ttflist}
    font = next((f for f in ("Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei",
                             "PingFang SC", "SimHei") if f in fonts), None)
    if font is None:
        raise RuntimeError("请安装 Noto Sans CJK SC 或其他中文字体后重绘。")
    ink, grey, grid = "#102E45", "#50687A", "#D8E2E8"
    blue, coral, teal = "#3359A5", "#BE481F", "#00756B"
    plt.rcParams.update({"font.family": [font, "DejaVu Sans"], "font.size": 11,
                         "text.color": ink, "axes.labelcolor": ink, "xtick.color": grey,
                         "ytick.color": grey, "axes.unicode_minus": False})
    fig = plt.figure(figsize=(14, 7), facecolor="white")
    fig.text(.5, .917, "共用交换方向，两种方差的首项能同时下降多少？",
             size=21, weight="bold", ha="center")
    fig.lines.append(Line2D([.548, .548], [.069, .847], lw=1, color=grid,
                            transform=fig.transFigure))
    fig.text(.287, .821, r"16 条方向规则 · 按 $(a,b)$ 合并为 9 组",
             size=14, weight="bold", ha="center")
    fig.text(.777, .821, r"放大第一象限 · 共同下降幅度 $\min(g,h)$",
             size=14, weight="bold", ha="center")

    left = fig.add_axes([.081, .222, .413, .54])
    right = fig.add_axes([.642, .222, .27, .54])
    for ax in (left, right):
        ax.set_axisbelow(True)
        ax.grid(color=grid, lw=.75)
        for spine in ax.spines.values():
            spine.set_visible(False)
        ax.tick_params(length=0, pad=6)
        ax.set_xlabel(r"单点计数方差下降 $g$（%）", labelpad=6)
        ax.set_ylabel(r"长窗积分方差下降 $h$（%）", labelpad=6)

    left.set(xlim=(-4.25, 4.25), ylim=(-24, 24), xticks=range(-4, 5, 2),
             yticks=range(-20, 21, 10))
    left.add_patch(Rectangle((0, 0), 4.25, 24, color="#EAF5F1", lw=0, zorder=-1))
    left.text(3.97, 21.6, "两项同时下降", color=teal, ha="right", va="center", size=11)
    left.axhline(0, ls=(0, (4, 3)), color="#79909F", lw=1)
    left.axvline(0, ls=(0, (4, 3)), color="#79909F", lw=1)

    # 坐标单位下的标签位置。靠近原点的三组分别引出。
    labels = {
        (-1, -1): (-3.42, 21.3, "left", coral, r"反向 $-$   $(-1,-1)$"),
        (-1,  0): (-1.56, 14.0, "left", grey, r"$(-1,0)$"),
        ( 0, -1): (-2.12,  7.3, "right", grey, r"$(0,-1)$"),
        (-1,  1): ( 1.04,  5.4, "left", blue, r"历史 $*$   $(-1,1)$"),
        ( 0,  0): (-.48,  3.5, "right", ink, r"基准 $0$"),
        ( 1, -1): (-.91, -5.2, "right", grey, r"$(1,-1)$"),
        ( 0,  1): ( 2.12, -7.3, "left", grey, r"$(0,1)$"),
        ( 1,  0): ( 1.56, -14., "right", grey, r"$(1,0)$"),
        ( 1,  1): ( 3.42, -21.3, "right", coral, r"同向 $+$   $(1,1)$"),
    }
    for ab, (tx, ty, ha, color, label) in labels.items():
        point = groups[ab]
        marker = "*" if point == star else "o"
        size = 15 if point == star else (9 if color != grey else 7)
        left.plot(*point, marker=marker, ms=size, color=color,
                  mec="white" if point != (0, 0) else ink, mew=1.2,
                  mfc="white" if point == (0, 0) else color, zorder=4)
        leader = ({"arrowstyle": "-", "color": color, "lw": .9, "shrinkB": 4}
                  if abs(point[0]) < .3 else None)
        left.annotate(label, xy=point, xytext=(tx, ty), color=color,
                      size=11, ha=ha, va="center", arrowprops=leader)
    fig.text(.287, .045, r"独立交换在原点，与 $(0,0)$ 组的 4 条规则重合。负值表示方差增加。",
             ha="center", color=grey, size=10.4)

    ticks = [0, .4, .8, 1.2, 1.6]
    right.set(xlim=(0, 1.7), ylim=(0, 1.7), xticks=ticks, yticks=ticks, aspect="equal")
    right.plot([0, 1.7], [0, 1.7], ls=(0, (4, 3)), color="#79909F", lw=1)
    right.text(1.46, 1.37, r"$g=h$", rotation=45, ha="center", va="center", color=grey)
    for (g, h), color, marker, size, name, dx, dy in (
            (opt, teal, "D", 9, r"32 格最优 $\mathrm{opt}$", .10, -.07),
            (star, blue, "*", 16, r"两位历史 $*$", .18, -.01)):
        side = min(g, h)
        right.add_patch(Rectangle((0, 0), side, side, facecolor=color, alpha=.1, lw=0))
        right.plot([0, side, side], [side, side, 0], color=color, lw=1.7)
        right.plot([g, side], [h, side], color=color, ls=(0, (2, 2)), lw=1.25)
        right.plot(g, h, marker=marker, ms=size, mec="white", mew=1.1, color=color, zorder=4)
        right.text(g + dx, h + dy, name, color=color, weight="bold", va="bottom", size=11.5)
        right.text(g + dx, h + dy - .025, f"({g:.5f}%, {h:.5f}%)",
                   color=color, va="top", size=10.4)
    fig.text(.777, .045, "从原点画出的正方形边长，等于两项降幅中的较小值。",
             ha="center", color=grey, size=10.4)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    draw()
