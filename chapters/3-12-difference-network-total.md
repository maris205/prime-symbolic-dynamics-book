# 第十二章 §12.420　抵消第一中心后，能量去了哪里

<a id="main"></a>

## 一　逐组分开中心旁瓣

**定理 12.700（完整方差）。** 对[共用列的表](3-12-difference-network-table.md#main)，[定理 12.693](3-12-difference-network-rule.md#main)的式 (2) 一致成立。中心误差按 $V$ 的均方根理解。

**证明。** 使用[完整谱范数](3-12-mixed-network-noise.md#main)。设 $V_0$ 为本组目标窗内保留目标块、其余新增端点改回绕数一相位零的基准。由[常数表求和](3-12-mixed-network-noise.md#background)及第一中心的非零贡献，$V_0\asymp1$。保留层截断、去宽度的误差由[全谱界](3-12-sync-test.md#setup)得，比 $b$ 的任意固定负幂小。以下把这种误差记为 $O(b^{-\infty})$。

在[低空间读数表](3-12-difference-network-coupling.md#main)中，所有非零标签与对应的大分母端逐项抵消，不论是否多重重合。唯一新增的理想项是
$$
 \sum_{i:G_i y\in\mathbb Z}t_i D_\varepsilon(y,t)
       \beta_{F_i}(\varepsilon y).
\tag{1}
$$
在 $y=1$ 所有组相加得到 $\lambda$，基准为 $-1$。其余整数点的包络为零。非整数点不与基准重合，因目标绕数只读整数 $y$，绕数一达不到截断内所需的角频率。

取 $S=b^{160}$。对 $y=1+s/G_i$，$0<|s|\le S$，既约分母为 $G_i$，因为每个筛孔都大于 $S$。更早的网格到不了此点。更晚的 $j>i$ 虽然能到，但 $G_i\mid F_j$，故几何和严格为零。这解释了选择 $F_j$ 时为何要向下取到前一周期的倍数。

设 $U_i=G_i/F_i=1/w_i+O(b^{-\infty})$。一个完整周期上的 Parseval 等式及几何和界给出
$$
 \sum_{0<|s|\le S}|\beta_{F_i}(s/G_i)|^2
 = U_i-1+O(U_i^2/S),\qquad
 |\beta_{F_i}(s/G_i)|\le\min(1,U_i/(2|s|))
\tag{2}
$$
后式取 $0<|s|\le G_i/2$。在中心附近把 $y^{-3/2}|D_\varepsilon(y,t)|^2$ 换成一，误差 $O(S/G_i)$。在 $2,3$ 附近则换成零。支撑内距所有整数超过 $S/G_i$ 的项，由 (2) 得本组范数 $\ll t_i U_i/\sqrt S$，合计 $O(\lambda b^{-36})$，与主项范数 $O(1+\lambda^{3/2}/\xi)=O(b)$ 相乘仍为 $o(\lambda)$。

恢复两侧余弦各自的模方因子 $1/4$ 与高度积分，中心变化为 $C_c(\lambda^2-2\lambda)$。旁瓣增量为
$$
 C_c\sum_i t_i^2(U_i-1)+o(\lambda)
 = C_c\lambda^3/\xi^2+o(\lambda),
$$
因为 $\sum t_i^2\ll\lambda^2/(IT^2)$。这一项全部来自 $0<|y-1|\le S/G_I$，比任意固定的 $z$ 的负幂还窄。

<a id="errors"></a>

## 二　其余角阶、空间模与抽样

记 $x=j'/G$。地址强制 $k/x\asymp\kappa^2$。条件于标签平移后，按[完整谱余项估计](3-12-actual-frequency-total.md#errors)分三项处理。

1. $x\ge1/2$ 时 $k\gg\kappa^2$，每细类按空间周期用 Parseval，再用 $x^{-3/2}$ 求和。每类的谱范数平方为 $O(1/\kappa)$，包括换掉的绕数一列。位置相位在同一细类中只是一个标量。
2. $0<x<1/2$ 时 $k\gg\kappa^2/G\ge G^{1/2+o(1)}$。每阶的确定舍入误差用[前缀估计](3-12-difference-network-budget.md#main)，空间加权平方和至多 $O(L^4\sqrt A)$。再对上述角阶求 $k^{-3/2}$，多出 $O(\sqrt G/\kappa)$。扣掉活动列的绕数一读数也同界。前两项即使对多项式个细类和块用三角不等式，合计仍是 $O(b^{-\infty})$。
3. 低空间的中心化抽样只在整数端出现。$k\gg G$，每标签用 $A_a\sqrt G$ 的界乘 $\sum_{k\gg G}k^{-3/2}$ 得 $O(A_a)$。不同块、不同细类在条件平均下正交，且与条件均值正交。记这一部分谱范数平方的平均为 $\mathcal R$，则
$$
 0\le\mathcal R\ll\sum_i (4t_i+\sum_{C\in\mathcal C_i}A_C)
 \ll\lambda .
$$

解除条件，合并即得所述完整公式。$\square$

取 $\lambda=1$ 时 $V_*\sim C_c/\xi^2$。若 $\lambda/\xi\to\infty$，则 $V_*-V_0\sim C_c\lambda^3/\xi^2$。若 $\lambda=O(\xi)$，完整方差与基准只差 $o(1)$。因此本族里调低中心补偿量也无法令 $V_*\to0$。

[§12.419　抗平移](3-12-difference-network-resistance.md#main) · [§12.421　不依赖相位表的下界](3-12-difference-network-floor.md#main)
