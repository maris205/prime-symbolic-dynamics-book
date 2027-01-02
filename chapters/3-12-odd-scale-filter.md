# 第十二章 §12.531　能否只用几个共有素因子驱动全部分母

<a id="main"></a>

## 一　一个素因子只要两次平移

现在允许任意重排，暂时保留[早层整数商条件](3-12-moving-receivers-weight.md#main)。即 $m<r$ 时 $q\mid f$，后层为任意正整数绕数。选 $h=3$ 或 $4$ 使 $r-h$ 为单块层，逐记录取该层最大绕数类 $q_0$。沿用[奇数空间行检验](3-12-moving-receivers-cover.md#main)，$K_*=G_J$，$Y=1+2v/K_*$。设 $A=q_0/q=T/C'$ 已约分，两指标均为整数时 $T,C'$ 为奇数，$T\mid K_*$。

**引理 12.810（额外的素因子幂）。** 若 $p$ 是 $C'$ 的任一素因子，令 $a_p=\nu_p(K_*)$，则实际命中必有
$$
 p^{a_p+1}\mid K_*+2v,\qquad \nu_p(|v|)=a_p .
\tag{1}
$$
给定含 $s_0$ 个不同奇素数的集合 $\mathcal P$，存在至多 $2^{s_0}$ 项的指数和
$$
 F(n)=\sum_j b_j e(nt_j),\qquad
 F(K_*)=1,\quad \sum_j |b_j|\le C_{\rm abs},
\tag{2}
$$
对任何被集合中某个 $p^{a_p+1}$ 整除的 $n$，均有 $F(n)=0$。

**证明。** 角阶要求 $(K_*/T)C'\mid K_*+2v$。因 $p\nmid T$，右边比 $K_*$ 至少多一个 $p$ 因子。作差且 $p$ 为奇数即得 (1)。这也证明中心只能由 $C'=1$ 命中。参见[有限整除证明](../lean/OddScale.lean)。

取 $t_p=m_p/p^{a_p+1}$，使 $K_*t_p\equiv(p-1)/(2p)\pmod1$，由 $K_*/p^{a_p}$ 与 $p$ 互素可取。令
$$
 F(n)=\prod_{p\in\mathcal P}
 \frac{1-e(nt_p)}{1-e(K_*t_p)} .
$$
每因子系数绝对值之和为 $1/\cos(\pi/(2p))$。由 $\sum_{n\ge3}n^{-2}<\infty$，全部因子相乘仍有绝对上界。展开得 (2)。$\square$

## 二　平移数受角窗长度约束

对截断内的后层，只需考虑 $\nu_2(q)=\nu_2(q_0)$ 且地址可能进入本次检验的 $q\nmid f$。称 $\mathcal P$ 覆盖它们，若每个这样的 $q$ 的 $q/\gcd(q,f)$ 至少含 $\mathcal P$ 中的一个素因子。由于 $q_0\mid f$，这些因子也整除 $C'=q/\gcd(q,q_0)$。允许集合依赖预留记录，有统一的个数上界 $s_0$。

**定理 12.811（共有素因子下界）。** 令 $\kappa=\log(2b)/b$。存在固定 $c_*>0$，若
$$
 2^{s_0/2}\kappa\le c_* ,
\tag{3}
$$
则 $V_*\gg1$。特别地，要使 $V_*\to0$，即使分母尺度和物理层距都已充分分散，统一覆盖所需的素因子数仍须至少为
$$
 2\log_2(b/\log(2b))-O(1).
$$

**证明。** 在[提前观测的提升测度](3-12-joint-modes-guard.md#main)上，把每个原子沿角坐标平移 $t_j$，赋复权 $b_j$ 后相加，空间坐标不动。频率 $K_*+2v$ 的读数乘上 $F(K_*+2v)$。故被覆盖的非整数商在全部检验频率上精确消失。零偏移保持不变，其他频率乘子的模一致有界。

剩余的 $q\mid f$ 按[整数商的层距分类](3-12-joint-modes-early.md#main)。远端的 $\log_2 A$ 在 $l\log_2 p_r+o(1)$ 附近，$l>0$，故按候选块求 $1/\log A$ 之和 $\ll\kappa$。取 $M=2^{s_0}$，在[角窗覆盖](3-12-integer-growth-cover.md#main)中取密度门槛 $D=M$，由 (3) 有 $1\le D\le b^3$。先标格、扩张并取角根，再对每个 $t_j$ 把这些集合一起平移，取并集后映到 $2\eta$，最后用次数至多 $.0025K_*$ 的 Fejér 核卷积。所得 $0\le g\le1$ 满足
$$
 \mathbb E\int g\ll M\kappa/\sqrt D,\qquad
 \mathbb E\int (1-g(2\eta))\,d|\widetilde\mu_{\rm far}|
 \ll \kappa\sqrt D .
\tag{4}
$$
第一式按平移数计长度。第二式中 $\widetilde\mu_{\rm far}$ 是平移后的复测度，未标质量与卷积尾只乘 $\sum_j|b_j|$。标出原子的每个平移副本都有同样的保护距离。这是 (2) 两个不同估计各自的用途。

将 $1-g(2\eta)$ 与中心指数相乘，再同目标作[奇数行空间配对](3-12-joint-modes-guard.md#main)。此时不用对已消失的非整数商取总变差，因为展开中只用 $|2v|\le .005 K_*$ 的已筛读数。目标只在 $v=0$ 进入，平均能量至少为固定 $c>0$。同层其他整数类各至多进入一个非零 $v$，仍只付 $O(\mathbb E\int g)$。远端用 (4)，合并读数用 (2) 及 Cauchy，得到
$$
 c\le C\big(\sqrt M\,\kappa+\sqrt{V_*}+O(r^{-5})\big).
$$
选小 $c_*$ 即证。$\square$

例如所有新分母都含三，即使额外素因子无穷增长，仍只需一个素因子。[本次构造](3-12-odd-scale-plan.md#main)的分母是许多互异的素数，跨前缀复用同一个分母与让全部分母共享一个素因子有实质差别。

[§12.530　抽样涨落](3-12-odd-scale-fraction.md#main) · [§12.532　任意绕数网格](3-12-odd-scale-grid.md#main)
