# 第十二章 §12.317　单个高角阶不能占住固定正频带

<a id="split"></a>

## 一　按箱内质量分解角度表

固定[一份表](3-12-critical-labels.md#notation)，令 $K=2^h\ge8,\ T=K/4$，取门槛 $D\ge1$。若 $T v_{qi}>D$ 就称该箱为密箱，其余为疏箱。记
$$
 W_q(\phi)=\sum_{i:\,T v_{qi}>D}w_i(\phi),\qquad
 d_q=\int_0^1 W_q(\phi)\,d\phi=\frac{\#\{\text{绕数 }q\text{ 的密箱}\}}T .
$$
$0\le W_q\le1$。用 $W_q$ 和 $1-W_q$ 将 $Q_q(s)e(k\phi_s)$ 分为两部分，变换分别记为 $C^{\rm d},C^{\rm s}$。由[分箱比较](3-12-critical-labels.md#main)，
$$
 \sum_q d_q\ll D^{-1/2}F_T,\qquad
 \sum_q M^{-1}\sum_{s<M}Q_q(s)(1-W_q(\phi_s))
       \ll D^{1/2} F_T .
\tag{1}
$$
因为密箱的 $f_T(v)$ 至少为常数乘 $\sqrt D/T$，疏箱有 $v\le\sqrt{1+D}f_T(v)$。另一方面，$W_q$ 的 Fourier 系数平方和不超过 $d_q$，支撑在 $|l|<T$，所以当 $K/2<k<2K$ 时
$$
 |C^{\rm d}_{q,k,j}|^2
 \le d_q\sum_{K/4<l<3K}|C_{q,l,j}|^2.
\tag{2}
$$

<a id="main"></a>

## 二　角阶甚至可以按绕数分别挑选

**命题 12.596（固定频带上的单阶界）。** 对每个绕数任选一个整数 $K/2<k_q<2K$，允许依表选取。对每个固定 $A>0$，
$$
 \left\langle\sum_q\sum_{0<x_j\le A/K}|C_{q,k_q,j}|^2\right\rangle
 \ll_A (1+B_*)(\log K)^{-2/3}.
\tag{3}
$$
因此在任一固定 $0<a\le\delta\le b<\infty$ 上，单个角阶 $k\to\infty$ 的块内加权能量一致趋零。

**证明。** 疏箱由 Parseval 和 (1) 给出 $O(\sqrt D F_T)$。密箱由 (2) 及 $l x_j\le3A$ 给出 $O_A(D^{-1/2}F_T\mathcal E)$。这两步都逐表成立。令 $D=1+\mathcal E$，由[跨尺度和与单调性](3-12-critical-scale.md#main)，左端平均以前的量至多为
$$
 C_A(1+\mathcal E)^{3/2}/\log K .
$$
又按每个 $q$ 分别用 Parseval，该量至多为 $\sum_q\mu(q)=1$。取两界的较小者，利用 $\min(1,t)\le t^{2/3}$ 再平均即得 (3)。固定正频带的权重 $\delta^{-3/2}\le a^{-3/2}$，正负角频率按[原分解](3-12-cross-chain-mass.md#fejer)处理即得末句。$\square$

例如[七孔表](3-12-critical-focus.md#main)的集中质量不与 (3) 冲突。它移向 $\delta=0$，那里权重本身发散。另一个区别是 (3) 只处理选出的角阶，不能把 $(\log K)^{-2/3}$ 直接在二进 $K$ 上求和。下面利用整个角阶组共享的相位分箱。

[§12.316　跨尺度和](3-12-critical-scale.md#main) · [§12.318　检测向量](3-12-critical-test.md#main)
