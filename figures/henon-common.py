"""Figure 11.32.1. Finite correlation test and the asymptotic amplitude bound."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from henon_common_holes import experiment, energy_changes, UNIT
from henon_common_bounds import budget
from henon_common_window import windows, certified_ratios

INK, GRAY, GRID = "#133048", "#496175", "#d7e3eb"
BLUE, ORANGE, GREEN = "#256290", "#bd5327", "#087461"


def label(fig, x, y, s, size, color=INK, bold=False):
    fig.text(x, y, s, fontsize=size, color=color, ha="center", va="center",
             weight="bold" if bold else "normal")


def panel(fig, bounds, lo, hi, top):
    ax = fig.add_axes(bounds)
    ax.set(xlim=(lo, hi), ylim=(-.55, top))
    ax.axis("off")
    return ax


def local(fig):
    label(fig, .168, .799, "局部跳变    |    首组方差变化率", 15, bold=True)
    label(fig, .168, .734, "仅第 76 行的门槛随孔位变化", 11, GRAY)
    ax = panel(fig, [.017, .192, .302, .414], -.0098, .0101, 4.22)
    ax.axvline(0, color=GRAY, lw=1)
    for row, (x, b, d) in enumerate(experiment()):
        y = 3-2*row
        ax.text(-.0095, y+.74, f"高度 {x/UNIT:.9f}", color=INK, weight="bold", fontsize=11)
        for k, num in enumerate(energy_changes(b, d)):
            value = 100*num/float(b@b)
            base = y-.46*k
            color = (ORANGE, BLUE)[k]
            ax.barh(base, value, height=.35, color=color)
            ax.text(value/2, base, f"{value:+.5f}%", weight="bold", ha="center",
                    va="center", color="white", fontsize=10.5)
    ax.text(-.0004, -.35, "减小", ha="right", va="center", color=GRAY)
    ax.text(.0004, -.35, "增大", ha="left", va="center", color=GRAY)
    marks = [Patch(color=ORANGE, label="原计数"), Patch(color=BLUE, label="扣除每张筛图的四字均值后")]
    ax.legend(handles=marks, frameon=False, loc="upper center",
              bbox_to_anchor=(.5,1.226), ncol=2, fontsize=10.5)
    label(fig, .168, .094, "两段区间各宽 0.000000010，局部变化有两种符号。", 11, INK, True)


def integrated(fig):
    label(fig, .494, .799, "三个倍增窗    |    方差积分变化率", 15, bold=True)
    label(fig, .494, .734, "颜色沿用左图，数值以 $10^{-10}$ 为单位", 11, GRAY)
    ax = panel(fig, [.348, .19, .294, .476], -6.1, 8.4, 6.07)
    ax.axvline(0, color=GRAY, lw=1)
    for row, (t, data) in enumerate(windows()):
        y = 5.35-2.14*row
        ax.text(-6, y-.27, f"[{t}, {2*t}]", va="center", weight="bold", color=INK)
        for k, value in enumerate(certified_ratios(t, data)):
            base = y-.58*k
            color = (ORANGE, BLUE)[k]
            ax.barh(base, value, height=.46, color=color)
            direction = 1 if value > 0 else -1
            ax.text(value+direction*.16, base, f"{value:+.3f}", weight="bold",
                    va="center", ha="left" if value > 0 else "right", color=color, fontsize=10.5)
    label(fig, .494, .094, "中间窗出现净抵消，逐图扣均值后符号翻转。", 11, INK, True)


def asymptotic(fig):
    label(fig, .828, .799, "渐近下界    |    第一谐波", 15, bold=True)
    label(fig, .828, .734, "令目标振幅为 1，按各项都朝抵消方向估计", 11, GRAY)
    ax = panel(fig, [.680, .19, .307, .476], -.62, 1.27, 5.56)
    costs, _ = budget()
    levels = [1.]
    for part in costs:
        levels.append(levels[-1]-float(part))
    labels = ["目标振幅", "其余 1 至 31 阶", "32 至 2048 阶", "更高阶", "同源速度变化", "振幅下界"]
    for row, s in enumerate(labels):
        y = 5-row
        ax.text(-.048, y, s, ha="right", va="center", color=INK, fontsize=11)
        if row in (0, 5):
            right = levels[0 if row == 0 else -1]
            color = INK if row == 0 else GREEN
            ax.barh(y, right, height=.56, color=color)
            ax.text(right+.035, y, "1" if row == 0 else "> 0.294",
                    weight="bold", va="center", color=color, fontsize=12)
        else:
            color = BLUE if row < 4 else ORANGE
            ax.plot([levels[row-1]]*2, [y+.28,y+.72], color=GRAY, lw=1, ls=":")
            ax.barh(y, levels[row-1]-levels[row], left=levels[row], height=.56, color=color)
            ax.text(levels[row]-.032, y, f"-{float(costs[row-1]):.4f}",
                    ha="right", va="center", color=color, fontsize=11)
    ax.plot([levels[-1]]*2, [.28,.72], color=GRAY, lw=1, ls=":")
    ax.axvline(0, color=GRID, lw=1)
    label(fig, .828, .094, "各项为振幅损失的上界，不能直接当作方差变化率。", 11, INK, True)


if __name__ == "__main__":
    names = {f.name for f in font_manager.fontManager.ttflist}
    family = next(f for f in ("Noto Sans CJK SC", "Source Han Sans SC",
                              "Microsoft YaHei", "SimHei", "PingFang SC") if f in names)
    plt.rcParams.update({"font.family":[family, "DejaVu Sans"], "font.size":11,
                         "text.color":INK, "axes.unicode_minus":False})
    fig = plt.figure(figsize=(20.4, 6.6), facecolor="white")
    label(fig, .5, .923, "同一次筛除改变速度和角度，能抵消多少波动？", 21, bold=True)
    for x in (.331, .657):
        fig.add_artist(Line2D([x,x], [.08,.835], transform=fig.transFigure, color=GRID))
    local(fig)
    integrated(fig)
    asymptotic(fig)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=128)
    plt.close(fig)
