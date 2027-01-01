# 第十二章 §12.385　在公因子网格上移动能量

<a id="main"></a>

## 一　原来的近邻偏移为什么遇不到

**引理 12.666（交点与复制）。** 取正整数 $H=Ga,H'=Ga'$，$(a,a')=1$。对整数 $s,t$，
$$
 n+s/H=n+t/H'
 \ \Longleftrightarrow\
 (s,t)=(au,a'u),\quad u\in\mathbb Z .
\tag{1}
$$
两边分母参数分别为 $C,E$，$(C,H)=(E,H')=1$。在这个交点，两个整除条件同时成立等价于
$$
 C\mid nH+s,\quad E\mid nH'+t
 \ \Longleftrightarrow\ [C,E]\mid nG+u .
\tag{2}
$$
这里 $[C,E]$ 为最小公倍数。取 $1\le F\le G$，在第一张表中将整数相位均匀分布到
$$
 J=Gv+l,\qquad 0\le v<a,\qquad 0\le l<F .
$$
则对所有 $s\in\mathbb Z$ 有
$$
 \mathbb E e\big((n+s/H)J\big)=
 \begin{cases}
 \beta_F(u/G),&s=au,\\
 0,&a\nmid s ,
 \end{cases}
 \quad \beta_F(x)=F^{-1}\sum_{l=0}^{F-1}e(lx).
\tag{3}
$$

**证明。** 交叉相乘得 $a's=at$，互素性给出 (1)。因 $nH+s=a(nG+u)$ 且 $(a,C)=1$，第一条整除要求化成 $C\mid nG+u$，另一边同理。对 $v$ 作根单位平均得到 $\mathbf1_{a\mid s}$，剩余的 $l$ 和即为 (3)。两网格同时用 (3)，在交点的几何平均完全一致。$\square$

<a id="effect"></a>

## 二　怎样避开原来的分离证明

单看 $0<|s|<a$，两表没有公共波。把整数相位区间复制 $a$ 次，恰好把这一段的期望读数全部消去，第一条可能的非零波移到了 $s=a$。另一张表同时移到 $t=a'$。实际能否命中仍要检验 (2)。

例如 $G=35,a=11,a'=13,C=1,E=2,n=1$。在 $s=11,t=13$ 两边都读到 $y=36/35$。在 $u=2$ 时分子为 $37$，仅第一条支路读到。复制是通过相位表实现的频率选择，列数没有额外乘上 $a$。这里的例子只说明算术，后文用很大的 $G$ 让交点落入指定邻域。

[Lean 文件](../lean/SharedGrid.lean)核对有符号偏移、首个交点、联合命中和复制相位的剩余类。复指数求和用上面的几何和证明。

[§12.384　集中估计](3-12-shared-grid-cost.md#main) · [§12.386　物理周期](3-12-shared-grid-schedule.md#main)
