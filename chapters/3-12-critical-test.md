# 第十二章 §12.318　固定后层以前，先处理有限层距

<a id="setup"></a>

## 一　目标、投影和权重

以下 $0<\alpha<1/3$，$\beta=\alpha/(1-\alpha)$。先取充分大的固定二次幂 $Q$，写 $P$ 为不超过 $Q$ 的素数之积，$\rho=\varphi(P)/P$。再取固定 $A_0\gg P$，最后令 $z=\log_2 N$ 充分大。按[单块层选择](3-12-long-memory-bands.md#position)取层 $r$，组数 $X=2^r$，周期 $M$，令
$$
 A=cR/X^2\in[A_0,A_1),\qquad A_1=4^{\lceil1/(1-\beta)\rceil}A_0 .
\tag{1}
$$
若有多个选择，取最大的 $r$。任一固定 $r$ 可被选择的 $z$ 集合长度至多为 $\lceil1/(1-\beta)\rceil$。

沿用[光滑检测权重](3-12-cross-chain-test.md#setup)。即 $W$ 光滑，支撑在 $(.75,.85)$ 内，取值在 $[0,1]$，在 $[.78,.82]$ 为一。取
$$
 \delta=J+s/M,\qquad w(\delta)=W(\delta/A)\mathbf1_{(M\delta,P)=1},
 \qquad t=\delta u^2/A,\qquad 6/5\le u\le7/5 .
\tag{2}
$$
$J$ 为整数，$0\le s<M$。此时 $1\le t\le2$，共同积分权重为 $2u^2A^{-3/2}du$。对每份记录，在 $U$ 上投影到目标块[最大比例绕数](3-12-critical-scale.md#mass)的正频率 $f$。记角阶一的投影为 $F$，其他候选项之和为 $G$。内积按 $\delta$ 带权 $w$ 求和，按 $u^2du$ 积分，并平均记录和 $V$。半格相位保留。由[宽度相位估计](3-12-cross-chain-sum.md#pair)可先在全谱去掉宽度修正，归一化误差 $o(1)$。故
$$
 V_*(z)\ge\frac{2\sqrt c}{\pi^2 A^{3/2}}\|F+G\|^2-o(1).
\tag{3}
$$

<a id="main"></a>

## 二　有限层距的两个重复次数

**引理 12.597（近层控制）。** 目标满足 $\|F\|^2\ge c_0\rho A$。记 $G_{\rm near}$ 为层距 $h\ge1$ 且 $K=2^h\le 8A_1$ 的候选总和，则
$$
 |\langle F,G_{\rm near}\rangle|\ll A/\sqrt Q
\tag{4}
$$
其中常数不依赖 $A_0,Q$。

**证明。** 每个 $s$ 的代表元权重和为 $\asymp\rho A$。目标的空间 Fourier 输出在各 $s$ 上的模方和为 $\mu(f)/4$，按[集中质量下界](3-12-critical-scale.md#mass)平均即得首式。角阶 $k\ge2$ 位于 $kuX$，只在后层出现。对每个 $h$ 有 $K/2<k<2K$，且后层至多两个物理块。

固定后层块 $B'$，周期 $M'$。因这里 $k<16A_1$，对充分大 $z$ 都有 $(k,MM')=1$。同频要求
$$
 k j'M=(MJ+s)M' .
$$
所以 $k\mid MJ+s$，$k\le Q$ 全被排除。固定 $s$ 时可用的 $J$ 在同一模 $k$ 余数类，目标读数重复至多 $1+A/k$ 次。另一方面，后层读数 $j'$ 模 $M'$ 一致要求 $\delta$ 相差 $k$ 的整数倍，故后层读数也至多重复 $1+A/k$ 次。

在固定记录、$u,V$ 下分别对两侧用 Parseval，再用 Cauchy 不等式，每个 $k$ 的交叉代价至多为常数乘
$$
 (1+A/k)\sqrt{\mu_{B'}(f/k)} .
$$
这里非正整数或非整数绕数取零质量。不同 $k$ 对应互异商，故一层的代价为 $O((1+A/K)\sqrt K)$。由 $Q/2<K\le8A_1$ 二进求和得 (4)。$\square$

因[互素比例](3-12-cross-chain-test.md#setup)满足 $\rho\gg_\epsilon Q^{-\epsilon}$，可固定 $Q$ 使 (4) 不超过目标下界的八分之一。[Lean 文件](../lean/CriticalFocus.lean)核对整除与同余步骤。

[§12.317　固定频带](3-12-critical-band.md#main) · [§12.319　密箱贡献](3-12-critical-dense.md#main)
