# 第十二章 §12.481　超过原有层数后怎样保留旧点

<a id="main"></a>

## 一　先控制角坐标，再展开空间坐标

以下按组写 $A=A_i$，$\mu$ 为[双坐标展开](3-12-growth-exponent-lift.md#main)后的旧表，$\nu$ 为新增部分，$\lambda=\mu+\nu$。所有点质量为 $1/N_*$。$d_+=\max(1,d)$。

**引理 12.759（变步长下的角带选择）。** 存在旧子表 $\mu_0$ 和新子表 $\nu_0$，满足
$$
 \mathbb E\|\mu_0\|\gg A,\qquad
 \mathbb E\|\lambda_0\|\ll d_+^2 A,\qquad
 \lambda_0=\mu+\nu_0 .
\tag{1}
$$
每个 $\mu_0$ 点与每个 $\nu-\nu_0$ 点的角距离至少为 $G^{-.82}$。同一个旧角点的全部 $Q$ 个空间根同时取舍。

**证明。** 取 $\sqrt\tau=K_1 d_+/S$，$K_1$ 为充分大固定常数。角带的分层先在物理表上做。在 $\tau\le1$ 时，用[粗事件](3-12-root-strata-cover.md#main)、[空间轴](3-12-root-strata-axis.md#main)和[细带估计](3-12-root-strata-split.md#main)。这些估计只用 $S^{-2}\le\tau\le1$、$1/\log G\asymp SA$、$S=O(\log b)$ 和 $A\ll b^{-41}$。每层例外概率为 $O(S A^{3/10}+G^{-.01})$，乘 $d\le D\ll\log b$ 仍为 $o(1)$。

当 $\tau>1$ 时，直接在 $[G^{.75},G^{.80}]$ 中等概率取二次幂 $W$，按[矩形检验](3-12-root-strata-kernel.md#main)的记号，凡 $z\ge\tau$ 且 $z\le G^{.01}$ 均有
$$
 \mathbb E\sum_{D_t(W)\le z}p_t\ll SA\sqrt z .
\tag{2}
$$
这里 $z$ 只是密度门槛。空间轴已能直接吸收。按 $z=2^h\tau$ 求和，权重取 $2^{-3h/4}$，超出截断的尾至多 $O((\tau/G^{.01})^{3/4})$，因为 $\tau=O(\log^2 b)$，可忽略。故[全圆覆盖引理](3-12-root-strata-cover.md#main)给出 $\mathbb E Q_\tau\ll SA\sqrt\tau$。保留 $D_t(W)\le\tau$ 的新原子，删去高密度带及两侧各两格的旧角。此时不必另设粗事件。

## 二　计算两类损失

两种情形的单层选中质量期望均为 $O(SA\sqrt\tau)$，例外角带的长度期望为 $O(SA/\sqrt\tau)$。按[联合删带](3-12-root-strata-test.md#main)把例外带提升到公共角圆，所用角区间数至多 $G^{.80+o(1)}$。旧表的角边缘在任意区间 $I$ 上满足
$$
 \mu(\mathbb T\times I)\ll S^{-2}|I|+1/M .
\tag{3}
$$
额外的空间取根不改变角边缘。故旧质量损失期望至多 $O(d\,SA/(S^2\sqrt\tau))+o(A)=O(A/K_1)+o(A)$。新增选中质量期望至多 $O(d\,SA\sqrt\tau)=O(K_1d_+^2A)$，角距离仍至少为 $1/(WL_l)\ge G^{-.82}$。得 (1)。$\square$

这一步保留了旧估计中的 $d^2$。改进发生在接下来的谱检验中。选中的新原子可以和旧原子一起贡献对角项。

[§12.480　双坐标](3-12-growth-exponent-lift.md#main) · [§12.482　反向斜率核](3-12-growth-exponent-kernel.md#main)
