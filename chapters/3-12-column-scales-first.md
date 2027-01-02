# 第十二章 §12.451　保护已经抵消的第一阶

<a id="main"></a>

## 一　一个逐格的充分条件

设同一原支的新增份数为 $B_0=b^{O(1)}$，都在可用日程内，记各格的新增乘子为
$$
 Q_l(k)=\sum_{h'}e(k\eta_{h',l}).
$$
在 $\delta=y$ 的第一阶带，$j=C$，$|k/a-1|<1/64$，每份都有公共地址。这里先取条件于平移参数的估计，参数与旧样本独立，允许各格、各份之间相关。

**引理 12.730（载频附近的一阶零点）。** 若每格在上述频带上满足
$$
 |Q_l(k)|\le G^{o(1)}\,|k-a|/a ,
\tag{1}
$$
则新增波在第一阶带中的谱范数为 $O(b^{-\infty})$，从而
$$
 \mathcal P_1=(151/140+o(1))S^{-2}.
\tag{2}
$$

**证明。** 中心化读数用[逐格任意权重界](3-12-column-scales-budget.md#main)。每项模方期望 $O(A/G)$，整段有 $O(a)$ 阶，合计每格每份 $O(A/C)$。按范数加总，因 $C\gg2^{b/4}$ 仍可忽略。分类舍入及根表误差由[实际读数估计](3-12-shared-denominator-spectrum.md#main)和[原第一阶证明](3-12-recursive-lobes-band.md#actual)控制。

[格内均值](3-12-column-scales-budget.md#mean)满足
$$
 |b_l(k)|\le G^{o(1)}/(1+|k-a|).
$$
确实 $|K-a|\le G^{o(1)}$，靠近载频用积分质量界，远处在 $k\pm K$ 分部积分。乘 (1) 后每项至多 $G^{-1+o(1)}$，求平方和仍为 $G^{-1+o(1)}$。在此频带内加权与不加权范数等价。最后由[原递归首项](3-12-recursive-lobes-band.md#main)和 $\sum A^2m\sim S^{-2}$ 得 (2)。$\square$

## 二　为什么每个尺度占两份

[成对的平移](3-12-column-scales-grid.md#law)对格 $l$ 给出
$$
 Q_l(k)=2\cos(\pi k/(2a))\sum_{h<N}e(k\beta_{h,c_l}).
\tag{3}
$$
这里 $a$ 不必是整数。因 $|\cos(\pi k/(2a))|\le\pi|k-a|/(2a)$，(1) 成立。在 $k/a$ 趋零的频带中，同一余弦又趋于一。这让低角阶的响应得以保留。

[§12.450　逐格预算](3-12-column-scales-budget.md#main) · [§12.452　交叉项](3-12-column-scales-response.md#main)
