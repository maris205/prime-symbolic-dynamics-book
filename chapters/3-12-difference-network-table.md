# 第十二章 §12.416　一个整数绕数的两种作用

<a id="main"></a>

## 一　共同的相位分布

在[每组](3-12-difference-network-schedule.md#grid)令 $G=G_i$。取
$$
 t_i=\frac{\lambda}{iT},\quad w_i=\frac{T}{\lambda i b^2},
 \quad F_i=G_{i-1}\left\lfloor w_iG_i/G_{i-1}\right\rfloor,
 \quad A_0=4t_i,\qquad A_C=\frac4{\sqrt{L a_C}} .
\tag{1}
$$
$G_{I-1}$ 也按同一前缀定义。由 $G_i/G_{i-1}\sim r\log r$，$F_i/G_i=w_i+O(1/p_{r-i+1})$，且 $1/w_i\le b^{44}$。特别地
$$
 \sum_i t_i=\lambda,\qquad t_iw_i=(ib)^{-2},
 \qquad \sum_i t_i^2/w_i=\lambda^3/\xi^2 .
\tag{2}
$$

沿用[两块读同一函数的做法](3-12-actual-frequency-table.md#main)。取固定光滑 $0\le g\le1/2$，支撑紧含于 $(1,2)$，在 $[1.09,1.61]$ 恒为 $1/2$。层距 $l$、块内位置 $u'$、列 $s$ 处写
$$
 v=2^lu'/\kappa,\quad x_s=P(s+1/2)/G,\quad
 \tau_j=(1+\cos(2\pi j/8))/8\quad(0\le j<8).
$$
大分母端取 $(P,\kappa,\sigma)=(C,a_C,+1)$，只设标签 $C$。整数端取 $(1,G,-1)$，在同一绕数下使用标签 $0$ 及全部 $C\in\mathcal C_i$。每个标签 $a$ 再分为 $j$ 和 $\ell=0,1$，概率与相位为
$$
 p_{a,j,\ell}(s)=\frac{A_a\tau_j}2
  \big(1+\sigma(2\ell-1)\cos(2\pi x_s)\big),\qquad
 \phi_s=\psi_a+\frac{j/8+\ell g(v)}{\kappa}.
\tag{3}
$$
大分母端 $\psi_C=0$。整数端用[分层序列](3-12-sync-table.md#strata)，在每个细类中按出现次序编号 $t$，置
$$
 \psi_C=\lfloor CY_t\rfloor/C,\qquad
 \psi_0=\lfloor F_iY_t\rfloor/G .
\tag{4}
$$
各块各细类的硬币取自 $V$ 的独立位。总活动概率为本块各标签 $A_a$ 之和，充分大时小于一。不活动列仍用绕数一和相位零。

<a id="columns"></a>

## 二　每列只有一个角

**引理 12.696（共用列的实现）。** 在每个物理块上可同时实现 (3) 的循环区间计数误差 $O(L)$。整数端可以让每个给定的活动列在面积平均下都有机会分配到每一种标签。

**证明。** 大分母端将同块 $B$ 个绕数的细类和不活动类一起做[最大欠额舍入](3-12-offcenter-table.md#main)。整数端先合并标签，按 $(j,\ell)$ 及不活动类舍入。在每个非空粗类的连续编号上再按常比例 $A_a/\sum A_a$ 舍入，最后用 $V$ 的新位将这条有限标签串均匀循环平移。循环区间至多分成两段，故每一细类仍有 $O(L)$ 偏差。正概率细类的预计列数远大于 $L$，每个都有代表。平移后才编 (4) 的序号。条件于所有循环平移，(4) 的抽样仍独立于这些选择。$\square$

整数端每个活动列实际只取 (4) 中的一个值。两种作用经空间 Fourier 求和同时出现，单次返回没有把两个角相加。所有活动列用 $q=f/\kappa$，与 $U$ 独立。$2^l/\kappa\in[1/2,2]$，故位置正阶导数一致有界。给定 $V$ 后用[可测水平剪切](3-12-dual-rule.md#model)及[自伴边界条件](3-12-merge-return.md#operator)，保持单行均匀、可逆保面积、自伴性和紧预解式。表在各层预先规定，运行时不读观测高度。

[§12.415　整数关系](3-12-difference-network-relation.md#main) · [§12.417　原权重](3-12-difference-network-budget.md#main)
