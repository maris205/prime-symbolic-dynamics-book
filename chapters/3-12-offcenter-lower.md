# 第十二章 §12.361　允许所有非整倍数增补后的下界

<a id="main"></a>

## 一　先比较绝对振幅

**完成[定理 12.637](3-12-offcenter-rule.md#lower)的证明。** 对最后 $b^8$ 条链中的每个末周期 $K$，在[保留集](3-12-offcenter-sieve.md#main)上写
$$
 Z_\ell=X_\ell+G_\ell,\qquad
 \|Z\|_{\mathcal L,1}=\sum_{\ell\in\mathcal L_K}
                    \mathbb E\int_1^2 |Z_\ell|\,dt .
$$
$X$ 为旧表的合并值，$G$ 包括全部新增命中。绕数一在此投影需要角阶至少为 $f$，超出截断，替换它不产生减项。由[末波的逐项下界](3-12-relay-terminal.md#last)，
$$
 \|X\|_{\mathcal L,1}\gg |\mathcal L_K|/P_0
                  \gg b^{12}/\log b .
\tag{1}
$$
对 $C>W$ 的命中，[全层距求和](3-12-offcenter-budget.md#count)至多给出 $O(b^{16/3})$。其余命中有 $Q\le C\le W$。由[层距计数](3-12-offcenter-sieve.md#short)和[单块引理](3-12-offcenter-budget.md#main)，后一部分合计
$$
 \ll (1+W/Q)\,b^9\log b\,(b^{16})^{-2/3}
 \ll b^{71/6}\log b=o(b^{12}/\log b).
\tag{2}
$$
这里 $71/6=27/2+9-32/3$。比较的是同一批偏移上的总量，不需要给不同绕数分配互不重叠的列或假设它们相互独立。

<a id="energy"></a>

## 二　再平方计入完整方差

三角不等式给出 $\|Z\|_{\mathcal L,1}\gg |\mathcal L_K|/P_0$。由 Cauchy 不等式，
$$
 \sum_{\ell\in\mathcal L_K}\mathbb E\int_1^2|Z_\ell|^2\,dt
 \ge\frac{\|Z\|_{\mathcal L,1}^2}{|\mathcal L_K|}
 \gg \frac{W}{P_0^2\log b}.
$$
不同末节点给出不同最简分母，$\lambda_\ell\asymp1$。这些都是[完整方差](3-12-long-memory-rule.md#formula)中已经合并的投影。按 $U$ 的正交性，乘以一个固定的正系数后可全部保留，另减原截断误差。故
$$
 V_*\gg b^8\frac{W}{P_0^2\log b}\gg b^6/\log b .
\tag{3}
$$

若只允许 $C\ge b^{20}$，则对任一末节点全部 $W$ 条正偏移，新增读数的绝对积分之和 $\ll (1+W/b^{20})b^{16/3}\ll b^{34/3}=o(W/P_0)$。此时不需要筛法，所有 $P_0$ 条链都可以计入，故 $V_*\gg W/P_0\gg b^{12}$。$\square$

**参数的余量。** 对任意固定 $0<\delta<1/2$，还可取 $Q=b^{13-\delta}$、$Y=b^{26-\delta}$ 及最后 $\lfloor b^{26/3-2\delta}\rfloor$ 条链。筛法参数 $(26-\delta)/(13-\delta)>2$，余项仍为 $o(W/\log b)$。式 (2) 的指数变成
$$
 (13+\delta)+(1+26/3-2\delta)-32/3=12-\delta .
$$
故 (3) 的右端可以换成 $b^{20/3-2\delta}/\log b$。对每个固定 $\epsilon>0$，取足够小的 $\delta$ 后即得 $V_*\gg_\epsilon b^{20/3-\epsilon}$。这里不声称达到端点。

<a id="scope"></a>

## 三　这个下界依赖哪里

用到旧表的地方有两处。第一，旧波在同频合并后仍有统一的单条振幅。第二，目标绕数的奇部限制了接收比分子的范围。若重排原表使素因子数的上限远高于所有末节点，式 (2) 中的层数会改变。若允许加上整倍数接收列，$C=1$ 可通过每一次筛选。两种改变都需要新的证明。

[§12.360　分子筛](3-12-offcenter-sieve.md#main) · [§12.362　任意绕数表](3-12-offcenter-graph.md#main)
