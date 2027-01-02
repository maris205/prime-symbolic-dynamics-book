# 第十二章 §12.494　每次把已抵消的倍角范围扩大一倍

<a id="main"></a>

## 一　分配前缀

以下从头安排整数端，停用旧的非整数商接收表。目标层一整块用绕数 $f$ 和共同相位 $\theta_r(w,V_0)$，其余未指明的列均用绕数一、相位零。允许 $\theta_r$ 在 $[1/2,4]$ 上随位置平滑演化，各固定正阶导数一致有界。举例可取
$$
 \theta_r(w,V_0)=V_0+\frac{\sin(2\pi w+\ell)}{8\pi},
 \qquad r=4^\ell .
$$
$V_0$ 表示共同预留的随机输入，与旧文中用作基准方差的记号分开。目标与后层共用这一个函数。

设 $\mathcal N=\{1,2,4,\ldots,2^{\lfloor\log_2 b\rfloor}\}$，第 $N$ 组校正 $N\le n<2N$。本节起 $N$ 为组号。设
$$
 W_N=N\sum_{n=N}^{2N-1}n^{-3}\asymp N^{-1},\qquad
 Z_b=\sum_{N\in\mathcal N}W_N^{1/3}.
$$
把[前缀指标](3-12-integer-growth-grid.md#main) $I\le i\le J$ 按顺序切成连续的组 $\mathcal I_N$，使
$$
 \kappa_N=\sum_{i\in\mathcal I_N}H_i^{-1}
          =(1+o(1))\,\kappa W_N^{1/3}/Z_b .
\tag{1}
$$
取累计和首次超过累计目标处为分界即可。因为每次误差至多 $H_I^{-1}\ll b^{-41}$，最小组的目标量仍 $\gg\kappa b^{-1/3}$，故相对误差一致趋零。以下公式一律用实际的 $\kappa_N$。

**构造 12.773（双向列角）。** 对 $i\in\mathcal I_N$，取
$$
 a=G_i,\quad q=f/a,\quad h_i=\lfloor H_i\rfloor,\quad
 p_i=\frac{4N}{\kappa_N H_i},\qquad
 m_i=\left\lceil\frac{N H_i}{\kappa_N}\right\rceil .
\tag{2}
$$
在层距 $h_i,h_i+1$ 各取一块。按[记忆覆盖](3-12-recursive-lobes-grid.md#main)，不同前缀的层对互不相交，$a$ 整除物理周期。短表列 $s=0,\ldots,a-1$，$x_s=(s+1/2)/a$。两类 $\sigma=\pm1$ 的列比例各取 $p_i/2$，其余列不活动。用[最大欠额舍入](3-12-offcenter-table.md#main)使每类在任意循环区间上的计数偏差 $O(1)$。

取[平方 Fejér 包络](3-12-recursive-lobes-product.md#main) $J_m=F_m^2/\int F_m^2$，$m=m_i$。给两类列同样的角边缘密度
$$
 \rho_i(\eta)=J_m(\eta)\left[1-\frac1N
      \sum_{n=N}^{2N-1}(-1)^n\cos(2\pi n a\eta)\right].
\tag{3}
$$
方括号在 $[0,2]$ 内。因 $J_m$ 的次数 $2m-2<a/2$，积分为一。每一类按出现顺序用[两次随机化的分层抽样](3-12-recursive-lobes-sampling.md#main)产生 $\eta_s$。各块各类用独立的二进位，且独立于 $V_0$。在层距 $h$ 的块上取
$$
 \phi_s(u,V)=\eta_s+\frac{\theta_r(2^hu/a,V_0)+\sigma x_s}{a},
 \qquad \text{列角为}\quad qU+\phi_s\pmod1 .
\tag{4}
$$

## 二　返回读取什么

式 (4) 使用块内位置和预定的表。在驻相地址上，$2^hu/a$ 恰好是目标位置 $w$。因 $2^h/a\in[1/2,2]$，定义域和导数均符合要求。绕数和分组在计算谱以前已固定。给定表和 $V$ 后，正整数 $q$ 仍使每一行的角度严格均匀。由[分条双射](3-12-dual-rule.md#model)及[原接合条件](3-12-merge-return.md#operator)，保面积性、自伴性和紧预解式不变。

在一个共同地址上，每对物理块只读一块。每组的活动比例之和恰为 $\sum_{i\in\mathcal I_N}p_i=4N$，舍入另付 $O(\sum_i a_i^{-1})$，其中 $a_i=G_i$。所以最后总质量为 $4L+O(b^{-\infty})$，$L=2\max\mathcal N-1$。这是一种按角阶区间递归的安排。后加入的一组在此前各中心的理想读数严格为零。

[§12.493　旧支路](3-12-integer-growth-legacy.md#main) · [§12.495　原权重](3-12-integer-growth-budget.md#main) · [§11.63　有限实验](3-11-integer-growth.md#figure)
