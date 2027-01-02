# 第十二章 §12.485　全部点数档共用同一份谱能量

<a id="main"></a>

## 一　让新增离散点自身支付对角项

**定理 12.763（指定分母的合并下界）。** 在[双坐标检验](3-12-growth-exponent-lift.md#cone)中，按[邻域尺度](3-12-growth-exponent-shift.md#main)取 $Y_0=K_3d_+H/S$，$H=K_2\log^2(2d_+)$。即使保留全部允许的跨层相关，也有
$$
 \mathcal E_C\gg Y_0^{-1}.
\tag{1}
$$

**证明。** 固定一组、位置和各表。对[选出的子表](3-12-growth-exponent-peak.md#main) $\sigma_i$，取 $R_i=K_5n_i$，$n_i=2^i$，以此代替[斜率核](3-12-growth-exponent-kernel.md#main)的 $R_0$。因 $n_i\ll d_+^2(1+H)^8$，有 $R_i\le b^2$。记全权为 $\Pi_i$，去掉低角阶、只留正角侧并删去 $C\mid j$ 的权为 $P_i$，其支撑包含于检验锥 (3)。令
$$
 H_i'=\sum_{k,j}\Pi_i|\widehat{\sigma_i}|^2,\qquad
 I_i=\Re\sum_{k,j}P_i\overline{\widehat{\sigma_i}}\,\widehat\lambda .
$$
这个 $H_i'$ 是核内积，和前缀对数无关。全核物理上非负，且每个选中的原子都在右因子中。故
$$
 \Re\sum_{k,j}\Pi_i\overline{\widehat{\sigma_i}}\,\widehat\lambda
 \ \ge H_i'\ \ge c R_i\|\sigma_i\|/N_* .
\tag{2}
$$
最后一步保留质量为 $1/N_*$ 的每个原子与自身的配对。这里必须在真实的两个坐标上等分。

扣掉低频的损失，由[核衰减](3-12-growth-exponent-kernel.md#main)式 (2) 和[邻域计数](3-12-growth-exponent-peak.md#main)式 (2)，至多 $O(n_i\|\sigma_i\|/N_*)$。在仍保留两侧时，筛出 $C\mid j$ 的核正好是 $\mathcal K_1$ 沿 $h/C$ 平移的平均。这次损失至多
$$
 O\!\left(R_i(\epsilon+o(1))\|\sigma_i\|/N_*\right).
$$
先按核和计数界选小 $\epsilon$，再按前两节确定常数，最后取 $K_5$ 充分大。两项合计不超过 $H_i'/2$。同时变号的共轭对称给出 $I_i\ge H_i'/4$。这一步只对选中的原子作测试，右侧仍是**全部同频读数之和**。

## 二　一个频率不能重复计费

取 $w_i=N_*/(R_i^2Y_0)$，$T=\sum_i w_i H_i'$。由 $P_i\le\Pi_i$ 和 Cauchy，
$$
 T/4\le\sum_i w_i I_i
 \le\sqrt T\left(\sum_{k,j}|\widehat\lambda|^2
                           \sum_i w_iP_i(k,j)\right)^{1/2}.
\tag{3}
$$
对固定 $y=k/a_*$，只有 $R_i\ge y/Y_0$ 才能进入。由斜率支撑 $\delta\asymp y^2$，以及 $\Pi_i\ll1/(N_*Y_0 y)$ 在 $P_i$ 支撑上的界，
$$
 \delta^{3/2}\sum_i w_iP_i(k,j)
 \ll\sum_{R_i\ge y/Y_0}\left(\frac y{R_iY_0}\right)^2
 \le 4/3
\tag{4}
$$
其中最后的 $4/3$ 只界定几何和。它与点数档的数量无关。故 (3) 括号内至多为常数乘单组在该锥内的原权重能量。

由 (2)，
$$
 T\gg \frac1{Y_0}\sum_i\frac{\|\sigma_i\|}{n_i}.
$$
当 $T=0$ 时这一项也为零。否则在 (3) 平方后约去 $T$。由[选点总量](3-12-growth-exponent-peak.md#main)式 (1) 取平均，单组能量至少为常数倍的 $A/Y_0$。最后用 $\sum A_i=1$ 即得 (1)。$\square$

所有抽样外的辅助尺度只用来选测试向量。把这些尺度平均掉并不改变实际谱。因 $Y_0$ 至多按 $b$ 的固定幂增长，[恢复真实高度权](3-12-growth-exponent-lift.md#cone)的误差为 $o(1/Y_0)$。这证明了[定理 12.753](3-12-growth-exponent-rule.md#main)。

[§12.484　邻域选择](3-12-growth-exponent-peak.md#main) · [§12.486　临界范围](3-12-growth-exponent-limits.md#main) · [有限算术的 Lean 核验](../lean/GrowthExponent.lean)
