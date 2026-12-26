# 第十二章 §12.188　同时压低越来越多的低阶读数

取[§12.187 的固定日程](3-12-wind-wheel.md#schedule)，在第 $j$ 阶段记 $N=N_j,\ J=j+1,\ P=P_j$，考察窗 $R=N^2$。对 $N\le n<2N$，取奇标号 $t=2n+1$ 的唯一组 $i$，写 $d=d(t)$。对[§12.185 的两个读数](3-12-wind-slope.md#ray)使用简写
$$
A_{i,\ell}=A_{\ell q_i,\ell m_i},\qquad
A^{\rm H}_{i,\ell}=A^{\rm H}_{\ell q_i,\ell m_i}.
$$
下标 $i$ 在这里指定测量方向，读数包含所有速度组。它们没有除以该方向上原有谐波的个数。

<a id="product"></a>

## 一　对实际门槛成立的乘积

**定理 12.440（共同低阶的消去）。** 对 $1\le\ell\le J$，全窗一致有
$$
A_{i,\ell}(y)=
\frac{e(\ell\theta(d))}{\ell}
\sin\!\left(\frac{2\pi\nu\ell y}{t}\right)
\prod_{p\mid P/d}
 \left(1+\frac{e(\ell d^{-1}u_p/J)}p\right)+O_\nu(N^{-1/5}).
\tag{1}
$$
其中 $e(x)=\exp(2\pi\mathrm i x)$，$d^{-1}$ 取模 $J$ 的逆元。相同公式对 $A^{\rm H}_{i,\ell}$ 成立。特别是
$$
\boxed{\quad
\sup_{R\le y\le2R}\frac1N\sum_{N\le n<2N}
 \sum_{\ell=1}^{J-1}\big(|A_{i,\ell}(y)|^2+
                  |A^{\rm H}_{i,\ell}(y)|^2\big)\ll_\nu e^{-2J}.
\quad}
\tag{2}
$$
这是在 $N$ 个指定组的前 $J-1$ 阶方向上的平均。没有对一个方向中各组分别平方，也没有把这些方向以外的频率算进去。

**证明第一步，真实速度的误差。** 对[§12.187 式 (8)](3-12-wind-wheel.md#alias)中的 $t'=ft$，实际速度 $v'$ 与宽度 $h'$ 满足
$$
h'\asymp(fN)^{1/3},\quad
v'/h'=t'/2+O((fN)^{-1/3}).
$$
这是因为组中心为 $h't'/2-3/2$，调和平均离中心 $O((h')^2/B')$，又允许 $O(1)$ 的速度移动。由 (5) 的增长条件，$v'\ll(PN)^{4/3}=o(N^2)$。展开平方根即得
$$
\left|z_{i'}(y)-\frac{2\nu y}{ft}\right|
\ll_\nu N^2(fN)^{-7/3}+\frac{(fN)^{5/3}}{N^2}
\ll_\nu P^{5/3}N^{-1/3}.
\tag{3}
$$
第一项来自线性速度偏移，第二项是平方根修正。对 $\sin(\pi k z)/k$ 使用关于 $z$ 的 $\pi$-Lipschitz 界，求和至多 $P$ 项，总代价 $O_\nu(P^{8/3}N^{-1/3})=O_\nu(N^{-1/5})$，与 $k$ 无关。

按[命题 12.439](3-12-wind-wheel.md#alias)，同一二维频率的全部项均在本阶段，且 $k=\ell f$，所以正弦因子相同。提出 $e(\ell\theta(d))$ 后用[模相位公式](3-12-wind-wheel.md#wheel)，余下的和为
$$
\sum_{f\mid P/d}\frac1f\prod_{p\mid f} e(\ell d^{-1}u_p/J).
$$
平方自由因子的展开恰给 (1)。

<a id="leak"></a>

## 二　换回原来的均匀面积

**第二步。** $y\le2N^2$ 时，可能活跃的组数为 $O(N^{3/2})$，因为 $\alpha=1/4$ 且 $B\ll N^2$。有效序号 $n'\ll N^{3/2}<N^2$，后续阶段尚未进入。按[§12.185 式 (4)](3-12-wind-slope.md#ray)，同一阶段若 $kq_{i'}=\ell q_i=r$ 但两斜率不同，则
$$
|km_{i'}-\ell m_i|=r\,|M_{b',c'}-M_{b,c}|/Q\ge N^8 .
$$
故每项至多 $O(N^{-4})$。以前阶段的参数偏移与本阶段相隔至少 $2^{-j-6}$，乘以 $r\ge Q$ 后更大。每组至多一个 $k$ 能进入该读数，因而
$$
\sup_{y,i,\ell}|A^{\rm H}_{i,\ell}-A_{i,\ell}|\ll N^{-5/2}.
\tag{4}
$$
主项中的抵消因此也能在原始均匀输入上读出。

<a id="mean"></a>

## 三　为什么被筛掉的因子不会破坏平均

**第三步。** 对 $1\le\ell<J$，$\ell d^{-1}$ 不是模 $J$ 的零元。因此
$$
\sum_{u=1}^{J-1}\cos(2\pi\ell d^{-1}u/J)=-1.
$$
对乘积模取对数。每个局部项给出相应余弦除以 $p$，误差 $O(p^{-2})$ 的总和有界。[§12.187 式 (4)](3-12-wind-wheel.md#schedule)的倒数和配平，使得全轮对数模为 $-J+O(1)$，对所有非零余类一致。去掉已命中的素数后，上界为
$$
-J+O(1)+D(t),\qquad D(t)=\sum_{p\mid d(t)}p^{-1}.
$$
因 $P$ 为奇数，$2n+1$ 在每个长 $P$ 段遍历所有余类。中国剩余定理给出
$$
\frac1P\sum_{t\bmod P}\exp(2D(t))
 =\prod_{p\mid P}\left(1+\frac{\exp(2/p)-1}{p}\right)\ll1.
\tag{5}
$$
$N\ge P$，故非负量在这 $N$ 个标号上的均值也有界。用 $\sum_{\ell\ge1}\ell^{-2}<\infty$ 及 $J N^{-2/5}=o(e^{-2J})$，得 (2)。$\square$

每个固定阶最终都落在这个区间中。证明的关键在于同一素数同时改变筛除记录、绕数和模平移。若只用命中次数，(3) 的误差估计仍可用，但角频率不再保证按 $f\mid P/d$ 完整相遇。

[§12.187　绕数规则](3-12-wind-wheel.md#wheel) · [§12.189　没有被消掉的阶](3-12-wind-escape.md#main) · [§11.36　有限乘积](3-11-winding.md#product)
