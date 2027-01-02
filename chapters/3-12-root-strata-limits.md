# 第十二章 §12.474　逼近连续补偿密度到底要求什么

<a id="main"></a>

## 一　旧波读数与角带质量的区别

在旧锥上得到相近的 Fourier 读数，并不保证一张样本表在角带上也接近连续密度。甚至当每根的概率律都完全正确时，共用随机输入仍能使同一次抽样中的点高度集中。以下给出一个单独的检验。

**推论 12.752（角带分层的原权重代价）。** 取一个后层，$2\le T\le S^2$，$B\asymp TA$。假设物理表的活动掩码在每个循环区间内相对常数比例 $B$ 的计数偏差为 $O(b^p)$，$p$ 固定。均匀随机取 $[G^{.75},G^{.80}]$ 内的二次幂 $W$，若对固定 $K_0\ge1$ 有
$$
 \mathbb E\sum_{D_t(W)\le K_0 T/S^2} p_t\gg B,
\tag{1}
$$
则该后层的[双侧原权重](3-12-root-strata-kernel.md#main)满足 $\mathbb E\mathcal B\gg\sqrt T$。这里没有预设它有界。

**证明。** 用[矩形检验](3-12-root-strata-kernel.md#main)取 $z=K_0T/S^2$。由掩码偏差和分部求和有 $\|r_J\|_\infty\ll b^p J/M'=o(z)$，因为 $\int |L'_J|\ll J$，整张等距网格对 $L_J$ 积分精确。导数界由构造 $L_J$ 的三角和及其导数的 $L^2$ 范数相乘得到。因此式 (3) 的积分项可以吸收。对 $W$ 求平均，由该节式 (5) 得
$$
 z B\ll z^{3/2}\mathbb E\mathcal B/\log G,\qquad
 \mathbb E\mathcal B\gg B\log G/\sqrt z\asymp\sqrt T .
\tag{2}
$$
$\square$

为什么取 $T/S^2$？[连续补偿](3-12-column-scales-relax.md#kernels)在任一角度层 $l$ 上，宽 $1/h'$ 的角区间内至多有 $O(1+AGm_l/h')$ 个旧点。用对应分位数区间计数即可，因 $h'\gg Q_{\rm aux}$。对空间积分后，角核 $B_{h'}$ 和 $|D_{h'}|$ 的卷积上界为 $O(h'/G+Am_l)=O(X_l^2)$，再卷积 $D_{4h}$ 只多付常数。于是连续密度的角边缘至多为 $O(\sum_l T X_l^2)=O(T/S^2)$。因 $T/X_l\ll C$，有 $h'/G\ll X_l^2$。按[空间边缘补足](3-12-column-scales-round.md#sample)取充分大的 $B\asymp TA$，沿角变量均匀补足，再等分到全部根，也不改变这个量级。

若每次抽样的每个所测角带的质量都不超过 $K_3 T/(WS^2)$，则由邻格权重可和，取足够大的 $K_0$ 后 (1) 自动成立。实际上只需正比例的质量符合带有邻格的上界。$T=S^2$ 时，这种逼近已迫使单层预算至少按 $S$ 增长。允许样本聚集以避开 (1)，仍须面对[完整谱下界](3-12-root-strata-bound.md#main)。

<a id="next"></a>

## 二　下一步先检验层数和旧表能否同时改变

首要问题是 $d^2$ 的两次损失能否同时达到。若各层的密集角带在取根后大量重叠，[联合删带](3-12-root-strata-test.md#main)中的长度也许能用实际并集代替各层长度之和。若它们基本不重叠，能否仍在同一批角阶上持续产生负交叉项？

另一个可以直接计算的方向是改变原组间距。将[等差步长](3-12-shared-denominator-grid.md#main)暂取为 $D\asymp(\log b)^\beta$，$0<\beta<1$，仍有 $S\asymp(\log b)^{1-\beta}$。若用满 $d\asymp D$ 个位置，当 $\beta>1/3$ 时已经超出本组的 $d=O(\sqrt S)$ 范围。只比较尺度，形式上
$$
 S/d^2\asymp(\log b)^{1-3\beta}.
\tag{3}
$$
$\beta>1/3$ 时这一个下界的尺度趋零。换日程还须重新核对旧表预算、原有抵消以及跨层频率重合。式 (3) 只说明哪处估计可能失去排除力，并没有构造出小方差。

本组保留指定旧表和 $q_l=fC/(P_lG)$ 的同分母支路。额外包含所测素因子 $C$ 的复合分母、重做旧活动列或一般长记忆网络仍须另证。四次根问题在一般稀疏高度子列上仍开放，也没有建立谱与黎曼零点的对应。

[§11.61　实验](3-11-root-strata.md#figure) · [§12.463　主定理](3-12-root-strata-rule.md#main) · [§12.473　剩余能量](3-12-root-strata-bound.md#new) · [路线图](../roadmap.html#research) · [§12.475　增长指数](3-12-growth-exponent-rule.md#main)
