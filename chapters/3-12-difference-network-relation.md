# 第十二章 §12.415　不同绕数之间的整数关系

<a id="main"></a>

## 一　中心既是和，也是两个实际波的差

固定一组，省略指标 $i$。写 $G=G_i$，$q_0=f/G$，$q_C=Cq_0$。先取不同的 $C,D\in\mathcal C_i$。解 $uC\equiv G\bmod D$，使 $u$ 最靠近 $G/(2C)$，置 $v=(G-uC)/D$。则
$$
 f=uq_C+vq_D,\qquad
 uC,\ vD=G/2+O(CD).
\tag{1}
$$
两系数都为正。由 $CD=o(G)$，这里的整数表示已经用上了实际角阶的量级。两项约为半频，尚未落在第一中心附近。

**命题 12.695（中心附近的加法关系）。** 任取三个不同分母 $C,D,E$ 及固定 $0<\rho\le1/64$，都有
$$
 d_1=uq_C-f,\quad d_2=vq_D-f,\quad d_3=wq_E-f,\qquad
 0<|d_j|<\rho f/2,\qquad d_1+d_2=d_3 .
\tag{2}
$$
可选的有序三元组至少有 $\gg_\rho G^2/(CDE)$ 组。它们全部进入[实际正侧读数](3-12-difference-network-coupling.md#real)。

**证明。** 在 $|wE-G|<\rho G/8$ 内取整数 $w$。解
$$
 uC\equiv G+wE\pmod D,\qquad |uC-G|<\rho G/8,
 \qquad v=(G+wE-uC)/D .
$$
第一个区间有 $\gg_\rho G/E$ 个选择，第二个区间的等差数列有 $\gg_\rho G/(CD)$ 项。$|vD-G|<\rho G/4$。任一差为零都会使相应素数整除 $G$。乘 $q_0$ 即得 (2)。$\square$

<a id="phase"></a>

## 二　同时反相的限制

若一次平移 $x$ 把三者都转到 $-1$，前两者相乘却给出 $+1$。更精确地，记 $\Delta_j=\|d_jx-1/2\|_{\mathbb R/\mathbb Z}$。圆上的三角不等式给出
$$
 \Delta_1+\Delta_2+\Delta_3\ge1/2,\qquad
 \max_j|1+e(d_jx)|\ge1 .
\tag{3}
$$
这只说明某一个偏移留下来。它可能很轻，所以还须证明[全部平移的加权下界](3-12-difference-network-resistance.md#main)。

(2) 还可写成 $uq_C+vq_D-wq_E=f$。这条关系约束平移的相位，线性叠加本身不会把三个不同频率相乘。要消去中心，必须有真实的一行在角阶 $G$ 命中 $f$。以下由接收这批邻波的整数端承担这个角阶。

[§12.414　网格](3-12-difference-network-schedule.md#grid) · [§12.416　返回表](3-12-difference-network-table.md#main) · [Lean 整数引理](../lean/DifferenceNetwork.lean)
