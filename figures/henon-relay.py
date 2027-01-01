"""Figure 11.52.1. A finite six-node relay, averaged over the phase law."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.colors import LinearSegmentedColormap
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from relay_chain import sweep

INK, GRAY, GRID = "#102e43", "#476074", "#d9e4ea"
RUST, TEAL = "#b84312", "#00705b"


def label(fig, x, y, msg, size=11, color=INK, bold=False):
    fig.text(x, y, msg, ha="center", va="center", size=size, color=color,
             weight="bold" if bold else "normal")


def panel(fig, x, title, note, xlabel, detail):
    label(fig, x, .768, title, 14, bold=True)
    label(fig, x, .712, note, color=GRAY)
    label(fig, x, .127, xlabel, color=GRAY)
    label(fig, x, .055, detail, 11, bold=True)
    ax = fig.add_axes([x-.111, .209, .237, .423])
    ax.spines[:].set_visible(False)
    ax.tick_params(which="both", length=0, pad=7, colors=GRAY, labelsize=10)
    ax.grid(axis="y", color=GRID)
    ax.set_axisbelow(True)
    return ax


def main():
    fonts = {f.name for f in font_manager.fontManager.ttflist}
    family = next((f for f in ("Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei",
                               "SimHei", "PingFang SC") if f in fonts), "DejaVu Sans")
    plt.rcParams.update({"font.family": [family, "DejaVu Sans"], "text.color": INK,
                         "font.size": 11, "axes.unicode_minus": False})
    fig = plt.figure(figsize=(17.8, 7), facecolor="white")
    label(fig, .5, .94, "六个节点依次接力，哪些波留到了最后？", 19, bold=True)
    label(fig, .5, .871, r"短周期从 $10\,007$ 开始，逐次加入素因子 103、101、97、89、83。"
          "各图使用有限列的期望振幅，以单链理想中心振幅为单位。", color=GRAY)
    for x in (.333, .667):
        fig.add_artist(Line2D([x, x], [.037, .817], transform=fig.transFigure, color=GRID))
    matrix, trace, center = sweep()
    ax = panel(fig, .165, "每一行追踪一条邻阶波", r"偏移 $\ell=1$，格内为复振幅的实部",
               "接收节点编号", "绿色为新发出的波，橙色为下一节点的反相响应。")
    ax.grid(False)
    ax.imshow(matrix.real, vmin=-1, vmax=1, aspect="auto",
              cmap=LinearSegmentedColormap.from_list("relay", [RUST, "#f1f5f7", TEAL]))
    ax.set_xticks(range(6), np.arange(1, 7))
    ax.set_yticks(range(6), [f"波 {j}" for j in range(1, 7)])
    for j in np.arange(.5, 5, 1):
        ax.axhline(j, color="white", lw=2)
        ax.axvline(j, color="white", lw=2)
    for (r, c), val in np.ndenumerate(matrix.real):
        if abs(val) > .01:
            ax.text(c, r, f"{val:.2f}", ha="center", va="center", color="white", fontsize=10)
    ax = panel(fig, .499, "中心的前四个倍角", "目标与接力链的响应方向相反",
               "倍角编号", "前四阶合并残差均小于 0.00060。")
    x = np.arange(1, 5)
    target = (-1.)**x
    ax.set(xlim=(.45, 4.55), ylim=(-1.36, 1.36), xticks=x, yticks=[-1, 0, 1])
    ax.bar(x-.145, target, width=.275, color=GRAY, label="原目标")
    ax.bar(x+.145, center[:4].real, width=.275, color=TEAL, label="接力链")
    ax.scatter(x, (target+center[:4]).real, color=RUST, s=44, edgecolor="white",
               label="合并", zorder=3)
    ax.legend(loc="lower center", bbox_to_anchor=(.5, .945), ncols=3, fontsize=10,
              columnspacing=1.3, handlelength=1.1, frameon=False)
    ax = panel(fig, .832, "接力后的邻阶残差", "纵轴为合并后复振幅的模，对数刻度",
               r"相对于各自短周期的偏移 $\ell$", "旧波明显减弱，末节点仍留下一整段邻阶波。")
    x = np.arange(1, 13)
    ax.set(yscale="log", ylim=(1.e-5, 2.5), yticks=10.**np.arange(-5, 1),
           xticks=[1, 3, 6, 9, 12], xlim=(.5, 12.5))
    for arr, color in ((abs(trace[-1]), RUST), (abs(trace[:-1]).max(axis=0), TEAL)):
        ax.plot(x, arr, "o-", lw=2, ms=6, color=color, markeredgecolor="white",
                markeredgewidth=.7)
    ax.text(.95, .115, "第 6 组", color=RUST, weight="bold")
    ax.text(.95, .00165, "前 5 组的最大值", color=TEAL, weight="bold")
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=110)
    plt.close(fig)


if __name__ == "__main__":
    main()
