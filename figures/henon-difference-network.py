"""Difference identities, matched neighbors and the centre sidelobes."""
from fractions import Fraction
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"examples"))
from difference_network import G, H, L, compute, triangle

INK, GRAY, GRID = "#123046", "#456177", "#dae5eb"
RUST, TEAL, BLUE = "#b34418", "#006953", "#265599"


def main():
    data, rows, stats = compute()
    triple = triangle(data)
    count = np.count_nonzero(data["count"])
    assert np.all(data["left"]+data["right"] == 0)
    assert stats["sampled"] <= stats["bound"]
    names = {f.name for f in font_manager.fontManager.ttflist}
    face = next((s for s in ["Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei",
                             "SimHei", "PingFang SC"] if s in names), "DejaVu Sans")
    plt.rcParams.update({"font.family": [face, "DejaVu Sans"], "text.color": INK,
                         "font.size": 11, "axes.unicode_minus": False})
    fig = plt.figure(figsize=(17.6, 6.8), facecolor="white")

    def label(x, y, msg, size=11, color=INK, bold=False):
        fig.text(x, y, msg, ha="center", va="center", size=size,
                 color=color, weight="bold" if bold else "normal")

    def box(left, width):
        ax = fig.add_axes([left, .218, width, .374])
        ax.spines[:].set_visible(False)
        ax.tick_params(which="both", length=0, pad=7, colors=GRAY, labelsize=10)
        ax.grid(axis="y", color=GRID)
        ax.set_axisbelow(True)
        return ax

    label(.5, .934, "邻波和中心都相消后，局部窗里还剩多少能量？", 19, bold=True)
    label(.5, .862, rf"共用模数 $G={G}$，{L} 个素数分母。"
          r"在 $|y-1|<1/64$ 内先合并同频复振幅，再求模方和。", color=GRAY, size=12)
    for x in (.331, .654):
        fig.add_artist(Line2D([x, x], [.046, .783], color=GRID, transform=fig.transFigure))
    for x, title in [(.165, "两端在每条邻波上反相"), (.492, "中心附近出现旁瓣"),
                     (.826, "旁瓣能量随覆盖比例下降")]:
        label(x, .731, title, 14, bold=True)

    ax = box(.052, .255)
    d = np.flatnonzero(data["count"][H:H+32])
    ax.axhline(0, color=GRAY, lw=.9)
    for key, color, name in [("right", TEAL, "整数端"), ("left", RUST, "分母端")]:
        y = 1000*data[key][H+d].real
        ax.vlines(d, 0, y, color=color, lw=2.5)
        ax.scatter(d, y, s=35, color=color, label=name, zorder=3)
    for off, c, _ in triple:
        ax.text(off, 1.15, str(c), ha="center", va="bottom", size=10.5, color=BLUE)
    ax.set(xlim=(0, 32), xticks=[0, 4, 8, 13, 18, 22, 26, 30],
           ylim=(-1.8, 1.8), yticks=[-1.5, -1, -.5, 0, .5, 1, 1.5])
    ax.legend(loc="lower center", bbox_to_anchor=(.5, 1.013), ncols=2, frameon=False,
              handletextpad=.3, columnspacing=1.6)
    label(.165, .123, r"横轴为 $d=kC-G$，纵轴为振幅实部乘以 $10^3$", 10.6, GRAY)
    label(.165, .054, r"蓝字为对应分母，三条偏移满足 $8+18=26$。", 11, TEAL, True)

    ax = box(.386, .246)
    offsets = np.arange(-10, 11)
    row = rows[Fraction(1, 2)]
    mass = abs(row["sample"][offsets+16])**2
    ax.bar(offsets, mass, width=.73, color=BLUE)
    ax.scatter(0, 0, marker="o", facecolor="white", edgecolor=RUST, s=50, lw=2, zorder=3)
    ax.set(xlim=(-10.5, 10.5), xticks=np.arange(-10, 11, 2), ylim=(-.015, .45),
           yticks=np.arange(5)/10)
    ax.text(3, .30, r"$d=\pm1$", color=BLUE, size=12)
    ax.text(3, .25, f"合计 {mass[9]+mass[11]:.4f}", color=BLUE, size=11)
    label(.492, .65, r"$w=1/2$，合并后的单频能量", 11, BLUE)
    label(.492, .123, r"偏移 $d$，空心点标出中心 $d=0$", 10.6, GRAY)
    label(.492, .054, f"中心能量为零，整窗剩余 {row['energy']:.6f}。", 11, TEAL, True)

    ax = box(.717, .255)
    widths = np.array([float(w) for w in rows])
    x = np.linspace(widths[0], 1, 401)
    ax.plot(x, 1/x-1, color=GRAY, lw=2, label=r"$1/w-1$")
    ax.scatter(widths, [v["energy"] for v in rows.values()], color=TEAL, edgecolors="white",
               lw=1, s=66, zorder=3, label="整窗剩余能量")
    ax.set(xlim=(.087, 1.038), xticks=widths,
           xticklabels=["1/8", "1/4", "3/8", "1/2", "5/8", "3/4", "7/8", "1"],
           ylim=(-.25, 7.5), yticks=[0, 1, 3, 5, 7])
    ax.legend(loc="lower center", bbox_to_anchor=(.5, 1.013), ncols=2, frameon=False,
              handletextpad=.5, columnspacing=1.3)
    label(.826, .123, r"中心子类的覆盖比例 $w$，取 $F=\lfloor wG\rfloor$", 10.6, GRAY)
    label(.826, .054, f"{count:,} 条邻波都相消，旁瓣到全覆盖才消失。", 11, TEAL, True)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=110)
    plt.close(fig)


if __name__ == "__main__":
    main()
