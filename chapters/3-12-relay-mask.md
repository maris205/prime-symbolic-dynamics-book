# 第十二章 §12.350　用整数平移压低疏箱贡献

<a id="main"></a>

## 一　空间核的均值

保留[上一节的分箱](3-12-relay-guard.md#dense)，并取
$$
 h>h_0=\lceil100\log_2(DA)\rceil,\quad K=2^h,\quad
 M_0=\lceil(DA)^6\rceil .
$$

**引理 12.632（任意分母的疏箱界）。** 在一块中先做 $J$ 的三角平均，再取疏箱列总贡献的负部。其积分至多为
$$
 C\left[\frac1h+\frac{D\sqrt L}{Ah}
       +M_0\left(\frac{M_0}{\sqrt K}\right)^{3/4}\right].
\tag{1}
$$
$C$ 不依赖 $D,A,L$，也不依赖既约比 $a=bd/c_0$ 中的 $c_0$。

**证明。** 沿用[单列核](3-12-relay-positive.md#main)。写 $a_n=b/\gcd(b,n)$，$W_0=\lfloor A/32\rfloor$。$J$ 的限制只有 $a_n\mid J$。按[平移根单位平均](3-12-sync-mask.md#main)，有
$$
 \begin{aligned}
 H_n(x)&=\frac1{W_0a_n}\sum_{j=0}^{a_n-1}
     \Phi_{W_0}(n(1/2-x)+j/a_n),\\
 \left|\sum_{a_n\mid J}\lambda_J e(nJ(1/2-x))\right|&\le H_n(x).
 \end{aligned}
$$
$H=2\sum_{n<D,\ n\ge1}H_n$ 非负，均值 $O(D/A)$，频率都是 $b$ 的倍数且次数 $\le DA$。每项的系数绝对和 $O(1)$，所以 $H$ 的 Lipschitz 常数为 $O(D^2A)$。由[核尾与零阶界](3-12-relay-positive.md#decay)，单列经 $J$ 平均后的负部至多为
$$
 K_a(\theta)\,\min(1,H(x)),\qquad x=(s+1/2)/a .
\tag{2}
$$
这里 $K_a$ 的绝对常数取到能同时控制 $H_a$ 和所有移位角核。

<a id="approx"></a>

## 二　截住峰值，再去掉角阶零

将 $\min(1,H)$ 与 $\Phi_{M_0}$ 卷积。由 $\Phi_M(y)\ll M/(1+M\|y\|)^2$，一致误差至多为
$$
 C D^2 A\log(2M_0)/M_0\le C'/A .
$$
给卷积加 $C'/A$ 得到三角多项式上界 $G$。它的峰值 $O(1)$，均值 $O(D/A)$，系数绝对和 $O(M_0)$，频率仍为 $b$ 的倍数。非零频率 $l$ 在列上给出整数空间指标 $l M'/a$，其归一化绝对值至多为 $2M_0/K<1/2$。没有折回到空间零模的项。

先对 $U_1$ 积分，$\int_0^1K_a(qU_1+\phi_s)dU_1\ll1$。按[疏箱的硬软比较](3-12-relay-guard.md#light)，只需估计
$$
 \sum_q\overline{Q_q(1-W_{q,L})G((s+1/2)/a)} .
$$
横线是列平均。各 $q$ 的位置先按 $v=au/K$ 分别换元，再把非负上界扩到同一完整区间。$G$ 可随 $q$ 改变。

使用[角均值分离恒等式](3-12-sync-block.md#main)的式 (4)。$Q_q(1-W_{q,1})$ 与 $m_q Q_q$ 由 $G$ 的峰值控制，合计 $\ll F_T$。剩余 $Q_qH_q$ 的角均值已去掉。它遇到 $G$ 的常数项时合计 $\ll (D/A)\sqrt L F_T$。对非零空间指标，由该节同一 Cauchy 估计及 $T\le\sqrt K$，总计
$$
 \ll M_0(M_0/\sqrt K)^{3/4}\sqrt{F_T\mathcal E}.
$$
这里 $\mathcal E$ 为[原权重的双侧和](3-12-critical-labels.md#notation)，其平均有界。最后用 $\langle F_T\rangle\ll1/h$ 即得 (1)。$\square$

式 (1) 仍保留一项 $1/h$。它来自两档分箱中不能用非零角阶控制的部分。对所有可能层距相加时，这一项决定了下一节的定量损失。

[§12.349　密箱](3-12-relay-guard.md#dense) · [§12.351　通用下界](3-12-relay-lower.md#main)
