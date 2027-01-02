# 第十二章 §12.447　下一步要改变同一张表上的哪些列

<a id="main"></a>

## 一　把新增质量换成实际的复制份数

**推论 12.726（稀疏参与的限制）。** 对[逐列响应](3-12-shared-denominator-mass.md#main)，假定一条新增支路只服务一个所测分母。第 $(i,g)$ 组若至多有 $N_{i,g}$ 份新增响应，每份在实际地址上的活动比例平均至多 $K A_i$，$K$ 固定，则
$$
 V_*\ge c S\exp\left(-C K\sum_{i,g} A_i N_{i,g}\right)
\tag{1}
$$
其中 $c,C>0$ 与各份数无关。特别地，若加权平均份数为 $o(\log S)$，则 $V_*\to\infty$。

**证明。** 按列比例求和，$\mathcal M_{\rm add}\le K\sum A_iN_{i,g}$。代入[新增质量下界](3-12-shared-denominator-cost.md#main)并取指数。$\square$

| 新层能做的事 | 已得到的限制 |
|---|---|
| 对旧表作三叉平移 | 第一阶和原检测矩形都趋零，约三倍位置的窄峰使 $V_*\gg 9^L S/\sqrt L$ |
| 每份独立预选一对空间与角度平移 | 允许份数随日程增长，仍有 $V_*\gg S$ |
| 新相位任意读取旧样本，原活动列固定 | $V_*=O(1)$ 至少需要 $\mathcal M_{\rm add}\gg\log S$ |

最后一行没有给出充分条件。若一列同时服务多个旧分母，[计费](3-12-shared-denominator-mass.md#main)包含重数，不能直接解释为互不重叠的列数比例。整表三叉例子在每个所测分母新增 $D-1$ 份，每份比例 $2A+O(b/G)$，故总新增质量 $\sim2(D-1)$，远超过对数门槛。它仍受到第二行的限制。

<a id="next"></a>

## 二　让不同的列接收不同尺度

下一步可先固定旧表，在 $N\asymp\log S$ 个新周期中，允许同一份里的不同列按旧空间位置和旧相位的分位区间选择各自的平移。每个角阶仍要读取同一套列，不能逐频率指定符号。最先需要回答的是下面两个问题。

1. 能否让[多尺度检验](3-12-shared-denominator-cost.md#kernel)中每个尺度都获得与旧对角项同阶的负贡献，并同时控制第一阶和新增角阶？逐列重排之后不再有公共乘子，需重新估计空间短和。
2. 能否将全部接收支路与整数端、目标端放在一起，先做到 $V_*=O(1)$ 且 $\mathcal P_1=o(1)$，再检验 $V_*=o(1)$？只把一个旧矩形降到零已由本组实现，不能用作完整谱的判据。

本组返回利用的是预设的筛孔前缀及辅助分母。尚未从实际多重筛除记录推出这些平移，也没有建立自伴谱和黎曼零点的对应。一般长记忆模型沿稀疏高度子列突破四次根仍开放。

[数值图](3-11-shared-denominator.md#figure)和[程序](../examples/shared_denominator.py)检验有限乘子。[Lean](../lean/SharedDenominator.lean)核验整数命中与三叉系数。预算、抽样下界、正核与完整方差均为书面推导。

[§12.437　主结论](3-12-shared-denominator-rule.md#main) · [§12.443　任意平移](3-12-shared-denominator-fejer.md#main) · [§12.446　逐列响应](3-12-shared-denominator-cost.md#main) · [全书路线图](../roadmap.html#research)

[§12.448　逐列选择接收尺度](3-12-column-scales-rule.md#main) · [§12.457　从对数门槛到线性门槛](3-12-column-scales-bound.md#main)
