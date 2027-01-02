# 第十二章 §12.558　把整数补偿与抽样代价分开

<a id="main"></a>

## 一　理想值不变，保留哪一部分误差

沿用[完整谱的划分](3-12-odd-scale-rule.md#main)，记 $\mathcal I,\mathcal F$ 分别为 $z=\delta f/|\omega|$ 是正整数、非整数时的能量。把实际奇分母端换成[虚表的理想项与中心化项](3-12-sector-joint-budget.md#main)。记 $E_{\rm I},E_{\rm F}$ 为只有这些奇分母中心化项时的两部分能量。

**命题 12.837（整数行的分解）。** 采用第 12.550 节的日程。不同标签、支路、细类和颜色的随机树条件独立，同色复用。设整数与奇分母接收端都关闭的基准表，在所选 $(a,d)$ 以外的整数空间能量为 $E_{\rm tail}$。有
$$
 \begin{aligned}
 \mathcal I={}&E_{\rm tail}
 +\sum_{(a,d)\in\mathcal R} W_{ad}
 \sum_{(i,g)\mapsto(a,d)}A_i^2\left(\int_0^1J_{M_i'}^2-1\right)
 +E_{\rm I}+O(S^{-4}),\\
 \mathcal F={}&E_{\rm F}+O(b^{-\infty}).
 \end{aligned}
\tag{1}
$$
对 $\mathcal R=\mathcal R_P$，$E_{\rm tail}\asymp P^{-1/2}\log P$，第二项为 $\asymp\sigma^{-2}$。

**证明。** 每条奇分母支路的理想空间行只有 $j=dC$，在所有需要补偿的偏移 $y=a+n/G$ 上，原来的两个位置符号和包络系数不变。故[逐轮恒等式](3-12-odd-scale-crt.md#main)仍把 $U_s$ 化为 $U_0$。不同组的非零偏移不相撞。每个已选标签的中心由 $\sum A_i=1$ 补上，平滑位置误差和高空间尾可忽略。按[原来的 Parseval 计算](3-12-odd-scale-integer.md#main)，确定部分就是前两项，$\int J_{M_i'}^2\asymp M_i'$。这里仅改变标签列表，不使用列表必须为正方形的条件。

整数端自身的中心化误差按[单类地址上界](3-12-odd-scale-budget.md#main)合计为 $O(S\beta^s)+O(b^{-\infty})=O(S^{-4})$。普通整块的 $z$ 是 $f$ 的正整数倍。不同树的中心化项在条件期望中两两正交，也与确定项正交。对同色扇区必须先按[扇区公式](3-12-sector-joint-spectrum.md#main)合并。最后处理从理想位置到物理列的范数误差。即使允许任意扇区分组，(1) 仍可使用。确实，对任意分组 $w_j\le1$，故[地址上界](3-12-sector-joint-address.md#main)使单类中心化能量至多为 $O(A_iH^2)$，全部保留项的范数至多 $\exp(O(b))$。另一方面，舍入与搬动的逐阶费用乘角阶尾后，每支得到 $G_i^{-1/2+o(1)}$ 的能量界。高空间尾更小。$G_i\ge 2^{c_0 b^{41}}$，因此它们与保留项的交叉项仍为 $O(b^{-\infty})$。位置平滑误差只在确定项内部计算，无须用它乘任意分组的范数。

基准表对每对实际角阶、空间指标，在给定高度只读一层的至多两块。$ad\le P$ 的读数全在中心区域，未选部分按[乘积求和](3-12-sector-joint-plan.md#main)给出上界。反向只取 $P<ad\le2P$，也都在中心区域，得同阶下界。一般列表中漏掉的 $ad\le P$ 项也都以各自的 $W_{ad}$ 计入 $E_{\rm tail}$。$\square$

在 (1) 中，恰好落在理想偏移上的中心化读数也被计算。证明依赖独立树的零条件均值，未假设实际频率互不相同。

[§12.557　单行方差](3-12-sector-joint-variance.md#main) · [§12.559　合计能量](3-12-sector-joint-balance.md#main)
