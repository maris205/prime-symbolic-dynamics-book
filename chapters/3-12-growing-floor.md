# 第十二章 §12.282　把空间零阶放回完整计数

<a id="main"></a>

## 一　同一个零阶会在许多整数频带中出现

**命题 12.561（零阶的累计损失）。** 在[引理 12.560](3-12-growing-position.md#main)的共同区间内，写 $T=|\mathcal P|$。固定预留记录，取 $U,V$ 的二范数。每个 $u\in[6/5,7/5]$ 都有
$$
 \sum_{P\in\mathcal P}\|A_P(Pu^2/A)\|^2
 \ge T\|D_{B,1,0}(u)\|^2-O_L(\sqrt T+1).
\tag{1}
$$
误差常数与 $K$、余数类数和所有绕数的大小无关。这里及下文先按 $L$ 选 $K$，再让 $N$ 充分大。

**证明。** 在整数标号 $\delta=P$ 上，另一候选块 $B'$ 的周期记为 $M'$。$P$ 小于截断内 $M'$ 的任一素因子。同频方程 $k'j'=P M'$ 给出
$$
 \begin{array}{lll}
 k'=d,& j'=PM'/d,& w'=d uX,\\
 k'=Pd,& j'=M'/d,& w'=Pd uX,
 \end{array}\qquad d\mid M'.
\tag{2}
$$
$d$ 有至多 $2^L$ 种素因子子集。若含 $i$ 个素数，$d\asymp_L m^i$，故两行的候选层分别在 $X'\asymp_L m^iX$ 和 $X'\asymp_L A m^i X$。对全部 $P,u$ 合起来，每种情形都只遇到有界多个块。第一行 $d=1$ 正是主项 $F_P$，等于 $D_{B,1,0}(u)$ 乘一个单位相位。

<a id="parseval"></a>

## 二　角阶不含检测素数

固定第一行的一个候选块与 $d>1$。它在块中的位置 $d uX/X'$ 与 $P$ 无关，角阶也固定。因此这些项只是在读取同一个离散 Fourier 变换的不同系数。由于 $P<d$，各个 $PM'/d$ 模 $M'$ 互异。由[Parseval 等式](3-12-growing-rule.md#formula)，这些项的范数平方和至多为 $1/2$。因候选块与因子种类有界，第一行除去主项的总和 $G_P$ 满足
$$
 \sum_P\|G_P\|^2\ll_L1,\qquad
 \sum_P|\langle F_P,G_P\rangle|\ll_L\sqrt T .
\tag{3}
$$
不同的宽度修正只贡献单位相位。这里可以允许每个余数类都有不同的慢相位，关键是先把位置统一。

<a id="mass"></a>

## 三　角阶含检测素数

固定第二行的一个候选块与 $d$。定义绕数的经验分布
$$
 \mu_{B'}(f)=\frac1{M'}\#\{s:q_{B',s}=f\},\qquad f=1,2,\ldots
$$
并在非正整数或非整数处补零。$F_P$ 的 $U$ 频率 $\pm f$ 的系数模至多为 $\mu_B(f)/2$。第二行此项的对应系数模至多为 $\mu_{B'}(f/(Pd))/2$，与它在块内的位置无关。固定 $f$，不同 $P$ 的正整数商必互异。因此
$$
 \sum_P\sum_{f\ge1}\mu_B(f)\mu_{B'}(f/(Pd))
 \le\sum_{f\ge1}\mu_B(f)=1 .
\tag{4}
$$
先对 $U$ 正交分解，再对 $V$ 积分，可知第二行总和 $H_P$ 满足 $\sum_P|\langle F_P,H_P\rangle|\ll_L1$。即使候选块的绕数种类与周期同时增长，(4) 仍然成立。

展开 $\|F_P+G_P+H_P\|^2$，只舍去非负的 $\|G_P+H_P\|^2$。代入 (3)–(4) 得 (1)。$\square$

<a id="finish"></a>

## 四　完整下界

**完成[定理 12.559](3-12-growing-rule.md#main)的证明。** 对每个固定 $u$，将 (1) 与[其余 $M-1$ 个系数](3-12-growing-position.md#loss)相加，得到
$$
 \sum_{P,s}\|A_{\delta_{P,s}}(\delta_{P,s}u^2/A)\|^2
 \ge T/2-O_L(\sqrt T+1)\ge T/4
$$
对充分大的 $K$ 成立。乘以共同权重 $2u^2/A^{3/2}$，在 $[6/5,7/5]$ 上积分。所有标号互异，每条带都先计入全部可能的竞争项。由[完整方差公式](3-12-growing-rule.md#formula)，
$$
 \frac{\mathscr V_R}N\ge
 \frac{\sqrt c}{\pi^2}\frac{T}{2A^{3/2}}\int_{6/5}^{7/5}u^2\,du+o(1)
 \gg_{\alpha,\nu,L}\frac1{\sqrt K\log K}.
$$
固定一个足够大的 $K$ 即得正下界。用[条件均值与两项主部之差](3-12-wind-return.md#read)为 $o(R^{1/4})$，完成证明。$\square$

这里没有把不同余数当作独立随机变量。证明也没有给出随 $L$ 一致的常数。若保留的筛孔个数本身增长，上一节的 $Q$ 与本节的因子种类都将改变。

[§12.281　统一位置](3-12-growing-position.md#main) · [§12.283　绕数全异](3-12-growing-flat.md#main)
