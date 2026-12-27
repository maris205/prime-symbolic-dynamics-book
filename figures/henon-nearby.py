"""Figure 11.38.1. Critical layers and a common phase with two tapered ends."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from henon_nearby_window import windows
from henon_nearby_limit import contributions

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
    label(fig, .5, .922, "近邻速度组共用一圈角度，哪些位置还需要逐位分散？", 21, bold=True)
    for x in (.336, .665):
        fig.add_artist(Line2D([x, x], [.068, .843], transform=fig.transFigure, color=GRID))

    ax = panel(fig, .169, "全包逐位分散的方差来自哪一层",
               r"各层贡献除以 $\sqrt{R}$，取 $\nu=1$ 的极限积分",
               r"相对层号   $j=\log_2(D/T)$", "两层合计约占单块极限的 59%。")
    j, amount = contributions()
    sel = (j >= -3) & (j <= 7)
    ax.bar(j[sel], amount[sel], width=.76,
           color=[GREEN if i in [0, 1] else BLUE for i in j[sel]])
    ax.set(xticks=j[sel], yticks=[0, .02, .04, .06, .08], ylim=(0, .092))

    rows = windows(powers=[20])
    cases = [rows[20, key] for key in ["entry", "late", "early"]]
    ticks = [r"$B$", r"$4B$", r"$X^2$"]
    loc = np.arange(3)
    ax = panel(fig, .5, "同一速度块的三种选角",
               r"单块窗方差除以 $\sqrt{R}$，误差线为一个标准误",
               r"高度窗的左端   $R$", "端部平滑压低前两窗，在第三窗高于同角。")
    for a, k, name, color in [(-.24, "raw", "同角", ORANGE), (0, "full", "全包分散", BLUE),
                              (.24, "joint", "端部平滑", GREEN)]:
        val = [c[k]/np.sqrt(c["R"]) for c in cases]
        se = [c["se"][k]/np.sqrt(c["R"]) for c in cases]
        ax.bar(loc+a, val, width=.217, label=name, color=color, yerr=se,
               error_kw=dict(elinewidth=1.2, capsize=2, ecolor=INK))
    ax.set(xticks=loc, xticklabels=ticks, yticks=[0, .1, .2, .3, .4, .5], ylim=(0, .592))
    ax.legend(loc="upper center", ncol=3, fontsize=10, columnspacing=1.3,
              frameon=False, handlelength=1.1)

    ax = panel(fig, .831, "端部平滑还剩下哪些波动",
               "端部逐位余项占单块方差的百分比", r"高度窗的左端   $R$",
               r"到 $X^2$ 窗，共同角的贡献已接近一半。")
    parts = [100*c["residual"]/c["joint"] for c in cases]
    ax.bar(loc, parts, width=.52, color=GREEN)
    for i, val in enumerate(parts):
        ax.text(i, val+2.5, f"{val:.1f}%", color=INK, ha="center", weight="bold")
    ax.set(xticks=loc, xticklabels=ticks, ylim=(0, 113), yticks=[0, 25, 50, 75, 100])
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=124)
    plt.close(fig)


if __name__ == "__main__":
    main()
