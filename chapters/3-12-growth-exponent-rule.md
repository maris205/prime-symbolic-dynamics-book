# 第十二章 §12.475　后层数量与旧表规模同时增长

<a id="main"></a>

## 一　跨过三分之一以后

[上组的估计](3-12-root-strata-limits.md#next)把各组能靠近旧角的新增质量合计为 $O(1+d^2)$。若后层数 $d\asymp(\log b)^\beta$，旧表归一化量随之降到 $S\asymp(\log b)^{1-\beta}$，于是 $S/d^2$ 在 $\beta=1/3$ 处改变行为。这个计算忽略了一件事。新列在真实物理周期内也是离散点，每个点都能在正核中与自身配对。

固定 $0<\alpha<1/3$、$0<\beta<1$，记 $V_*=\mathscr V_R/\sqrt R$。在[新日程](3-12-growth-exponent-grid.md#main)中每个指定分母 $C=C_1^+$ 至多用 $d$ 个后层，$d_+=\max(1,d)$。保持旧表、[逐块原权重](3-12-sync-rule.md#model)、单行角度均匀和自伴接合。不同列、根和后层可任意相关。

**定理 12.753（分数空间模与增长指数）。** 将角坐标和空间坐标同时取根，记 $\mathcal E_C$ 为[指定支路的正侧锥](3-12-growth-exponent-lift.md#cone)按组相加的能量。先合并所有命中的波再平方。若没有未计入的支路进入这些投影，则
$$
 \boxed{\displaystyle V_*\gg \mathcal E_C\gg
       \frac{S}{d_+\log^2(2d_+)} .}
\tag{1}
$$
这里 $C$ 随组改变。用满后层时，(1) 给出
$$
 \mathcal E_C\gg
     \frac{(\log b)^{1-2\beta}}{(\log\log b)^2}.
\tag{2}
$$
因此即使只看指定支路，在 $1/3<\beta<1/2$ 仍然发散。[证明](3-12-growth-exponent-bound.md#main)不使用另一条未改动的旧支路、目标倍角或绕数一的背景。

## 二　三个不同的问题

| 检测对象 | 结论 |
|---|---|
| 一段旧矩形 | [三叉返回](3-12-growth-exponent-negative.md#main)能产生持续的负交叉项。$\beta>1/3$ 时，该矩形和整个第一阶都能趋零。 |
| 指定分母的可见空间模 | [双坐标取根](3-12-growth-exponent-lift.md#main)保留短表漏掉的分数指标。用满后层且 $\beta\ge1/2$ 时，(2) 不再给出一致正下界。 |
| 完整计数方差 | 保留原目标且[整数端总活动质量](3-12-growth-exponent-target.md#main)有界时，对所有固定 $0<\beta<1$ 都有 $V_*\gg1$。若只调整 $C_1^+$，还有[另一支更强的下界](3-12-growth-exponent-fixed.md#main)。 |

因此 $1/3$ 是旧估计的界限。新估计中的 $1/2$ 也还不能认作动力系统的临界指数。这里所有高度结论都针对预定的稀疏高度窗。

[§12.474　起点](3-12-root-strata-limits.md#next) · [§11.62　实验](3-11-growth-exponent.md#figure) · [§12.476　日程](3-12-growth-exponent-grid.md#main) · [§12.486　范围](3-12-growth-exponent-limits.md#main)
