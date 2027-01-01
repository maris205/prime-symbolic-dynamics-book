# 第十二章 §12.380　每条支路各选宽度和相位平移

<a id="setup"></a>

## 一　放开共同分布

[§12.376](3-12-mixed-network-width.md#main)允许不同基点使用不同宽度。在同一基点内，仍然把所有支路的几何平均提到除数和外面。现在进一步让每个 $(i,C)$ 自己选取
$$
 1\le F_{i,C}\le K_i,\qquad K_{i-1}\mid F_{i,C},\qquad
 0\le t_{i,C}<K_i,\quad t_{i,C}\in\mathbb Z .
$$
将[相位表](3-12-mixed-network-schedule.md#table)中 $J$ 的 $F$ 换成各自的 $F_{i,C}$，并把 $\phi_s$ 的分子增加 $t_{i,C}$。每个基点、分母及谐波可分别选 $|\lambda_{i,C,n}|\le D$。保留原来的最大欠额分类、分层序列和层地址。暂不要求任何中心读数。下面只假设返回表满足逐块原权重界，不额外规定 $F_{i,C}/K_i$ 的上限。

<a id="main"></a>

## 二　绕得越多，同样的相位区间要占用越多角度

**引理 12.662（每条支路的宽度上限）。** 设
$$
 \sigma=\frac1{P D^4 b^2}.
$$
在上述假设下有
$$
 \boxed{\displaystyle C F_{i,C}/K_i\ll\sigma.}
\tag{1}
$$

**证明。** 简记 $K=K_i,H=Kd,F=F_{i,C},t_0=t_{i,C}$，$w=F/K$。固定一个活动类 $v$。在这个类的整数相位分布中，角点等质量地取
$$
 \frac{Cu}{d}+\frac{C(l+t_0+v/L)}H\bmod1,\qquad
 0\le u<d,\quad 0\le l<F .
\tag{2}
$$
$u$ 对应的起点构成等距 $1/d$ 网格，因为 $(C,d)=1$。每段从起点起延伸至多 $Cw/d$。

取二进箱数 $d\le T\le H^{1/3}$。任何长 $1/T$ 的箱至多与 $O(1+Cw)$ 个起点的段相交，按穿过圆周的次数计重。确实，把起点的所有整数平移放在实轴上，它们的间距仍为 $1/d$，所需起点位于长度 $1/T+Cw/d$ 的区间中。每次相交至多读到 $1+H/(CT)$ 个 $l$。除以 $dF$ 后，单类理论概率至多
$$
 \ll\frac{1+Cw}{TCw}.
$$
拉回到 $Y_t$ 的输入区间时，所用点按 $u,l$ 的次序分段，每次相交只需一个区间。按[二进分层的计数偏差](3-12-offcenter-event.md#main)，在每类上总误差为 $O((1+Cw)\log H)$ 个点。合计所有类后，这个绕数的硬箱质量满足
$$
 \mu_j\ll \frac{A}{T\min(1,Cw)}+\frac{L(1+Cw)\log H}{H}
 \ll\frac{A}{T\min(1,Cw)} .
$$
总质量为 $A+O(L/H)$。所有常数与平移无关。

因 $\log d\ll Db$ 且 $\log H\asymp PD b$，所用二进尺度有 $\asymp\log H$ 个。重复[宽度证明](3-12-mixed-network-width.md#width)得到
$$
 \frac{A\log H}{\sqrt{1+A/\min(1,Cw)}}\ll1.
$$
$A\log H\to\infty$，故 $\min(1,Cw)\ll1/(A\log^2H)\asymp\sigma$，从而得 (1)。$\square$

不同平移会影响两条支路之间的交叉项，但不能改变本支路在角度圆上占据的长度。下面将利用这个长度，不逐对估计交叉项。

[§12.379　一般网络](3-12-mixed-network-resistance.md#main) · [§12.381　平移后的能量](3-12-mixed-network-comb.md#main)
