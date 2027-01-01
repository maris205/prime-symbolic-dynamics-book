# 第十二章 §12.357　用一个接收比选出整个余数类

<a id="main"></a>

## 一　把接收层插入原来的空隙

**命题 12.640（同余类接收）。** 在[原日程](3-12-relay-schedule.md#main)中，每条链除最后一条外，均可用一对相邻层消去该链末节点 $K$ 上所有 $C_*\mid K+\ell$ 的指定邻阶主项，保持其余指定读数的主项。这里 $C_*$ 是任取的 $b^2<C_*<2b^2$ 的素数。

**证明。** 此区间存在素数可用 Bertrand 定理。设 $K=K_i$，$p=p_{r-i}$，$H=pK=K_{i+1}$，$C=C_*$。令
$$
 \kappa=H/C,\qquad q=fC/H,\qquad h=\lfloor\log_2\kappa\rfloor .
$$
在 $r+h,r+h+1$ 各取一块使用同一张表。距上一节点的层差为 $\log_2(p/C)+O(1)$，距下一节点的层差为 $\log_2 C+O(1)$，均趋于无穷。$H\mid M_m$，因为所需最早素数在[记忆范围](3-12-relay-schedule.md#main)内。对 $y=n\lambda$，接收条件与地址为
$$
 k=\kappa y\in\mathbb N,\quad j/M_m=n/\kappa,\quad
 w_k=2^r\kappa\sqrt{5t\lambda/4}.
\tag{1}
$$
因此在考察的各条波上恰有一层活跃，$n\le N_1=b^{40}$ 时所有整数指标均在截断内。

<a id="budget"></a>

## 二　整数部分改用提升表

在[有限相位表](3-12-offcenter-table.md#phase)中取 $\tau_n=1/2$，
$$
 J(y)=K\lfloor py\rfloor+\lfloor F_i\{py\}\rfloor,\qquad
 F_i/K\sim w_0=b^{-26}.
$$
与[整数提升](3-12-relay-energy.md#main)相同，段内变差 $O(lCw_0)$，段间可用 $O(p)$，全程单调的相位给出 $O(lC)$。故[能量引理](3-12-offcenter-energy.md#main)可取 $w_1\asymp Cw_0$，$C_1=C$。$\beta_l$ 以 $H$ 为周期。因 $(C,H)=1$，有
$$
 \sum_{l=1}^H|\beta_l|^2=H/(pF_i)\asymp1/w_0 .
$$
首周期内能量引理 (1) 中的乘子至多一，此后第 $mH<l\le(m+1)H$ 段至多 $m^{-3/2}$。代入 $A=8b^{-13}$，$L=2b+1$，$\log(2H)\ll b^{16}$，$\log(2p)\ll b$，三项主要上界分别为
$$
 O(b^{-5/2}),\qquad O(1),\qquad
 O((b^{-3/2}+b^{-7/2})\log^2 b).
$$
所以可以一致控制原权重。全日程只需检查 $b$ 的固定次幂个读数。由[读数方差](3-12-offcenter-energy.md#fix)，用 Chebyshev 不等式和并集界，单表全部偏差小于 $r^{-10}$ 的概率趋于一。取与能量不超过统一期望上界四倍的事件之交，逐表固定。

<a id="mask"></a>

## 三　选择哪一些邻阶

记 $v=\varepsilon n\lambda$，$\beta_F(v)=F^{-1}\sum_{j=0}^{F-1}e(jv)$。在 (1) 的允许角阶上，整数部分的期望是 $\beta_{F_i}(v)\beta_p(Kv)$。于是
$$
 \mathbf1_{Hv/C\in\mathbb Z}\beta_p(Kv)
 =\mathbf1_{Kv/C\in\mathbb Z}.
\tag{2}
$$
事实上，命中时 $pKv$ 是整数，故几何和先要求 $Kv$ 为整数，再由 $(p,C)=1$ 得 $C\mid Kv$。反向直接代入。见[整数掩码证明](../lean/OffCenter.lean)。

由[有限相位公式](3-12-offcenter-table.md#main)，$B_n(\pm n)=-(-1)^{n+1}/P_0$ 对 $n\le D$ 成立。对考察的所有 $\lambda$，$v$ 离 $\varepsilon n$ 至多 $N_1 W/K_{\min}$，其中 $K_{\min}$ 是全日程最小短周期。用 Lipschitz 界，也用[原表系数](3-12-relay-samples.md#main)的积分公式，得到
$$
 B_n(v)=-R_n(v)+O(r^{-10}).
$$
$n>D$ 时两者都是零。舍入误差同样小于 $r^{-10}$。整数部分的 $\beta_{F_i}(v)$ 在这里必须完整保留。

在本节点上 $n\le D<C$，式 (2) 等价于 $C\mid K+\ell$。在中心的前 $D$ 阶不命中。更高倍角虽有可能命中，其在 $D<n\le N_1$ 的读数主项为零。对更早节点的邻阶，$F_i$ 是上一节点周期的倍数，几何和为零。对更晚节点的邻阶，$Kv$ 非整数，式 (2) 为零。故读数恰好消去所选末波的主项。$\square$

[§12.356　能量](3-12-offcenter-energy.md#main) · [§12.358　超大分母](3-12-offcenter-single.md#main)
