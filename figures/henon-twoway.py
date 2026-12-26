"""Figure 11.33.1. Collision signs, the two controls and mixed modes."""
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle, Patch
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"examples"))
from henon_two_way import summaries, RULES
from henon_two_way_pairs import summaries as pair_summaries
from henon_two_way_checks import transitions

INK, GRAY, GRID = "#143246", "#455e71", "#dce6ec"
GREEN, BLUE, ORANGE = "#087962", "#3064a2", "#bd5024"


def label(fig,x,y,s,size=11,color=INK,bold=False):
    fig.text(x,y,s,va="center",ha="center",color=color,size=size,
             weight="bold" if bold else "normal")


def collision(fig):
    assert min(transitions())==1
    label(fig,.167,.793,"速度相遇时的第四谐波",15,bold=True)
    label(fig,.167,.732,"临界偏移 δ = 1，连线表示两个槽趋于同频",11,GRAY)
    ax=fig.add_axes([.012,.205,.307,.463])
    ax.set(xlim=(-2.02,8.3),ylim=(-.25,4.3))
    ax.axis("off")
    for k in range(8):
        ax.text(k+.5,4,f"{k}",va="center",ha="center",color=GRAY)
    ax.text(-.18,4,"槽位",ha="right",va="center")
    for state in (1,0):
        y=.6+state*1.72
        ax.text(-.18,y+.415,f"状态 {state}",ha="right",va="center")
        for k in range(8):
            neg=state^(k//4)
            ax.add_patch(Rectangle((k+.052,y),.896,.83,facecolor=ORANGE if neg else GREEN))
            ax.text(k+.5,y+.45,"−" if neg else "+",ha="center",va="center",color="white",
                    weight="bold",size=18)
        for k in range(1-state,7,2):
            ax.plot([k+.5,k+.5,k+1.5,k+1.5],[y-.05,y-.29,y-.29,y-.05],color=INK,lw=1.55)
    label(fig,.167,.139,"状态 1 的四条同频边全部同号。",11,INK,True)
    label(fig,.167,.084,"改写第三位也至少会留下一条同号边。",11,GRAY)


def controls(fig,stats):
    label(fig,.494,.793,"方差下降，均方误差怎样变？",15,bold=True)
    label(fig,.494,.732,"T = 2048，横条总长为相对计数主部的均方误差",11,GRAY)
    ax=fig.add_axes([.359,.245,.271,.36])
    ax.set(xlim=(-23,101),ylim=(-.6,3.6))
    ax.axis("off")
    for row,(rule,name) in enumerate(zip((*RULES,"pairs"),("原行速度","仅重排","双向反馈","等速配对"))):
        y=3-row
        v=float(stats[rule]["total"])
        mse=stats[rule]["mse"]
        ax.text(-1.6,y,name,ha="right",va="center",color=INK,weight="bold")
        ax.barh(y,v,height=.55,color=BLUE)
        ax.barh(y,mse-v,left=v,height=.55,color="#b5c9d6")
        ax.text(v*.5,y,f"{v:.2f}",ha="center",va="center",color="white",weight="bold")
        ax.text(mse+1,y,f"{mse:.2f}",ha="left",va="center",color=INK,weight="bold")
    ax.legend(handles=[Patch(color=BLUE,label="总方差"),Patch(color="#b5c9d6",label="偏差平方的平均")],
              frameon=False,loc="upper center",bbox_to_anchor=(.5,1.247),ncol=2,fontsize=10.5)
    label(fig,.494,.139,"等速配对消去四倍阶，但主部偏差增大。",11,INK,True)
    label(fig,.494,.084,"后两组均取 δ = 1/4。",11,GRAY)


def joint(fig,data):
    label(fig,.827,.793,"联合观测中的三类筛除",15,bold=True)
    label(fig,.827,.732,"双向反馈，首三位条件均值的方差除以 √T",11,GRAY)
    ax=fig.add_axes([.704,.244,.262,.362])
    ids=np.arange(len(data))
    bot=np.zeros(len(data))
    for c,color in enumerate((GREEN,BLUE,ORANGE)):
        vals=np.array([float(ds["feedback"][f"mixed{c}"])/np.sqrt(t) for t,ds in data.items()])
        ax.bar(ids,vals,bottom=bot,width=.65,color=color,label=f"{c} 次命中")
        bot+=vals
    ax.set_axisbelow(True)
    ax.grid(axis="y",color=GRID)
    ax.set_xticks(ids,list(map(str,data)))
    ax.tick_params(length=0,pad=7,labelsize=10)
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.set_ylim(0,1.2*max(bot))
    for i,val in enumerate(bot):
        ax.text(i,val+.027*max(bot),f"{val:.3f}",ha="center",va="bottom",color=INK,size=10)
    ax.legend(frameon=False,ncol=3,loc="upper center",bbox_to_anchor=(.5,1.247),
              fontsize=10.5,handlelength=1.2,columnspacing=1.15)
    label(fig,.827,.139,"整数高度窗起点 T",11,INK,True)
    label(fig,.827,.084,"每个窗中，首字与第三位的单独贡献均为零。",11,GRAY)


if __name__=="__main__":
    names={f.name for f in font_manager.fontManager.ttflist}
    family=next(f for f in ("Noto Sans CJK SC","Source Han Sans SC","Microsoft YaHei",
                            "SimHei","PingFang SC") if f in names)
    plt.rcParams.update({"font.family":[family,"DejaVu Sans"],"font.size":11,"text.color":INK,
                         "axes.unicode_minus":False,"xtick.color":GRAY,"ytick.color":GRAY})
    data=summaries()
    data[2048]['pairs']=pair_summaries()[2048]
    for t,stats in data.items():
        for key,d in stats.items():
            print(t,key,*(round(float(v),7) for v in d.values()))
    fig=plt.figure(figsize=(19.8,6.7),facecolor="white")
    label(fig,.5,.913,"速度和角度双向反馈后，波动藏在哪里？",21,bold=True)
    for x in (.33,.655):
        fig.add_artist(Line2D([x,x],[.07,.825],transform=fig.transFigure,color=GRID))
    collision(fig)
    controls(fig,data[2048])
    joint(fig,data)
    fig.savefig(Path(__file__).with_suffix(".png"),dpi=120)
    plt.close(fig)
