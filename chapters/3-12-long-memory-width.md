# 第十二章 §12.294　真实宽度使后层失去相干

<a id="main"></a>

## 一　检测高度可以固定的情形

**命题 12.573（超临界宽度）。** 在[增长记忆模型](3-12-long-memory-rule.md#model)中，若 $1/3<\alpha<1/2$，则 $\mathscr V_R/N\gg1$，不限制绕数商。

**证明。** 在[共同位置](3-12-long-memory-bands.md#position)取充分大的固定 $A_0$。以下推导先允许 $p\ge1/2$。取后层角阶 $k\ge2$ 和物理块 $B'$，写 $h=h_B,\ h'=h_{B'}$。它只在 $X'\le kuX<2X'$ 的子区间参与。给定 $k$，整个 $u$ 区间只遇到有界多个块，且 $X'\asymp kX$。设 $v=1/u$。相同频带上的宽度相位差为
$$
 \Psi(v)=\Delta_{B',k,\delta}-\Delta_{B,1,\delta}
 =-\frac{c^2(k^2h'^2-h^2)}{2X\delta}\,v+\mathcal R(v).
\tag{1}
$$
由[驻相值的 Taylor 展开](3-12-joint-poisson.md#width)，代入 $t=\delta u^2/A$ 即得首项。截断内两个展开参数 $ck^2h'^2/(\delta N^2t)$ 和 $ch^2/(\delta N^2t)$ 均为 $O(N^{2p-2}H^{O(1)})$，对 $v$ 的前两阶导数有相同界。因物理宽度不减，$k^2h'^2-h^2\ge3k^2h'^2/4$。故
$$
 \|\mathcal R\|_{C^2}\ll N^{2p-2}H^{O(1)}\Lambda,\qquad
 |\Psi'|\asymp\Lambda,\quad |\Psi''|\ll\Lambda,\qquad
 \Lambda=\frac{k^{2+2p}X^{2p-1}}{A}.
\tag{2}
$$
这里比较的是余项相对于斜率的大小，无须余项本身趋零。

<a id="ibp"></a>

## 二　一次分部积分同时控制很多列

固定 $k,B'$，从所有准许的 $(s,J)$ 中选取一组。若每个 $s$ 最多出现 $b$ 次，且同一 $s$ 对应的 $j'=\delta M'/k$ 模 $M'$ 一致，则目标与这一组的交叉积分绝对值之和至多为
$$
 C b\,\frac{1+k}{\Lambda}
 \ll b\, A X^{1-2p} k^{-1-2p}.
\tag{3}
$$
这里已经对公共角积分，位置积分带 $u^2du$，尚未乘共同因子 $2A^{-3/2}$。

事实上，不同 $s$ 不会给出同一 $j'\bmod M'$，否则 $\delta$ 之差是 $k$ 的整数倍。每个 $s$ 留一个代表，令 $F_s(v)=D_{B,1,s}(1/v)$，$G_s(v)=D_{B',k,j'}(kX/(vX'))$。由 Parseval，逐点有
$$
 \sum_s(\|F_s\|_2^2+\|G_s\|_2^2)\ll1,\qquad
 \sum_s(\|F'_s\|_2^2+\|G'_s\|_2^2)\ll 1+k^2 .
\tag{4}
$$
导数界来自列相位对位置的一致光滑性和 $kX/X'\asymp1$。内积 $\langle G_s,F_s\rangle$ 乘上 $v^{-4}$ 和常数半格相位后，对 $e(\Psi)$ 分部一次。端点值及振幅的一阶导数积分用 (4) 和 Cauchy 不等式求和，至多损失 $b$ 倍。相位分母及其导数都为 $O(1/\Lambda)$。这就证明 (3)。

<a id="finish"></a>

## 三　超临界时一批代表就够了

现在 $p>1/2$。在检测区间选同一个整数 $J$ 给所有 $s$，于是 $b=1$。由 (3)，全部竞争项与目标的交叉积分之和为
$$
 O\left(A X^{1-2p}\sum_{k\ge2}k^{-1-2p}\right)=o(1).
$$
目标本身的能量为 $\tfrac12\int_{6/5}^{7/5}u^2du$。竞争项之和的模方非负，故乘回 $2A^{-3/2}$ 和[完整展开](3-12-long-memory-rule.md#formula)的常数便得结论。$\square$

当 $p=1/2$ 时，(3) 仍给出 $O(b A/k^2)$，但 $X$ 的衰减消失。此时可以比较多个 $J$ 所产生的相位斜率。

[§12.293　因子代价](3-12-long-memory-cost.md#main) · [§12.295　临界宽度](3-12-long-memory-critical.md#main)
