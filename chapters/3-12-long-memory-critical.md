# 第十二章 §12.295　临界宽度下的斜率分离

<a id="main"></a>

## 一　先排除低角阶

**命题 12.574（临界宽度）。** 在[增长记忆模型](3-12-long-memory-rule.md#model)中，$\alpha=1/3$ 时仍有 $\mathscr V_R/N\gg1$，不限制绕数商。

**证明。** 这时 $p=1/2$。选充分大的固定 $A_0$，令 $A_0\le A<4^{L_0}A_0$，按[引理 12.571](3-12-long-memory-sift.md#main)取 $\beta=2/5,\ Z=A^{2/5}$。所有比较均在乘回 $2A^{-3/2}$ 以前进行。目标向量按 $u^2du$ 积分的能量为 $\asymp A/\log A$。取 $N$ 充分大，使截断内所有周期的最小素因子 $P_*$ 大于 $2A$。

若 $2\le k<P_*$，同频要求 $D\mid M'$ 且 $k\mid DJ+a$。因此 $k<Z$ 无贡献。对给定的 $k,s,B'$，准许的 $J$ 在模 $k$ 的同一类，数目至多 $1+A/k$，且全部读取同一 $j'\bmod M'$。

<a id="large"></a>

## 二　大角阶由单个斜率控制

由[分部估计 (3)](3-12-long-memory-width.md#ibp)，对 $A^{7/10}<k<P_*$ 的交叉积分绝对值求和至多得
$$
 C\sum_{k>A^{7/10}}\frac{A}{k^2}(1+A/k)
 \ll A^{3/10}+A^{3/5}.
\tag{1}
$$
对 $k\ge P_*$，固定 $J$ 后再用同一估计，最后求和 $O(A)$ 个 $J$，代价为 $O(A^2/P_*)=o_N(1)$。这里和下文每个 $k$ 只有有界多个候选块。

<a id="middle"></a>

## 三　中间角阶要比较一组斜率

对 $A^{2/5}\le k\le A^{7/10}$，先固定 $A_0$，按[相位差 (1)](3-12-long-memory-width.md#main)舍去余项。总误差是 $o_N(1)$，因为 $k,J$ 的数目由 $A_0$ 控制，每个 $k,J$ 的振幅绝对值在 $s$ 上由 Parseval 和 Cauchy 不等式一致可和。

对每个 $s$，将准许的 $J$ 按大小排列。记对应的半格相位因子为 $\xi_J$，其模为一。以 $v=1/u$ 为变量，需估计
$$
 P_s(v)=\sum_J \xi_J e(\lambda_Jv),\qquad
 \lambda_J=-\frac{c^2(k^2h'^2-h^2)}{2X(J+s/M)}.
\tag{2}
$$
因 $h'^2\asymp kX$ 且相邻 $J$ 至少相隔 $k$，相邻斜率之差至少为常数乘 $k^4/A^2$。在候选块的活动区间 $I$ 上展开模方，对每个非对角项用 $O(|\lambda_J-\lambda_{J'}|^{-1})$ 积分，按指标距离求调和和，得到
$$
 \int_I |P_s(v)|^2\,dv\ll
 \frac Ak\left(1+\frac{A^2\log A}{k^4}\right).
\tag{3}
$$

沿用[前节的振幅](3-12-long-memory-width.md#ibp)。由目标的函数值和一阶导数平方和有界，积分 $\partial_v\|F_s\|_2^2$ 再对 $s$ 求和，得 $\sum_s\sup_I\|F_s\|_2^2\ll1$。同时 $\sum_s\int_I\|G_s\|_2^2dv\ll1$。对 $\sum_s\int_I v^{-4}P_s\langle G_s,F_s\rangle\,dv$ 先在 $v$ 上再在 $s$ 上用 Cauchy 不等式，故每个 $k$ 的总代价至多为
$$
 C\sqrt{A/k}\left(1+\frac{A\sqrt{\log A}}{k^2}\right).
$$
求和得 $O(A^{17/20}+A^{9/10}\sqrt{\log A})=o(A/\log A)$。第一项用角阶上端，第二项用下端。

先选 $A_0$ 足够大，使这些显式界和 (1) 远小于目标能量，再选 $N$ 使其余误差也足够小。舍去全部竞争波之和的非负模方，乘回共同权重，得 $\mathscr V_R/N\gg A_0^{-1/2}/\log A_0$。固定此 $A_0$ 即证。$\square$

这完成了[定理 12.569](3-12-long-memory-rule.md#main)的全部下界。在 $p<1/2$ 时，固定角阶间的宽度相位差趋零，(3) 的斜率分离机制不再适用。接下来直接构造能持续相消的频带。

[§12.294　宽度相位](3-12-long-memory-width.md#main) · [§12.296　共用筛孔](3-12-long-memory-pair.md#main)
