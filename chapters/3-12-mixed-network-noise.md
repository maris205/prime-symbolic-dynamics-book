# 第十二章 §12.372　从期望振幅到完整计数谱

<a id="main"></a>

## 一　误差在哪个范数中计算

把[完整展开](3-12-long-memory-rule.md#formula)的 $A_\delta(t)$ 按 $U$ 作 Fourier 分解，记系数为 $a_{\delta,\omega}$。定义
$$
 \|a\|_{\rm sp}^2=
 \frac{\sqrt c}{\pi^2}\sum_{\delta>0,\omega\in\mathbb Z}\delta^{-3/2}
 \int_1^2\sqrt t\,\mathbb E_V|a_{\delta,\omega}(t)|^2dt .
$$
恢复余弦因子 $1/2$。各频率内先相加。令 $a^0$ 只含目标块和各支路的[低空间理想读数](3-12-mixed-network-envelope.md#main)，均去掉宽度相位。

**引理 12.654（整窗误差）。** 对[全部允许权重](3-12-mixed-network-rule.md#main)，
$$
 V_*=\|a\|_{\rm sp}^2+o(1),\qquad
 \|a-a^0\|_{\rm sp}^2\ll 1+D^4 .
\tag{1}
$$

**证明。** 第一式由完整展开和 Parseval 得到。$0<\alpha<1/3$ 时，[宽度修正](3-12-cross-chain-sum.md#pair)的总范数为 $o(1)$，其负幂节省压过所有截断重数。其他目标组都在本窗的层截断外。

<a id="background"></a>

## 二　常数表与远层的最低角阶

所有普通块先按绕数一、相位零的整表计算，包括各支路占据的块，但不含目标块。只有整数空间频率 $m\ge1$ 有输出。固定 $\omega=\pm k$ 和 $\delta=km$ 后，地址唯一选中一层，至多两个物理块。因此该部分的范数平方 $\ll\sum_{k,m\ge1}(km)^{-3/2}=O(1)$。在支路块上还需扣除活动列占去的这一部分。

对任一支路块，不管哪种绕数，只要某项在该块活跃，写 $x=j/H>0$，就有
$$
 \sqrt{k/x}\asymp\kappa,\qquad
 k\gg\kappa^2/H=H/C^2 .
\tag{2}
$$
第一式来自真实地址 $2^r\sqrt{5tk/(4x)}$，第二式用 $j\ge1$。对给定绕数，角阶在 $U$ 中正交，同一角阶的各空间指标又给出不同 $\delta$。在 $x\ge1/2$ 上，每阶的空间和 $\sum x^{-3/2}|\widehat Z(j)|^2\ll1$，因为按整周期分段，逐段用 Parseval，再加可和的段权。这里列值模至多一。于是这部分每块的范数平方 $\ll C/\sqrt H$。

<a id="round"></a>

## 三　确定的舍入误差

在 $0<x<1/2$ 上，活动列扣去的常数表及其绕数 $q$ 的期望舍入误差，都是[各类偏差](3-12-offcenter-energy.md#mean)的有界系数组合。其空间加权平方和每阶至多 $O(L^4\sqrt A)$。用 (2) 后，每块的范数平方 $\ll L^4\sqrt A\,C/\sqrt H$。最小 $H$ 超过 $b$ 的任意固定次幂，因此以上两类误差即便在 $2PD$ 块之间用三角不等式，总范数也是 $o(1)$。

<a id="random"></a>

## 四　中心化抽样的所有波

剩余的随机误差，是活动列的整数相位指数减去自身均值。用[空间短和估计](3-12-offcenter-energy.md#fluct)中只依赖窗长的那一项，有
$$
 \mathbb E_V\,\overline{|S_X|^2}\ll AX,\qquad
 \mathbb E_V\,\mathcal H\ll A\sqrt H .
$$
第二式由二进窗求和得到。按 (2) 加入角阶权重，单块在本窗的范数平方
$$
 \ll A\sqrt H\sum_{k\gg H/C^2}k^{-3/2}\ll AC .
$$
各物理块使用 $V$ 中互不相交的抛币，中心化项即使落在同一 $(\delta,\omega)$ 上，协方差仍为零。故这一部分的总范数平方至多
$$
 O\left(P A\sum_{C\le D}C\right)=O(D^4).
$$
这就证明了 (1)。$\square$

逐块原权重的证明要支付每个角阶的全部能量。此处只计算一扇指定高度窗，地址条件给出了额外的角阶下限。两种求和的范围不同。

[§12.371　理想读数](3-12-mixed-network-envelope.md#main) · [§12.373　整数附近的峰](3-12-mixed-network-peaks.md#main)
