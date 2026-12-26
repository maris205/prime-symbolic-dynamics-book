"""Figure 11.26.1. Exact cancellation and the gain from two return schedules."""
from itertools import product
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from henon_cross_certificate import P, S, OPT

INK, GREY, GRID = "#142F48", "#4E6379", "#D9E2EA"
BLUE, CORAL, TEAL = "#254592", "#BE4827", "#006E61"


def toy():
    """Rank, 4 times the coarse increment, 4 times the fine increment."""
    cutoff = np.array([2, 1, 1, 0])
    table = np.arange(4) < cutoff[:, None]
    rows = np.arange(4)
    rank, changes = [], []
    for x, y in product((0, 1), repeat=2):
        # A zero bit denotes a positive sign. The fine sign is xy.
        child = (rows % 2) ^ np.array([x, x, y, y])
        final = 2*child + ((rows//2) ^ x ^ y)
        assert np.array_equal(np.sort(final), rows)
        initial4 = table.sum()
        middle4 = 2*(table[rows, 2*child].sum() + table[rows, 2*child+1].sum())
        final4 = 4*table[rows, final].sum()
        rank.append(final)
        changes.append((middle4-initial4, final4-middle4))
    rank = np.array(rank)
    assert np.all(np.sort(rank, axis=0) == rows[:, None])
    assert changes == [(2, -2), (0, 0), (0, 0), (-2, 2)]
    return table, rank, np.array(changes)


def left_panel(fig):
    table, rank, changes = toy()
    centers = .098 + np.arange(4)*.103
    fig.text(.2525, .747, r"行阈值为 $2,1,1,0$，细层两方向均取 $xy$",
             ha="center", color=GREY, size=11.5)
    for i, (center, label) in enumerate(zip(centers, ["++", "+−", "−+", "−−"])):
        ax = fig.add_axes([center-.040, .503, .080, .177])
        ax.set(aspect="equal", xlim=(-.5, 3.5), ylim=(3.5, -.5))
        ax.axis("off")
        for r, j in product(range(4), repeat=2):
            ax.add_patch(Rectangle((j-.5, r-.5), 1, 1,
                                   fc="#C3E7DC" if table[r, j] else "#F1F5FA",
                                   ec="white", lw=1.3))
        for r, j in enumerate(rank[i]):
            ax.scatter(j, r, s=79 if table[r, j] else 51,
                       c=TEAL if table[r, j] else "#657E98", linewidth=0)
        if i == 0:
            for r in range(4):
                ax.text(-.87, r, str(r), ha="center", va="center", color=GREY, size=9)
                ax.text(r, -.87, str(r), ha="center", va="center", color=GREY, size=9)
        fig.text(center, .459, label, size=14, ha="center", weight="bold")
    fig.text(.032, .459, r"$(x,y)$", ha="center", size=11, color=GREY)
    ax = fig.add_axes([centers[0]-.0515, .201, .412, .174])
    ax.set(xlim=(-.5, 3.5), ylim=(-2.9, 2.9))
    ax.axis("off")
    ax.axhline(0, color="#A9BACB", lw=1.)
    for i, (values, color, label) in enumerate(zip(changes.T, (BLUE, CORAL),
                                                  (r"$4\Delta_1$  粗层", r"$4\Delta_2$  细层"))):
        pos = np.arange(4)+(.135 if i else -.135)
        ax.bar(pos, values, .208, color=color, label=label)
        for x, val in zip(pos, values):
            if val == 0:
                ax.scatter(x, 0, color=color, s=32, zorder=4)
            ax.text(x, val+(.45 if val >= 0 else -.45),
                    f"{val:+d}".replace("-", "−") if val else "0",
                    ha="center", va="center", weight="bold", color=color, size=11)
    ax.legend(loc="upper center", bbox_to_anchor=(.5, 1.37), ncol=2, frameon=False,
              handlelength=1.25, handleheight=.78, fontsize=10.9)
    fig.text(.2525, .137, r"$\Delta_1+\Delta_2=0$        $\mathrm{Cov}(\Delta_1,\Delta_2)=-1/8$",
             ha="center", weight="bold", color=TEAL, size=13)
    fig.text(.2525, .050, "点的列号给出该行的角秩。四种情形都恰有一个点落入绿色区域。",
             ha="center", color=GREY, size=10.2)


def right_panel(fig):
    eta = float(OPT.mid())
    x = np.sort(np.r_[np.linspace(0, 1, 401), eta])
    point, area = [100*((1-x)*float(p.mid())+x*float(s.mid())) for p, s in zip(P, S)]
    best = np.minimum(point, area)
    peak = best.max()
    assert abs(x[best.argmax()]-eta) < 1e-9
    assert abs(point[best.argmax()]-area[best.argmax()]) < 1e-12
    ax = fig.add_axes([.554, .21, .39, .486])
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color=GRID)
    ax.set(xlim=(-.01, 1.01), ylim=(0, 2.6), xticks=np.arange(6)/5,
           yticks=np.arange(6)/2)
    ax.tick_params(length=0, pad=7)
    ax.set_ylabel("方差首项的相对降幅（%）", labelpad=8)
    ax.set_xlabel(r"切换至方案 $S$ 的顶层块比例 $\eta$", labelpad=8)
    ax.fill_between(x, 0, best, color="#D7F1EA")
    ax.plot(x, point, color=BLUE, lw=2.4, label="单点计数")
    ax.plot(x, area, color=CORAL, lw=2.4, label="长窗积分")
    ax.plot(x, best, color=TEAL, lw=1.5, ls=(0, (4, 4)), label="两项中较小者")
    ax.vlines(eta, 0, peak, color=TEAL, lw=1.4, ls=(0, (2, 2)))
    ax.scatter([eta], [peak], s=106, facecolor=TEAL, zorder=5,
               edgecolor="white", linewidth=1.3)
    ax.annotate(f"最优比例  {eta:.7f}\n共同降幅  {peak:.6f}%",
                (eta, peak), (.744, 1.89), ha="center", va="center", size=12.7,
                color=TEAL, weight="bold", linespacing=1.6,
                arrowprops=dict(arrowstyle="-", color=TEAL, lw=1.1, shrinkB=7))
    ax.legend(loc="upper center", ncol=3, frameon=False, bbox_to_anchor=(.5, 1.165),
              fontsize=10.8, columnspacing=1.45, handlelength=2)
    fig.text(.747, .050, r"其余顶层块采用方案 $P$。两项降幅均相对独立交换计算。",
             ha="center", color=GREY, size=10.2)


def draw():
    fonts = {f.name for f in font_manager.fontManager.ttflist}
    font = next((f for f in ("Noto Sans CJK SC", "Source Han Sans SC",
                             "Microsoft YaHei", "PingFang SC", "SimHei") if f in fonts), None)
    if font is None:
        raise RuntimeError("需要中文字体")
    plt.rcParams.update({"font.family": [font, "DejaVu Sans"], "font.size": 11,
                         "text.color": INK, "axes.labelcolor": INK, "xtick.color": GREY,
                         "ytick.color": GREY, "axes.unicode_minus": False})
    fig = plt.figure(figsize=(15, 6.8), facecolor="white")
    fig.text(.5, .912, "跨筛层的负相关能消去多少波动？", size=21, weight="bold", ha="center")
    fig.text(.2525, .809, "四行算例中，两个增量逐次相消", size=15, weight="bold", ha="center")
    fig.text(.747, .809, "二通道谱中，两种方差首项同时下降", size=15, weight="bold", ha="center")
    left_panel(fig)
    right_panel(fig)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    draw()
