# 第十二章 §12.507　从两个空间模推广到全部倍角邻带

<a id="main"></a>

## 一　成对增加角阶

定义 $\mathcal P_\infty=\sum_{h\ge1}\mathcal P_h$。它同时包含所有倍角的中心和每个中心附近固定半宽的全部邻波。不同 $h$ 的 $z$ 不同，故能量可以相加。取偶数 $4\le L\le S/(16\log S)$，把 $1,\ldots,L$ 分成
$$
 \mathcal R=\{\{1,3\},\{2,4\},\{5,6\},\{7,8\},\ldots\}.
$$
对每对 $R_0\in\mathcal R$ 写
$$
 w_{R_0}=\sum_{h\in R_0}h^{-3},\qquad
 Z_L=\sum_{R_0}w_{R_0}^{1/3}.
$$
把原来的组 $\lambda=(i,g)$ 分给各对，每组只给一对。记
$$
 S_{R_0}=\sum_{\lambda\mapsto R_0}H_i^{-1},\qquad
 A_\lambda=1/(S_{R_0}H_i).
$$
要求每个 $S_{R_0}\ge1$，故每对的 $A_\lambda$ 之和为一。对各组取 $S_{R_0}^{-2}\le\theta_{\lambda,h}\le1$。用[同一四类公式](3-12-joint-modes-table.md#main)，把两个下标替换为该对的两个正整数，将 $s_h$ 改为 $-(-1)^h$。这使偶数倍角也能消去中心。

**引理 12.787（成对求和）。** 上述表保持逐块原权重和几何条件。置
$$
 B_{R_0}=\sum_{\lambda\mapsto R_0}\frac{A_\lambda}{\sqrt{\min_{h\in R_0}\theta_{\lambda,h}}},
 \qquad \Theta_h=\sum_{\lambda\mapsto R_0}A_\lambda\theta_{\lambda,h}\quad(h\in R_0).
$$
一致有
$$
 \begin{aligned}
 \mathcal F&\asymp\sum_{R_0} B_{R_0},\qquad V_*=\mathcal F+O(1),\\
 \mathcal P_\infty/C_c
 &=(151/140+o(1))\sum_{h\le L}h^{-3}\Theta_h
             +\sum_{h>L} h^{-3}+O(S^{-10}).
 \end{aligned}
\tag{1}
$$

**证明。** 每组仍为四类。$h\le S$ 小于全部筛孔和接收素数。两个空间余弦的乘积没有常数项。[共同位置](3-12-joint-modes-grid.md#main)只用 $y/z$，故在相同相对偏移 $y/h-1$ 下所有倍角的地址相同。高次包络 $D_h(hu)$ 的平方根积分仍相同，[次数上界](3-12-joint-modes-budget.md#main)改为 $10L(2\max_h m_h+s)P$ 即可。角阶权与空间权的乘积只多出 $h^{-3}$。现在 $A_\lambda\le H_i^{-1}$，式 (2) 中最后一项仍由 $S_{R_0}\sqrt{\theta_{\lambda,-}}\ge1$ 控制。各物理块内标签数不增加。

[下界](3-12-joint-modes-fraction.md#main)中的 (3) 用到的 $k\pm hK$ 对所有 $h\ge1$ 都有模 $\gg k$，掩码上界、段跨度和概率平均也不变。每组只付一次这笔代价。[整数空间模的总误差](3-12-joint-modes-bands.md#main)中，$\sum_\lambda A_\lambda/\sqrt{\theta_{\lambda,-}}\le\sum_{R_0} S_{R_0}=S$，故仍比 $S$ 的任意固定负幂小。未处理的邻带只有目标的理想中心，因为目标的 $y$ 必须是整数。被截去的尾部用 $\sum h^{-3}$ 控制，截断已包含超过 $S$ 的任意固定次幂的倍角。这给出 (1)。$\square$

## 二　怎样分配有限的层距

**定理 12.788（全部倍角邻带的同时衰减）。** 对充分大的 $S$，取
$$
 L=2\left\lfloor\frac{S}{32\log S}\right\rfloor .
$$
存在上述联合表，使
$$
 \boxed{\displaystyle
 \mathcal P_\infty\sim\frac{151}{560}C_c\frac{(\log S)^3}{S^2},
 \qquad \mathcal F\asymp V_*\asymp S .}
\tag{2}
$$
在本节的配对和参数范围内，给定 $L$ 时前 $L$ 个邻带的首项下界可以达到。另有 $\mathcal F^2\sum_{h\le L}\mathcal P_h\gg Z_L^3$。

**证明。** 令 $D_{R_0}=\sum_{h\in R_0} h^{-3}\Theta_h$。由[凸性](3-12-joint-modes-balance.md#main)，$D_{R_0}\ge w_{R_0}/B_{R_0}^2$。用 Hölder 不等式，
$$
 Z_L^3\le\left(\sum_{R_0}D_{R_0}\right)
      \left(\sum_{R_0}B_{R_0}\right)^2
 \le S^2\sum_{R_0} D_{R_0}.
\tag{3}
$$
按累积和切分组，使 $S_{R_0}=(1+o(1))S w_{R_0}^{1/3}/Z_L$。每个分界至多损失 $H_I^{-1}$，而 $Z_L\le1+\log L$，$w_{R_0}^{1/3}\ge1/L$，所以最小份额仍大于一。每对两边都取 $\theta_{\lambda,h}=S_{R_0}^{-2}$，于是 $B_{R_0}=S_{R_0}$，且 (3) 渐近取等。

对第 $j$ 个相邻数对 $\{2j-1,2j\}$，其 $w^{1/3}=2^{-2/3}/j+O(j^{-2})$。前两对的改变只付常数。故 $Z_L^3\sim(\log L)^3/4$，又 $\sum_{h>L}h^{-3}\sim1/(2L^2)=o(Z_L^3/S^2)$。代入 (1) 即证。$\square$

这一次全部倍角邻带都已纳入。即使如此，$z\notin\mathbb N$ 的波仍然存在。$z$ 是整数但 $y$ 远离 $z$ 的波也没有计入 $\mathcal P_\infty$。

[§12.506　两阶精度](3-12-joint-modes-balance.md#main) · [§12.508　提前读取](3-12-joint-modes-early.md#main)
