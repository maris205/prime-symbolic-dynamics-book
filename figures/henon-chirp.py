"""Figure 11.41.1. Height transport, folding and adjacent-scale locking."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from henon_chirp_mass import profiles, _heights
from henon_chirp_lock import windows

INK, GRAY, GRID = "#133149", "#465e73", "#dbe5ec"
GREEN, BLUE, ORANGE = "#08775e", "#2a64a0", "#bb4b24"


def label(fig, x, y, s, size=11, color=INK, bold=False):
    fig.text(x, y, s, va="center", ha="center", color=color,
             size=size, weight="bold" if bold else "normal")


def panel(fig, x, title, unit, xlabel, conclusion):
    label(fig, x, .802, title, 14, bold=True)
    label(fig, x, .738, unit, 11.5, GRAY)
    label(fig, x, .145, xlabel, 11.5, GRAY)
    label(fig, x, .071, conclusion, 11.5, bold=True)
    ax = fig.add_axes([x-.113, .247, .246, .413])
    ax.spines[["left", "top", "right"]].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(length=0, pad=7, colors=GRAY, labelsize=10.5)
    ax.grid(axis="y", color=GRID)
    ax.set_axisbelow(True)
    return ax


def main():
    family = next(f for f in ("Noto Sans CJK SC", "Source Han Sans SC",
                             "Microsoft YaHei", "SimHei", "PingFang SC")
                  if f in {item.name for item in font_manager.fontManager.ttflist})
    plt.rcParams.update({"font.family": [family, "DejaVu Sans"], "font.size": 11,
                         "text.color": INK, "axes.unicode_minus": False})
    fig = plt.figure(figsize=(19, 6.6), facecolor="white")
    label(fig, .5, .922, "改变剪切频率后，波动移到了哪里？", 21, bold=True)
    for x in (.336, .665):
        fig.add_artist(Line2D([x, x], [.068, .843], transform=fig.transFigure, color=GRID))

    colors = [BLUE, GREEN, ORANGE]
    names = ["等频", "升频", "折返"]
    ax = panel(fig, .169, "一处位置对应哪个高度",
               r"第一空间频率的驻相高度  $t=u^2\Phi'(u)$",
               r"块内位置  $u=n/X$", "折返曲线上，同一高度可以对应多处位置。")
    u = np.linspace(1., 2., 1001)
    for v, color, name in zip(_heights(u), colors, names):
        ax.plot(u, v, lw=2.2, color=color, label=name)
    ax.set(xlim=(1, 2), ylim=(.82, 5.02), xticks=np.linspace(1, 2, 5),
           yticks=[1, 2, 3, 4, 5])
    ax.legend(loc="upper left", frameon=False, fontsize=10.5, handlelength=1.5)
    ax.axhline(2, color=GRAY, lw=1, ls=":")

    ax = panel(fig, .5, "把高度范围逐渐放宽",
               r"单个复波从 $0.8$ 起的累计能量，$X=65\,536$",
               r"归一高度上限  $t$", "短窗内相差约两成，长窗总量都接近 1.67。")
    data = profiles()
    t = data["t"]
    ax.axvspan(1, 2, color=GRID, alpha=.45)
    ax.text(1.5, 1.06, "短窗", fontsize=10.5, color=GRAY, ha="center")
    for key, color in zip(["linear", "chirp", "fold"], colors):
        y = data[key]
        cumul = np.r_[0, np.cumsum((y[1:]+y[:-1])*.5*np.diff(t))]
        ax.plot(t, cumul, lw=2.4, color=color)
        ax.scatter([2], [np.interp(2, t, cumul)], s=32, color=color,
                   edgecolor="white", linewidth=.6, zorder=4)
    ax.set(xticks=[1, 2, 3, 4, 5], yticks=[0, .4, .8, 1.2, 1.6],
           ylim=(0, 1.85), xlim=(.8, 5))

    rows = list(windows().values())
    loc = np.arange(len(rows))
    ax = panel(fig, .831, "前块一阶与后块二阶的配对",
               r"合计方差与独立方差之比（%，对数刻度）",
               r"前块组数  $X$", "最大窗里，同步配对只剩约 0.039%。")
    ax.set_yscale("log")
    for key, color, name in [("control", GRAY, "两块同速"),
                            ("ratio", GREEN, r"前块提速 $\sqrt{2}$ 倍")]:
        ax.plot(loc, [100*r[key] for r in rows], color=color, marker="o",
                lw=2.4, ms=5, label=name)
    ax.set(ylim=(.021, 280), xlim=(-.18, 5.18), xticks=loc,
           xticklabels=[r"$2^{%d}$" % r for r in (4, 7, 10, 13, 16, 19)],
           yticks=[.03, .1, 1, 10, 100], yticklabels=["0.03", "0.1", "1", "10", "100"])
    ax.minorticks_off()
    ax.legend(loc="lower left", frameon=False, fontsize=10.5, handlelength=1.5)
    ax.text(5.05, .115, "0.039", ha="right", color=GREEN, fontsize=10.5, weight="bold")
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=124)
    plt.close(fig)


if __name__ == "__main__":
    main()
