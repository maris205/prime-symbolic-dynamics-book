# 第十二章 §12.442　在一段斜率上同时看见旧表的波

<a id="main"></a>

## 一　把矩形下界扩展到更高的角阶

固定每组 $C=C_1^+$，取正角侧，仍使用[原接收表](3-12-recursive-lobes-table.md#main)的两个符号细类。设
$$
 \mathcal C=\{(k,j)\in\mathbb N^2:
 CX\le j\le 7DCX,\quad 0.99\le (k/a)/(j/C)\le1.06\}.
\tag{1}
$$
因 $DX\to0$，整段满足 $0<j<C/2$。在 $1\le t\le2$ 上，公共地址的根式严格介于一与二之间。

**引理 12.721（逐点方差下界）。** 对[原系数](3-12-shared-denominator-spectrum.md#main)一致有
$$
 \operatorname{Var}_V Z^+(k,j)\gg A/G\qquad ((k,j)\in\mathcal C).
\tag{2}
$$
因而对任意预定平移，完整方差满足
$$
 V_*\ \ge\ c_0\sum_{i,g}\frac A G
    \sum_{(k,j)\in\mathcal C}(j/C)^{-3}|F^+(k,j)|^2
     - O(b^{-\infty})
\tag{3}
$$
其中 $c_0>0$ 与 $D$ 无关。

**证明。** 只看 $\sigma=+1$。沿用[Haar 证明](3-12-recursive-lobes-lower.md#variance)，这次随 $j$ 选取不超过 $\epsilon AG/j$ 的最大二次幂 $T$。$\epsilon>0$ 为足够小的固定数。全段上 $T\gg b$，$T/(AG)=o(1)$，且
$$
 jT/(AG)\in(\epsilon/2,\epsilon],\qquad
 Tm/k\ll \epsilon\,\theta/(j/C)^2\ll4096\epsilon.
\tag{4}
$$
载频 $K\sim a$，而 $k=o(a)$。密度 $B(u)(1+\cos(2\pi K u))$ 满足 $\|B\|_\infty\ll m$、$\int|B'|\le G^{o(1)}$。在 $T$ 个等质量区间上对 $k,k\pm K$ 分部积分，条件平均函数的平方范数至多 $O((Tm+\int|B'|)/k)<1/2$。因此每个长 $T$ 的单位 Haar 系数均方至少 $1/2$。不同节点由[输入置换](3-12-recursive-lobes-sampling.md#haar)正交。

## 二　实际列之间的相位差

该细类有 $AG+O(b)$ 列，列权至多 $2A$，区间偏差 $O(b)$。按编号分成不交的长 $T$ 段，至少固定比例的段跨度至多 $4T/A$。每段前半和后半按次序配对，相距至少 $T/(8A)$。由 (4)，短跨度段的转角至多 $4\epsilon$ 圈，每对沿中点切线方向的投影差同号且模 $\gg\epsilon$。于是空间指数在该段的单位 Haar 系数模方 $\gg T\epsilon^2$。求和并除以 $G^2$ 得 (2)，另一细类独立，不会降低方差。

不同组的这些投影由既约分母分开，同一支路内的 $(k,j)$ 也由投影唯一决定。合并后的 $F^+$ 与抽样无关，$\delta\asymp(j/C)^2$。在[谱范数](3-12-shared-denominator-spectrum.md#main)里先扣除可忽略的误差，再用 $|v+w|^2\ge |v|^2/2-|w|^2$，得到 (3)。这里不允许观察抽样结果再选择平移。$\square$

[§12.441　局部衰减](3-12-shared-denominator-recursion.md#main) · [§12.443　双变量正核](3-12-shared-denominator-fejer.md#main)
