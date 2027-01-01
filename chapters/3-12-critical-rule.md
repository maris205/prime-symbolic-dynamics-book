# 第十二章 §12.312　原权重下的高角阶集中

<a id="model"></a>

## 一　两个极限

[上一节](3-12-cross-chain-edge.md#endpoint)留下两个问题。真实角度表能否把几乎全部低频能量移到单个高角阶？即使能做到，这些波能否持续抵消其他层的第一角阶？

沿用[增长记忆返回](3-12-long-memory-rule.md#model)和[块内低频定义](3-12-cross-chain-rule.md#model)。$0<\alpha<1/2$，$c=\nu/2>0$，$N=\sqrt R$，$z=\log_2 N$。组数层 $r$ 的组数为 $X=2^r$，周期 $M=M_r$ 为最近 $L_r$ 个素数的乘积，$L_r\to\infty$ 且 $L_r\log(2r)=o(\sqrt r)$。给定预留记录，端部修正以前的列角为 $q_sU+\phi_s$，其中 $q_s$ 是正整数，$\phi_s=f_{B,s}(u,V)$。记录与 $U,V$ 及端部表独立。保留原有位置光滑界。写
$$
 D_{B,k,j}(u)=\frac1M\sum_{s=0}^{M-1}
       \cos(2\pi k(q_sU+\phi_s))e(-js/M),\qquad e(y)=\exp(2\pi\mathrm i y).
$$
本组只假设各充分大物理块满足
$$
 \boxed{\displaystyle
 B_*=\sup_B\sum_{k\ge1} k^{-3/2}E_{B,k}<\infty,\qquad
 E_{B,k}=\int_1^2\sum_{1\le j\le M/2}
        (j/M)^{-3/2}\mathbb E|D_{B,k,j}(u)|^2\,du .}
\tag{1}
$$
期望包括预留记录。这是同频相加前的块内条件，恰用原权重。零阶的整数平移和更高的空间频率仍须计入完整方差。等价地，可以在 (1) 里把空间和扩大到一切正 $j$，因为 $j/M>1/2$ 的部分由逐周期 Parseval 与 $\sum k^{-3/2}<\infty$ 一致控制。

<a id="main"></a>

## 二　高度窗的例外比例

**定理 12.591（临界权重下的高度分布）。** 记 $V_*(z)=\mathscr V_{2^{2z}}/2^z$，其中 $\mathscr V_R=\int_1^2\mathbb E|Y(\nu Rt)-S_v(\nu Rt)|^2dt$。在 (1) 下，对充分小的固定 $\lambda>0$，
$$
 \boxed{\displaystyle
 \limsup_{Y_0\to\infty}\frac1{Y_0}
 \left|\{z\in[Y_0,2Y_0]:V_*(z)<\lambda\}\right|
 \ll\lambda^{1/3}.}
\tag{2}
$$
绝对值表示长度。常数可依赖 $B_*,\alpha,\nu$ 及原有统一光滑界。特别地，完整均方根不可能为 $o(R^{1/4})$。这里并未得到所有充分大窗的一致正下界。 [§12.324](3-12-sync-rule.md#main)在限制共同素因子个数时进一步给出逐窗界。

事实上，对 $1/3\le\alpha<1/2$，[宽度振荡](3-12-long-memory-width.md#main)与[临界斜率](3-12-long-memory-critical.md#main)已经给出逐窗下界。新内容是 $0<\alpha<1/3$，绕数商无界，允许任意多链共享输入。证明见[§12.315](3-12-critical-labels.md#main)至[§12.322](3-12-critical-density.md#main)。

<a id="guide"></a>

## 三　为什么需要跨尺度求和

[七个筛孔的例子](3-12-critical-focus.md#main)把原权重下的几乎全部低频能量放到一个 $K\to\infty$ 上。其合成频率 $\delta=k j/M$ 趋零，读取它的物理层也随之移动。[完整方差公式](3-12-critical-transfer.md#main)算出这次转移后的贡献。

一般情形先固定可能提供抵消的后层，再合计它在所有层距上能接走多少早层波。相位分箱控制密集部分，空间重复的网格控制稀疏部分，历史素因子决定哪些层距要单独处理。这个次序允许不同后层各自在不同角阶达到峰值。

[§12.311　原权重问题](3-12-cross-chain-edge.md#endpoint) · [§12.313　单阶集中](3-12-critical-focus.md#main) · [§11.50　实验](3-11-critical-focus.md#figure)
