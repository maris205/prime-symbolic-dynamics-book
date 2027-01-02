"""Three rounds of cancellation, visible sidebands, and bandwidth cost."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from integer_growth import M, ORDERS, compute, cost

INK, GRAY, GRID = "#123046", "#456177", "#dae5eb"
RUST, TEAL = "#b34418", "#006953"


def main():
    data = compute()
    faces = {f.name for f in font_manager.fontManager.ttflist}
    face = next((s for s in ["Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei",
                             "SimHei", "PingFang SC"] if s in faces), "DejaVu Sans")
    plt.rcParams.update({"font.family": [face, "DejaVu Sans"], "text.color": INK,
                         "font.size": 11, "axes.unicode_minus": False})
    fig = plt.figure(figsize=(17.6, 6.8), facecolor="white")

    def label(x, y, msg, size=11, color=INK, bold=False):
        fig.text(x, y, msg, ha="center", va="center", size=size,
                 color=color, weight="bold" if bold else "normal")

    def box(left, bottom, width, height):
        ax = fig.add_axes([left, bottom, width, height])
        ax.spines[:].set_visible(False)
        ax.tick_params(which="both", length=0, pad=6, colors=GRAY, labelsize=10)
        ax.set_axisbelow(True)
        return ax

    label(.5, .934, "前七个倍角抵消后，中心附近还剩下什么？", 19, bold=True)
    label(.5, .862, r"有限概率表取 56 个不同的整数端，每端活动比例为 1/2。图中读数取正角侧，省去余弦因子和高度积分。", 12, GRAY)
    for x in (.334, .674):
        fig.add_artist(Line2D([x, x], [.046, .783], color=GRID, transform=fig.transFigure))
    for x, title in [(.169, "三轮校正各覆盖一段倍角"),
                     (.503, "第一包的 128 条旁瓣"),
                     (.839, "增大包络带宽的代价")]:
        label(x, .731, title, 14, bold=True)

    label(.169, .646, "深色格的振幅模为 1，浅色格接近 0。", 11, TEAL)
    ax = box(.056, .246, .257, .335)
    for row, z in enumerate(data["stages"][:, 1]):
        for n, amp in zip(ORDERS, abs(z)):
            active = amp > .5
            ax.add_patch(plt.Rectangle((n-.462, row-.421), .924, .842, lw=0,
                                       color=TEAL if active else "#e5f2ef"))
            ax.text(n, row, str(round(amp)), ha="center", va="center", fontsize=11,
                    color="white" if active else TEAL)
    ax.set(xlim=(.5, 9.5), ylim=(3.5, -.5), xticks=ORDERS, yticks=range(4),
           yticklabels=["初始", "第 1 轮", "第 2 轮", "第 3 轮"])
    label(.169, .141, r"横轴为倍角 $n$，后两阶留作对照。", 10.6, GRAY)
    label(.169, .064, r"前七个中心的双侧残差均小于 $4\times10^{-13}$。", 10.8, TEAL, True)

    label(.503, .646, r"取 $m=5$，空心点标出合并后的中心。", 11, RUST)
    ax = box(.378, .246, .274, .335)
    delta = 1000*data["offset"]
    power = 1000*abs(data["amp"])**2
    ax.vlines(delta, 0, power, lw=.9, color=RUST, alpha=.56)
    ax.scatter(delta, power, color=RUST, s=12, zorder=3)
    ax.scatter(0, 0, marker="o", s=60, edgecolor=TEAL, facecolor="white", lw=2, zorder=4)
    ax.grid(axis="y", color=GRID)
    ax.set(xlim=(-32, 32), xticks=range(-30, 31, 10), ylim=(-.75, 15.5), yticks=range(0, 16, 3))
    label(.503, .141, r"横轴为 $10^3(y-1)$，纵轴为 $10^3 |Z|^2$。", 10.6, GRAY)
    label(.503, .064, "8 个整数端在中心相遇，非零偏移彼此分开。", 10.8, RUST, True)

    label(.839, .646, r"第一包的加权旁瓣能量随 $m$ 近似线性增加。", 11, TEAL)
    ax = box(.716, .246, .251, .335)
    widths = np.arange(1, 25)
    exact, approx = np.array([cost(int(m)) for m in widths]).T
    ax.plot(widths, approx, color=TEAL, lw=2.2)
    ax.scatter(widths, exact, s=24, color=RUST, linewidth=.6, edgecolor="white", zorder=3)
    ax.annotate(f"  {exact[M-1]:.4f}", (M, exact[M-1]), xytext=(8.1, .22), color=RUST,
                arrowprops={"arrowstyle": "-", "color": RUST})
    ax.text(2, 2.85, "●  有限表", color=RUST, ha="left", fontsize=11)
    ax.text(2, 2.37, "━  理想包络", color=TEAL, ha="left", fontsize=11)
    ax.grid(axis="y", color=GRID)
    ax.set(xlim=(.5, 24.5), xticks=[1, 5, 10, 15, 20, 24], ylim=(-.1, 3.3), yticks=range(4))
    label(.839, .141, r"横轴为 $m$，理想包络给出 $(\int J_m^2-1)/8$。", 10.6, GRAY)
    label(.839, .064, "两条读数只计第一包，并未计入完整方差。", 10.8, TEAL, True)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=110)
    plt.close(fig)


if __name__ == "__main__":
    main()
