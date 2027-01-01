# 第十二章 §12.440　从实际列读出同一个空间模

<a id="main"></a>

## 一　精确的标签和近似的振幅

对一个原接收分母的全部活动列，写
$$
 Z^\pm(k,j)=G^{-1}\sum_{s\ {\rm active}}
        e(\pm k\phi_s-j(s+1/2)/G).
\tag{1}
$$
这里 $\phi_s$ 按物理列记。使用[完整谱](3-12-long-memory-rule.md#formula)中的范数，包含 $\delta^{-3/2}$、两侧的 $1/2$、面积平均与高度积分。沿用[去宽度和截尾](3-12-recursive-lobes-upper.md#main)，误差比 $b$ 的任何固定负幂小，记为 $O(b^{-\infty})$。新物理层仍在同一截断内，最大物理周期对数为 $O(b^{46})$。$0<\alpha<1/3$ 使宽度相位在截断内一致可去。

**引理 12.719（合并公式）。** 对每一复制端，只保留 $k'=P_d k$、$0<j<G/2$，在其实际地址上用
$$
 e(\pm k\beta_d-j\tau_d)\,Z^\pm(k,j)
\tag{2}
$$
替代该端的两侧读数，余弦因子另乘。恢复不活动列的绕数一基准。所有这些替换合计的谱范数误差为 $O(b^{-\infty})$。在此谱范数误差内，[公共地址](3-12-shared-denominator-grid.md#main)有效时，整支读数为 (1) 乘
$$
 F^\pm(k,j)=\sum_{d=0}^{D-1}e(\pm k\beta_d-j\tau_d).
\tag{3}
$$
公共地址外，只加实际被读到的那些项。

## 二　为什么非倍数角阶不形成另一片大波

**证明。** 写 $P=P_d$，$x'=j/(PG)$。地址要求 $k'\asymp(Pa)^2x'$。对 $x'\ge1/2$，每阶由周期 Parseval 和 $\sum_{n\ge1}n^{-3/2}<\infty$ 得空间加权和 $O(1)$，再对 $k'\gg(Pa)^2$ 求和，代价 $O(1/(Pa))$。对 $0<x'<1/2$ 有
$$
 k'\gg PG/C^2 .
\tag{4}
$$
[逐块证明](3-12-shared-denominator-budget.md#main)中非倍数阶和倍数阶搬动误差，每阶空间范数平方粗估都至多 $O((Pb)^{3/2})$。由 (4) 求角阶尾，总费用 $\ll P b^{3/2} C/\sqrt G$。绕数一上删掉的掩码也用相同的地址尾与短和界。注意 $\log P=O(Db)$、$\log C=O(b)$ 而 $\log G\gg b^{41}$。

## 三　中间表的半格相位

倍数阶的中间表以 $j/G=x$ 为旧空间频率。即使在 $x'<1/2$ 内，$x\ge1/2$ 的部分也可丢掉。此时 $(k'x')^{-3/2}=(kx)^{-3/2}$，中间表乘子模至多一，旧系数按模 $G$ 用 Parseval，$k\gg a^2$，故代价 $O(1/a)$。

对于 $0<x<1/2$，将每列的 $P$ 个半格点绕原中点对称求和。令 $w$ 为最接近 $PG\tau_d$ 的整数，得到的空间乘子为
$$
 e(-jw/(PG))\frac{\sin(\pi j/G)}{P\sin(\pi j/(PG))}
       = e(-j\tau_d)+O(x).
\tag{5}
$$
误差平方乘 $x^{-3/2}$ 仍有界。对旧表用 Parseval，求 $k\gg G/C^2$ 的尾，代价 $O(C/\sqrt G)$。每一支内 $(k',j)$ 唯一确定投影，反之亦然。跨支、跨块可以先取范数再加，项数只按 $b$ 的固定次幂增长。所需保留的 $k\ll a^2$ 和物理空间指标均落在原截断内。这证明了误差估计。最后由 $q'=q/P$，同一旧角频率要求 $k'=Pk$，再由 $\delta$ 相等得到短表指标仍为 $j$。$\square$

[§12.439　原权重](3-12-shared-denominator-budget.md#main) · [§12.441　三叉递归](3-12-shared-denominator-recursion.md#main) · [整数核验](../lean/SharedDenominator.lean)
