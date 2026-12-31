# 第十二章 §12.293　合计所有后层的竞争

<a id="main"></a>

## 一　以同一块的完整输出作比较

**命题 12.572（保留的检测能量）。** 在[上一节的选择](3-12-long-memory-sift.md#split)下，一致地对 $6/5\le u\le7/5$ 有
$$
 \sum_{s=0}^{M-1}\sum_{J\in\mathcal J_s}
 \mathbb E|A_\delta(\delta u^2/A)|^2\gg A/\log A,
 \qquad \delta=J+s/M .
\tag{1}
$$

**证明。** 固定预留记录。把各 $(s,J)$ 上的角函数合成向量，范数平方按这些指标求和并对 $U,V$ 积分。记目标为 $F$，后层 $k\mid M'$ 的全部项为 $G$，其余为 $E$。它们都含原来的半格与宽度相位。由[式 (5)](3-12-long-memory-bands.md#position)及[代表元计数](3-12-long-memory-sift.md#main)，
$$
 \|F\|^2=\sum_s|\mathcal J_s|\,\mathbb E|D_{B,1,s}(u)|^2
       \asymp A/\log A .
\tag{2}
$$

<a id="divisors"></a>

## 二　角阶是周期因子的情形

固定一个候选块 $B'$ 和一个 $k=d>1,\ d\mid M'$。读取位置 $duX/X'$ 与 $(s,J)$ 无关。在准许的指标中，$j'=\delta M'/d$ 模 $M'$ 相同，当且仅当 $\delta$ 相差 $d$ 的整数倍，即 $s$ 相同且 $J$ 同余模 $d$。故 Parseval 给出这一向量的范数平方上界
$$
 \ll\begin{cases}
 A/(d\log A),& d\le A^{1-\eta},\\
 A^\eta,&d>A^{1-\eta}.
 \end{cases}
\tag{3}
$$
第二行只用了区间中每类至多 $1+A/d$ 个整数。

先加第一行的范数。固定 $d,u$，地址 $duX$ 只在一层，最多有两块。所有可能的 $d\le(2m)^T$ 用到的素数指标在 $[r-T,r+O(T\log m)]$ 内。把这个区间记作 $I$，除以 $\|F\|$ 后的代价至多为常数乘
$$
 \prod_{i\in I}(1+p_i^{-1/2})-1
 \le\exp\big(O(T\log m/\sqrt m)\big)-1=o(1).
\tag{4}
$$

第二行要把候选层数算得更细。含 $i$ 个素因子的 $d$ 落在 $[(m/2)^i,(2m)^i]$ 内，所以 $\log_2 d$ 的区间长仅为 $2i$。固定 $i$ 只遇到 $O(i+1)$ 个层，合计 $O(T^2)$ 个块。每块至多 $2^T$ 个因子。除以 $\|F\|$ 后，第二行的范数和至多为
$$
 O\big(T^2 2^T A^{-(1-\eta)/2}\sqrt{\log A}\big)=o(1)
\tag{5}
$$
因为 $\lambda(1-\eta)>2$。故 $\|G\|=o(\|F\|)$。

<a id="integer"></a>

## 三　只剩整数频带时改用角频率

对 $E$ 只需估计它与目标的内积。其地址为 $d\ell uX$，其中 $d\mid M',\ Z\le\ell\le A$。在上一段的每个对数区间加长 $\log_2 A=O(T)$，仍只遇到 $O(T^2)$ 个块。固定 $B',k$，分解 $d=\gcd(k,M'),\ \ell=k/d$ 唯一。因 $\ell\mid J$，涉及的 $J$ 不超过 $A/Z$ 个。

按[绕数分布](3-12-growing-floor.md#mass)记 $\mu_B(f)$ 为块内绕数等于正整数 $f$ 的列比例，在其余点补零。目标在角频率 $\pm f$ 的系数模至多 $\mu_B(f)/2$，竞争者的至多 $\mu_{B'}(f/k)/2$。固定 $f$ 时不同 $k$ 对应不同的商。故每块的内积绝对值至多为
$$
 \frac{A}{2Z}\sum_{f\ge1}\mu_B(f)\sum_{k\ge2}\mu_{B'}(f/k)
 \le\frac{A}{2Z}.
\tag{6}
$$
即 $|\langle F,E\rangle|\ll T^2 A/Z=o(A/\log A)$。展开 $\|F+G+E\|^2$，保留目标和两个交叉项，舍去非负的 $\|G+E\|^2$，得到 (1)。$\square$

<a id="finish"></a>

## 四　从检测能量回到整条谱

将 (1) 乘以 $2u^2 A^{-3/2}$ 积分。所有入选标号互异，每个标号中保留了全部竞争者。因此由[定量展开](3-12-long-memory-rule.md#formula)，
$$
 \frac{\mathscr V_R}{N}\gg
 \frac1{\sqrt A\log A}\asymp \frac{2^{-(1+\varepsilon)T}}{T}.
$$
这里 $H^{-1/3}=o(A^{-1/2}/\log A)$。再用[两项主部之差](3-12-phase-scale.md#linear) $\|S_v-\mathcal M\|_2\ll1+R^{(3\alpha-1)/2}$，其指数严格小于 $1/4$。这就证明了[定理 12.569](3-12-long-memory-rule.md#main)的 (4)。

例如 $L_r=2+\lfloor\log_2 r\rfloor$ 在大层成立时，下界是 $\mathscr V_R/N\gg_\varepsilon(\log N)^{-1-\varepsilon}/\log\log N$。这个损失来自检测所用的高度和代表元密度。它不表示某条返回规则已实现此降幅。

[§12.292　筛选频率](3-12-long-memory-sift.md#main) · [§12.294　宽度相位](3-12-long-memory-width.md#main)
