# 第十二章 §12.328　同时控制整数平移的均值与峰值

<a id="setup"></a>

## 一　为什么需要两个上界

固定 $d>1$ 和[分组指标](3-12-sync-divisors.md#cost) $g,h$。本节只处理 $g\ge4\log_2 z$，故 $K\gg_D z^4$。写 $p=p_{g,h}$。一条列的负贡献至多为 $Cp$，这个常数不依赖 $D$。另一方面，按 $J$ 先求和会出现很窄的空间峰值。需要让平均值享受窄峰带来的节省，同时让最大值保留前一个界。

写 $x_s=(s+1/2)/a$。对固定目标列和候选列，除了不依赖 $J$ 的单位相位，第 $n$ 阶的整数平移和为
$$
 \sum_{a_n\mid J}\lambda_J e(nJ(1/2-x_s)),\qquad c_0\mid n .
\tag{1}
$$
这里用到了[同一位置](3-12-sync-test.md#setup)。变换 $J$ 时，位置 $v$ 与 $u$ 均不动。

<a id="main"></a>

## 二　具有有限频率支撑的正上界

**引理 12.607（截峰多项式）。** 对每个能命中的绕数 $q'$，存在一个关于 $x$ 的非负三角多项式 $G$。用它在 $x_s$ 的值作上界，可以控制该绕数下一列的负贡献，列权另计。它满足
$$
 0\le G\le Cp,\qquad \widehat G(0)\ll_D A^{-1},
 \qquad \sum_l|\widehat G(l)|\ll_D p .
\tag{2}
$$
第一式的 $C$ 与 $D$ 无关。所有非零频率 $l$ 满足
$$
 b\mid l,\quad |l|\ll_D A,\qquad
 j_l=l M'/a\in\mathbb Z,\quad 0<|j_l|/M'\ll_D A/K<1/2 .
\tag{3}
$$
因此列平均恰为 $\widehat G(0)$。取相反符号的空间指标不改变这些界。

**证明。** 将 $a_n\mid J$ 用根单位平均表示。由于[三角权重](3-12-sync-test.md#main)的变换是调制后的 $\Phi_W/W$，(1) 的绝对值不超过
$$
 H_n(x)=\frac1{W a_n}\sum_{j=0}^{a_n-1}
        \Phi_W\big(n(1/2-x)+j/a_n\big).
$$
令 $H=2\sum_{1\le n<D,\ c_0\mid n}H_n$。目标列质量至多为一，因此 $H$ 是负贡献的另一个上界。其均值 $O_D(1/A)$。只有 $a_n\mid l'$ 的核频率 $|l'|<W$ 被保留，所得 $l=-nl'$ 是 $b$ 的倍数，且
$$
 \sum_l|\widehat H(l)|
 \ll\sum_{n<D}(1/W+1/a_n)\ll_D p .
$$
最后沿用 $b\le DA$ 和 $b>K/(4\cdot2^g)$。

取绝对常数 $C_0$ 使[单列界](3-12-sync-divisors.md#main)为 $C_0p$。再取只依赖 $D$ 的整数 $m_0\ge1$，使上式系数绝对和不超过 $m_0 C_0p$。置
$$
 G(x)=2C_0p\left[1-\left(1-\frac{H(x)}{m_0 C_0p}\right)^{m_0}\right].
\tag{4}
$$
对 $0\le y\le m_0$ 有
$\tfrac12\min(1,y)\le1-(1-y/m_0)^{m_0}\le\min(1,y)$。所以
$$
 \min(C_0p,H)\le G\le2\min(C_0p,H).
$$
这给出了峰值和均值界。按二项式展开，利用乘积的 Fourier 系数绝对和不超过各自绝对和之积，得 (2) 末式。次数至多 $m_0DW$，频率仍为 $b$ 的倍数。因 $M'/a=c_0 M'/(bd)$，(3) 成立。充分大 $z$ 时没有非零项折回零模。$\square$

直接用 $H$ 也能得到小的均值，但它的峰值界随倍角数增长。保留 (2) 中第一个绝对常数，将使后面所有层的这部分代价只增长为 $\log D$。

[§12.327　单列界](3-12-sync-divisors.md#main) · [§12.329　单块估计](3-12-sync-block.md#main)
