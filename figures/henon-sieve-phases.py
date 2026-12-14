"""Figure 11.9.1. Read relative Hénon phases on common sieve survivors.

Both examples are recomputed using exact residue tests.  The lower panel
shows only the four consecutive old events in the indicated window, with
their actual offsets labelled.  It does not draw the intervening 70 zeros.
"""

from fractions import Fraction
from math import gcd, prod
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from henon_sieve_recovery import PRIMES, decode


INK, TEAL, RUST = "#1e3848", "#047b70", "#ab4b26"
GRAY, PALE = "#526974", "#dce5e7"
ORIGIN = 150038488979037495714577494


def events(M, p, origin, offsets):
    """Advance both rule-II encodings, starting in opposite phases."""
    a, b = 0, 1
    sequence = []
    for j in offsets:
        n = 2*(origin+j)+1
        if gcd(n, M) != 1:
            continue
        old = "AB"[a]
        a ^= 1
        new = "O"
        if n % p:
            new = "AB"[b]
            b ^= 1
        sequence.append((j, old, new))
    return sequence


def examples():
    small = events(3, 5, 0, range(16))
    common = [(2*j+1, a == b) for j, a, b in small if b != "O"]
    assert [2*j+1 for j, a, b in small if b == "O"] == [5, 25]
    flips = [(i, j) for (i, x), (j, y) in zip(common, common[1:]) if x != y]
    rate = Fraction(len(flips), len(common)-1)
    assert flips == [(1, 7), (23, 29)] and rate == Fraction(2, 8)
    assert decode(rate) == 5
    M = prod(q for q in PRIMES if q < 71)
    large = events(M, 71, ORIGIN, range(-3, 73))
    assert large == [(-3, "A", "B"), (0, "B", "O"),
                     (71, "A", "O"), (72, "B", "A")]
    return small, large


def draw():
    small, large = examples()
    available = {font.name for font in font_manager.fontManager.ttflist}
    preferred = ("Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei", "SimHei")
    chinese = next((name for name in preferred if name in available), None)
    if chinese:
        plt.rcParams["font.family"] = [chinese, "DejaVu Sans"]

    def label(zh, en):
        return zh if chinese else en

    fig = plt.figure(figsize=(12.9, 8.25), facecolor="white")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(-2.9, 16.1)
    ax.set_ylim(0, 12.1)
    ax.set_axis_off()

    def text(x, y, s, size=11, color=INK, ha="center", **kwargs):
        ax.text(x, y, s, ha=ha, va="center", color=color, fontsize=size, **kwargs)

    def letters(x, a, b, y):
        for code, level in ((a, y), (b, y-.60)):
            if code == "O":
                ax.plot(x, level, "x", color=RUST, ms=10, mew=2.1)
            else:
                ax.plot(x, level, "o", color=TEAL if code == "A" else INK, ms=21)
                text(x, level, code, 10.8, "white", weight="bold")

    def relative(points, upper, lower):
        """Connect only successive common survivors; leave other sites unmarked."""
        coords = [(x, upper if a == b else lower) for x, a, b in points if b != "O"]
        for (x, y), (xx, yy) in zip(coords, coords[1:]):
            ax.plot([x, xx], [y, yy], color=INK if y == yy else RUST, lw=2,
                    solid_capstyle="round", zorder=2)
        for x, y in coords:
            ax.plot(x, y, "o", color=INK, ms=7, mec="white", mew=1.1, zorder=4)

    def row(y, zh, en):
        text(-.68, y, label(zh, en), 10.9, GRAY, ha="right")

    def header(y, zh, en, right):
        text(-2.34, y, label(zh, en), 13.8, ha="left", weight="bold")
        text(15.42, y, right, 12.6, TEAL, ha="right")

    text(6.6, 11.59, label("相邻共同幸存点之间，相对相位何时翻转？",
                           "Which deletions change the relative phase?"), 18)
    text(6.6, 10.99, label("按规则乙，每层在幸存点交替写 A、B。灰点表示旧层已筛去的位置，叉号表示新删点。",
                           "Rule II alternates A and B on survivors. Gray dots mark old holes, crosses mark new deletions."),
         11.2, GRAY)
    ax.hlines([10.57, 5.23], -2.34, 15.45, colors=PALE, lw=1.05)

    header(10.09, "单删使相对相位翻转", "One deletion reverses the relative phase",
           r"$M=3,\quad p=5,\quad F/s=2/8=1/4$")
    row(9.40, "奇整数", "Odd number")
    row(8.77, "旧层", "Old")
    row(8.17, "新层", "New")
    row(7.15, "相同", "Same")
    row(6.31, "不同", "Different")
    ax.axvspan(14.54, 15.46, ymin=6.03/12.1, ymax=9.72/12.1,
               color="#edf3f5", lw=0, zorder=0)
    for j in range(16):
        n = 2*j+1
        text(j, 9.40, str(n), 11.0, RUST if n in (5, 25) else INK)
        if n % 3 == 0:
            ax.plot([j, j], [8.77, 8.17], "o", ms=4.0, color="#acbdc4")
    for j, a, b in small:
        letters(j, a, b, 8.77)
        if b != "O":
            ax.vlines(j, 7.15 if a == b else 6.31, 7.86,
                      colors=PALE, lw=1.0, linestyles=(0, (3, 2)), zorder=1)
        else:
            text(j, 7.59, label("删 1 点", "Drop 1"), 10.4, RUST)
    relative(small, 7.15, 6.31)
    text(1.5, 5.95, label("翻转", "Flip"), 11.1, RUST)
    text(12.5, 5.95, label("翻转", "Flip"), 11.1, RUST)
    text(7, 5.73, label("奇整数每格加 2。末列 31 是下一轮起点，用来读最后一段。",
                       "Step size 2. Column 31 starts the next turn and closes the final gap."),
         10.8, GRAY)

    header(4.76, "连续删两点，相对相位不变", "Two consecutive deletions cancel",
           label("递增筛至 71 的局部窗口", "Local window when adding 71"))
    row(4.03, "奇数格偏移  $j$", "Offset  $j$")
    row(3.49, "整数差  $2j$", "Distance  $2j$")
    row(2.83, "旧层", "Old")
    row(2.23, "新层", "New")
    row(1.23, "不同", "Different")
    points = []
    for x, (j, a, b) in zip((0, 3, 12, 15), large):
        text(x, 4.03, f"${j}$", 11.6, RUST if b == "O" else INK)
        text(x, 3.49, f"${2*j}$", 10.8, GRAY)
        letters(x, a, b, 2.83)
        points.append((x, a, b))
        if b != "O":
            ax.vlines(x, 1.23, 1.94, colors=PALE, lw=1.0, linestyles=(0, (3, 2)))
        else:
            text(x, 1.75, label("删去", "Drop"), 10.3, RUST)

    text(7.5, 3.47, label("只列旧幸存点，间隔未按比例画出", "Only old survivors shown; not to scale"),
         10.5, GRAY)
    text(7.5, 2.84, label("中间 70 格已被旧筛删去", "70 intermediate sites were already absent"),
         11.2, GRAY)
    text(7.5, 1.73, label("两端的新旧字母均不同", "Opposite phases at both ends"), 11.4, INK)
    relative(points, 1.61, 1.23)
    text(6.6, .51, label("两端相隔 75 个奇数格，即 150 个整数步。旧层换相 3 次，新层换相 1 次。",
                          "Across 75 odd sites (150 integer steps), the old phase toggles 3 times and the new phase once."),
         11.0, GRAY)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=165, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw()
