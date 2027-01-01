"""Figure 11.53.1: arithmetic support and a rounded two-sided receiver."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from offcenter_checks import hit, rough
from offcenter_table import sweep, K, C, ELL

INK, GRAY, GRID = "#132e42", "#486579", "#dae5ec"
RUST, TEAL, BLUE = "#b34617", "#006b57", "#265996"


def main():
    fonts = {f.name for f in font_manager.fontManager.ttflist}
    family = next((f for f in ("Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei",
                               "SimHei", "PingFang SC") if f in fonts), "DejaVu Sans")
    plt.rcParams.update({"font.family": [family, "DejaVu Sans"], "text.color": INK,
                         "font.size": 11, "axes.unicode_minus": False})
    fig = plt.figure(figsize=(16, 6.7), facecolor="white")

    def label(x, y, txt, size=11, color=INK, bold=False):
        fig.text(x, y, txt, size=size, color=color, ha="center", va="center",
                 weight="bold" if bold else "normal")

    label(.5, .933, "避开中心后，一个绕数还能接走哪些邻波？", 19, bold=True)
    label(.5, .854, r"短周期 $K=101$。左图检查第一阶的整数条件，右图对指定邻波逐列计算复振幅。", 12, GRAY)
    fig.add_artist(Line2D([.593, .593], [.063, .782], color=GRID, transform=fig.transFigure))
    label(.298, .741, "同一行的命中点按分母等距排列", 14, bold=True)
    label(.79, .741, r"第 3 条邻波的两侧合并残差", 14, bold=True)
    ax = fig.add_axes([.074, .227, .488, .44])
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, pad=8, colors=GRAY)
    den = [2, 3, 5, 7, 11, 13]
    offsets = np.arange(41)
    ax.axvspan(-.52, .52, color="#fce9df", zorder=-1)
    for i, c in enumerate(den):
        y = 6-i
        passed = [x for x in range(41) if hit(K, K+x, 1, K*103, c, K*103)]
        ax.scatter(offsets, np.zeros(41)+y, color=GRID, s=20)
        ax.scatter(passed, np.zeros(len(passed))+y, color=TEAL, s=44)
    kept = rough(K, 40, C)
    ax.axhline(.52, color=GRID)
    ax.scatter(offsets[1:], np.zeros(40), color=GRID, s=20)
    ax.scatter(kept, np.zeros(len(kept)), s=47, c=BLUE, marker="D")
    ax.scatter(ELL, 1, s=118, color="none", edgecolors=RUST, linewidth=2)
    ax.set(xlim=(-.8, 40.8), ylim=(-.55, 6.6), xticks=[0, 3, 8, 12, 16, 20, 24, 28, 32, 36, 40],
           yticks=[6, 5, 4, 3, 2, 1, 0], yticklabels=[rf"$C={c}$" for c in den]+["保留"])
    label(.313, .144, r"相对于中心的偏移 $\ell$，浅橙列为中心，橙圈为右图的接收点", color=GRAY)
    label(.302, .062, "筛去分子中小于 13 的素因子后，40 条邻波中有 8 条保留。", 11, BLUE, True)
    ds, low, high = sweep()
    ax = fig.add_axes([.659, .224, .295, .393])
    ax.spines[:].set_visible(False)
    ax.tick_params(which="both", length=0, pad=6, colors=GRAY)
    ax.set_axisbelow(True)
    ax.set_yscale("log")
    ax.set_xscale("log")
    ax.set_xticks(ds, [str(d) for d in ds])
    ax.set_xticks([], minor=True)
    ax.set_yticks([1e-2, 1e-3, 1e-4, 1e-5])
    ax.grid(axis="y", color=GRID)
    ax.set_ylim(.7e-5, 1.5e-2)
    for values, marker, color, msg in [(low, "o", TEAL, "第 1–4 阶"),
                                       (high, "s", RUST, "第 5–10 阶")]:
        ax.plot(ds, values, marker=marker, color=color, linewidth=2, markersize=7,
                markeredgecolor="white", label=msg)
    ax.legend(loc="lower center", bbox_to_anchor=(.5, 1.008), ncols=2, frameon=False, fontsize=11)
    label(.796, .144, r"新增因子 $d$，纵轴为组内最大绝对残差", color=GRAY)
    label(.797, .062, r"$d=5003$ 时，前四阶最大残差约为 $1.48\times 10^{-5}$。", 11, TEAL, True)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=114)
    plt.close(fig)


if __name__ == "__main__":
    main()
