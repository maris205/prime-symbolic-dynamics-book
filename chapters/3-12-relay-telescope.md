# 第十二章 §12.345　把旧网格上的整段波交给下一层

<a id="main"></a>

## 一　两张表只相差一个网格平均

设 $K_i=dK_{i-1}$，同链，写
$$
 U_i(v)=\mathbf1_{K_i v\in\mathbb Z}\,\beta_{F_i}(v).
$$
在链首约定前一项为零。以下 $v=\varepsilon n\lambda$。

**引理 12.627（整条链的相消恒等式）。** 忽略[选表误差](3-12-relay-samples.md#main)及宽度修正，第 $i$ 个节点两张表的读数之和为
$$
 R_n(v)\big(U_i(v)-U_{i-1}(v)\big).
\tag{1}
$$
因此一条链的贡献恰为末节点的 $R_n(v)U_{\rm end}(v)$。

**证明。** 正表取 $d=1$。负表额外产生
$$
 \mathbf1_{K_i v\in\mathbb Z}\frac1d
       \sum_{u=0}^{d-1}e(u K_{i-1}v)
 =\mathbf1_{K_{i-1}v\in\mathbb Z}.
$$
若新网格命中，则这是对 $d$ 次单位根作平均。新网格未命中时旧网格也不能命中。负表沿用旧表的 $F_{i-1}$，小数相位的非零空间系数恰好变号。由此得 (1)。[整数命中关系](../lean/NeighborRelay.lean)也可单独核对。$\square$

<a id="old"></a>

## 二　为什么新的正表不会重新点亮旧邻阶

令 $\lambda=1+\ell/K_j,\ 0<|\ell|\le W$，$1\le n\le b^{40}$。最小素因子 $\gg r\log r$，故 $n|\ell|$ 小于该因子，$v$ 的最简分母为 $K_j$。各组的 $\lambda$ 互异。对 $i<j$，$U_i(v)=0$。若 $i>j$ 且 $i$ 不是链首，则 $K_j\mid K_{i-1}\mid F_i$，从而
$$
 U_i(v)=0\qquad(i>j,\ i\text{ 非链首}).
\tag{2}
$$
这是整周期几何和的严格零点。后续链首可能有输出，但它被该链的下一节点接走。故所有链合并后，只有 $j$ 本身是末节点时才可能留下 $R_n(v)U_j(v)$。

对 $n=1$，$|C_1(\varepsilon\lambda)|\ge1/2-O(W/K_j)$，并且
$$
 |\beta_{F_j}(\varepsilon\lambda)-1|
 \le 2\pi F_j W/K_j\le 2\pi/4096 .
$$
因此在第 $j$ 节点原本确有 $\gg1/P_0$ 的振幅。若它不是末节点，下一层把这项消去并将自身的正表输出放到新的分母上。这里一个节点在物理上由[两相邻层](3-12-relay-schedule.md#address)实现，每个位置恰有一层实际读取。

<a id="central"></a>

## 三　中心的倍角如何同时消失

$\lambda=1$ 时所有 $U_i(\pm n)$ 都为一。每条链在前 $D$ 阶留下 $(-1)^{n+1}/P_0$。所有 $P_0$ 条链相加，恰好与目标块的半格相位 $(-1)^n$ 对消。对 $D<n\le b^{40}$，链的主项为零，目标本来的高阶读数仍在。此后还要按原始谱权重核算。

[§12.344　读数](3-12-relay-samples.md#main) · [§12.346　完整谱中的末层](3-12-relay-terminal.md#main)
