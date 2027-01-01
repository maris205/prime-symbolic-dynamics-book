# 第十二章 §12.434　第一阶趋零和完整方差的权衡

<a id="main"></a>

## 一　各组可以选不同的宽度

保留[筛孔与分母的排布](3-12-recursive-lobes-grid.md#main)，在每组允许分别选择 $S^{-2}\le\theta_{i,g}\le1$，令 $m=\lfloor\theta_{i,g}/A_i\rfloor$。再放宽一个条件。不同物理块可以任意共用面积坐标 $V$，只要求每个物理块内的整张表保持[原来的联合分布](3-12-recursive-lobes-sampling.md#main)。仍用共同的独立均匀角 $U$。这里的自由度包括重新关联不同筛层的抽样结果，不包括在一个块内重排细类的联合抽样律。

**定理 12.713（跨块相关不能改善阶数）。** 令
$$
 B_1=\sum_{i,g}A_i\theta_{i,g},\qquad
 B_2=\sum_{i,g}A_i/\sqrt{\theta_{i,g}}.
$$
则一致有
$$
 \boxed{\displaystyle
 \mathcal P_1=(151/140+o(1))B_1,\qquad
 V_*\asymp B_2,\qquad V_*\sqrt{\mathcal P_1}\gg1.}
\tag{1}
$$
因此在这一族中，固定第一阶整段的误差趋零会迫使完整归一化方差发散。没有对任意相位表作出这个断言。

<a id="separate"></a>

## 二　哪些波根本没有伙伴

**证明。** 对第 $i$ 组绕数 $fC/G_i$ 的任意角阶 $k$ 和短表空间指标 $j$，在任一侧都有
$$
 y=|\omega|/f=kC/G_i,\qquad \frac{\delta}{y}=\frac jC .
\tag{2}
$$
比值是投影本身的函数。若接收端 $C\nmid j$，约分后的分母为素数 $C$。它在整个日程中只属于一条支路，故其他支路和整数端都不能进入同一投影。在这条支路上，给定投影唯一确定 $k,j$，每个高度位置只读取一对物理块中的一块。因而这些项的能量完全由单块分布决定。[下界所用的波](3-12-recursive-lobes-lower.md#main)全部在其中。绕数一的频率达不到这里的角频率。

对于 $j=Cv$，只估计中心化项。地址要求 $k\asymp a v$，$\delta\asymp v^2$。每个系数的模方期望由[任意权重界](3-12-recursive-lobes-sampling.md#main)控制在 $O(A_i/G_i)$。所用列数为 $O(A_i G_i)$。故每接收细类在全部这种投影上的能量至多
$$
 \ll \sum_{v\ge1}v^{-3}(1+av)A_i/G_i\ll A_i/C .
\tag{3}
$$
所有 $C$ 都大于常数乘 $2^{b/4}$，所以即使先取范数再跨块相加，也得到 $O(b^{-\infty})$。均值项仍须先逐波合并，不能用 (3) 估计它们。

<a id="nested"></a>

## 三　整数端的重合部分也很小

在整数端 $C=1$，写 $\pi_i=G_i/G_{i-1}$。对每个 $i$ 先把 $\pi_i\mid k$ 的中心化读数取出。此时 $j=v$，$k\asymp G_i v$，同 (3) 只需把项数改为 $O(1+G_i v/\pi_i)$。每个细类得到 $O(A_i/\pi_i)$，跨块用三角不等式仍然可忽略。

其余各组按 $i$ 正交。因为 $y=k/G_i$ 的既约分母含 $\pi_i$，更早的组不含这个筛孔。同一个 $i$ 的所有 $g$ 使用同一对物理块。给定 $(\delta,\omega,t)$，同一次读取只会选中其中一块，该块内部仍按原法估计。所有整数端的中心化能量合计由[地址界](3-12-recursive-lobes-energy.md#main)得
$$
 \ll\beta^s B_2+O(b^{-\infty})=o(S^{-2}).
$$
上面按支撑裁掉的项即使和其他项有协方差，也只引入 $O(b^{-\infty})$ 误差，因为所有保留项的总范数至多按 $b$ 的固定次幂增长。

## 四　对各组加权

[第一阶主项](3-12-recursive-lobes-band.md#main)只需换成 $\sum A_i^2m_{i,g}=B_1+o(S^{-2})$。由 (2)、(3)，其余中心化能量可以用[原先的地址上界](3-12-recursive-lobes-upper.md#other)和[匹配下界](3-12-recursive-lobes-lower.md#phase)逐组估计，得到
$$
 \mathcal R\asymp B_2,\quad
 V_*=V_0-C_c+C_c(151/140+o(1))B_1+\mathcal R .
$$
基准独占第一中心，故 $V_0\ge C_c-O(b^{-\infty})$，且 $B_2\ge1$。由于 $\sum A_i=1$，凸函数 $x^{-1/2}$ 的 Jensen 不等式给出 $B_2\ge B_1^{-1/2}$。这证明了 (1)，取同一参数也完成[定理 12.703](3-12-recursive-lobes-rule.md#main)的证明。$\square$

| 各组共同的 $\theta$ | 第一阶整段能量 | 完整归一化方差 | 完整均方根除以 $R^{1/4}$ |
|---|---|---|---|
| $1$ | $\to151/140$ | $\asymp1$ | $\asymp1$ |
| $1/S$ | $\sim151/(140S)$ | $\asymp\sqrt S$ | $\asymp S^{1/4}$ |
| $1/S^2$ | $\sim151/(140S^2)$ | $\asymp S$ | $\asymp\sqrt S$ |

这里的结论只固定各块的边缘分布，不要求物理块相互独立。换用能让不同分母在非整数 $j/C$ 上重合的新网格，需要另行计算。

[§12.433　下界](3-12-recursive-lobes-lower.md#main) · [§12.435　旧中心的限制](3-12-recursive-lobes-old.md#main)
