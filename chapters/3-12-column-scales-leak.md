# 第十二章 §12.461　旧锥已小，非倍数角阶却变大

<a id="main"></a>

## 一　一个新空间指标已经足够

**命题 12.740（独立排列的代价）。** 对[上节的独立抽样](3-12-column-scales-round.md#sample)，取各组新抽样彼此条件独立。逐块原权重不再有统一上界，完整方差满足
$$
 V_*\gg\sum_{i,g} T A_i C_1^+\gg T\,2^{b/4}.
\tag{1}
$$

**证明。** 仍条件于旧表。对 $P\nmid k'$，每个活动列的根平均为零，且指数模为一。各列独立，所以在任意 $j$ 上，新活动支的读数恰有
$$
 \mathbb E_0 Z'_{k',j}=0,\qquad
 \mathbb E_0|Z'_{k',j}|^2=\frac{n_0}{M^2}=\frac B M .
\tag{2}
$$
先取 $k'=1,j=1$。短周期重复到物理周期后，空间频率仍为 $1/M$。绕数一与 $q'$ 对 $U$ 正交。只留正侧，按[原权重](3-12-sync-rule.md#model)该块已经支付 $B\sqrt M/4$，随组号增大无界。

完整谱还要求实际地址有效。仍用 $j=1$，取
$$
 Pa/C\le k'\le1.01Pa/C,\qquad P\nmid k'.
\tag{3}
$$
这时 $(k'/(Pa))/(j/C)$ 在 $[1,1.01]$，两块恰有一块有效，所有 $t$ 都成立。有 $\asymp Pa/C$ 个角阶，$\delta=k'/M\asymp C^{-2}$。角频率 $k'q'$ 不能与本支旧表重合，其他原分母不能进入比值 $1/C$，绕数一也无法到达。不同组由既约分母分开。因而仅用正侧和 (2)，一组已有
$$
 \gg (Pa/C)\,C^3\,B/M=B C
$$
量级的贡献。所有检测项都在[完整截断](3-12-long-memory-rule.md#formula)中，位置相位为常数，去宽度误差可忽略。用 $B\asymp TA$ 及 $\sum A=1$ 得 (1)。$\square$

## 二　哪一步需要换掉

同一个新素数 $P$ 使[旧投影上的离散误差](3-12-column-scales-round.md#sample)只有 $O(BC/P)$，却开放了约 $P$ 倍的角阶。若根编号独立，额外的角阶刚好用掉这一节省。原来的[完整根组](3-12-shared-denominator-budget.md#main)能控制非倍数角阶，但要求许多列按同一相位成组读取。把独立列直接捆成完全相同的根组，将失去[独立列方差公式](3-12-column-scales-round.md#sample)所用的取样数量。两种估计不能直接同时套用。

[§12.460　离散抽样](3-12-column-scales-round.md#main) · [§12.462　下一步](3-12-column-scales-limits.md#main)
