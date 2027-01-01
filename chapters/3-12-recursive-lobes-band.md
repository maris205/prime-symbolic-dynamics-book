# 第十二章 §12.431　实际第一阶频段可以整体趋零

<a id="main"></a>

## 一　先合并，后平方

**定理 12.710（第一阶的精确首项）。** 令 $S^{-2}\le\theta\le1$。对[整个第一阶投影](3-12-recursive-lobes-rule.md#main)，一致有
$$
 \mathcal P_1=\sum_{i,g}A_i^2\left(\int J_{m_i}^2-1\right)
                 +o(\theta)
             =(151/140+o(1))\theta .
\tag{1}
$$
任一更窄的子带，即使宽度随高度改变，能量也不超过此值。结论针对实际列的面积平均。

**证明。** 在第一阶，$q=fC/G$ 的正角阶必须满足 $k=ay$。空间指标必须为 $j=C$，因为 $kj/G=y$。目标块在本段只有中心 $-1$。绕数一的角阶达不到 $fy$。由[列角公式](3-12-recursive-lobes-table.md#read)及[递归](3-12-recursive-lobes-product.md#main)，每组的理想读数只剩
$$
 y=1+vP/G_i,\qquad |v|\le2m_i-2,\qquad A_i\widehat J_{m_i}(v).
\tag{2}
$$
先合并本组全部命中项即可，消去以前不同组即使同频也不影响这一等式。在 $v=0$ 处 $\sum A_i=1$，正好消去目标。非零 $v$ 的绝对值小于最小筛孔，$P$ 与 $G_J$ 互素，故分母恰是 $G_i$。固定 $i$ 的不同组有互素的 $P$，每个都大于所有 $2m_i$，故非零偏移两两不同。这些项一律处在 $|y-1|\le G_i^{-1+o(1)}$ 内。于是平方求和得到 (1) 首项。[包络常数](3-12-recursive-lobes-product.md#constant)和[振幅分配](3-12-recursive-lobes-grid.md#sizes)给出第二式。

<a id="actual"></a>

## 二　所有非理想角阶也要计入

每类的前缀偏差 $O(b)$。在 $j=C$ 用分部求和，均值读数的舍入误差每项 $O(b C/G)$，本段每类至多 $O(a)$ 项。按范数求和，多项式个类的合计仍小于 $b$ 的每个固定负幂，以下记为 $O(b^{-\infty})$。

中心化项的不同细类和不同物理块独立，故按方差相加。每个接收类用[任意权重界](3-12-recursive-lobes-sampling.md#main)，每项的模方期望至多 $O(A/G)$。本段合计 $O(A/C)$，因 $C\gg 2^{b/4}$，全加仍为 $O(b^{-\infty})$。

整数端不能使用这一最后的节省。这里 $j=1$，$k\asymp G$，权重 $(k/G)^{-3/2}\asymp1$。可直接用[地址估计 (3)](3-12-recursive-lobes-energy.md#main)和 $d=s$，所有整数端的方差合计
$$
 \ll\sum_{i,g}\sqrt{A_i/m_i}\,\beta^s+O(b^{-\infty})
 \ll \beta^s/\sqrt\theta+O(b^{-\infty})=o(\theta).
$$
最后使用 $S\asymp\log b$ 及 $\theta\ge S^{-2}$。两块合并没有漏掉地址，因 $|y-1|<1/64$ 时 $1<\sqrt{5ty/4}<2$。这些估计证明了 (1)。$\square$

这一步用到了接收端的空间指标 $C$。若改为允许附近的所有空间指标，项数也会增长，单项上的 $1/G$ 无法给出相同的总节省。

[§12.430　原权重](3-12-recursive-lobes-budget.md#main) · [§12.432　完整方差分解](3-12-recursive-lobes-upper.md#main) · [§11.58　复算](3-11-recursive-lobes.md#run)
