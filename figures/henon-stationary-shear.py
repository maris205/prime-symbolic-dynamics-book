"""Figure 11.40.1. Fresnel defect and the new zero-mode stationary wave."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from henon_shear_windows import windows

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


def defect(beta, u):
    """Equation 12.214 (4) and a check using the two propagation operators."""
    s = np.arange(256)/256
    r = np.fft.fftfreq(len(s))*len(s)
    C = -np.sin(beta*np.sin(2*np.pi*s))
    b = np.fft.fft(C)
    phase = -2j*np.pi*(u[:, None]/4)*r**2
    first = np.fft.ifft(np.exp(phase)*b)
    second = np.fft.ifft(np.exp(.5*phase)*np.fft.fft(2*C**2-1))
    direct = np.mean(second-(2*first**2-1), axis=1).real
    theory = 2*np.sum((abs(b)/len(s))**2*(1-np.cos(2*phase.imag)), axis=1)
    np.testing.assert_allclose(direct, theory, rtol=0, atol=1.e-13)
    return theory


def main():
    family = next(f for f in ("Noto Sans CJK SC", "Source Han Sans SC",
                             "Microsoft YaHei", "SimHei", "PingFang SC")
                  if f in {item.name for item in font_manager.fontManager.ttflist})
    plt.rcParams.update({"font.family": [family, "DejaVu Sans"], "font.size": 11,
                         "text.color": INK, "axes.unicode_minus": False})
    fig = plt.figure(figsize=(19, 6.6), facecolor="white")
    label(fig, .5, .922, "驻相区间里的往返剪切怎样改变计数波动？", 21, bold=True)
    for x in (.336, .665):
        fig.add_artist(Line2D([x, x], [.068, .843], transform=fig.transFigure, color=GRID))

    rows = list(windows().values())
    loc = np.arange(len(rows))
    xlabels = [r"$2^{%d}$" % (3*b+1) for b in range(1, 7)]
    ax = panel(fig, .169, "旧驻点的倍角偏差",
               r"先倍角与先传播之差的空间均值（实部）",
               r"驻点在块内的位置   $u=y/X$", "筛孔命中越多，这组参数下的偏差越大。")
    u = np.linspace(1, 2, 301)
    for hits, color in [(2, ORANGE), (1, BLUE), (0, GREEN)]:
        beta = (.25+2+hits)/10
        ax.plot(u, defect(beta, u), color=color, lw=2.5,
                label=rf"命中 {hits} 次，$\beta={beta:.3f}$")
    ax.set(xlim=(1, 2), ylim=(0, .38), yticks=[0, .1, .2, .3],
           xticks=[1, 1.25, 1.5, 1.75, 2])
    ax.legend(loc="upper right", frameon=False, fontsize=10, handlelength=1.4)

    ax = panel(fig, .5, "更低的高度窗里出现新波",
               r"正弦剪切的第一阶能量除以 $X^{3/2}$（千分数）",
               r"速度组数   $X$，窗起点   $R=2X^{3/2}$",
               "有限窗预测保留了组宽和端部权重。")
    ax.bar(loc-.17, [1000*r["sine"] for r in rows], width=.32,
           color=BLUE, label="调和速度实算")
    ax.bar(loc+.17, [1000*r["sine_pred"] for r in rows], width=.32,
           color=GREEN, label="零阶驻点预测")
    ax.set(xticks=loc, xticklabels=xlabels, ylim=(0, 16), yticks=[0, 4, 8, 12, 16])
    ax.legend(loc="upper right", frameon=False, fontsize=10.5, handlelength=1.2)

    ax = panel(fig, .831, "单块第一谐波的预测吻合度",
               "投影到驻相预测上的能量比例（%）",
               r"速度组数   $X$，固定 $V=1/2$",
               "最大窗的正弦剪切投影占 99.986%。")
    for key, color, mark, name in [("fitted", ORANGE, "o", "单向转动"),
                                    ("sine_fit", GREEN, "s", "往返剪切")]:
        ax.plot(loc, [100*r[key] for r in rows], color=color, marker=mark,
                markersize=5, lw=2.15, label=name)
    ax.set(xticks=loc, xticklabels=xlabels, yticks=[40, 55, 70, 85, 100],
           xlim=(-.15, 5.15), ylim=(36, 105))
    ax.legend(loc="lower right", frameon=False, fontsize=10.5)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=124)
    plt.close(fig)


if __name__ == "__main__":
    main()
