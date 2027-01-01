# 第十二章 §12.360　在频率分子上再做一次筛法

<a id="main"></a>

## 一　用小素数挑出难以接走的波

取 $Q=b^{25/2}$，对每个末周期 $K$ 保留
$$
 \mathcal L_K=\{1\le\ell\le W:\ p\nmid K+\ell
                         \text{ 对每个素数 }p<Q\}.
\tag{1}
$$
被筛的对象是频率 $\lambda_\ell$ 的分子。这里没有对 $K+\ell$ 为素数的概率作任何假设。

**引理 12.643（粗分子）。** 一致于整数 $K>0$，
$$
 |\mathcal L_K|\gg W/\log b .
\tag{2}
$$
若新增绕数的既约分母 $C>1$ 且命中这组波的第一阶，则 $C\ge Q$。

**证明。** 对长为 $W$ 的连续整数，任一平方自由模数 $d$ 的倍数计数为 $W/d+O(1)$，误差对起点一致。取筛法水平 $Y=b^{51/2}$，于是 $s=\log Y/\log Q=51/25>2$。应用一维 Rosser–Iwaniec 下界筛，局部密度 $1/p$ 满足维数一条件，得到
$$
 |\mathcal L_K|\ge W\prod_{p<Q}(1-1/p)
 \{f_{\rm lin}(s)-o(1)\}-O(Y).
$$
这里用到的下界及余项见 [Suzuki 讲义定理 14.8，第 98 页](https://www.suzuyu1729.com/notes/NagoyaSeminar2022/RosserIwaniec.pdf#page=98)，维数一时 $2<s\le4$ 的正性见[同讲义第 101 页](https://www.suzuyu1729.com/notes/NagoyaSeminar2022/RosserIwaniec.pdf#page=101)。筛权绝对值至多一，故余项总量至多常数乘 $Y$。Mertens 乘积给出主项 $\asymp W/\log Q$，且 $Y=o(W/\log b)$。这证明 (2)。最后由 $C\mid K+\ell$，任何 $C>1$ 都有一个至少为 $Q$ 的素因子。$\square$

<a id="short"></a>

## 二　为什么取最后一批链

只用 (2) 与[全层距界](3-12-offcenter-budget.md#count)还不够。应把 $Q\le C\le W$ 和 $C>W$ 分开。后者每个绕数至多命中一次，前者的物理层距受到额外限制。

取最后 $b^8$ 条链的末节点。它们与 $K_{\max}$ 相差至多 $(b+1)b^8=O(b^9)$ 个筛孔。若 $K\mid T\mid K_{\max}$，令 $j$ 为 $T$ 的素因子数，则只有 $O(b^9)$ 种 $j$，每个 $j\asymp b^{15}$。由[乘积宽度](3-12-sync-scale.md#main)和地址条件，
$$
 h=j\log_2 p_r-\log_2 C+O(1).
\tag{3}
$$
对 $C\le W$，每个 $j$ 只需 $O(\log b)$ 个整数层距，且这些 $h$ 都满足 $h\asymp b^{16}$。这一计数不要求 $T$ 的素因子连续。它只用了固定目标绕数的奇部和原链的嵌套结构。

[§12.359　逐块预算](3-12-offcenter-budget.md#main) · [§12.361　合并后的下界](3-12-offcenter-lower.md#main)
