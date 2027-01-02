# 第十二章 §12.542　在实际地址上分离倍数角阶

<a id="main"></a>

## 一　角阶放大，空间指标不变

沿用[十二份接收端](3-12-root-order-sieve.md#main)。下文误差 $O(b^{-\infty})$ 表示比 $b$ 的任意固定负幂小。对固定的 $i,g,C$，记原件的正负角侧读数为
$$
 Z^\pm(k,j;w)=G^{-1}\sum_{v=0}^{n-1}
 e\big(\pm k\eta_v(w)-j(s_v+1/2)/G\big),
$$
其中 $s_v$ 是原活动列。去掉公共余弦因子 $1/2$。在第 $h$ 份上，若物理短表指标为 $(Hk,j)$，则
$$
 y=|\omega|/f=kC/G,\quad z=\delta/y=j/C,\quad
 w=\sqrt{5ty/(4z)},\qquad
 \text{地址}=2^r(HG/C)w .
\tag{1}
$$
因此相同的 $k,j$ 给出相同的角频率和高度频率 $\delta=kj/G$。令 $\mathcal A(w)$ 为地址在各自三个指定层内的份数下标集。

**引理 12.822（实际返回的合并公式）。** 在[完整谱](3-12-long-memory-rule.md#formula)的范数内，全部奇分母读数可同时替换为
$$
 \boxed{\displaystyle
 Z^\pm(k,j;w)\sum_{h\in\mathcal A(w)}e(-j\tau_h),
 \qquad k\ge1,\quad 0<j<G/2 .}
\tag{2}
$$
同时将这些块的普通绕数恢复成整块基准。合计范数误差为 $O(b^{-\infty})$，其中包括全部新增非倍数角阶。即使原件在某位置没有读到，$Z^\pm$ 仍用[第 12.541 节式 (3) 的共同旧表](3-12-root-order-sieve.md#main)计算。

## 二　非倍数角阶在哪里才会被读到

**证明。** 依照[完整截断与去宽度](3-12-shared-denominator-spectrum.md#main)，本批所有物理周期的对数为 $O(b^{46})$，且 $0<\alpha<1/3$，故截断和去宽度误差可忽略。写实际角阶 $k'$、$x'=j/(HG)$、$\gamma_h=(HG/C)\sqrt{a/d}$。地址要求 $k'/x'\asymp\gamma_h^2$。对 $x'\ge1/2$，分周期使用 Parseval 再求 $k'\gg\gamma_h^2$ 的尾，每份能量 $O(1/\gamma_h)$。这里和下文须注意，同一 $k'$ 在不同 $j$ 可能读到不同位置。按旧表的两个平移符号拆开，每一部分的位置相位为模一公因子，故 Parseval 仍可使用。

在 $0<x'<1/2$，一定有
$$
 k'\ge K_h=c_0 HG/(NC^2)\gg H ,
$$
其中 $c_0>0$ 足够小。对 $H>1$，非倍数部分由[定理 12.820](3-12-root-order-budget.md#choice)的尾和控制，能量至多
$$
 O\big(\sqrt{pH/K_h}\big)=O\big(C\sqrt{pN/G}\big).
\tag{3}
$$
为处理不同 $j$ 的位置，用同一排列，分别把非对应符号的整包置零。式 (2) 的[片段上界](3-12-root-order-budget.md#main)仍由未置零的原费用控制，因为每包要么完整保留，要么完全删去。这样每个符号只需对固定相位用一次尾界。普通绕数被删去的掩码也由[短和及地址尾](3-12-odd-scale-budget.md#main)控制。

## 三　搬动与半格误差

倍数阶的搬动在每阶花费 $O((Hb)^{3/2}\sqrt p)$。同样按符号拆开，因两个活动列表有共同前缀，置零不影响前缀差上界。乘角阶尾 $O(K_h^{-1/2})$ 后仍比 $b$ 的任意负幂小。此处 $\log H=O(b)$，$\log G\gg b^{41}$。

逐列重复的中间表满足 $k'x'=kj/G$。对 $x=j/G\ge1/2$，按旧表周期做 Parseval，角阶 $k\gg\gamma_0^2$，能量 $O(1/\gamma_0)$。对 $0<x<1/2$，设 $d_h$ 为最接近 $HG\tau_h$ 的整数，半格求和给出
$$
 e(-jd_h/(HG))\frac{\sin(\pi j/G)}{H\sin(\pi j/(HG))}
       = e(-j\tau_h)+O(x).
\tag{4}
$$
平方误差乘 $x^{-3/2}$ 后有界，按旧表求角阶尾，费用 $O(C\sqrt{N/G})$。由 (1)，各份恰在共同的 $w$ 读同一旧表。全部份数和标签仅为 $b$ 的多项式个，误差按范数相加，仍为 $O(b^{-\infty})$。$\square$

式 (3) 和[原权重下界](3-12-root-order-lower.md#main)可以同时成立。原权重计入每一档角阶，实际地址把最昂贵的低阶部分排除在这个高度窗外。

[§12.541　物理分列](3-12-root-order-sieve.md#main) · [§12.543　十二项平移](3-12-root-order-return.md#main) · [有限列的实际误差](3-11-root-order.md#positions)
