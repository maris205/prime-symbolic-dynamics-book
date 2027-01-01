# 第十二章 §12.315　在每个绕数内分辨相位

<a id="notation"></a>

## 一　固定一份真实角度表

从本节起回到[临界条件](3-12-critical-rule.md#model)。先固定一个物理块、预留记录、$u,V$，只保留对 $U$ 的 Fourier 分解。记
$$
 Q_q(s)=\mathbf1_{q_s=q},\qquad C_{q,k,j}=\frac1M\sum_{s<M}Q_q(s)e(k\phi_s-js/M).
$$
下文的 $s<M$ 从零开始。$j$ 遍历模 $M$ 的代表元，$x_j=\|j/M\|_{\mathbb R/\mathbb Z}$。对整数 $k\ne0$，写
$$
 \mathcal E=\sum_{k\ne0}|k|^{-3/2}\sum_{q,j\ne0}x_j^{-3/2}|C_{q,k,j}|^2 .
\tag{1}
$$
求和中 $q$ 为正绕数，$j\ne0$ 表示非零模指标。用 $\langle\cdot\rangle$ 表示再对记录、$u,V$ 取平均。由[正负频率分解](3-12-cross-chain-mass.md#fejer)，充分大块上 $M$ 为奇数，故 $\langle\mathcal E\rangle=8\sum_{k\ge1}k^{-3/2}E_{B,k}\le8B_*$。不假设 $\mathcal E$ 逐表有统一上界。

<a id="main"></a>

## 二　尺度翻倍时发生什么

取二次幂 $T\ge2$，把相位圆按 $I_i=[i/T,(i+1)/T)$ 分箱，中心为 $y_i=(i+1/2)/T$。记 $\mu_{qi}$ 为绕数 $q$ 且相位落在 $I_i$ 内的列比例。定义
$$
 f_T(v)=\frac v{\sqrt{1+Tv}},\qquad
 F_T=\sum_{q,i} f_T(\mu_{qi}).
\tag{2}
$$

**引理 12.594（细分与平滑分箱）。** $F_{2T}\le F_T\le1$。可以用频率严格小于 $T$ 的非负三角多项式 $w_i$ 作权重，满足 $\sum_i w_i=1$、在 $I_i$ 上 $w_i\ge c_0>0$。记
$$
 a_{qi}(s)=Q_q(s)w_i(\phi_s),\qquad v_{qi}=M^{-1}\sum_s a_{qi}(s).
$$
则有
$$
 \sum_{q,i} f_T(v_{qi})\ll F_T
 \ll \sum_{q,i}\frac{\mu_{qi}}{\sqrt{1+T v_{qi}}}.
\tag{3}
$$

**证明。** $f_T$ 凹，故父箱分成比例 $x,y$ 的两个子箱后，
$f_{2T}(x)+f_{2T}(y)\le 2f_{2T}((x+y)/2)=f_T(x+y)$。由此得到单调性。

取 $n=T/2$，定义
$$
 w_i(\phi)=\frac{|\sum_{l=0}^{n-1}e(l(\phi-y_i))|^4}{Tn(2n^2+1)/3}.
\tag{4}
$$
分子的常数项是 $\sum_{|l|<n}(n-|l|)^2=n(2n^2+1)/3$，最高频率为 $T-2$。故平移求和恰为一，每个 Fourier 系数模至多 $1/T$。几何和公式给出本箱上的正下界，且在第 $j$ 箱上有 $w_i\ll(1+\operatorname{dist}_T(i,j))^{-4}$，其中距离取模 $T$ 的最短距离。

因 $f_T$ 次可加，且 $f_T(cx)\le\max(c,\sqrt c)f_T(x)$，按上述衰减逐箱求和得 (3) 左半。对右半，取大常数 $R_0$。在 $v_{qi}>R_0(\mu_{qi}+1/T)$ 的箱上，$f_T(\mu_{qi})\le R_0^{-1/2}f_T(v_{qi})$，故此部分合计至多为 $F_T/2$。其余箱上 $1+Tv_{qi}\le(1+R_0)(1+T\mu_{qi})$。移项即得结论。$\square$

[§12.314　移动层](3-12-critical-transfer.md#main) · [§12.316　跨尺度总和](3-12-critical-scale.md#main)
