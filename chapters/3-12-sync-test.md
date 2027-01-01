# 第十二章 §12.326　从完整方差取出同步检测量

<a id="setup"></a>

## 一　位移、角阶与同频条件

沿用[上一节](3-12-sync-moment.md#setup)。设 $B'$ 为任一候选块，层号 $m$，周期 $M'=M_m$，写 $h=m-r,\ K=2^h$。对它的绕数 $q'$ 写正有理数
$$
 a=f/q',\qquad v=au/K .
$$
在角频率 $nf$ 和合成频率 $n^2J$ 上，所需角阶、空间指标和地址只能是
$$
 k=na,\qquad j'=nJM'/a,\qquad w_k=auX .
\tag{1}
$$
必须 $k,j'$ 均为整数，且 $1\le v<2$。故 $K/2<a<2K$。给定 $u$ 后，位置条件与 $n,J$ 无关。单列在正频率系数乘二后的相位为
$$
 e\left(n\left[a\phi'_s(v,V)-J(s+1/2)/a\right]\right).
\tag{2}
$$
令 $Z_{n,J}$ 为所有候选块的总读数。即各块按 $1/M'$ 对符合条件的列求和，再将块相加，包括同层其他项和[目标](3-12-sync-moment.md#setup) $P_n$。

这些读数可以直接使用[完整截断](3-12-long-memory-rule.md#formula)。先限于其中的组数层 $N/H\le2^m\le NH$。在这些层，$M'=H^{o(1)}$，且 $k j'=n^2JM'\ll_D z M'$，故满足 (1) 的正整数自动在角阶和空间截断内。目标层也在其中。按[宽度估计](3-12-cross-chain-sum.md#pair)，舍去宽度相位的全谱误差为 $O(N^{2\alpha/(1-\alpha)-1}H^{O(1)})$，与截断误差合计为 $O_L(z^{-L})$，对每个固定 $L>0$ 成立。下文始终保留层截断。

<a id="main"></a>

## 二　两个三角权重

令 $J_0$ 为离 $.8A$ 最近的整数，$W=\lfloor A/32\rfloor$。定义
$$
 \lambda_J=W^{-1}(1-|J-J_0|/W)_+,\qquad
 \mathcal T=\sum_J\lambda_J\,\mathbb E_0\,
 2\Re\sum_{1\le n<D}(1-n/D)\overline{P_n} Z_{n,J}.
\tag{3}
$$
$\lambda_J$ 之和为一，支撑在允许区间内。以后 $D$ 先固定，$A$ 可随高度增长。

**引理 12.605（检测不等式）。** 对任意固定 $L>0$，
$$
 |\mathcal T|\ll_D A^{1/4}\big(V_*(z)+O_L(z^{-L})\big)^{1/2}.
\tag{4}
$$
根号内的误差可取正的上界。

**证明。** 不同 $J$ 在固定 $n$ 下给出不同的 $\delta$。即使不同 $n$ 的 $\delta$ 重复，逐记录的正频率 $nf$ 也互异，可以在同一 $U$ 积分中分别投影。由 (1) 及 $t=Ju^2/A$，
$$
 \delta^{-3/2}\sqrt t\,dt=2n^{-3}A^{-3/2}u^2\,du .
$$
所以完整方差加上误差至少为常数乘 $A^{-3/2}\sum_{n,J}n^{-3}\mathbb E_0|Z_{n,J}|^2$，这里只加 $\lambda_J>0$ 的项。用 $\lambda_J\ll1/A$、$|P_n|\le1$ 和 Cauchy 不等式即得 (4)。$\square$

[目标的正和](3-12-sync-moment.md#main)就是 $\mathcal T$ 中 $Z_{n,J}=P_n$ 的部分。其余列都在同频合并后进入 (4)，故可以直接估计它们对 $\mathcal T$ 的负贡献。

[§12.325　目标角矩](3-12-sync-moment.md#main) · [§12.327　共同因子](3-12-sync-divisors.md#main)
