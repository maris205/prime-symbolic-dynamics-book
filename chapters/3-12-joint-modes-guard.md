# 第十二章 §12.509　任意重排下的提前观测下界

<a id="main"></a>

## 一　有理绕数比和偶数频移

**定理 12.790（预留层对的四次根下界）。** 在[引理 12.789](3-12-joint-modes-early.md#main)的假设下，任意重做各块的绕数、相位和列间关联，仍有
$$
 V_*\gg_H1,\qquad \|Y(\nu Rt)-S_v(\nu Rt)\|_2\gg_H R^{1/4}.
\tag{1}
$$
若下面的整组中心均方根 $B_0=o(1)$，则 $V_*\gg_H\kappa^{-2}$。特别地，每个非整数商仍按自身的 $a=f/q$ 匹配层对且 $q\le f$ 时，允许在其层对内任意处理 $C,3C$ 及其他空间模，允许重做全部整数商列，结论仍成立。此时取 $H=3$ 即可，$\mu_H=0$。

**证明。** 以下用 $Y,Z,u,v,j$ 表示[上节的投影](3-12-joint-modes-early.md#main)，(1) 左边的 $Y(\nu Rt)$ 为原计数。对可能进入的任意 $q$，将 $A=q_0/q=T/C'$ 约到最简。两指标的奇偶性强迫 $T,C'$ 都是奇数。因 $T\mid q_0\mid f$，有 $T\mid K_*$，所以
$$
 L'=K_*/A\in\mathbb N,\qquad
 B'=\frac{T M_0}{\gcd(T M_0,C'M_m)} .
$$
将每个原子平均取角根和空间平移，
$$
 \eta=(\phi_s+a')/L',\qquad
 x=(s+1/2)/(AM_0)+b'/B',\quad
 0\le a'<L',\quad0\le b'<B'.
\tag{2}
$$
在 $(K_*+2v,j)$ 求 $e((K_*+2v)\eta-jx)$ 的平均，恰得 (3) 所需的两次整除及半格相位。对不满足奇偶必要条件的列直接略去。所有被读到的物理角阶至多 $2K_*$，而 $k'\ge1$ 强迫 $A\gg1$，因此 $j'\ll_H M_m$。这就核对了截断。给定输入和 $u$ 后，各列的位置在整个网格内固定。

对整数商中 $l>0$ 的部分记提升测度为 $\mu_{\rm far}$。用[统一角窗证明](3-12-integer-growth-cover.md#main)，以 $A$ 替换原来的 $a$。该证明分箱时只需 $A\le M_m$，不需整数性。当 $l>0$ 时 $r<m\le r+O(b^{43})$，记忆覆盖全部前缀，故 $A\le K_*$ 且 $K_*\mid M_m$。每档的候选物理块由上节统一限制。虽 $q_0$ 可依赖记录，每块不同 $q$ 的预算仍先在同一物理位置合计，再对记录取期望。

由于这里只测偶数偏移，标出角格取 $L'$ 个根以后，再用 $\eta\mapsto2\eta$ 送到角圆。并集长度至多加倍，已扩张格内到补集的保护距离不会缩小。用次数至多 $.0025 K_*$ 的 Fejér 核卷积，得到 $0\le g\le1$。设 $\ell_g=\int g$，则对 $1\le D\le b^3$，
$$
 \mathbb E\ell_g\ll\kappa/\sqrt D,\qquad
 \mathbb E\int (1-g(2\eta))\,d\mu_{\rm far}\ll\kappa\sqrt D .
\tag{3}
$$
确实，原带数 $W\le A^{.04}$，卷积尾仍为 $O(L'W/K_*)=O(A^{-.96})$。期望含 $u$ 的均匀平均。次数选择保证所用的 $2v$ 全在检测窗内。

## 二　同一层的其他绕数如何处理

取支撑于 $4^h(1.26,2.42)$ 的非负光滑权 $\chi$，使 $\sum_m\chi(t+2m)=1$。记 $T_j$ 为单块目标绕数 $q_0$ 在 $v=0$ 的角侧振幅，省去余弦的 $1/2$。对奇数 $j$ 按 $\chi(j/M_0)$ 定义加权范数 $\|\cdot\|_\chi$。由[奇数空间模检验](3-12-integer-growth-moving.md#main)，
$$
 A_0=\mathbb E\|T\|_\chi^2=\mathbb E\frac{\#\{s:q_s=q_0\}}{M_0}\gg1,\quad
 \sup_x\left|\sum_{j\ {\rm 奇}}\chi(j/M_0)\overline{T_j}e(-jx)\right|\ll_H1 .
\tag{4}
$$
这里只用一个角阶，因为早层只有一个物理块。单样本有 $\|T\|_\chi^2\le1$。

令 $P_v$ 表示所有列合并的正侧读数，仍去掉 $1/2$，并写
$$
 B_0=(\mathbb E\|P_0\|_\chi^2)^{1/2},\qquad
 E=\mathbb E\sum_{0<|2v|\le .005K_*}\|P_v\|_\chi^2.
$$
用 $1-g(2\eta)$ 乘 (2) 的中心指数，与 $T$ 作空间配对。逐样本的 Fourier 展开只用 $P_v$。目标只在零频移出现，因此目标配对的期望至少为 $A_0-\mathbb E\ell_g$。各误差如下。

- 远处的整数商列由 (3)、(4) 合计付 $O_H(\kappa\sqrt D)$。
- 同层的其他整数商绕数由 $k'=1$ 至多命中一个非零 $v=(K_*/2)(q/q_0-1)$。其上的窗系数模至多 $\ell_g$。由 (4) 每个绕数的配对只需乘该绕数的列比例，列比例总和至多一。故合计付 $O_H(\mathbb E\ell_g)$。
- 非整数商列直接由 $|1-g|\le1$ 和 (4) 付 $O_H(\mu_H)$。这里需要取完整的角根和空间平移，避免逐频重复收取列质量。

另一方面，合并读数中中心的配对至多 $\sqrt{A_0}B_0$，非中心项由 Parseval 及 Cauchy 至多 $(\mathbb E\ell_g)^{1/2}\sqrt E$。所以
$$
 \sqrt{A_0}-B_0\ll_H \mu_H+\kappa\sqrt D+
                   (\kappa/\sqrt D)^{1/2}\sqrt E .
\tag{5}
$$
若 $B_0\ge\sqrt{A_0}/2$，已得到正下界。否则取 $\sqrt D=c_H/\kappa$，$c_H$ 为足够小的固定正数。由 $\mu_H=o(1)$，(5) 给 $E\gg_H\kappa^{-2}$。在该窗内高度权、换元雅可比及 $\delta^{-3/2}$ 都有依赖 $H$ 的固定正上下界。逐记录的 $q_0$ 在积分 $U$ 前已确定，不同 $(v,j)$ 给不同投影。故 $B_0^2+E\ll_H V_*+O_H(b^{-\infty})$，得 (1)。$\square$

[§12.508　位置条件](3-12-joint-modes-early.md#main) · [§12.510　重复提前观测](3-12-joint-modes-mass.md#main)
