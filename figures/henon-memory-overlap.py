"""Frozen overlap sums, limiting frequency classes, and six spatial atoms."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt, ticker
from matplotlib.lines import Line2D
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from henon_memory_overlap import SCALE, _eta, constants, windows


INK, GRAY, GRID = "#102e43", "#476074", "#d9e4ea"
RUST, TEAL = "#b84312", "#00705b"
STYLES = ((0, RUST, "s"), (3, TEAL, "o"))


def label(fig, x, y, text, size=11, color=INK, bold=False):
    fig.text(x, y, text, ha="center", va="center", size=size, color=color,
             weight="bold" if bold else "normal")


def axes(fig, center):
    ax = fig.add_axes([center-.108, .224, .237, .402])
    ax.spines[["left", "top", "right"]].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(which="both", length=0, pad=7, colors=GRAY, labelsize=10)
    ax.set(ylim=(-.12, .12), yticks=[-.1, -.05, 0, .05, .1])
    ax.yaxis.set_major_formatter(ticker.FuncFormatter(
        lambda y, _: "0" if y == 0 else f"{y:.2f}".replace("-", "−")))
    ax.grid(axis="y", color=GRID)
    ax.axhline(0, color="#879fae", lw=1)
    ax.set_axisbelow(True)
    return ax


def frozen(ax, data, limits):
    b = list(data)
    ax.set(xscale="log", xlim=(3.3, 6.e5), xticks=[10, 100, 1000, 10000, 100000])
    for h, color, mark in STYLES:
        gain = [data[p][h]["gain"] for p in b]
        ax.axhline(limits[h]["gain"], color=color, lw=1.1, alpha=.55, ls=(0, (3, 3)))
        ax.plot(b, gain, color=color, lw=1.8, ms=6.5, marker=mark, markeredgecolor="white",
                markeredgewidth=.9)
        ax.text(2.e5, .054 if h else -.03, f"$h={h}$", color=color, size=12, ha="right")


def signed_number(v, places=4):
    return f"{v:+.{places}f}".replace("-", "−")


def split(ax, limits):
    ax.set(xlim=(-.5, 2.5), xticks=[0, 1, 2], xticklabels=["整数频带", "非整数频带", "合计"])
    for h, color, _ in STYLES:
        x = np.arange(3)+(.17 if h else -.17)
        y = [limits[h][key] for key in ("integer", "fractional", "gain")]
        ax.bar(x, y, color=color, width=.29)
        for pos, val in zip(x[1:], y[1:]):
            ax.text(pos, val+np.sign(val)*.012, signed_number(val), color=color,
                    size=10, va="center", ha="center")
    assert np.isclose(limits[0]["integer"], limits[3]["integer"], atol=1.e-14, rtol=0)
    ax.text(0, .029, signed_number(limits[0]["integer"]), color=INK,
            size=10, ha="center", va="center")


def atoms(ax, limits):
    u = np.arange(1, 7)/6
    mass = np.array([1/6, 1/18, 0., 1/18, 1/6, 5/9])
    ax.set(xlim=(.48, 6.55), xticks=range(1, 7),
           xticklabels=["1/6", "2/6", "3/6", "4/6", "5/6", "1"])
    for h, color, mark in STYLES:
        # The alternating series includes every nonnegative integer translate of u.
        y = -SCALE*mass*np.cos(2*np.pi*(h-.5)*u)*_eta(u)
        np.testing.assert_allclose([y.sum(), y[-1], y[:-1].sum()],
                                   [limits[h][key] for key in ("gain", "integer", "fractional")],
                                   atol=1.e-14, rtol=0)
        x = np.arange(1, 7)+(.14 if h else -.14)
        ax.vlines(x, 0, y, color=color, lw=3)
        ax.scatter(x, y, marker=mark, color=color, s=46, zorder=4,
                   edgecolor="white", linewidth=.85)
        ax.text(1.1, y[0]*1.19, signed_number(y[0]), color=color,
                size=10, ha="center", va="center")
        ax.text(5, y[4]+np.sign(y[4])*.016, signed_number(y[4]), color=color,
                size=9.5, ha="center", va="center")


def main():
    fonts = {f.name for f in font_manager.fontManager.ttflist}
    family = next(f for f in ("Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei",
                              "SimHei", "PingFang SC") if f in fonts)
    plt.rcParams.update({"font.family": [family, "DejaVu Sans"], "text.color": INK,
                         "font.size": 11, "axes.unicode_minus": False})
    data, limits = windows(), constants()
    fig = plt.figure(figsize=(18, 7.2), facecolor="white")
    label(fig, .5, .937, "共用旧筛孔，右侧平移三格能减少多少波动？", 19, bold=True)
    label(fig, .402, .867, r"$\nu=1$，收益为独立与共用两种方差之差除以 $\sqrt{R}$", 11, GRAY)
    for h, color, mark in STYLES:
        x = .689 if h else .582
        fig.add_artist(Line2D([x], [.867], marker=mark, color=color, markersize=6,
                              transform=fig.transFigure))
        label(fig, x+.044, .867, r"平移 $h=3$" if h else r"对照 $h=0$", color=color)
    for x in (.333, .667):
        fig.add_artist(Line2D([x, x], [.049, .813], transform=fig.transFigure, color=GRID))
    for x, title, note, caption, conclusion in (
        (.165, "固定共用模数的收益", "计入全部正频率，虚线标出极限",
         r"共用素数的乘积 $b$（对数轴）", "平移三格后，方差由增加转为降低。"),
        (.497, "极限收益来自哪些频带？", "以频带的既约分母区分整数与非整数",
         "两种位移下的极限收益", r"$h=3$ 时非整数频带贡献约 0.0725。"),
        (.831, "六组空间频率的贡献", r"每组计入 $\ell/6+n$，其中 $n=0,1,2,\ldots$",
         r"起始频率 $\ell/6$，$1\leq \ell\leq6$", "第一组的贡献由负转正。")):
        label(fig, x, .765, title, 14, bold=True)
        label(fig, x, .703, note, size=11, color=GRAY)
        label(fig, x, .121, caption, size=11, color=GRAY)
        label(fig, x, .053, conclusion, size=11, bold=True)
    frozen(axes(fig, .165), data, limits)
    split(axes(fig, .497), limits)
    atoms(axes(fig, .831), limits)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=112)
    plt.close(fig)


if __name__ == "__main__":
    main()
