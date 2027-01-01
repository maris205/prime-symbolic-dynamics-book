# 第十二章 §12.391　三次方代价可以达到

<a id="main"></a>

## 一　直接比较同一个第一阶频率段

在[定理 12.664](3-12-shared-grid-rule.md#main)中取 $\mathcal B$ 为[四个顶点的全部层对](3-12-shared-grid-schedule.md#layers)，只选活动列。取最优权重，记 $\mathcal P_{\ne0}$ 为从 $\mathcal P$ 去掉中心后的量。

**推论 12.672（同阶上下界）。** 一致于 $\xi\le m\le1$，
$$
 M=m+o(m),\quad
 \mathcal P_{\ne0}=\frac27 X+\mathcal R_1+o(m),\quad
 0\le\mathcal R_1\ll m,\qquad
 \mathcal P\asymp\mathcal P_{\ne0}\asymp\frac{M^3}{\eta^2}.
\tag{1}
$$
换言之，即使要求实际在非嵌套周期上生成交叉补偿，仍能达到一般下界的量级。

**证明。** $y=1$ 时只有 $C=1$ 能命中。每个端点的角阶是整数 $H$，故式 (4) 中的[整数平移](3-12-shared-grid-table.md#main)对每列都消去。所有块合计的确定舍入误差小于 $b$ 的任意固定负幂。因此在每个目标位置，$Z_1=m+o(m)$，中心能量为 $m^2+o(m^2)$。

非零偏移只取第一阶和正侧，不含余弦因子，不加高度权重。对[主峰求和](3-12-shared-grid-total.md#peaks)，只需将 $W(s/G)^2=1+O(S/G)$ 代入，故主项为 $XQ_1=2X/7$。同节的余项证明仍适用，因 $y$ 在固定邻域，位置换元的雅可比和谱权重都有正的上下界。限制到本段不会放大谱范数超过固定倍数。中心化误差的平方和给出 $\mathcal R_1$。最后 $X/m=(m/\xi)^2\ge1$，$\eta\sim4\xi/5$，得到 (1)。$\square$

<a id="regimes"></a>

## 二　完整方差的三个尺度

由[完整方差公式](3-12-shared-grid-total.md#main)可读出三个不同的结果。以下 $\mathcal Q$ 取[四网格最优系数](3-12-shared-grid-weights.md#compare)。

| 补偿振幅 | 完整归一化方差 |
|---|---|
| $m=1$ | $V_*\sim C_c\mathcal Q\,b^2/T^2$，六个指定中心全部抵消到舍入误差，但方差发散 |
| $m=\lambda\xi^{2/3}$，$\lambda>0$ 固定 | $V_*-V_{\rm base}\to C_c\lambda^3\mathcal Q$ |
| $\xi\le m=o(\xi^{2/3})$ | $V_*-V_{\rm base}=o(1)$，第一阶中心仍然存在 |

更精确地，若 $m/\xi\to\infty$，则 $V_*-V_{\rm base}\sim C_c\mathcal Q X$。因此在此范围中，补偿反而增加了完整方差。$m=O(\xi)$ 时，抽样余项与中心带来的节省可能同阶，式 (1) 不判断完整方差的变化符号。以上结论没有将技术性的 $\mathcal P$ 误作 $V_*$。

<a id="allocation"></a>

## 三　为什么恰好按层距倒数分配

在[所选预算](3-12-shared-grid-table.md#setup)内把 $a_j$ 改为任意非负份额，仍令 $a_j w_j=1/(jb)^2$，份额为零的项略去。由 Hölder 不等式，
$$
 \left(\sum_j a_j\right)^3
 \le \left(\sum_j (jb)^2a_j^3\right)
       \left(\sum_j\frac1{jb}\right)^2 .
$$
等号要求 $a_j$ 正比于 $1/j$。因此对这一宽度约定，$\sum a_j^2/w_j$ 的极小值恰为 $X$。一般下界不需要这条宽度约定。这里的最优化只解释构造为什么选取这样的尺度分配。

[§12.390　方差](3-12-shared-grid-total.md#main) · [§12.392　远层重排的比较](3-12-shared-grid-compare.md#main)
