# 第十二章 §12.307　低频上界迫使绕数有集中质量

<a id="main"></a>

## 一　重新允许任意多条链

从现在起只用[定理 12.580 的假设](3-12-cross-chain-rule.md#main)，不再限制标签数、共享平移或绕数比。固定预留记录 $\omega$，定义
$$
 \mu_B(q)=M^{-1}\#\{s:q_{B,s}=q\}.
$$
这个概率分布可以依赖 $\omega$，与 $u,V$ 无关。在非正整数和非整数处补零。记定理 12.580 中式 (3) 的上界为 $B_0$。

**引理 12.586（稀少绕数的总比例）。** 一致地对 $0<\tau\le1$ 和充分大的块，
$$
 \mathbb E_\omega\sum_{\mu_B(q)\le\tau}\mu_B(q)
 \ll_\sigma (1+B_0)\tau^\sigma .
\tag{1}
$$
特别地，取每块出现比例最大的绕数 $f=f(B,\omega)$，并列时取最小者，则 $\mathbb E_\omega\mu_B(f)\ge c_0>0$。

<a id="fejer"></a>

## 二　两个方向同时作正平均

**证明。** 暂时固定 $\omega,u,V$，写 $\phi_s=f_{B,s}(u,V)$。对所有整数 $k,j$ 定义
$$
 C_{q,k,j}=M^{-1}\sum_{s:q_s=q}e(k\phi_s-js/M).
$$
对 $k>0$，正负角频率在 $U$ 上正交，所以
$$
 \mathbb E_U |D_{B,k,j}|^2
 =\tfrac14\sum_q(|C_{q,k,j}|^2+|C_{q,k,-j}|^2).
\tag{2}
$$
取正整数 $T\ge32$。只考虑 $0<\mu_B(q)\le1/(4T)$。若存在这样的 $q$，则 $M\ge4T$。令 $J=\lceil4M/T\rceil$，此时 $J\le M/2$。对该 $q$ 用权重 $w_n(a)=(1-|a|/n)_+$。有
$$
 \sum_{k,j\in\mathbb Z}w_T(k)w_J(j)|C_{q,k,j}|^2
 \ge \frac{TJ}{M}\mu_B(q)\ge4\mu_B(q).
\tag{3}
$$
展开平方后，每对列的系数为两个 Fejér 核的乘积。由 $\sum_a w_n(a)e(ay)=n^{-1}|\sum_{l=0}^{n-1}e(ly)|^2$，每项非负。仅留同列的项就给出 (3)。

$k=0$ 的整条轴由 Parseval 至多为 $\mu_B(q)$。$j=0$ 的整条轴至多为 $T\mu_B(q)^2\le\mu_B(q)/4$。除去两轴，剩下部分足以控制 $\mu_B(q)$。对所有稀少绕数求和，用 (2) 合并正负频率并取期望和位置积分，得到
$$
 \mathbb E_\omega\sum_{\mu_B(q)\le1/(4T)}\mu_B(q)
 \ll T^{-3/2}\sum_{1\le k<T}E_{B,k}
 \le B_0 T^{-\sigma}\cdot O(1).
\tag{4}
$$
这里用了 $0<|j|/M\le5/T$。若稀少绕数集为空，左端对应记录的贡献为零。取 $T=\lfloor1/(4\tau)\rfloor$，其余较大 $\tau$ 用总质量一，即得 (1)。

取固定 $\tau_0$ 使 (1) 的右端小于 $1/2$。出现比例大于 $\tau_0$ 的绕数至多有 $1/\tau_0$ 个，故最大比例的期望至少为 $\tau_0/2$。$\square$

<a id="consequence"></a>

## 三　同一个目标角频率能读多少绕数

固定目标正角频率 $f$，它可以按记录选取。对 $K\le k<2K$，后层能贡献的绕数只能是 $q=f/k$，各 $k$ 所给正整数商互异。于是在任一候选块 $B'$，
$$
 \mathbb E_\omega\sum_{K\le k<2K}\sqrt{\mu_{B'}(f/k)}
 \ll K^{1/2-\sigma/4}.
\tag{5}
$$
对 $\mu\le K^{-1/2}$ 的部分用 Cauchy 不等式和 (1)，得 $O(K^{1/2-\sigma/4})$。其余至多 $K^{1/2}$ 个，平方根之和至多 $K^{1/4}$。整个推导都不要求两块记录独立。

[§12.306　跨链收益](3-12-cross-chain-mean.md#main) · [§12.308　检测带](3-12-cross-chain-test.md#main)
