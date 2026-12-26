"""Figure 11.28.1. Two-step Hénon routing and counting opportunities."""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.ticker import NullLocator
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from henon_fold import map_xy, matching, cutoff, read_rank, route
from henon_fold_contact import experiment


INK, GRAY = "#142F48", "#526B7B"
BLUE, ORANGE, GREEN = "#234DA1", "#BB4A22", "#006E61"
GRID = "#D8E3EB"


def bare(ax):
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0, pad=7)
    ax.set_axisbelow(True)


def example(fig):
    M, X = 1024, 21340
    src, dst = (6, 5, 8), (8, 3, 101)
    edges = matching(M)
    assert edges[dst] == src
    _, before = route(M, edges)
    _, after = route(M, edges, {src})
    path = [(1,1), map_xy(1,1,4,(51,)), map_xy(1,1,4)]
    assert path == [(1,1), (3,1), (3,3)]
    ax = fig.add_axes([.052,.317,.209,.405])
    ax.set(xlim=(-.52,3.52), ylim=(-.52,3.52), aspect="equal",
           xticks=range(4), yticks=range(4))
    bare(ax)
    ax.set_facecolor("#F1F6FA")
    ax.grid(color="white", linewidth=2.)
    ax.set_xlabel("位置", labelpad=5)
    ax.set_ylabel("角格高位", labelpad=5)
    for (x,y), (u,v) in zip(path, path[1:]):
        ax.annotate("", (u,v), (x,y), arrowprops=dict(arrowstyle="-|>",
                    shrinkA=14, shrinkB=14, lw=2.0, color=INK, mutation_scale=16))
    for name, (x,y), col in zip(("源","1","2"), path, (BLUE, INK, ORANGE)):
        ax.scatter(x,y,s=505,c=col,ec="white",lw=1.4,zorder=4)
        ax.text(x,y,name,ha="center",va="center",size=11,weight="bold",color="white",zorder=5)
    for y,n,col,shade in ((.586,1346,BLUE,"#EAF1FF"),(.367,1875,ORANGE,"#FFF1E8")):
        k = cutoff(M,n,X)
        a, b = read_rank(M,k,before[n-M]), read_rank(M,k,after[n-M])
        box = FancyBboxPatch((.279,y), .176,.140, boxstyle="round,pad=.010",
                             transform=fig.transFigure,fc=shade,ec="none")
        fig.add_artist(box)
        fig.text(.367,y+.094, f"第 {n} 行", ha="center",color=col, size=12)
        delta = f"{b-a:+d}".replace("-", "−")
        fig.text(.367,y+.031,f"{a}  →  {b}      {delta}",ha="center",color=col,
                 size=16,weight="bold")
    fig.text(.266,.189, "翻转一位，整块计数保持 14,650", ha="center",
             size=14,weight="bold",color=GREEN)
    fig.text(.266,.105, "两次交换各有一行改变计数，另一行读数不变。",ha="center",size=10.8,color=GRAY)
    fig.text(.266,.053, "其余首次方向固定为正，横纵坐标从零编号。",ha="center",size=10.8,color=GRAY)


def contacts(fig):
    rs=[4,8,16,32,64,128]
    vals=np.asarray([experiment(r) for r in rs])
    assert np.array_equal(vals[:,1],vals[:,3])
    assert tuple(vals[-1]) == (524288,654811,399,654811)
    rates=100*vals[:,2]/vals[:,1]
    ax=fig.add_axes([.573,.297,.388,.431])
    bare(ax)
    ax.set_yscale("log")
    ax.set(xlim=(-.23,5.45), ylim=(.025,190), xticks=np.arange(6),xticklabels=rs,
           yticks=[.1,1,10,100],yticklabels=["0.1","1","10","100"])
    ax.yaxis.set_minor_locator(NullLocator())
    ax.set_xlabel(r"方块边长 $r$",labelpad=5)
    ax.set_ylabel("双端触及占比（%）",labelpad=8)
    ax.grid(axis="y",color=GRID)
    ax.axhline(100,ls=(0,(4,3)),lw=1.7,color=GRAY)
    ax.plot(range(6), rates, lw=2.4,color=GREEN,marker="o",markersize=8,
            markeredgecolor="white",markeredgewidth=1.3)
    ax.text(5.23,63,"原位置、邻格对照",color=GRAY,ha="right",va="top",size=11)
    ax.text(2.82,4,"两步 Hénon",color=GREEN,weight="bold",size=12)
    for i in (1,3,5):
        ax.text(i+.06,rates[i]*1.52,f"{rates[i]:.3f}%",color=GREEN,ha="left" if i<5 else "center",
                va="bottom",size=10.7)
    fig.text(.76,.165,"654,811 个源地址中，399 个两端都触及",size=13,
             weight="bold",color=GREEN,ha="center")
    fig.text(.76,.096, "每个源送到四个后代，统计角格与跳点范围的相交。",size=10.8,color=GRAY,ha="center")
    fig.text(.76,.047, "相交只给出相消的机会，未计入方向和行号的限制。",size=10.8,color=GRAY,ha="center")


def draw():
    names = {f.name for f in font_manager.fontManager.ttflist}
    family = next(f for f in ("Noto Sans CJK SC", "Source Han Sans SC",
                  "Microsoft YaHei","SimHei","PingFang SC") if f in names)
    plt.rcParams.update({"font.family":[family,"DejaVu Sans"],"font.size":11,
                         "text.color":INK,"axes.labelcolor":INK,"xtick.color":GRAY,
                         "ytick.color":GRAY,"axes.unicode_minus":False})
    fig=plt.figure(figsize=(15.7,6.9),facecolor="white")
    fig.text(.5,.914,"非局部返回能找到相消的伙伴吗？",ha="center",size=21,weight="bold")
    fig.text(.263,.804,r"一对孤立响应恰好抵消  ·  $M=1024$，$X=21340$",
             ha="center",size=14,weight="bold")
    fig.text(.763,.804,"把目标补到四个，仍需两端同时触及跳点",ha="center",size=14,weight="bold")
    example(fig)
    contacts(fig)
    fig.savefig(Path(__file__).with_suffix(".png"),dpi=126)
    plt.close(fig)


if __name__ == "__main__":
    draw()
