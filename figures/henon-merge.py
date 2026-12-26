"""Figure 11.34.1. Growth exponents, the limiting cusp and the width optimum."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"examples"))
from henon_scale_merge import summaries, ALPHAS
from henon_merge_profile import profile, limiting_phase, C1, constants, width

INK, GRAY, GRID = "#133149", "#465e73", "#dde6ec"
GREEN, BLUE, ORANGE = "#08775e", "#2a64a0", "#bd5128"


def label(fig,x,y,s,size=11,color=INK,bold=False):
    fig.text(x,y,s,va="center",ha="center",color=color,size=size,
             weight="bold" if bold else "normal")


def axes(fig,x,y=.247):
    ax=fig.add_axes([x,y,.264,.39])
    ax.spines[["left","top","right"]].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(length=0,pad=7,colors=GRAY,labelsize=10.5)
    ax.grid(axis="y",color=GRID)
    ax.set_axisbelow(True)
    return ax


def windows(fig):
    label(fig,.171,.802,"组长增长太快或太慢，代价都在上升",14,bold=True)
    label(fig,.171,.735,"独立相位，整数窗均方根除以 $T^{1/4}$",11,GRAY)
    data=summaries()
    ax=axes(fig,.047)
    ticks=np.arange(8,17)
    for a,color in zip(ALPHAS,(BLUE,GREEN,ORANGE)):
        v=[np.sqrt(row[a]["mse"]/np.sqrt(t)) for t,row in data.items()]
        ax.plot(ticks,v,color=color,marker="o",lw=2.3,ms=5,label=f"α = {a}")
        ax.text(16.17,v[-1],f"{v[-1]:.3f}",va="center",weight="bold",color=color,size=10.5)
    ax.set(xticks=ticks,xlim=(7.8,17.37),ylim=(.45,2.53),yticks=[.5,1,1.5,2,2.5])
    ax.legend(ncol=3,loc="lower center",bbox_to_anchor=(.48,.99),columnspacing=1.2,
              handlelength=1.5,frameon=False,fontsize=10.5)
    label(fig,.171,.145,"高度窗起点的二进对数   $\\log_2 T$",11,GRAY)
    label(fig,.171,.072,"平方根组长给出三者中最小的增长指数。",11,INK,True)


def waves(fig):
    label(fig,.5,.802,"主部偏差趋向同一条周期曲线",14,bold=True)
    label(fig,.5,.735,"块内一个周期，按入口间距和高度归一化",11,GRAY)
    ax=axes(fig,.373)
    for B,c,ls,marker in [(4096,ORANGE,"-","o"),(65536,BLUE,"-","s")]:
        t,f=profile(B)
        ax.plot(t,f,color=c,alpha=.9,lw=1.7,ls=ls,marker=marker,markevery=13,ms=4.5,
                label=f"B = {B}")
    t=np.linspace(0,1,513)
    ax.plot(t,limiting_phase(t),ls="--",lw=2.15,color=INK,label="极限")
    ax.set(xlim=(0,1),xticks=[0,.25,.5,.75,1])
    ax.legend(ncol=3,loc="lower center",bbox_to_anchor=(.5,.99),columnspacing=1.2,
              handlelength=1.6,frameon=False,fontsize=10.5)
    label(fig,.5,.145,"距组左端的相对位置",11,GRAY)
    label(fig,.5,.072,"拐点来自整组速度同时越过最低频率。",11,INK,True)


def optimize(fig):
    label(fig,.831,.802,"临界尺度上怎样选组长",14,bold=True)
    label(fig,.831,.735,"固定比例 h = a√B，纵轴为归一化均方误差极限",11,GRAY)
    ax=axes(fig,.704)
    a=np.linspace(.78,3.18,300)
    var=(1.5+np.sqrt(2))/(6*a)
    bias=C1*np.log(2)*a**3
    for v,c,name in zip([var,bias,var+bias],[BLUE,ORANGE,GREEN],["取整方差","偏差平方","总误差"]):
        ax.plot(a,v,color=c,lw=2.4,label=name)
    x=width(1.,"flat")
    y=constants("flat")[2]**2
    ax.scatter([x],[y],s=65,color=GREEN,ec="white",lw=1.5,zorder=4)
    ax.plot([x,x],[0,y],color=GRAY,ls=":",lw=1.4)
    ax.annotate(f"a = {x:.3f}",xy=(x,y+.01),xytext=(x,.496),ha="center",color=GREEN,
                weight="bold",arrowprops={"arrowstyle":"->","color":GREEN})
    ax.set(xlim=(.78,3.18),ylim=(0,.68),xticks=[1,1.5,2,2.5,3],yticks=[0,.15,.3,.45,.6])
    ax.legend(ncol=3,loc="lower center",bbox_to_anchor=(.5,.99),columnspacing=1.1,
              handlelength=1.5,frameon=False,fontsize=10.5)
    label(fig,.831,.145,"组长系数 a",11,GRAY)
    label(fig,.831,.072,"最优点上，取整方差是偏差平方的三倍。",11,INK,True)


if __name__=="__main__":
    names={f.name for f in font_manager.fontManager.ttflist}
    family=next(f for f in ("Noto Sans CJK SC","Source Han Sans SC","Microsoft YaHei",
                            "SimHei","PingFang SC") if f in names)
    plt.rcParams.update({"font.family":[family,"DejaVu Sans"],"font.size":11,"text.color":INK,
                         "axes.unicode_minus":False})
    fig=plt.figure(figsize=(20.4,6.8),facecolor="white")
    label(fig,.5,.922,"逐层合并速度，为什么最优组长落在平方根尺度？",21,bold=True)
    for x in (.336,.665):
        fig.add_artist(Line2D([x,x],[.068,.838],transform=fig.transFigure,color=GRID))
    windows(fig)
    waves(fig)
    optimize(fig)
    fig.savefig(Path(__file__).with_suffix(".png"),dpi=124)
    plt.close(fig)
