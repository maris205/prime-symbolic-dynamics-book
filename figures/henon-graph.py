"""Figure 11.17.1. Shared-prime chains and two kinds of spectral response."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import numpy as np
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from henon_graph import C4, shifts
from henon_graph_cancel import CENTRE, H, speeds, values


def coefficients():
    """Independent 15-by-15 diagonalization at the centre of the proof box."""
    u, v = map(float, CENTRE)
    x, y = 19/5, 12/5
    a = np.sqrt(u*(5+v)*(10+u-v)/10)
    b = np.sqrt((10+u)*(5-v)*(u-v)/10)
    matrix = np.diag(np.arange(1., 16.))
    for i, j, g in ((1, 4, np.sqrt(x*(x+3))), (10, 13, np.sqrt(y*(y+3))),
                    (2, 7, a), (7, 12, b)):
        matrix[i-1, j-1] = matrix[j-1, i-1] = -g
    eig = np.linalg.eigvalsh(matrix)
    assert np.max(abs(eig-np.sort(np.array(speeds(*CENTRE), float)))) < 1e-12
    coeff = np.array([np.exp(-2j*np.pi*eig/h).mean() for h in H])
    rational, _ = values(*CENTRE)
    assert max(abs(z-complex(*rational[h])) for h, z in zip(H, coeff)) < 1e-10
    return coeff


def draw():
    fonts = {f.name for f in font_manager.fontManager.ttflist}
    font = next((x for x in ("Noto Sans CJK SC", "Source Han Sans SC",
                             "Microsoft YaHei", "SimHei") if x in fonts), None)
    if font:
        plt.rcParams["font.family"] = [font, "DejaVu Sans"]

    def tr(cn, en):
        return cn if font else en

    ink, grey, grid = "#122E43", "#516477", "#DDE5EA"
    teal, blue, coral, violet = "#007369", "#3458A5", "#B5461B", "#7A4B93"
    plt.rcParams.update({"font.size": 11, "text.color": ink, "axes.labelcolor": ink,
                         "xtick.color": grey, "ytick.color": grey, "axes.titlecolor": ink,
                         "axes.unicode_minus": False})
    fig = plt.figure(figsize=(13, 7.8), facecolor="white")
    fig.text(.5, .938, tr("同一张筛表的两种接法", "Two couplings of the same sieve"),
             fontsize=20, weight="bold", ha="center")
    fig.text(.5, .883, tr("原点，模 15 的一个周期。只画命中过的距离，周期边界外的延伸省略。",
                          "One period modulo 15 at the origin. Only hit distances are shown."),
             color=grey, ha="center", fontsize=11.5)
    fig.lines.append(Line2D([.5, .5], [.13, .825], lw=.9, color=grid,
                            transform=fig.transFigure))
    for side, left in enumerate((.047, .535)):
        top = fig.add_axes([left, .565, .415, .219])
        top.set(xlim=(-.46, 4.46), ylim=(-1.52, 1.52))
        top.axis("off")
        name = tr("逐边调权，保留三段", "Four adjusted links") if side else tr(
            "两层边权都取 g", "Equal edge weight g")
        top.set_title(name, fontsize=14, pad=13, weight="bold")
        xy = {1: (0, 0), 4: (1, 0), 7: (2, 0), 10: (3, 0),
              13: (4, 0), 2: (2, 1.08), 12: (2, -1.08)}
        for i, j in ((1, 4), (4, 7), (7, 10), (10, 13), (2, 7), (7, 12)):
            if side and (i, j) in ((4, 7), (7, 10)):
                continue
            top.plot(*zip(xy[i], xy[j]), lw=3, color=teal if j-i == 3 else blue)
        for i, (x, y) in xy.items():
            color = ink if i == 7 else (blue if y else teal)
            top.scatter(x, y, color=color, s=545, zorder=4, ec="white", lw=1.3)
            top.text(x, y, str(i), ha="center", va="center", color="white",
                     weight="bold", zorder=5)
        top.text(.5, .4, r"$q=3$", ha="center", color=teal)
        top.text(2.25, .59, r"$q=5$", color=blue, va="center")
    a = fig.add_axes([.091, .183, .352, .292])
    b = fig.add_axes([.566, .183, .383, .292])
    for ax in (a, b):
        ax.spines[["top", "right"]].set_visible(False)
        ax.spines[["bottom", "left"]].set_color("#BCCAD4")
        ax.grid(axis="y", color=grid, lw=.7)
        ax.set_axisbelow(True)
        ax.axhline(0, color=grey, lw=.9)
    a.set_title(tr("每个位置的四阶位移系数", "Fourth-order shift by site"),
                loc="left", fontsize=13, pad=13)
    cells = np.arange(15)
    colors = [teal if i in (4, 10) else blue for i in cells]
    a.bar(cells, C4, color=colors, width=.58)
    approx = shifts(.1)/.1**4
    a.scatter(cells, approx, s=21, facecolor="white", edgecolor=ink, zorder=4)
    for i, txt in ((2, "-1/40"), (4, "+1/24"), (10, "-1/24"), (12, "+1/40")):
        a.text(i, C4[i]+.008*np.sign(C4[i]), txt, ha="center", va="center", fontsize=10)
    a.set(xticks=[0, 2, 4, 7, 10, 12, 14], ylim=(-.058, .058),
          xlim=(-.65, 14.65), yticks=[-.04, -.02, 0, .02, .04])
    a.set_xlabel(tr("距离模 15", "Distance mod 15"))
    b.set_title(tr("四个复数首尾相接，接近闭合", "Four Fourier terms nearly close"),
                loc="left", fontsize=13, pad=13)
    z = np.r_[0j, np.cumsum(coefficients())]
    for i, (h, color, offset) in enumerate(zip(
            H, (blue, teal, violet, coral), [(-30, -20), (9, 0), (0, 13), (-23, 10)])):
        start, end = z[i], z[i+1]
        mid = (start+end)/2
        b.annotate("", xy=(end.real, end.imag), xytext=(start.real, start.imag),
                   arrowprops=dict(arrowstyle="-|>", shrinkA=0, shrinkB=0, color=color,
                                   lw=2.1, mutation_scale=14))
        b.annotate(r"$B(1)$" if h == 1 else rf"$B(1/{h})$", (mid.real, mid.imag),
                   xytext=offset, textcoords="offset points", color=color, fontsize=10)
    b.scatter(0, 0, c=ink, s=26, zorder=5)
    b.set(xlim=(-.02, .515), ylim=(-.16, .08), xticks=np.arange(5)*.1,
          yticks=[-.15, -.1, -.05, 0, .05])
    b.set_xlabel(tr("实部", "Real part"))
    b.set_ylabel(tr("虚部", "Imaginary part"))
    fig.text(.266, .067, tr("空心点为 g = 0.1 的位移除以 g⁴。", "Circles: shifts / g⁴ at g = 0.1."),
             ha="center", fontsize=10.8, color=grey)
    fig.text(.748, .067, tr("取参数方框中心。精确根处四项和为零。", "Box centre. At the exact root the sum vanishes."),
             ha="center", fontsize=10.8, color=grey)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=145)
    plt.close(fig)


if __name__ == "__main__":
    draw()
