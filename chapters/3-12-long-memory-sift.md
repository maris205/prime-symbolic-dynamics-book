# 第十二章 §12.292　在检测频率上再做一次筛

<a id="main"></a>

## 一　给每个空间指标保留一批代表元

沿用[统一位置](3-12-long-memory-bands.md#position)。把 $s/M$ 约为 $a/D$，其中 $s=0$ 时取 $0/1$。选 $1/3<\beta<1/2$，令
$$
 Z=A^\beta,\qquad
 \mathcal J_s=\{J\in[.75A,.85A]\cap\mathbb Z:
             \text{没有素数 }l<Z\text{ 整除 } DJ+a\}.
\tag{1}
$$
这里筛的是检测频带的分子。原来的地址、角度和计数都不变。

**引理 12.571（代表元及其重复次数）。** 设 $A_0$ 为充分大的固定数，或 $A_0=2^{\lambda T}$，其中 $\lambda>0$ 固定。给定 $0<\eta<1$。对截断中任一层的周期 $M'$ 及 $d\mid M',\ d\le A^{1-\eta}$，一致地有
$$
 |\mathcal J_s|\asymp A/\log A,\qquad
 |\{J\in\mathcal J_s:J\equiv J_0\bmod d\}|
       \ll A/(d\log A).
\tag{2}
$$
常数可依赖 $\beta,\lambda,\eta$。固定 $A_0$ 时先选它，再取充分大的 $N$。

**证明。** 使用[陶哲轩《254A 补充讲义 5》定理 2 的一维线性筛](https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/)。在长 $W$ 的整数区间上，每个素数排除一个余数类。由中国剩余定理，对平方自由的 $b$，对应交集的计数为 $W/b+O(1)$。故局部密度为 $1/l$，筛至 $z$ 的乘积为 $\asymp1/\log z$，水平 $D_*$ 以下的余项总和为 $O(D_*)$。记 $\sigma=\log D_*/\log z$。固定 $\sigma>1$ 时上筛函数有限，$2<\sigma\le4$ 时下筛函数 $2e^\gamma\log(\sigma-1)/\sigma$ 严格为正。

对全区间，$l\nmid D$ 时 $DJ+a\equiv0\bmod l$ 恰好排除一个类。$l\mid D$ 时没有排除，可人为再排除一个类来取下界。取 $z=Z,\ D_*=A^{\beta+1/2}$，则 $2<\sigma<5/2$，且余项为 $o(A/\log A)$。这给出下界。

对等差数列写 $J=J_0+dy$，则 $W\asymp A/d\gg A^\eta$。只筛到 $z=A^{\eta/4}\le Z$，取 $D_*=A^{\eta/2}$。若某个筛素数排除整个数列，结论显然。否则对 $l\mid Dd$ 中缺少排除类的素数各补一类，上筛后再加回这些类的全部计数。截断内各记忆窗的素数均在 $[m/2,2m]$ 内，补回量至多
$$
 O(WT/m+T)=o(W/\log A)
$$
当 $A_0=2^{\lambda T}$ 时成立，因为 $T\log A/m=o(1)$ 且 $W\gg A^\eta$。若 $A_0$ 固定，充分大 $N$ 时已无须补回。取 $d=1$ 同时得到全区间的上界。$\square$

<a id="split"></a>

## 二　后层还能用什么角阶

为证明[指数界](3-12-long-memory-rule.md#main)，给定 $\varepsilon>0$，取
$$
 \lambda=2(1+\varepsilon),\qquad A_0=2^{\lambda T},
 \qquad \max(1/3,1/\lambda)<\beta<1/2,\qquad
 0<\eta<1-2/\lambda .
\tag{3}
$$
于是 $Z>2^T$。若后层 $r'>r$ 以角阶 $k\ge2$ 相遇，则
$$
 D\mid M',\qquad k j'=(DJ+a)M'/D .
\tag{4}
$$

- 若 $s\ne0$，则 $D>1$。至少一个指标不超过 $r$ 的素因子仍在后层记忆内，所以 $r'-r<T$。由[地址限制](3-12-long-memory-bands.md#gcd)，$k<2^T<Z$。于是 $(k,DJ+a)=1$，从而 $k\mid M'/D$。
- 若 $s=0$，令 $d=\gcd(k,M'),\ k=d\ell$。因 $(\ell,M'/d)=1$，有 $\ell\mid J$。因此要么 $k=d\mid M'$，要么 $\ell\ge Z$。

第一类竞争者的角阶都是周期的因子。第二类只可能在整数频带上出现。下一节分别估计两类的总影响。

[§12.291　共同分母](3-12-long-memory-bands.md#main) · [§12.293　因子代价](3-12-long-memory-cost.md#main)
