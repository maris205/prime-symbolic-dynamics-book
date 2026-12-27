"""Figure 11.37.1. A four-packet window, a long chain, and a late pair."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import NullLocator

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from henon_chain_windows import windows, limit, late_bound
from henon_chain_limit import bracket, finite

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
    label(fig, .5, .922, "一条共振链能省多少方差？换到计数入口附近再看一次", 21, bold=True)
    for x in (.336, .665):
        fig.add_artist(Line2D([x, x], [.068, .843], transform=fig.transFigure, color=GRID))

    ax = panel(fig, .169, "取链首四包，保留实际速度",
               "相对包间独立的方差降幅（%）", "首块组数指数   $r$",
               "同样的平移，有些窗里反而增大了方差。")
    data = windows()
    ps = [r for r in data if data[r]["active"] == 4]
    gain = [100*(1-data[r]["joint"]/data[r]["ind"]) for r in ps]
    ax.axhline(0, lw=1.2, color=GRAY)
    ax.plot(ps, gain, lw=2.2, color=BLUE)
    ax.scatter(ps, gain, c=[GREEN if y >= 0 else ORANGE for y in gain], zorder=3, s=29)
    base, joint, _ = limit()
    g = float(100*(1-joint/base))
    ax.axhline(g, lw=1.5, ls="--", color=GREEN)
    ax.text(44, g+.23, f"四包极限  {g:.3f}%", color=GREEN)
    ax.set(xticks=[36, 144, 240, 360, 480, 600], yticks=[0, 2, 4, 6],
           xlim=(18, 616), ylim=(-1.15, 7.3))

    ax = panel(fig, .5, "把所有距离的响应加回来",
               "线性门槛下每包的平均方差降幅（%）", "包数（首相位为零）",
               "包长偶尔翻倍，长链极限由翻倍频率决定。")
    ns = [2**s for s in range(2, 11)]
    ys = [float(100*(1-6*finite(n))) for n in ns]
    gain_limit = float(100*(1-6*bracket()[0]))
    ax.plot(range(len(ns)), ys, lw=2.2, color=GREEN, marker="o", ms=5.2)
    ax.axhline(gain_limit, lw=1.5, ls="--", color=GREEN)
    ax.text(.1, gain_limit+.035, f"长链极限  {gain_limit:.4f}%", color=GREEN)
    ax.set(xticks=range(0, 9, 2), xticklabels=ns[::2], yticks=[6, 6.3, 6.6, 6.9],
           xlim=(-.3, 8.3), ylim=(5.94, 7.17))

    ax = panel(fig, .831, "固定前两包，改变高度窗",
               "两包协方差的绝对值（对数刻度）", "首块组数指数   $r$",
               "在第二包的入口附近，协方差上界趋于零。")
    rs = list(range(12, 109, 12))
    ax.set_yscale("log")
    ax.axhline(1/132, lw=1.6, ls="--", color=GREEN)
    ax.text(14, .012, r"对齐窗极限  $1/132$", color=GREEN)
    ax.plot(rs, [float(late_bound(r)) for r in rs], color=ORANGE, lw=2.2,
            marker="o", ms=5.2)
    ax.text(53, .00012, "入口附近的上界", color=ORANGE)
    ax.set(xticks=rs[::2], xlim=(8, 112), ylim=(2.e-8, .055),
           yticks=[1e-2, 1e-4, 1e-6, 1e-8])
    ax.yaxis.set_minor_locator(NullLocator())
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=124)
    plt.close(fig)


if __name__ == "__main__":
    main()
