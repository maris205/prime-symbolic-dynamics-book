# 第十二章 §12.344　一次选定所有需要的读数

<a id="main"></a>

## 一　分布的计算与真实表之间的误差

沿用[日程](3-12-relay-schedule.md#main)，记
$$
 \beta_F(y)=F^{-1}\sum_{j=0}^{F-1}e(jy),\qquad
 C_n(y)=\int_0^1 e(y\eta)\cos(2\pi n\eta)\,d\eta .
$$

**引理 12.626（同时选表）。** 对[两类表](3-12-relay-energy.md#setup)，可以逐表固定所有整数和相位，使原权重一致有界，并使下式对 $\varepsilon=\pm1$、$1\le n\le b^{40}$ 及全部待检 $\lambda$ 同时成立。写 $y=n\lambda$，仅在 $Ky$ 是整数时读取。以 $Q$ 表示这张表的活动列，则
$$
 \begin{aligned}
 \frac1K\sum_{s<K}Q(s)e(\varepsilon Ky\phi_s-nx_s)
 &=\sigma\,R_n(\varepsilon y)\,\beta_F(\varepsilon y)
          \beta_d(\varepsilon P y)+O(r^{-10}),\\
 R_n(v)&=\mathbf1_{n\le D}\frac{a(-1)^{n+1}}{2D}C_n(v).
 \end{aligned}
\tag{1}
$$
特别地 $R_n(\pm n)=(-1)^{n+1}/P_0$ 对 $n\le D$ 成立。此处的 $-nx_s$ 包括半格相位。

**证明。** $J(Y_t)$ 均匀取遍 $Pu+j$，其中 $0\le u<d$、$0\le j<F$，故其变换为两个几何和的乘积。再把小数部分和空间变量作积分，
$$
 a\int_0^1\!\int_0^1 e(v\eta-nx)\rho^\sigma(\eta\mid x)\,d\eta\,dx
 =\sigma R_n(v).
$$
由于活动列计数偏差有界，分部求和后，用此积分替换离散平均的误差为 $O((1+n+D)/K)$。这里用到 $\chi$ 关于 $x$ 的总变差 $O(D)$，与 $v$ 的大小无关。

先给定 $Y_t$，关于 $\eta_s$ 的条件方差为 $O(a/K)$。条件均值的中心化和按[分层方差的长度界](3-12-relay-energy.md#fluct)处理。用 $b'$ 个连续编号时方差 $O(b')$，乘上 $\chi(x_s)e(-nx_s)$ 后按前缀分部求和，故归一化后的方差至多为 $C(1+n+D)^2 a/K$。每张表待检的读数总数 $O(b^{81})$，而最小 $K$ 比 $r$ 的任何固定幂增长得快。由 Chebyshev 不等式和并集界，每张表上所有偏差不超过 $r^{-10}$ 的概率为 $1-o(1)$，一致于表号。

另由[全角阶期望界](3-12-relay-energy.md#main)和 Markov 不等式，以至少 $3/4$ 的概率这张表的能量不超过统一上界的四倍。取交集中的一份即可。逐表选择后在相邻两层复制使用，最后按两表之和估计能量。这里不需要在一次独立试验中令所有块同时通过。$\square$

<a id="scope"></a>

## 二　两个不同的截断

$D=b$ 是小数相位密度能够主动控制的最高谐波。$b^{40}$ 是检查误差时所用的较大截止。中间的 $D<n\le b^{40}$ 阶在 (1) 中主项自动为零，但仍须对更高角阶求无穷尾。逐块原权重的证明已经处理了所有角阶，并未在这两处截断。

[§12.343　日程](3-12-relay-schedule.md#main) · [§12.345　逐段相消](3-12-relay-telescope.md#main)
