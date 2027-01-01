# 第十二章 §12.384　交点任意重叠时的集中估计

<a id="main"></a>

## 一　先合并再判断能量

令 $U_1$ 为独立均匀的辅助角，只用于分析。取复值三角多项式
$$
 T(U_1)=\sum_{|y-1|<\rho}W(y-1) Z_y e((y-1)fU_1).
$$
频率 $(y-1)f=\omega-f$ 是互异整数，故
$$
 \int T\,dU_1=Z_1,\qquad \mathbb E_0\int |T|^2dU_1=\mathcal P.
\tag{1}
$$

**引理 12.665（同一角度上的集中）。** 对任意 $L\ge1$，存在依赖记录、$u,V$ 的角集 $E$，使
$$
 \mathbb E_0|E|\ll\eta/\sqrt L,\qquad
 \mathbb E_0\int_{E^c}|T|\,dU_1\ll\sqrt L\,\eta .
\tag{2}
$$

**证明。** 在层距 $h$ 的块中，绕数 $q$ 令 $a=f/q$。地址有效时 $2^{h-1}<a<2^{h+1}$，空间条件为 $M_B/a\in\mathbb N$，其中 $M_B$ 是物理周期。在该地址，每列的相位固定，空间指数也不随 $y$ 改变。除去列质量和模为一的因子，单列复和为
$$
 \sum_{k\in\mathbb Z}W(k/a-1)e(k(qU_1+\phi_s)).
$$
支撑内 $k>0$ 且自动在[原截断](3-12-relay-packet.md#setup)内。由[两次差分](3-12-relay-positive.md#decay)，它的模至多为 $C a/(1+a\|qU_1+\phi_s\|)^2$，对 $U_1$ 积分为 $O(1)$。这里不需要先按中心是否命中分类。

按[密箱移除](3-12-relay-guard.md#dense)取箱数 $2^{\lfloor h/2\rfloor}$ 和门槛 $L$。对所有候选绕数取坏集的并。每块的平均坏集长度 $\ll1/(h\sqrt L)$，密箱列在余集上的绝对积分 $\ll2^{-h/2}$。后一个界直接对上面的尾核积分即可。由[硬软比较及换元](3-12-sync-block.md#setup)，疏箱列的平均质量 $\ll\sqrt L/h$，对它们使用整个圆上的核积分上界。所选列只是这些列的一部分，三个非负上界仍适用。合计各块，由 $2^{-h/2}\ll1/h$ 得 (2)。$\square$

<a id="balance"></a>

## 二　门槛由希望补回的量决定

**完成[定理 12.664](3-12-shared-grid-rule.md#main)的证明。** 在 $E$ 上对输入和角度联合用 Cauchy 不等式，由 (1)、(2) 得
$$
 M\le C_1\eta\sqrt L+C_2(\eta/\sqrt L)^{1/2}\mathcal P^{1/2}.
\tag{3}
$$
若 $M\ge2C_1\eta$，取 $\sqrt L=M/(2C_1\eta)$，移项平方即得 $\mathcal P\gg M^3/\eta^2$。其余情形直接用第一项的量级。最后，全部列的加权段能量由[单阶换元](3-12-mixed-network-cut.md#setup)控制在 $O(V_*+z^{-2})$ 内，故 $\mathcal P\ll V_*+\mathcal P_{\rm rest}+z^{-2}$。这一步保留全部频率上的合并，未要求不同块正交。$\square$

如果只看非零偏移，应从 $\mathcal P$ 中减去 $\mathbb E_0|Z_1|^2$，一般不能减去 $M^2$。下文的构造将直接估计前者。

[§12.383　三次方代价](3-12-shared-grid-rule.md#main) · [§12.385　交点算术](3-12-shared-grid-pair.md#main)
