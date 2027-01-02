# 第十二章 §12.448　逐列选择接收尺度的非自治返回

<a id="main"></a>

## 一　负相关能累积多远

[上一节](3-12-shared-denominator-limits.md#next)把问题留在对数级新增质量。现在同一层里的不同列能读到不同尺度，同一次筛除的记录会在后续各层重复使用。我们分别计算新旧波的交叉项与合并后的模方。即使交叉项为负，新波本身的模方和别处的增幅仍须支付。

沿用[稀疏原组](3-12-shared-denominator-grid.md#main)，$0<\alpha<1/3$，$S\to\infty$，$\theta=S^{-2}$，$X=1/(64S)$，$N=\lfloor\log_2 S\rfloor$。保留原表，每组检测 $C=C_1^+$。记 $\mathcal M_{\rm add}$ 为[按分母累计的新增列比例](3-12-shared-denominator-mass.md#main)，$V_*=\mathscr V_R/\sqrt R$，$\mathcal P_1$ 为[第一阶整段能量](3-12-recursive-lobes-rule.md#main)。

**定理 12.727（对数级的响应与线性门槛）。** 在上述日程上，有以下结论。

1. 存在逐列分配尺度的非自治返回，满足逐块原权重平均有界、单行角度均匀、可逆保面积、自伴接合及紧预解式。每组写 $a=G/C$、$T=\lfloor aX\rfloor$。在公共地址有效的旧投影上，对 $2T\le k\le(N+1)T$，新增匹配读数相对原读数的条件平均乘子为 $-\cos(\pi k/(2a))$，一致趋于 $-1$。这里先按[实际列误差](3-12-column-scales-budget.md#main)还原到同一张旧表。这个构造满足
$$
 \mathcal M_{\rm add}=4N+o(1),\quad
 \mathcal P_1=(151/140+o(1))S^{-2},\quad
 V_*\asymp S N^2 .
\tag{1}
$$
2. 在[更宽的逐列模型](3-12-shared-denominator-mass.md#main)中，允许新相位依赖整张旧表，仍有
$$
 \boxed{\displaystyle V_*\gg\frac{S}{1+\mathcal M_{\rm add}} .}
\tag{2}
$$
特别地，$\mathcal M_{\rm add}=O(\log S)$ 时 $V_*\gg S/\log S$。仅要 $V_*=O(1)$ 就需要 $\mathcal M_{\rm add}\gg S$。若要求 $V_*=o(1)$，必须有 $\mathcal M_{\rm add}/S\to\infty$。

## 二　哪些条件可以放宽

[相位分格](3-12-column-scales-grid.md#main)给出实际返回。[条件响应](3-12-column-scales-response.md#main)有连续和二进两种排法，[低阶回升](3-12-column-scales-variance.md#main)解释 (1)。另一个[确定性构造](3-12-column-scales-deterministic.md#main)直接压低多个区间的读数，无需先取新增平移的平均。

(2) 用到旧样本的分层结构，没有要求新增响应继续使用它。关键是[按斜率合并非负核](3-12-column-scales-kernel.md#main)，在接收质量增长时同步扩大测量范围。[正测度放松](3-12-column-scales-relax.md#main)则讨论只测旧投影时能否达到这个量级。一般长记忆返回的四次根问题仍然开放。

把连续密度放入一个新筛孔的[独立列](3-12-column-scales-round.md#main)，旧锥的上界仍能保留，但[非倍数角阶](3-12-column-scales-leak.md#main)使原权重失控。这一步给出了后续构造必须避开的具体排法。

[§12.447　出发点](3-12-shared-denominator-limits.md#next) · [§12.449　筛除分配](3-12-column-scales-grid.md#main) · [§11.60　图与复算](3-11-column-scales.md#figure)
