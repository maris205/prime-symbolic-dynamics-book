# 第十二章 §12.356　多圈相位表的逐块原权重

<a id="main"></a>

## 一　统一的能量估计

用 $\mathcal H$ 表示[短周期空间范数的平方](3-12-sync-budget.md#main)，周期为 $H$。令 $Q=\sum_vQ_v$，$g_l(y)=e(lJ(y)/\kappa)$。假设
$$
 \operatorname{Var}(g_l)\ll l w_1+\min(lC_1,p),\qquad
 \sum_{l\ge1}|\beta_l|^2(\kappa/l)^{3/2}\min(1,l/\kappa)^2\ll1/w_0 .
\tag{1}
$$
$\operatorname{Var}$ 在此指总变差。允许整个 $\min$ 项缺席。$C_1\ge1$，$w_0=b^{-26}$，并设 $AH\gg L$。

**引理 12.639（按相位分组后的谱权重）。** 对[上节相位表](3-12-offcenter-table.md#phase)，有
$$
 \begin{aligned}
 &\mathcal H(1-Q)+
 \mathbb E\sum_{l\ge1}l^{-3/2}\mathcal H(Qe(l\phi))\\
 &\ll L^4\sqrt A+A^2/w_0\\
 &\quad+L\sqrt A\log^2(2/A)
 \left[\sqrt{w_1}\log(2H)+\sqrt{C_1}\log(2p)\right]+A .
 \end{aligned}
\tag{2}
$$
若变差中没有第二项，删去 $\sqrt{C_1}\log(2p)$。负侧同界。这里不含绕数比的分母 $C$ 的单独损失。

<a id="mean"></a>

## 二　先分出条件均值

写 $Z_v(s)=Q_v(s)-p_v(x_s)$。每类的循环短和为 $O(L)$，其绝对值的起点平均为 $O(AX)$，其中 $X$ 为窗长。后一式来自 $Q$ 的总列数为 $AH+O(L)$。因此均方 $\ll\min(L^2,LAX)$，用[二进短和公式](3-12-sync-budget.md#window)得 $\mathcal H(Z_v)\ll L^2\sqrt A$。按 $v$ 相加再平方，任意模至多一的类系数合计代价 $\ll L^4\sqrt A$。取系数全一也控制了不活动部分，因为 $\sum_v p_v=A$。

对条件均值 $\beta_l\sum_v Q_v e(lv/(L\kappa))$，舍入部分已经估过。理想部分除空间常数外只在 $\pm n C$ 有系数，$1\le n\le D$。把 $e(lv/(L\kappa))$ 换成 $e(lv/(L\kappa))-1$ 不改变非零空间模。由 $|e(x)-1|\le\min(2,2\pi|x|)$，这些非零系数的绝对值之和在乘 $\beta_l$ 之前至多为 $O(A\min(1,l/\kappa))$。每一项的空间权重至多为 $(H/C)^{3/2}\ll\kappa^{3/2}$。故按角阶求和代价 $\ll A^2/w_0$。关键是空间振荡也随 $C$ 提高。

<a id="fluct"></a>

## 三　再把抽样波动加到无穷角阶

令 $v_l=l w_1+\min(lC_1,p)$ 或 $v_l=l w_1$。减去均值后，任何长 $X$ 的空间窗在每类中至多截出两段连续编号。由[连续编号的方差证明](3-12-sync-table.md#strata)，长度 $m$ 的一段方差
$$
 \ll\min\{m,\ v_l(1+\log_+(m/v_l))^2\}.
$$
不同类独立，接缝两段用平方和的二倍作界。用 $m\le X$，并将总活动数对起点平均，得到
$$
 \mathbb E\,\overline{|S_X|^2}\ll
 \min\{AX,\ L v_l(1+\log_+(X/v_l))^2\}.
$$
这里 $S_X$ 只包含中心化的随机部分。按 $X=v_l/A$ 划分二进和，两边合计至多为 $O(L\sqrt{A v_l}\log^2(2/A))$。若分点小于一，可把右边的二进级数向下延长至分点再估计。只用第一项还得 $O(A\sqrt H)$。

对 $l\le H$ 用第一个界。$\sqrt{lw_1}$ 给出对数和，$\sqrt{\min(lC_1,p)}$ 在 $p/C_1$ 两侧分开求和。对 $l>H$ 用第二个界，代价为 $O(A)$。合并即得 (2)。$\square$

<a id="fix"></a>

## 四　一次选定读数

对任意给定的角阶和空间指数，先按类合并，分部求和时每类的指数权重沿编号的总变化不超过 $2\pi nC$。用连续段方差的长度界，归一化读数的方差 $\ll A(1+nC)^2/H$。这个估计用于下节 $C\asymp b^2$ 的情形。再下一节 $C$ 极大，但所需角阶都是 $\kappa$ 的整数倍，整数部分自动消去，指定读数的方差严格为零。

[§12.355　有限相位](3-12-offcenter-table.md#main) · [§12.357　接收一个余数类](3-12-offcenter-class.md#main)
