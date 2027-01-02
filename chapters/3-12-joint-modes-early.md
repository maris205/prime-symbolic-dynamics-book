# 第十二章 §12.508　把观测提前几层，避开任意重排的接收表

<a id="main"></a>

## 一　按实际层号和绕数选择检测位置

现在放弃四类掩码、指定密度和块内抽样律。保留[原权重和增长记忆](3-12-sync-rule.md#model)，以及[本次的 $r,R,f$ 和物理周期](3-12-joint-modes-grid.md#main)。记 $K_*=G_J$，$f=2^rK_*$。在层 $m$ 定义
$$
 \lambda(m,q)=2^{m-r}q/f .
$$
整数商列满足 $q\mid f$。非整数商列若按 $a=f/q$ 放在层距 $\lfloor\log_2a\rfloor$ 和下一层，必有 $1/2<\lambda(m,q)\le2$，且在本次日程中 $q\le f$。以下允许额外的非整数商列。对固定整数 $H\ge3$，置
$$
 \mu_H=\mathbb E_{\rm rec}\sum_{B\ {\rm retained}}\frac1{M_m}
 \#\{s:q_{B,s}\nmid f,\ \lambda(m,q_{B,s})\le2^{1-H}\}.
\tag{1}
$$
这里只取[层截断](3-12-long-memory-rule.md#formula)内的块。允许同一份记录决定所有列。

**引理 12.789（提前的单块目标）。** 可选 $h=H$ 或 $H+1$，使 $m_0=r-h$ 只有一个物理块。若在这两层所有 $q\le f$ 且 $\mu_H=o(1)$，则在所选块中，逐记录取 $q\mid f$ 中列数最多的 $q_0$，其期望比例有固定正下界。在下面的投影内，所有能进入的非整数商列的期望总质量至多为 $\mu_H$。

**证明。** [组数层](3-12-long-memory-rule.md#model)的编号为 $m=\lceil(1-\alpha)a_{\rm phys}\rceil$。相邻两层对应半开区间长 $2/(1-\alpha)<3$，合计至多三个物理块，所以至少一层只有一块。在这块上 $q\le f$，故所有非整数商列都由 (1) 计入。由[最大绕数类的质量引理](3-12-critical-scale.md#mass)，原来最大类有一致正的期望比例。扣去非整数商列后仍有正下界。若某份记录没有整数商列，令 $q_0=1$，该份目标质量计零。

令 $M_0=M_{m_0}$。用正角频率，取
$$
 \begin{aligned}
 Y&=\omega/q_0=1+2v/K_*,\qquad |Y-1|\le .005,\\
 Z&=\delta/Y=j/M_0\in 4^h(1.26,2.42),\qquad j\ \text{奇},\\
 u&=2^h\sqrt{5tY/(4Z)}\in[1.005,1.01] .
 \end{aligned}
\tag{2}
$$
这里 $v,j$ 为整数。代回 $t=4Zu^2/(5\cdot4^hY)$ 得 $1<t<2$。若 $q_0Y$ 非整数则该项为零。任一列要进入，令 $A=q_0/q$，必须有
$$
 k'=AY,\quad j'=jM_m/(AM_0),\quad
 2^m\le2^{m_0}Au<2^{m+1}.
\tag{3}
$$
最后一式给 $\lambda(m,q)\le2^{-h}(q_0/f)u<2^{1-H}$，证明完成。$\square$

## 二　两个整数指标同时限制二的幂次

先看整数商列。写 $f/q_0=2^{e_0}d_0,\ f/q=2^ed$，$d_0,d\mid K_*$。因 $K_*+2v$、$K_*$、$j$ 及两个物理周期均为奇数，(3) 的角阶要求 $e\ge e_0$，空间指标要求 $e\le e_0$。于是
$$
 A=d/d_0,\qquad
 \log_2 A=l\log_2p_r+o(1),\qquad l=\omega_0(d)-\omega_0(d_0),
\tag{4}
$$
$\omega_0$ 表示不同素因子个数。第二式由[子积的统一估计](3-12-integer-growth-grid.md#main)相减，误差对所有记录一致。

- $l<0$ 时 $k'<1$，无读数。
- $l=0$ 时 $A=1+o(1)$，只可能在 $m_0$ 层用 $k'=1$。若 $q\ne q_0$，则最多命中一个非零 $v$。
- $l>0$ 时 $A\ge 2^{b(1+o(1))}$。每个 $l$ 的候选层数一致有界，且这些层的位置范围不依赖记录。按物理块合计 $1/\log A$ 得 $O(\kappa)$，其中 $\kappa=\sum_{i=I}^J H_i^{-1}\asymp(\log b)/b$。

相对于新的 $q_0$，$A$ 可以是非整数。所以下一步必须为有理比取根，不能直接假定 $A\mid K_*$。

[§12.507　全部邻带](3-12-joint-modes-ladder.md#main) · [§12.509　完整方差](3-12-joint-modes-guard.md#main)
