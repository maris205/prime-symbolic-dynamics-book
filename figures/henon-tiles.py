"""图 11.25.1. Four AND pulses and the three-channel return at every cut."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from henon_drive import drive_values, word as drive_word

P = 3*5*7
INK, GREY, GRID = "#142F48", "#4E6379", "#D9E2EA"
BLUE, CORAL = "#254592", "#BC4422"


def schedule(offsets):
    """Natural-origin pulse sites and all cuts making the full word a palindrome."""
    word = [all((2*(t+s)+1) % p for s in offsets for p in (3, 5, 7)) for t in range(P)]
    assert tuple(map(int, word)) == drive_word('T' if 4 in offsets else 'S')
    cuts = [k for k in range(P) if (word[k:]+word[:k]) == (word[k:]+word[:k])[::-1]]
    return np.flatnonzero(word), cuts


def polar(t, radius=1.):
    # Common orientation: between sites 48 and 49 at the top, clockwise.
    angle = 2*np.pi*(np.asarray(t)-48.5)/P
    return radius*np.sin(angle), radius*np.cos(angle)


def wheel(ax, offsets, label, color, cut):
    hits, cuts = schedule(offsets)
    assert cuts == ([cut] if cut is not None else [])
    gaps = np.diff(np.r_[hits, hits[0]+P])
    assert sorted(gaps) == [15, 15, 30, 45]
    ax.set(aspect="equal", xlim=(-1.37, 1.37), ylim=(-1.37, 1.37))
    ax.axis("off")
    ax.plot(*polar(np.arange(P+1)), color=GRID, lw=1.15)
    ax.scatter(*polar(np.arange(P)), s=7, color="#ACBECF", edgecolors="none")
    if cut is not None:
        ax.plot([0, 0], [-1.12, 1.12], color=color, lw=1.2, ls=(0, (3, 3)))
        ax.scatter([0], [1.145], s=49, marker="v", color=color)
    for t, gap in zip(hits, gaps):
        ax.text(*polar(t+gap/2, .706), str(gap), ha="center", va="center",
                color=GREY, fontsize=10.9, bbox=dict(color="white", pad=.3))
        ax.text(*polar(t, 1.19), str(t), ha="center", va="center",
                color=color, fontsize=12, weight="bold")
    ax.scatter(*polar(hits), color=color, s=98, edgecolor="white", linewidth=1.1, zorder=4)
    ax.text(0, 0, label, ha="center", va="center", size=20, color=color,
            bbox=dict(color="white", pad=3))


def draw():
    fonts = {f.name for f in font_manager.fontManager.ttflist}
    font = next((f for f in ("Noto Sans CJK SC", "Source Han Sans SC",
                             "Microsoft YaHei", "PingFang SC", "SimHei") if f in fonts), None)
    if font is None:
        raise RuntimeError("需要中文字体")
    plt.rcParams.update({"font.family": [font, "DejaVu Sans"], "font.size": 11,
                         "text.color": INK, "axes.labelcolor": INK, "xtick.color": GREY,
                         "ytick.color": GREY, "axes.unicode_minus": False})
    dplus, dminus = [np.abs(np.asarray(drive_values(name), dtype=float)) for name in ("T", "S")]
    assert dplus.shape == dminus.shape == (P,)
    assert np.argmin(dplus) == 49 and dplus[49] < 1e-12
    assert np.argmin(dminus) == 61 and 8.26e-6 < dminus[61] < 8.28e-6
    # The palindromic product is symmetric by construction.
    dplus[49] = 0.

    fig = plt.figure(figsize=(15, 6.5), facecolor="white")
    fig.text(.5, .909, "同样四次脉冲，筛轮的次序怎样影响返回？", size=21, weight="bold", ha="center")
    fig.text(.244, .799, "105 步筛轮上的循环间距", size=15, weight="bold", ha="center")
    fig.text(.738, .799, "三通道返回的双向跃迁概率差绝对值", size=15, weight="bold", ha="center")
    for mid, offsets, label, color, cut, caption in (
        (.128, (0, 3, 4, 7), r"$J_+$", BLUE, 49, "唯一回文切口  $k=49$"),
        (.360, (0, 1, 3, 7), r"$J_-$", CORAL, None, "无回文切口"),
    ):
        wheel(fig.add_axes([mid-.115, .233, .23, .531]), offsets, label, color, cut)
        fig.text(mid, .191, caption, ha="center", weight="bold", size=12.7, color=color)
        fig.text(mid, .122, label[:-1] + r"=\{" + ", ".join(str(i) for i in offsets) + r"\}$",
                 ha="center", size=12.4, color=color)
    fig.text(.244, .043, "沿顺时针读，外圈为脉冲时刻，内圈为相邻脉冲的间距。", ha="center",
             color=GREY, size=10.5)
    ax = fig.add_axes([.548, .209, .398, .478])
    ax.set_axisbelow(True)
    for spine in ax.spines.values():
        spine.set_visible(False)
    k = np.arange(P)
    for data, color, marker, label, pos in (
        (dplus, BLUE, "o", r"$J_+$", 49), (dminus, CORAL, "^", r"$J_-$", 61)
    ):
        ax.scatter(k, data, color=color, marker=marker, s=22, alpha=.81, linewidths=0,
                   label=label, zorder=3)
        ax.scatter([pos], [data[pos]], color=color, marker=marker, s=81, linewidths=1.1,
                   edgecolor="white", zorder=4)
    ax.tick_params(length=0, pad=7, which="both")
    ax.grid(axis="y", color=GRID)
    ax.axhline(0, color="#9AAFC2", lw=.95)
    ax.set_yscale("symlog", linthresh=1e-5, linscale=.9)
    top = int(np.ceil(np.log10(max(dplus.max(), dminus.max()))))
    ax.set(xlim=(-2, 106), ylim=(-1.6e-6, 10.**top*1.28), xticks=[0, 15, 30, 45, 60, 75, 90, 104])
    ax.set_yticks([0]+[10.**i for i in range(-5, top+1)],
                  ["0"]+[rf"$10^{{{i}}}$" for i in range(-5, top+1)])
    ax.set_xlabel("切口  $k$（整轮从这一时刻开始）", labelpad=9)
    ax.set_ylabel(r"$|d_k|$", rotation=0, labelpad=17, va="center", fontsize=14)
    ax.legend(ncol=2, frameon=False, bbox_to_anchor=(.5, 1.19), loc="upper center",
              fontsize=12.2, columnspacing=2.4, markerscale=1.7, handletextpad=.15)
    for idx, val, target, color, txt in (
        (49, 0., (25, 3e-6), BLUE, r"$k=49\quad |d_k|=0$"),
        (61, dminus[61], (81, 2.5e-6), CORAL, r"$k=61\quad |d_k|\approx 8.27\times10^{-6}$"),
    ):
        ax.annotate(txt, (idx, val), target, color=color, ha="center", va="center", size=11.8,
                    arrowprops=dict(arrowstyle="-", color=color, lw=1.15, shrinkB=5),
                    bbox=dict(facecolor="white", edgecolor="none", pad=1.7))
    fig.text(.741, .043, r"$|d_k|=\left||U_{01}|^2-|U_{10}|^2\right|$，纵轴在 $10^{-5}$ 以下为线性，其余为对数。",
             ha="center", color=GREY, size=10.5)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    draw()
