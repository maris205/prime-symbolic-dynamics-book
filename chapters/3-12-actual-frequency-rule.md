# 第十二章 §12.397　只筛实际出现的频率

<a id="setup"></a>

## 一　先保留同频相消

[精确平移的最小支撑](3-12-shared-grid-dense.md#optimal)要求同时消去若干个完整的倍数类。现在只计算指定观测窗中实际出现的偏移，并按合并振幅的平方计费。平移作用于证明中引入的合成角，不改变任何一行的返回角。

采用[任意逐块原权重有界的模型](3-12-sync-rule.md#model)和[素因子判据的投影](3-12-shared-grid-cover.md#near)。设 $0<\alpha<1/3$，$z=\log_2\sqrt R$，$V_*=\mathscr V_R/\sqrt R$。$D$ 是足够大的固定二次幂，$1\le n<D$，$\rho=1/(128D)$，$W_\rho(v)=(1-|v|/\rho)_+$。取 $Q\ge D$，
$$
 \Lambda=\max_{|l-z|\le z^{0.51}}L_l\le2z^{19/40},
 \qquad \epsilon_z=\frac{\log(2Q)\log(2+\Lambda)}{\log z}\to0 .
$$
固定记录、位置 $u$ 和面积坐标 $V$，三者合称输入。对目标分量内的顶点，写 $a_i=f/q_i=T_i/C_i$ 为既约分数，$d_i=(T_i,M_i)$。将合成和分为
$$
 T_n(x)=b_n+F_n(x)+H_n(x).
\tag{1}
$$
$b_n$ 取 $d_i=1$ 的全部项，仅含中心。$F_n$ 取 $d_i>1,C_i\le Q$。$H_n$ 取所有 $C_i>Q$ 的项，它们都不能命中中心。三部分对应互不相交的顶点组，但后两部分可以同频。

设 $N=nf$，$y=\omega/f$，$d=\omega-N$。对 $|y-n|<\rho$ 令
$$
 H_n(x)=\sum_{d\ne0} h_d e(dx),\qquad
 h_d=W_\rho(y-n) Z^{\rm out}_{n,y},\qquad w_d=|h_d|^2.
\tag{2}
$$
$Z^{\rm out}_{n,y}$ 为大分母组在该频率的合并正侧读数，按原约定乘二、去宽度。各和有限，未出现的频率赋权零。

<a id="main"></a>

## 二　近似筛选的误差

**命题 12.678（加权残差）。** 取至多 $m$ 个平移，复系数满足
$$
 \mathcal L=\sum_{j=1}^m c_j\tau_{t_j},\quad
 \tau_t g(x)=g(x+t),\quad \sum_j c_j=1,\quad
 \sum_j|c_j|\le K,\quad p(d)=\sum_j c_j e(dt_j).
$$
则 $p(0)=1$，且
$$
 \mathcal R_n(\mathcal L):=\|\mathcal L H_n\|_2^2
     =\sum_{d\ne0}w_d|p(d)|^2,\qquad
 \|\mathcal L T_n\|_2\le K\|T_n\|_2 .
\tag{3}
$$
总有 $K=1$ 的选择使 $\mathcal R_n\le m^{-1}\sum w_d$。

**证明。** 第一式是 Parseval 恒等式，第二式用平移等距。取独立均匀的 $t_j$ 和 $c_j=1/m$，每个 $d\ne0$ 都满足 $\mathbb E|p(d)|^2=1/m$，故存在不超过均值的选择。$\square$

允许滤子随输入和 $n$ 改变，不能依赖合成角 $x$。要检验四次根下界，需把残差与[下一节的尺度](3-12-actual-frequency-cost.md#main)比较。相对误差小仍可能留下很大的绝对误差。

[§12.396　起点](3-12-shared-grid-limits.md#next) · [§12.398　必要残差](3-12-actual-frequency-cost.md#main) · [§11.56　图与复算](3-11-actual-frequency.md#run)
