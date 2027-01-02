# 第十二章 §12.562　按实际点密度选择交叉检验的权重

<a id="main"></a>

## 一　不再指定一张旧表

以下两节允许不同扇区的角表任意相关。沿用[共同网格](3-12-root-order-lift.md#main)的频率和位置条件，撤掉其中保留旧细类的要求。每个 $g$ 取 $C=C_{g,1}^+$。在所测投影中，所有实际读数均来自 $q_i=fC/G_i$，按实际列和角放入测度 $\lambda=\lambda_C$。仍要求没有其他绕数系列进入这些投影。各 $C$ 所测的非整数投影互不相交。令
$$
 M=G_J,\quad Q\ge M^3,\quad (Q,C)=1,\quad
 U_*=QC,\quad a_*=M/C,\quad N_*=MQ .
$$
$Q$ 按共同网格选为所需周期比的公倍数。每个提升点计质量 $1/N_*$，重合按重数计。可以任取子测度 $\mu=\mu_C\le\lambda$，要求它在空间平移 $1/Q$ 下不变，例如从按 $G_i$ 重复的短表取完整的空间根组。$\lambda$ 本身无需满足这一对称性。

对函数 $F$ 写 $[F]_Q(x,\eta)=Q^{-1}\sum_{l=0}^{Q-1}F(x+l/Q,\eta)$。取 $b^{-1}\le Y\le1/2,\ 2\le D,\ DY\le1$，使用[斜率正核](3-12-growth-exponent-kernel.md#main)中 $Y_0=Y,\ R_0=D$ 的 $\Pi,\Pi_1$ 及 $\mathcal K,\mathcal K_1$。定义实函数
$$
 h=N_*[\mathcal K*\lambda]_Q,\qquad
 v=N_*[\mathcal K_1*\lambda]_Q .
$$
卷积使用实偶核，角、空间的指数符号与原网格相同。以下 $\mathbb E$ 包含共同位置 $w\in[1.22,1.42]$ 及记录平均。

**定理 12.841（逐点加权下界）。** 若各组用同一 $Y,D$，则
$$
 \boxed{\displaystyle
 \mathcal F\gg\frac1{D^2Y}\sum_g
       \mathbb E\int\frac{(v_+)^2}{h}\,d\mu_C .}
\tag{1}
$$
在 $h=0$ 处商取零。固定 $Y$，还可以把右端对 $2\le D\le 1/Y$ 的所有二次幂相加。该式不要求独立抽样、单点角密度上界或任一矩形内的点数上界。

## 二　先让空间根群排除整数行

**证明。** 固定 $C$、位置和记录。在 $\mu$ 上取 $t=v_+/h$，令 $d\nu=t\,d\mu$。若某个 $\mu$ 原子有正质量，则由 $\mu$ 的平移不变性和 $\mathcal K(0)\gg D$ 得 $h>0$。$t$ 和 $\nu$ 都有同一空间平移对称性。记 $J_+=\int(v_+)^2/h\,d\mu$。由 Fourier 展开，
$$
 J_+=N_*\sum_{k,j}\Pi_1(k,j)\overline{\widehat\nu(k,j)}\widehat\lambda(k,j).
\tag{2}
$$
只有 $Q\mid j$ 出现。在正角侧，支撑上 $y=k/a_*\in[Y,DY]$，$1.01\le y/(j/U_*)\le1.05$。故 $0<j<QC$，结合 $(Q,C)=1$ 得 $C\nmid j$。负角侧为其共轭。这一步使投影完全落在分数行内，不必再从核中减去空间平移平均。

由 $\mathcal K\ge0$ 和 $2t(u)t(z)\le t(u)^2+t(z)^2$，
$$
 \begin{aligned}
 N_*\sum\Pi|\widehat\nu|^2
 &\le N_*\int t^2(\mathcal K*\mu)\,d\mu\\
 &\le N_*\int t^2(\mathcal K*\lambda)\,d\mu
 =\int t^2 h\,d\mu=J_+ .
 \end{aligned}
\tag{3}
$$
最后交换平移平均用的是 $t^2\mu$ 的不变性。对 (2) 用 Cauchy 和 $0\le\Pi_1\le\Pi$，消掉 $J_+$ 得
$$
 J_+\le N_*\sum_{Q\mid j}\Pi_1(k,j)|\widehat\lambda(k,j)|^2 .
$$
若 $J_+=0$ 则直接成立。支撑内 $\delta\asymp |y|^2$ 且 $\Pi_1\ll1/(N_*Y|y|)$，故
$$
 \frac{N_*\Pi_1}{D^2Y}\,\delta^{3/2}
 \ll\left(\frac{|y|}{DY}\right)^2 .
$$
右侧不超过常数，按允许的二次幂 $D\ge |y|/Y$ 求和仍有界。取期望，用[真实投影比较](3-12-root-order-lift.md#main)式 (5) 相加，即得 (1) 和求和版本。$\square$

[§12.561　局部计数的变化](3-12-sector-joint-geometry.md#main) · [§12.563　两个尺度上的点数](3-12-sector-joint-crowd.md#main)
