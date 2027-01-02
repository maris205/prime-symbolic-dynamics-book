# 第十二章 §12.482　交换两条坐标轴后的斜率正核

<a id="main"></a>

## 一　选取带宽和尺度

沿用[共同坐标](3-12-growth-exponent-lift.md#main)。因 $U_*=QC$ 远大于 $a_*=M/C$，本次固定角阶 $k$，让空间指标 $j$ 随整数斜率变化。取 $b^{-1}\le Y_0\le b$，$2\le R_0\le b^2$，令
$$
 J=a_* Y_0,\qquad W=U_*Y_0/400,\qquad h_0=U_*/a_*,
 \qquad \rho(x,\eta)=U_*Y_0\|x\|+a_*Y_0\|\eta\|.
\tag{1}
$$
$\|\cdot\|$ 表示到最近整数的距离。$\rho(z,z')$ 表示代入两点之差。

**引理 12.760（带有空间衰减的正核）。** 存在实非负权 $\Pi(k,j)$，其合成核 $\mathcal K=\sum\Pi(k,j)e(k\eta-jx)$ 非负，$\mathcal K(0,0)\gg R_0$。另有 $0\le\Pi_1\le\Pi$，去掉了低角阶。以 $\mathcal K_1$ 为其核，存在绝对常数 $c_1>0$，使
$$
 \begin{aligned}
 |\mathcal K|+|\mathcal K_1|&\ll R_0\exp(-c_1\sqrt{\rho}),\\
 |\mathcal K-\mathcal K_1|&\ll\exp(-c_1\sqrt{\rho}).
 \end{aligned}
\tag{2}
$$
在 $\Pi_1$ 的正角侧有
$$
 Y_0\le y=k/a_*\le R_0Y_0,\quad
 1.01\le y/(j/U_*)\le1.05,\qquad
 \Pi_1(k,j)\ll1/(N_*Y_0 y).
\tag{3}
$$

## 二　说明衰减常数为何能固定

**证明。** 取支撑在 $[-1/2,1/2]$ 的非负偶函数 $v$，内部取 $\exp(-1/(1-4x^2))$。令 $p=v*v$ 再归一到 $p(0)=1$。另取 $\chi$ 为 $[-3/2,3/2]$ 的指示函数与积分归一的 $v$ 的卷积。于是 $0\le\chi\le1$，在 $[-1,1]$ 上为一。对 $p,\chi$ 和 $\chi(t)p(t/R_0)$ 都有一致界
$$
 \|g^{(m)}\|_\infty\le C_0^{m+1}(m!)^2.
\tag{4}
$$
确实，设 $s=1-4x^2$。在以 $x$ 为心、半径 $s/32$ 的复圆盘内有 $\Re(1/(1-4z^2))\gg1/s$。Cauchy 导数估计得 $m!(32/s)^m e^{-c/s}$，对 $s$ 优化即得 (4)。卷积、乘积及 $R_0\ge2$ 的伸缩保留同型界。

因此对 $T\ge1$，
$$
 \left|T^{-1}\sum_n g(n/T)e(nt)\right|
 \ll\exp(-c_2\sqrt{T\|t\|}).
\tag{5}
$$
反复差分 $m$ 次，用 (4) 得上界 $C(C_3m^2/(T\|t\|))^m$，在 $T\|t\|$ 大时取 $m$ 为 $\sqrt{T\|t\|}$ 的小常数倍取整即可。差分后的支撑长度为 $O(T+m)$，所选 $m=O(\sqrt T)$，故除以 $T$ 后常数一致。$g=p$ 时左边模号内的实核非负，因为 $p$ 的连续 Fourier 变换是实偶函数的平方，其周期化给出此核。

## 三　把空间指标沿角阶展开

令 $\mathcal H$ 为 $[.965h_0,.975h_0]$ 中的所有整数，取
$$
 \Pi(k,j)=\frac{p(k/(R_0J))}{JW|\mathcal H|}
      \sum_{h\in\mathcal H}p((j-hk)/W),\qquad
 \Pi_1=(1-\chi(k/J))\Pi .
\tag{6}
$$
固定 $h$，以 $j-hk$ 代替 $j$，得到变量为 $\eta-hx$ 和 $x$ 的两个一维核之积。全核非负且原点值 $\asymp R_0$。低角阶部分用 (4) 中的乘积，角带宽为 $J$。因 $Jh\ll W$，有 $\rho\ll J\|\eta-hx\|+W\|x\|$，故 (5) 给出 (2)。

当 $k\ge J$ 时，$|j-hk|\le W$ 给出 (3) 的斜率范围。固定 $k,j$ 最多有 $1+2W/k\ll W/k$ 条斜率，因为 $W\gg R_0 J$。故 $\Pi_1\ll 1/(Jh_0 k)$，正是 (3) 的最后一式。$\square$

若只需任意小的幂次损失，可以换成固定阶的多项式衰减。(2) 的平方根指数使后面选取的邻域半径只需按对数平方增长。

[§12.481　保留旧点](3-12-growth-exponent-near.md#main) · [§12.483　空间平移](3-12-growth-exponent-shift.md#main)
