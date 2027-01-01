# 第十二章 §12.441　三叉平移怎样保住中心

<a id="main"></a>

## 一　让一段频率靠近三次单位根

按字典序把 $\{0,1,2\}^L$ 与 $0\le d<D$ 对应，$s_d$ 为字的数字和。每个字占用[一份真实周期](3-12-shared-denominator-grid.md#main)。选
$$
 u\in\{3(2n+1)/2:n\ge0\}
 \quad\text{最接近 }1/(1.005X),\qquad
 \tau_d=s_d\,u/(3C),\quad \beta_d=0 .
\tag{1}
$$
同一数字和出现多次，对应不同物理层。实现时没有把同一个位置同时分给多个相位。

**命题 12.720（整片矩形的衰减）。** 对[定理 12.716](3-12-shared-denominator-rule.md#main)的 $\mathcal B_X$ 和 $\mathcal P_1$，有
$$
 \mathcal B_X\ll S\,10^{-2L}=o(1),\qquad
 \mathcal P_1=(151/140+o(1))S^{-2}.
\tag{2}
$$

**证明。** (1) 代入[合并公式](3-12-shared-denominator-spectrum.md#main)，在公共地址处得
$$
 z_j=e(-ju/(3C)),\qquad F_j=(1+z_j+z_j^2)^L,\qquad
 |F_j|=|1+2\cos(2\pi u j/(3C))|^L .
\tag{3}
$$
每轮给每个旧字添上 $0,1,2$ 三个可能的末位。故每轮恰乘同一个三项式，各实物副本的权重均为一。[整数证明](../lean/SharedDenominator.lean)也按模三统计了系数。

在 $X\le j/C\le1.01X$，$|uj/C-1|\le0.005+O(X)$。因 $1+2\cos(2\pi/3)=0$，余弦的 Lipschitz 界给出充分大 $b$ 时 $|F_j|\le10^{-L}$。所取 $k/a$ 与 $j/C$ 之比在 $[1/1.01,1.01]$，所有 $t$ 都满足[公共地址条件](3-12-shared-denominator-grid.md#main)。此时 $0<j<C$，既约分母 $C$ 排除本支以外的所有接收端、整数端和目标端。绕数一在截断内达不到该角频率。

移去副本时，这批投影的总能量 $\asymp S$。下界仅用[每组的一条支路](3-12-recursive-lobes-lower.md#main)，上界用[所有支路的地址估计](3-12-recursive-lobes-upper.md#other)。改取稀疏原组只改变 $S$ 的求和范围，$\sum A=1$ 和 $mA\sim S^{-2}$ 仍成立。因此复制后总量 $\ll10^{-2L}S+O(b^{-\infty})$，由 $S\asymp9^L$ 得第一式。

## 二　中心及中心两侧为何不变

在第一阶的整段投影 $\delta=y$ 上只能有 $j=C$，此时 $z_C=-1$，故 $F_C=1$。该段所有 $k$ 都满足公共地址条件。没有旧角阶对应的新读数，由[非倍数角阶估计](3-12-shared-denominator-spectrum.md#main)知其总范数可忽略。第一阶投影的权重在固定正数之间，故这一误差也适用于不加权的 $\mathcal P_1$。

由[原递归首项](3-12-recursive-lobes-band.md#main)，非零偏移仍两两不同，$\sum A^2m=\theta+o(\theta)$，且整数端抽样误差 $O(\beta^s S)=o(\theta)$，其中 $\beta=23/24$。得到 (2) 的第二式。$\square$

把 (3) 的相位再转到整数，三项会同时同向。最近的正位置是 $j/C=3/u\sim3.015X$。单点可能落在格间，[完整谱估计](3-12-shared-denominator-total.md#main)将使用一段包含越来越多整数的区间。

[§12.440　合并公式](3-12-shared-denominator-spectrum.md#main) · [§12.442　斜率范围](3-12-shared-denominator-cone.md#main) · [§11.59　有限实验](3-11-shared-denominator.md#band)
