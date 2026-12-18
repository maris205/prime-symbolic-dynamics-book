"""图 11.24.1. Sheared trajectories and the top-block frequency trade-off."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from henon_shear_certificate import ALPHA, C, P, mix


def draw():
    fonts = {f.name for f in font_manager.fontManager.ttflist}
    font = next((f for f in ("Noto Sans CJK SC", "Source Han Sans SC",
                             "Microsoft YaHei", "PingFang SC", "SimHei") if f in fonts), None)
    if font is None:
        raise RuntimeError("需要中文字体")
    ink, grey, grid = "#142F48", "#4E6379", "#D9E2EA"
    blue, coral, teal = "#254592", "#C54A25", "#007364"
    plt.rcParams.update({"font.family": [font, "DejaVu Sans"], "font.size": 11,
                         "text.color": ink, "axes.labelcolor": ink, "xtick.color": grey,
                         "ytick.color": grey, "axes.unicode_minus": False})
    fig = plt.figure(figsize=(14, 6.7), facecolor="white")
    fig.text(.5, .917, "四块剪切与非自治返回日程", size=21, weight="bold", ha="center")
    fig.text(.253, .812, "一个新方向怎样传给四个位置块", size=15, weight="bold", ha="center")
    fig.text(.732, .812, "两个方差首项的共同降幅在哪里最大", size=15, weight="bold", ha="center")
    fig.text(.253, .751, "分别画出奇数层和偶数层的一条轨迹", size=10.8, color=grey, ha="center")
    left = fig.add_axes([.09, .20, .336, .49])
    right = fig.add_axes([.557, .20, .381, .49])
    for ax in (left, right):
        ax.set_axisbelow(True)
        for spine in ax.spines.values():
            spine.set_visible(False)
        ax.tick_params(length=0, pad=7)
    left.set(xticks=range(4), yticks=range(10), xlim=(-.32, 3.32), ylim=(-.55, 9.55))
    left.set_xlabel("位置块号  $i$", labelpad=8)
    left.set_ylabel("父角格号  $a_i$（局部）", labelpad=9)
    left.grid(axis="both", color=grid)
    b = np.arange(4)
    for k, start, color in ((1, 0, blue), (-1, 9, coral)):
        y = start+k*b
        left.plot(b, y, color=color, lw=2.4)
        left.scatter(b, y, c=color, s=415, zorder=3, edgecolors="white", linewidths=1.3)
        for i, v in zip(b, y):
            left.text(i, v, "+" if i % 2 == 0 else "−", ha="center", va="center",
                      color="white", fontsize=14, weight="bold")
    left.text(.08, 3.22, "偶数层   $k_\\ell=+1$", color=blue, weight="bold",
              ha="left", va="center", bbox=dict(color="white", pad=3))
    left.text(2.92, 8.8, "奇数层   $k_\\ell=-1$", color=coral, weight="bold",
              ha="right", va="center", bbox=dict(color="white", pad=3))
    left.axhline(4.5, lw=1., color="#9CADBB", ls=(0,(4,4)))
    freq = float(ALPHA.mid())
    optimum = float(mix(ALPHA)[0].mid())*100
    x = np.r_[np.linspace(0., .36, 541), freq]
    x.sort()
    u, v = [100*(x*float(p.mid())+(1-x)*float(c.mid())) for p, c in zip(P, C)]
    right.set(xticks=np.arange(0, 37, 6), yticks=np.arange(-2, 11, 2),
              xlim=(-.4, 36.35), ylim=(-2.1, 10.55))
    right.grid(axis="y", color=grid)
    right.axhline(0, color="#90A4B7", lw=1)
    right.set_xlabel("采用同角格同向配对的顶层块比例（%）", labelpad=8)
    right.set_ylabel("相对独立交换的方差降幅（%）", labelpad=8)
    right.plot(x*100, u, color=blue, lw=2.4, label="单点计数")
    right.plot(x*100, v, color=coral, lw=2.4, label="长窗积分")
    right.fill_between(x*100, 0, np.maximum(0, np.minimum(u, v)), color="#D8F1E9")
    right.plot(x*100, np.minimum(u, v), lw=1.5, color=teal, ls=(0, (3, 4)), label="两项中较小者")
    right.legend(ncol=3, frameon=False, bbox_to_anchor=(.46, 1.18), loc="upper center",
                 fontsize=10.7, columnspacing=1.5, handlelength=2)
    right.vlines(freq*100, -2.1, optimum, color=teal, linestyle=":", linewidth=1.35)
    right.scatter(freq*100, optimum, s=90, color=teal, edgecolors="white", linewidths=1.3, zorder=5)
    right.annotate(f"最优比例  {freq*100:.3f}%\n共同降幅  {optimum:.4f}%",
                   (freq*100, optimum), (22.6, 7.3), color=teal, fontsize=12.4,
                   linespacing=1.55, ha="left", va="center", weight="bold",
                   arrowprops=dict(arrowstyle="-", color=teal, lw=1.25),
                   bbox=dict(facecolor="white", edgecolor="none", pad=3))
    fig.text(.253, .050, "符号表示相对首块的交换方向。下一层反转剪切斜率。", ha="center", color=grey, size=10.4)
    fig.text(.738, .050, "其余顶层块使用四块剪切。图中只展示比例 0% 至 36% 的区间。", ha="center", color=grey, size=10.4)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    draw()
