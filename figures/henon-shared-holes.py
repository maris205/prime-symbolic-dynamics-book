"""Figure 11.15.1. Shared CRT prefixes. Python 3.10+, NumPy and Matplotlib."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import numpy as np
from matplotlib import font_manager, pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from henon_shared_holes import DEPTHS, HEIGHTS, scan


def draw():
    fonts = {f.name for f in font_manager.fontManager.ttflist}
    zh = next((f for f in ("Noto Sans CJK SC", "Source Han Sans SC",
                           "Microsoft YaHei", "SimHei") if f in fonts), None)
    if zh:
        plt.rcParams["font.family"] = [zh, "DejaVu Sans"]

    def label(cn, en):
        return cn if zh else en

    ink, grey = "#122E43", "#516477"
    teal, red, grid = "#086B67", "#AD4217", "#DFE8ED"
    plt.rcParams.update({"font.size": 11, "text.color": ink, "axes.labelcolor": ink,
                         "xtick.color": grey, "ytick.color": grey, "axes.titlecolor": ink})
    data = [scan(t) for t in HEIGHTS]
    pct = np.array([[100*r.cross/r.independent for r in row] for row in data])
    fig, (a, b) = plt.subplots(1, 2, figsize=(13, 6.35),
                               gridspec_kw={"width_ratios": [1.22, 1]})
    fig.subplots_adjust(left=.113, right=.957, bottom=.215, top=.715, wspace=.27)
    fig.text(.5, .912, label("共享筛孔对计数方差的影响", "Variance of counts under shared sieve holes"),
             ha="center", fontsize=20, weight="bold")
    fig.text(.5, .845, label("自由谱，前缀整轮枚举", "Free spectrum, complete CRT prefixes")
             + r"     $\varepsilon=c=1$" + label("　　　三点乘积截至 997", "       Triple cutoff 997"),
             ha="center", color=grey, fontsize=12)

    a.set_title(label("前缀协方差占独立方差的百分比", "Prefix covariance relative to independent variance"),
                loc="left", fontsize=13, pad=15)
    cmap = LinearSegmentedColormap.from_list("sign", [teal, "#F9F8F5", red])
    a.imshow(pct, norm=TwoSlopeNorm(vmin=-45, vcenter=0, vmax=45), cmap=cmap, aspect="auto")
    for (i, j), value in np.ndenumerate(pct):
        a.text(j, i, f"{value:+.1f}%", color="white" if abs(value) >= 26 else ink,
               ha="center", va="center", fontsize=11.5)
    a.set(xticks=np.arange(len(DEPTHS)), xticklabels=DEPTHS, yticks=np.arange(len(HEIGHTS)),
          yticklabels=[f"{t:,}" for t in HEIGHTS])
    a.set_xlabel(label("共享到的素数", "Last shared prime")+r"  $z$", labelpad=7)
    a.set_ylabel(label("频率上限", "Threshold")+r"  $T$", labelpad=7)
    a.tick_params(length=0, pad=7)
    a.spines[:].set_visible(False)

    b.set_title(label("前缀方差与各行贡献之和", "Variance of the prefix vs sum by row"),
                loc="left", fontsize=13, pad=15)
    x = np.arange(len(DEPTHS))
    b.set(xticks=x, xticklabels=DEPTHS, xlim=(-.22, 4.22), ylim=(0, 345))
    b.grid(axis="y", lw=.9, color=grid)
    b.set_axisbelow(True)
    b.spines[["top", "right"]].set_visible(False)
    b.spines[["bottom", "left"]].set_color("#A6BACA")
    b.axhline(data[-1][0].independent, color=grey, lw=1.4, ls="--")
    b.text(.06, 293, r"$V_{\rm ind}=318.44$", color=grey)
    b.text(4.10, 293, r"$T=10\,240\,000$", color=ink, ha="right")
    b.plot(x, [r.D for r in data[-1]], "o-", color="#3458A5", lw=2, ms=7)
    b.plot(x, [r.P for r in data[-1]], "s-", color=teal, lw=2, ms=7)
    b.text(4.04, 253, r"$D_{13}=236.67$", color="#3458A5", ha="right")
    b.text(4.04, 119, r"$P_{13}=156.83$", color=teal, ha="right")
    b.set_xlabel(label("共享到的素数", "Last shared prime")+r"  $z$", labelpad=7)
    fig.text(.5, .052, label("左图为", "Left panel shows")+r"  $(P_z-D_z)/V_{\rm ind}$"
             + label("。橙色表示增大，绿色表示减小。后续层仍共享时，总方差至少为",
                     ". Orange adds, green subtracts. With all layers shared, variance is at least")
             + r"  $P_z$"+label("。", "."), ha="center", color=grey)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=145)
    plt.close(fig)


if __name__ == "__main__":
    draw()
