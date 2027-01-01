# 第十二章 §12.311　距原谱权重还差多少

<a id="main"></a>

## 一　可以去掉固定的幂次余量

设
$$
 B(T)=\sup_B T^{-3/2}\sum_{k\le T} E_{B,k},\qquad T\ge2 ,
$$
只对充分大块取上确界。[定理 12.580](3-12-cross-chain-rule.md#main)的假设给出 $B(T)\ll T^{-\sigma}$。上一节证明所需的衰减可以更慢。

**命题 12.590（较弱的角阶平均条件）。** 若有固定 $c_1>0,\ 0<a<1$ 使
$$
 B(T)\ll\exp(-c_1(\log T)^a),
\tag{1}
$$
则仍有 $\mathscr V_R/N\gg1$。例如，只要存在这样的 $a,c_1$ 使
$$
 \sup_B\sum_{k\ge1}k^{-3/2}\exp(c_1(\log(2k))^a)E_{B,k}<\infty ,
\tag{2}
$$
就能使用这一结论。因 $t^{3/2}\exp(-c_1(\log(2t))^a)$ 最终递增且趋于无穷，(2) 推出 (1)。

**证明。** $\alpha\ge1/3$ 时沿用宽度下界。其余情形仍用[原检测权重](3-12-cross-chain-test.md#setup)。下文 $c'>0$ 允许逐行减小。由[双重正平均 (4)](3-12-cross-chain-mass.md#fejer)，
$$
 \mathbb E\sum_{\mu(q)\le\tau}\mu(q)
 \ll \exp(-c'(\log(1/\tau))^a).
\tag{3}
$$
所以最大比例仍有固定正期望。按 $K^{-1/2}$ 分割比例后，[互异商估计](3-12-cross-chain-mass.md#consequence)变为 $O(\sqrt K\exp(-c'(\log K)^a))$。于是 $Q\le K\le A$ 的二进交叉代价合计 $O(A\exp(-c'(\log Q)^a))$。这里和以下用到了
$$
 \sum_{n\ge n_0}\exp(-b n^a)
 \le\exp(-b n_0^a/2)\sum_{n\ge1}\exp(-b n^a/2).
$$

为与检测密度比较，只须 $\rho\gg(\log Q)^{-C}$。对每个 $n=2^j$，$(n,2n]$ 中的素数全都整除 $\binom{2n}n\le4^n$，个数为 $O(n/\log n)$。故素数倒数在每段的和为 $O(1/j)$，加至 $Q$ 后为 $O(\log\log Q)$。对密度乘积取对数即得所需界。因此可先选足够大的固定 $Q$。

对 $K>A$，沿用[上一节](3-12-cross-chain-floor.md#main)的两部分估计。由 (3)，小比例部分为 $O_Q(A\exp(-c'(\log(1/\tau))^a))$。大比例部分同时有两个界
$$
 \ll \sqrt{A/\tau},\qquad
 \ll A^{5/4}\exp(-b(\log K)^a)\tau^{-1/2}
\tag{4}
$$
其中 $b>0$，第二式由能量和 $B(2K)$ 得到。令 $K_*=\exp((C_1\log A)^{1/a})$。

- 当 $A<K\le K_*$，取 $\tau=A^{-1/2}$。仅有 $O((\log A)^{1/a})$ 个二进段，(4) 第一式与小比例项之和累计为 $o_Q(A)$。
- 当 $K>K_*$，取 $\tau=\exp(-b(\log K)^a)$。大比例部分由 (4) 第二式得 $O(A^{5/4}\exp(-b(\log K)^a/2))$，对足够大固定 $C_1$，尾和为 $o(A)$。小比例部分至多为 $O_Q(A\exp(-c'(\log K)^{a^2}))$，尾和同样为 $o_Q(A)$。

按[完整下界的最后一步](3-12-cross-chain-floor.md#finish)先定 $A_0$ 再增大 $N$，即证。$\square$

<a id="endpoint"></a>

## 二　只按原权重有界时还缺什么

完整展开含有 $(kx)^{-3/2}$。若只给出
$$
 \sup_B\sum_{k\ge1}k^{-3/2} E_{B,k}<\infty ,
\tag{5}
$$
直接估计只得 $B(T)=O(1)$，没有 (1) 的一致衰减率。作为纯数列的例子，令第 $m$ 个块只在 $k=m$ 放置 $m^{3/2}$，则 (5) 的值为一，而 $B(m)\ge1$。这个例子没有构造成角度表，不能当作动力学反例。若仅在合并同频波后检查低频能量，也不能直接把结果代入块内条件。

[两条交错长链](3-12-cross-chain-schedule.md#main)在最强的逐角阶条件下就已经有界。它们接走了 $2/b$ 的波，也保留了 $1/b$ 的波。对更一般的耦合，[七孔表](3-12-critical-focus.md#main)给出了满足 (5) 的单阶集中实例。[高度分布定理](3-12-critical-rule.md#main)直接使用 (5)，排除了在所有高度上将均方根改善到 $o(R^{1/4})$ 的可能。逐窗一致下界的已知范围见[共同尺度判据](3-12-sync-floor.md#main)和[跨层能量条件](3-12-sync-energy.md#main)。

[§12.301　问题与假设](3-12-cross-chain-rule.md#main) · [§12.306　跨链收益](3-12-cross-chain-mean.md#main) · [§11.49　复算](3-11-cross-chain.md#run)
