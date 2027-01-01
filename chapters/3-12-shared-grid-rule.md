# 第十二章 §12.383　非嵌套筛孔周期与中心补偿的三次方代价

<a id="setup"></a>

## 一　把各基点放回同一个角度变量

[上一节的覆盖判据](3-12-mixed-network-limits.md#next)用到了不同基点的非零投影互异。现在允许任意多个基点在同一个非零投影相遇。先给出不依赖交点个数的下界，再构造一组在不同尺度上有不同公共网格的回路，达到下界的量级。

取[逐块原权重有界的返回模型](3-12-sync-rule.md#model)，$0<\alpha<1/3$，$V_*=\mathscr V_R/\sqrt R$。沿用[单平移目标](3-12-relay-harmonic.md#setup)的记号，$r$ 是目标层，$A=cR/4^r\asymp1$，$f$ 是目标绕数。只取第一阶，令
$$
 \rho=1/64,\quad W(x)=(1-|x|/\rho)_+,\quad
 y=\omega/f,\quad t=u^2/(Ay),\quad |y-1|<\rho .
$$
目标位置 $u$ 取同一层中长度有统一正下界的子区间，要求 $1\le t\le2$。例如 $A=5/4$ 时可以取 $6/5\le u\le7/5$。记 $\mathbb E_0$ 为对位置、记录和 $V$ 的平均。

在截断内选一批远处的物理块 $\mathcal B$，层距 $h_B\ge10$，每块可只用部分绕数，甚至只用某些列。选取可以依赖记录、$u,V$，同一列必须整段保留，选择不依赖 $y$ 或下文的合成角。$\mathcal B$ 是确定的候选块集，允许实际选择更少。定义
$$
 \eta=\sum_{B\in\mathcal B}1/h_B .
\tag{1}
$$
两块在同一层时各算一次。对这些列在[移动投影](3-12-relay-packet.md#setup)上的正侧读数先同频相加，记为 $Z_y$。与该节相同，读数已经乘二，去掉了宽度修正。令
$$
 M=\mathbb E_0 |Z_1|,\quad
 \mathcal P=\mathbb E_0\sum_{|y-1|<\rho} W(y-1)^2|Z_y|^2 .
\tag{2}
$$
$\mathcal P$ 包括中心，$M$ 先在每份输入上合并所有补偿，再取绝对值和平均。

<a id="main"></a>

## 二　小幅补偿和完全补偿的价格不同

**定理 12.664（中心振幅的三次方下界）。** 若 $\eta>0$，则
$$
 \boxed{\displaystyle M\ll\eta+(\eta^2\mathcal P)^{1/3}.}
\tag{3}
$$
特别地，当 $M\ge C_0\eta$ 且 $C_0$ 足够大时，$\mathcal P\gg M^3/\eta^2$。这对任意相位分布和任意交叠图都成立。各层不必独立，原权重只需逐块平均有界。

若所有其余列合并后的同一段能量为 $\mathcal P_{\rm rest}$，则
$$
 M\ll\eta+\big[\eta^2(V_*+\mathcal P_{\rm rest}+z^{-2})\big]^{1/3},
 \qquad z=\log_2\sqrt R .
\tag{4}
$$
若 $\eta\to0$ 而 $V_*+\mathcal P_{\rm rest}=O(1)$，最多只能补回 $O(\eta^{2/3})$ 的中心振幅。若补回固定正量且 $V_*=O(1)$，其余列就必须在同一段频率上提供 $\gg\eta^{-2}$ 的能量。

下面的[非嵌套构造](3-12-shared-grid-sharp.md#main)同时保持逐块原权重有界、单行角度均匀和自伴性，在 $\eta\ll M\le1$ 的尺度上达到 $\mathcal P\asymp M^3/\eta^2$。常数没有作最优化。

[§12.382　分段判据](3-12-mixed-network-limits.md#next) · [§12.384　证明](3-12-shared-grid-cost.md#main) · [§11.55　复算](3-11-shared-grid.md#run)
