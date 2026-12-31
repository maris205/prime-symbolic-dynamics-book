# 第十二章 §12.308　选择一批不受小角阶影响的频带

<a id="setup"></a>

## 一　先定角阶，再定检测高度

取 $0<\alpha<1/3$。固定充分大的二次幂 $Q$，令 $P$ 为不超过 $Q$ 的素数之积，$\rho=\prod_{l\mid P,\ l\ {\rm prime}}(1-1/l)$。对任意固定 $\epsilon>0$ 有 $\rho\gg_\epsilon Q^{-\epsilon}$。为看清这一粗界，先取固定的前若干素数之积 $P_0$，使其互素比例小于 $\epsilon/2$。这是可行的，因为有限 Euler 乘积的倒数展开至少包含截止到最后一个素数的调和和。其余素数的倒数和至多为与 $P_0$ 互素整数的倒数和，按模 $P_0$ 分组得上界 $(\epsilon/2)\log Q+O_{P_0}(1)$。再用 $\sum_{n\ge2}n^{-2}<\infty$ 对乘积取对数即可。

取固定光滑函数 $0\le W\le1$，支撑在 $(.75,.85)$ 内且在 $[.78,.82]$ 上为一。给定 $Q$ 后取固定 $A_0\gg P$，随后令 $N$ 充分大。按[单块层的选择](3-12-long-memory-bands.md#position)取组数 $X$、周期 $M$ 的唯一物理块 $B$，使
$$
 A=cR/X^2\in[A_0,4^{\lceil1/(1-p)\rceil}A_0).
$$
检测标号、权重与位置为
$$
 \delta=J+s/M,\qquad
 w(\delta)=W(\delta/A)\mathbf1_{(M\delta,P)=1},\qquad
 t=\delta u^2/A,\quad 6/5\le u\le7/5.
\tag{1}
$$
这里 $J$ 为整数，$0\le s<M$。每个 $s$ 的权重和为 $\asymp\rho A$，因为 $M$ 与 $P$ 互素，长 $P$ 的每段整数恰有 $\rho P$ 个通过。这一点对所有截断周期也成立。若 $2\le k\le Q$ 的后层角阶参与，则 $kj'M=M\delta M'$，而 $(k,M')=1$，这与检测条件冲突。

<a id="main"></a>

## 二　只在一个角频率上检测

**引理 12.587（目标能量和中等角阶的代价）。** 对每份预留记录，在 $U$ 上正交投影到[最大比例绕数](3-12-cross-chain-mass.md#main)的正频率 $f$。将目标角阶一的投影记作 $F$，所有后层角阶 $K\le k<2K$ 的投影和记作 $G_K$。范数平方对 $\delta$ 带权 $w(\delta)$ 求和，对 $u$ 按 $u^2du$ 积分，再对记录和 $V$ 平均。则
$$
 \|F\|^2\gg\rho A,\qquad
 \sum_{Q\le K\le A}|\langle F,G_K\rangle|
       \ll A Q^{-\sigma/4},
\tag{2}
$$
其中 $K$ 只取二次幂。以下一律使用去掉宽度相位后的展开，[舍去代价](3-12-cross-chain-sum.md#pair)为 $o(1)$，无需假设双链日程。

**证明。** 目标读出的空间指标为 $MJ+s$。去掉半格相位后，其正频率系数是
$$
 \frac1{2M}\sum_{q_{B,n}=f}e(f_{B,n}(u,V)-sn/M).
$$
对 $s$ 求模方和恰为 $\mu_B(f)/4$。用 (1) 的代表元数和[引理 12.586](3-12-cross-chain-mass.md#main)即得第一式。固定记录、$u,V$ 时，目标向量范数总是 $O(\sqrt A)$。

固定 $K$，所有 $k\in[K,2K)$ 的候选块都满足 $X'\asymp KX$，在整个位置区间只遇到有界多个块。每个 $k,B'$ 读取位置 $u'=kuX/X'$，与 $\delta$ 无关。若 $j'=\delta M'/k$ 模 $M'$ 相同，则 $\delta$ 相差 $k$ 的整数倍，重复次数至多 $1+A/k$。候选正频率只取 $q'=f/k$，故由 Parseval，其向量范数至多
$$
 \tfrac12(1+A/k)^{1/2}\sqrt{\mu_{B'}(f/k)} .
\tag{3}
$$
对每个 $k$ 用 Cauchy 不等式，再用[互异商估计](3-12-cross-chain-mass.md#consequence)，得
$$
 |\langle F,G_K\rangle|
 \ll \sqrt A(1+A/K)^{1/2}K^{1/2-\sigma/4}.
\tag{4}
$$
在 $K\le A$ 时按二进求和即得 (2)。$\square$

对 $K>A$，直接使用 (4) 会失去衰减。下一节改用原始余数列上的加权平均。

[§12.307　绕数分布](3-12-cross-chain-mass.md#main) · [§12.309　光滑核](3-12-cross-chain-kernel.md#main)
