"""§12.98　相邻位置块同向时，跨层修正与相邻角格的比较。

在书稿根目录运行 python figures/henon-adjacent.py，输出同名 PNG。
左图独立计算 §12.98 式 (2) 与式 (7) 的修正核，右图直接用式 (12)。
二进制浮点求积误差只作数值诊断，核恒等式的证明见命题 12.274。
"""
from math import sqrt
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager, pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from henon_interval_kernel import Rule


K0 = 16*(5*sqrt(2)-6)/225


def triangle(t):
    """W=1+V-U 的概率密度。"""
    return np.maximum(0., 1.-np.abs(t-1.))


def weight(y, angular):
    """§12.84 式 (4) 的 L(y)=-A'(y)/y，分别取 A=C 或 S。"""
    if angular:
        # y>0 时 S(y)=C(y-1)/2。y=0 是零宽小区间内可能重复的端点。
        u = y-1
        r = np.abs(u)
        derivative = np.where(r <= .5, u*(1-1.5*r), np.sign(u)*.5*(1-r)**2)
        return .5*derivative/np.where(y > 0, y, 1.)
    return np.where(y <= .5, 1-1.5*y, (1-y)**2/np.maximum(1., 2*y))


def correction(rule, c, angular):
    """先在距离 t 上组合密度，再计算紧区间二重积分。

    按 §12.84 式 (4) 将 C 换成 A，即使 L 有正负号仍可用该积分式，
    因为 L 在紧支撑上有界。先算 L(y) 乘两个根式之和减 2c 的积分，
    再按各自的距离密度差对 t 积分。两种配对不共享彼此的求积值。
    """
    z = c*c
    ymax, tmax = (2., 2.) if angular else (1., 4.)
    breaks = np.arange(.5, ymax+.25, .5)
    # 根号折点 4ty=c² 穿过固定 y 分点时也分割 t。每段两端作 sin² 代换。
    edges = np.unique(np.r_[np.arange(0., tmax+.25, .5), np.minimum(tmax, z/(4*breaks))])
    if 0 < z < .5:
        edges = np.unique(np.r_[edges, np.geomspace(z, .5, 1+int(np.ceil(np.log(.5/z)/np.log(8))))])
    t, wt = rule.mesh(edges)
    y0 = np.minimum(ymax, z/(4*t))
    extra = [] if not 0 < z < .5 else [np.minimum(ymax, y0*b) for b in (16., 256., 4096.)]
    grid = np.stack([0*t, y0, *extra, *(0*t+b for b in breaks)], axis=-1)
    y, wy = rule.mesh(np.sort(grid, axis=-1))
    q = 4*t[..., None, None]*y
    bracket = np.sqrt(z+q)+np.sqrt(np.maximum(0., z-q))-2*c
    if c:
        # 在 q << c² 时用有理化的等价式，避免两个接近的量相减。
        mask = q <= z
        u = q[mask]
        bracket[mask] = -2*u*u/((z+np.sqrt((z-u)*(z+u)))*(bracket[mask]+4*c))
    mass = .25*wt*(wy*weight(y, angular)*bracket).sum(axis=(-1, -2))
    if angular:
        return (mass*(triangle(t)-2*triangle(2*t))).sum()
    prev = 2*triangle(2*t-1)-triangle(t)
    curr = .5*(triangle(t)+triangle(t-2)-2*triangle(t-1))
    return (mass*prev).sum(), (mass*curr).sum()


def samples(c, order):
    rule = Rule(order)
    return np.array([(*correction(rule, x, False), correction(rule, x, True)) for x in c]).T


def rates(gamma):
    """相对独立交换的首项变化，按上一层、本层、合计排列。"""
    def moment(x):
        return ((x+2)**(gamma+2)-2*(x+1)**(gamma+2)+x**(gamma+2))/((gamma+1)*(gamma+2))

    prev = moment(1)/(2**gamma*moment(0))-1
    curr = -2**(gamma+1)*prev
    return np.array([prev, curr, prev+curr])*100


def draw():
    c = np.linspace(0., 4., 401)
    coarse = samples(c, 20)
    fine = samples(c, 32)
    prev, curr, angular = fine
    total = prev+curr
    rates_point, rates_area = rates(.5), rates(1.5)
    diff = np.max(np.abs(coarse-fine))
    residual = np.max(np.abs(total-angular))
    print(f"max |order 20 - order 32| = {diff:.4g}")
    print(f"max |position - angular| = {residual:.4g}  (401 samples, 0 <= c <= 4)")
    print("point, area (%)", rates_point, rates_area)
    assert diff < 1.e-10 and residual < 1.e-11
    assert np.max(abs(100*np.array([prev[0], curr[0], total[0]])/K0-rates_point)) < 1.e-10

    fonts = {f.name for f in font_manager.fontManager.ttflist}
    font = next((f for f in ("Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei",
                             "PingFang SC", "SimHei") if f in fonts), None)
    if font is None:
        raise RuntimeError("请安装 Noto Sans CJK SC 或其他中文字体后重绘。")
    ink, grey, grid = "#102E45", "#50687A", "#D8E2E8"
    blue, coral, teal = "#253F8B", "#BE481F", "#00756B"
    plt.rcParams.update({"font.family": [font, "DejaVu Sans"], "font.size": 11,
                         "text.color": ink, "axes.labelcolor": ink, "xtick.color": grey,
                         "ytick.color": grey, "axes.unicode_minus": False})
    fig = plt.figure(figsize=(14.3, 7.1), facecolor="white")
    fig.text(.5, .916, "相邻位置块同向时，两层修正怎样改变方差？",
             size=20.5, weight="bold", ha="center")
    fig.lines.append(Line2D([.569, .569], [.069, .774], lw=1, color=grid,
                            transform=fig.transFigure))
    fig.text(.295, .727, "两种配对的临界核改变量重合",
             size=14, weight="bold", ha="center")
    fig.text(.778, .727, "两种方差的首项向相反方向变化",
             size=14, weight="bold", ha="center")
    left = fig.add_axes([.079, .217, .452, .445])
    right = fig.add_axes([.606, .217, .345, .445])
    for ax in (left, right):
        ax.set_axisbelow(True)
        for spine in ax.spines.values():
            spine.set_visible(False)
        ax.tick_params(length=0, pad=6)

    left.set(xlim=(-.045, 4.045), ylim=(-5, 7.6), xticks=np.arange(0, 4.1, .5),
             yticks=np.arange(-4, 7, 2))
    left.set_xlabel(r"归一化高度间距  $c$", labelpad=7)
    left.set_ylabel(r"临界核改变量（$\times 10^{-3}$）", labelpad=7)
    left.grid(axis="y", color=grid, lw=.8)
    left.axhline(0, color="#79909F", lw=1)
    left.plot(c, 1000*prev, lw=2.15, color=teal, ls=(0, (5, 2)), label="上一层对角修正")
    left.plot(c, 1000*curr, lw=2.15, color=coral, ls=(0, (6, 2, 1, 2)), label="本层交叉修正")
    left.plot(c, 1000*total, lw=2.55, color=blue, label="位置块配对合计")
    left.plot(c[::20], 1000*angular[::20], ls="", marker="o", ms=6.6, mfc="white",
              mew=1.6, mec=blue, label="相邻角格配对")
    fig.legend(*left.get_legend_handles_labels(), loc="center", bbox_to_anchor=(.5, .83),
               ncol=4, frameon=False, columnspacing=2.35, handlelength=3, fontsize=11.8)

    right.set(xlim=(-14.5, 35), ylim=(-.4, 7.5), xticks=np.arange(-10, 31, 10), yticks=[])
    right.set_xlabel("相对独立交换的变化（%）", labelpad=7)
    right.grid(axis="x", color=grid, lw=.8)
    right.axvline(0, color="#79909F", lw=1)
    right.axhline(3.59, color=grid, lw=.8)
    for base, title, data in ((4., "单点计数", rates_point), (0., "长窗积分", rates_area)):
        right.text(-14.1, base+2.91, title, size=12.5, weight="bold", va="center")
        for j, (value, color) in enumerate(zip(data, (teal, coral, blue))):
            height = base+2-j
            right.barh(height, value, color=color, height=.52)
            right.text(value+np.sign(value)*.83, height, f"{value:+.4f}%",
                       color=color, ha="left" if value > 0 else "right",
                       va="center", size=11.2, weight="bold" if j == 2 else "normal")
    fig.text(.295, .05, r"实线与圆点分别由式 (2) 和式 (7) 独立求积，均已减去独立交换的核 $K_0(c)$。",
             size=10.2, ha="center", color=grey)
    fig.text(.778, .05, r"柱长由式 (12) 给出。固定反向时，每一项都变号。",
             size=10.2, ha="center", color=grey)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    draw()
