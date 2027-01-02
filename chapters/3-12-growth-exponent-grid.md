# 第十二章 §12.476　为后层让出空间时旧表怎样改变

<a id="main"></a>

## 一　同一条日程上的两个增长量

取 $r=4^\ell$，$b=\log_2r$，$R=5\cdot4^r/(4c)$。沿用[原前缀与记忆](3-12-recursive-lobes-grid.md#main)的 $I=b^{40}$、$J=b^{42}$、$G_i$、$H_i=\log_2G_i$、$f=2^rG_J$。固定 $0<\beta<1$，规定
$$
 L=\lfloor\beta\log_3(\log b)\rfloor,\quad D=3^L,\quad
 i=I,I+D,\ldots\le J-D+1,\quad
 g\in[b/4,b/2]\cap4\mathbb Z .
\tag{1}
$$
不带下标的对数是自然对数。$D$ 包括原件。每组给每个接收素数 $C$ 留出至多 $D-1$ 个后层。取 $G=G_i$，
$$
 P_l=G_{i+l}/G,\quad M_l=P_lG,\quad
 a_l=M_l/C,\quad q_l=fC/M_l,\quad 0\le l<D.
\tag{2}
$$
层距为 $\lfloor\log_2 a_l\rfloor$ 和其下一层，各一块。原件 $l=0$。候选编号先于记录确定。

**引理 12.754（变步长日程）。** 取
$$
 S=\sum_{i,g}H_i^{-1},\quad A_i=(SH_i)^{-1},\quad
 \theta=S^{-2},\quad m_i=\lfloor\theta/A_i\rfloor,\quad X=(64 S)^{-1}.
$$
则
$$
 S\sim\frac{\log b}{8D},\qquad
 \sum_{i,g}A_i=1,\qquad m_i\sim H_i/S,\qquad A_i m_i\sim S^{-2}.
\tag{3}
$$
原件和[整组根复制](3-12-shared-denominator-grid.md#columns)的逐块原权重均有统一上界。未添加后层时 $\mathcal P_1\sim151/(140 S^2)$，$V_*\asymp S$。

**证明。** 因 $H_i\sim ib$，等差子列上的调和和为 $(2+o(1))\log b/D$，所用 $g$ 有 $(1+o(1))b/16$ 个，得 (3)。$S$ 趋于无穷，$A_i\ll b^{-41}$，故取整误差一致可忽略。不能同时保留原有的 $S\asymp D^2$。

各 $i$ 预留的前缀段互不相交。固定前缀时，起始层距相对于 $\lfloor H_{i+l}\rfloor-g$ 的误差至多一，而 $g$ 间隔四。相邻前缀的接收层距相隔 $\asymp b$，整数端避开这些层对。层距均为 $O(b^{43})$，沿用[物理记忆覆盖](3-12-shared-denominator-grid.md#main)可得 $M_l$ 整除该对两块的周期，亦整除 $f$。不同 $r$ 的预留区间分离。

旧表取[递归相位](3-12-recursive-lobes-table.md#main)和[分层抽样](3-12-recursive-lobes-sampling.md#main)。每块的预算来自 $S\sqrt\theta=1$ 及每级衰减 $(23/24)^{l-1}$，见[原权重证明](3-12-recursive-lobes-budget.md#main)。这里的增长指数 $\beta$ 与旧文记作 $\beta$ 的常数 $23/24$ 分开。对整表复制，$\log P_l=O(bD)$，故每支搬移及非倍数阶的代价
$$
 O\!\left(\sqrt A\,[b^{3/2}+\log^3(2P_l)]\right)
$$
在同一块的 $O(b)$ 支相加后仍为 $o(1)$，见[根表预算](3-12-shared-denominator-budget.md#main)。各组总和只用 $\sum A_i=1$、$\sum A_i^2m_i\sim S^{-2}$ 和 $(23/24)^{\lceil48\log b\rceil}S=o(S^{-2})$。代回[第一阶计算](3-12-recursive-lobes-band.md#main)与[完整上下界](3-12-recursive-lobes-trade.md#main)得最后两式。$\square$

## 二　允许的跨层相关

后文允许全部接收分母同时复用。对于各组的 $C_1^+$，预留的后层编号至多 $d$ 个。可在其物理周期内任意选列，全部同绕数列均须计入。相位可依赖整张旧表和筛除记录。给定记录与 $V$ 后，$q_l U+\phi_s$ 模一均匀。位置光滑条件、[分条双射](3-12-dual-rule.md#model)与[自伴接合和紧预解式](3-12-merge-return.md#operator)不变。任意选列时，逐块原权重有界是定理的假设。

[§12.475　结论](3-12-growth-exponent-rule.md#main) · [§12.477　实际负相关](3-12-growth-exponent-negative.md#main)
