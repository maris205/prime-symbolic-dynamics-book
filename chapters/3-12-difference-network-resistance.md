# 第十二章 §12.419　只在实际偏移上做三角核检验

<a id="main"></a>

## 一　许多缺口在平移检验中相互补足

固定 $0<\rho\le1/64$。用[实际频率权重](3-12-actual-frequency-rule.md#setup)，$n=1$，$Q$ 取固定的 $D$。在本构造中绕数一的列因地址不合而不参与。大分母端读数先同频合并，再乘 $W_\rho$。取目标位置 $6/5\le u\le7/5$，$t=4u^2/(5y)$。下界一致于该区间。

**引理 12.699（互素分母的三角权）。** 固定一组，记 $R_0=\lfloor\rho G/2\rfloor$，
$$
 \tau(s)=\frac{(1-|s|/R_0)_+}{R_0},\qquad
 \mu(s)=\tau(s)\frac1L\sum_{C\in\mathcal C_i} C\,\mathbf1_{C\mid G+s}.
$$
于是 $\mu(0)=0$。记 $\widehat\mu(x)=\sum_s\mu(s)e(sx)$，则
$$
 \|\widehat\mu-\widehat\tau\|_\infty
 \le\frac{1+\pi^2 C_*^4/(6R_0^2)}{L}.
\tag{1}
$$

**证明。** $\widehat\tau=|R_0^{-1}\sum_{j<R_0,\ j\ge0}e(jx)|^2$。把整除指示展开，零字符给出 $\widehat\tau$，其余为
$$
 \frac1L\sum_C\sum_{j=1}^{C-1}e(jG/C)\widehat\tau(x+j/C).
$$
所有非零分数在圆上的间距至少为 $1/C_*^2$。最近的一项至多一，剩余第 $l$ 近的距离至少为 $l/(2C_*^2)$。代入 $\widehat\tau(x)\le1/(4R_0^2\|x\|^2)$ 求和。$\square$

<a id="rank"></a>

## 二　提升到实际加权残差

设 $p(d)=\sum_{j=1}^m c_j e(dt_j)$，$\sum c_j=1,\ \sum|c_j|\le K$。用 (1) 逐项比较展开后的二次型。再用[差集秩下界](3-12-actual-frequency-rank.md#main)，对 $R_0$ 个等距整数取步长 $f/G$，连对角元一起保留，得到
$$
 \sum_s\mu(s)|p(sf/G)|^2
 \ge \sum_s\tau(s)|p(sf/G)|^2-\frac{(1+o(1))K^2}L
 \ge\frac1m-\frac{(1+o(1))K^2}L .
\tag{2}
$$
即使零点在左边缺席也成立，损失已经计在 (1) 中。

在 $\mu$ 的支撑上，$W_\rho\ge1/2$。每个 $C\mid G+s$ 的大分母端提供的模方 $\asymp C/(LG)$。由[同频同向性](3-12-difference-network-coupling.md#real)，跨组重合时合并模方也至少是各模方之和的固定倍数。因此 $\mathcal R_1$ 至少为 (2) 左端按组相加的常数倍，常数依赖 $\rho$。$m\le L/(4K^2)$ 时得到 $\gg_\rho N/m$。

反向估计须控制重合。每个分母有 $O(a_C)$ 个频率，单独总能量 $O(1/L)$。若另一个分母 $D$ 也命中 $kC/G_i$，则 $D\mid k$，因为 $D$ 与 $C$ 及所有 $G_j$ 互素。重复点在本端的能量至多
$$
 \ll L^{-1}\sum_{D\ne C}(D^{-1}+a_C^{-1}).
$$
各分母与 $a_C$ 均超过 $b$ 的任意固定幂，乘以总端数 $NL$ 支付最坏重数后仍可忽略。总能量 $O(N)$，用[均匀随机平移](3-12-actual-frequency-rule.md#main)得上界 $O(N/m)$。这就证明了[主定理](3-12-difference-network-rule.md#main)的 (1)。

固定 $Q$ 时 $\epsilon_z\asymp\xi$。尽管本段通过了[必要残差](3-12-actual-frequency-cost.md#main)要求的数量级检验，这只涉及大分母端和固定宽度。半宽缩至 $z^{-\kappa}$ 后，同一计算给出大分母端总能量 $O(N z^{-\kappa})=o(1)$，因为每端只剩 $O(1+a_C z^{-\kappa})$ 项。这一点在[缩窗定理](3-12-difference-network-window.md#main)中至关重要。

[§12.418　同频读数](3-12-difference-network-coupling.md#main) · [§12.420　完整方差](3-12-difference-network-total.md#main)
