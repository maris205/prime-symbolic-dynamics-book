# 第十二章 §12.491　中心压低一部分，旁瓣至少付多少

<a id="main"></a>

## 一　选一条能避开偶商的倍角

目标层仅一个物理块使用 $f$，整块相位为 $\theta_r(w,V_0)$。允许它依赖位置、层号和共同随机输入，满足原来的位置光滑条件。取 $n=z=3$，$j=3M$ 为奇数。目标的[中心振幅](3-12-integer-growth-lift.md#main)为 $T_0=-e(3\theta_r)$，模为一。固定 $w$ 的闭区间 $W_0$，有正长度且包含于 $(\sqrt{5/4},\sqrt{5/2})$。再取足够小的常数 $\epsilon>0$，使 $y=3+v/K$、$|v|\le\epsilon K$ 时整个区间都在高度窗内。

写 $Z_v$ 为去掉余弦因子的合并振幅，期望包括 $W_0$ 的归一化平均。置
$$
 d=(1-\|Z_0\|_2)_+,\qquad
 E=\mathbb E\sum_{0<|v|\le\epsilon K}|Z_v|^2 .
$$

**定理 12.769（旁瓣的三次下界）。** 在[整数商条件](3-12-integer-growth-grid.md#main)下有
$$
 d\ll\kappa+\kappa^{2/3}E^{1/3}.
\tag{1}
$$
特别地，若 $d\ge C\kappa$，其中 $C$ 是足够大的固定数，则 $E\gg d^3/\kappa^2$。同一结论允许[旧复制支路](3-12-integer-growth-legacy.md#main)存在。

**证明。** 先只计整数商。取[统一角窗](3-12-integer-growth-cover.md#main) $g$，令 $h=1-g$，$\widehat h(v)=\int h(x)e(-vx)\,dx$。把 (3) 式的读数乘 $\widehat h(v)$ 后相加。目标是 $K$ 个等距根，只有常数项能通过。故逐样本有
$$
 (1-\ell_g)Z_0+\sum_{0<|v|\le\epsilon K}\widehat h(v) Z_v
 =(1-\ell_g)T_0+\int h(\eta)e(3K\eta-3Mx)\,d\mu_1 .
\tag{2}
$$
右端最后一项的模在期望中至多为 $O(\kappa\sqrt T)$。由 Parseval，$\sum_{v\ne0}|\widehat h(v)|^2\le\int g^2\le\ell_g$。移项后先逐样本用 Cauchy，再对期望用一次，得到
$$
 d\le C_1\kappa\sqrt T+C_2(\kappa/\sqrt T)^{1/2}E^{1/2}.
\tag{3}
$$
这里用了 $\mathbb E(1-\ell_g)=1-O(\kappa/\sqrt T)$ 和 $\mathbb E|(1-\ell_g)Z_0|\le\|Z_0\|_2$。当 $d\ge2C_1\kappa$，取 $\sqrt T=d/(2C_1\kappa)$，符合 $1\le T\le b^3$。吸收第一项即得结论。若还存在谱范数 $O(b^{-\infty})$ 的支路，用三角不等式加入即可。$\square$

## 二　从内窗回到完整高度窗

若整个高度窗按 $\sqrt t\,dt$ 归一化的中心均方根至多 $1-\rho$，$\rho>0$ 固定，就在 $w$ 坐标取两端只漏掉充分小质量的内窗，保留对应的归一化权 $w^2\,dw$。内窗均方根至多 $1-\rho/2$。上面的证明对这种上下有界的固定权逐字成立。由[共同换元](3-12-integer-growth-lift.md#main)得到 $V_*\gg_\rho\kappa^{-2}$。

允许 $\epsilon$ 取任意更小的正常数。甚至当 $\epsilon=b^{-A}$，$A>0$ 固定时，[卷积尾](3-12-integer-growth-cover.md#main)只多出 $b^A$，仍可忽略。因此这里的代价可以完全发生在越来越窄的邻域内。全部旁瓣已经逐频合并，递归地把同一条旁瓣交给另一层并不会使它逃出 (2)。

[§12.490　角窗](3-12-integer-growth-cover.md#main) · [§12.492　任意目标列](3-12-integer-growth-moving.md#main) · [有限代数](../lean/IntegerGrowth.lean)
