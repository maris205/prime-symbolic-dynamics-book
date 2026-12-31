# 第十二章 §12.286　独立平移的完整方差

<a id="model"></a>

## 一　两套只相差一处的返回

取 $L=1$，故 $M_r=p_r$。本节至[§12.287](3-12-growing-reuse.md#main)令 $0<\alpha<1/3$，保留[深度标签](3-12-growing-depth.md#model)。由一次预留的公平筛位决定配对左端层号的奇偶性。对每个左端 $r$，只将本层第一块和 $r+1$ 层第一块配对。重复层的第二块各自单独运行。配对一次选定，不随高度窗改变。

写 $Z_d=p_{d+1}U+d/7-(d+1)V^2$。在端部修正以前规定左块和右块分别使用
$$
 x_L=2(Z_d+T_L)\pmod1,\qquad x_R=Z_d+T_R\pmod1 .
\tag{1}
$$
各自按所在层的余数 $s$ 计算 $d=d(s)$。未配对块使用右式和独立平移。每份 $T$ 均为[预留筛除交汇产生的均匀角](3-12-wind-return.md#map)，独立于 $U,V$、端部表及配对奇偶位。

| 日程 | 对内关系 | 不同对 |
|---|---|---|
| $\mathrm{ind}$ | $T_L,T_R$ 独立 | 独立 |
| $\mathrm{mem}$ | $T_L=T_R$ | 独立 |

单列分布、角绕数、深度标签与配对位置完全相同。方差对配对奇偶位和各份平移也取平均。这样可以把跨层复用同一平移的影响单独测出。

<a id="main"></a>

## 二　完整的基准函数

记 $z=\log_2 N,\ \beta=\alpha/(1-\alpha)$，将[块数公式](3-12-shared-memory.md#single)延拓到所有整数，
$$
 n_r=1+\lfloor r\beta\rfloor-\lfloor(r-1)\beta\rfloor .
$$
沿用[频率权重](3-12-growing-atoms.md#main)，记 $x_{d,\ell}=\ell/P_{d+1}$、$C_*=\sqrt c I_t/\pi^2$。

**命题 12.565（独立平移的首项）。** 有 $\mathscr V_R^{\rm ind}/N=\mathcal F(z)+o(1)$，其中
$$
\begin{aligned}
 r(z,t,k,x)&=\lfloor z+\tfrac12\log_2(ctk/x)\rfloor,\\
 \mathcal F(z)&=\frac{\sqrt c}{2\pi^2}
 \sum_{d\ge0}\sum_{k,\ell\ge1}
 (k x_{d,\ell})^{-3/2}\omega_{d,\ell}
 \int_1^2\sqrt t\,n_{r(z,t,k,x_{d,\ell})}\,dt .
\end{aligned}
\tag{2}
$$
对每个 $z$，
$$
 F_0\le\mathcal F(z)\le1.686 F_0,\qquad
 F_0=C_* Z^2\mathcal B/2 .
\tag{3}
$$

**证明。** 不同块因独立平移而正交。同一块内，平移先分开不同角阶，同一角阶的不同深度再由 $U$ 的不同正频率分开。于是每个 $k,j,d$ 只留下 $|\widehat H_{M,d}(j)|^2/2$，半格相位与宽度相移的模均为一。地址为 $N\sqrt{ctk/x}$，其中 $x=j/M$。

先取有限个 $d,k$ 和远离零的紧支连续频率截断。对单层 $X$，将 $\sqrt t$ 在满足
$$
 X\le N\sqrt{ctk/x}<2X,\qquad 1\le t\le2
$$
的区间上积分。端点由 $x X^2/(cN^2k)$ 和它的四倍截到 $[1,2]$ 得到。这些积分是 $x$ 的一致等度连续函数，且只涉及有界多个层。用[引理 12.564](3-12-growing-atoms.md#main)逐层取极限后，各个极限原子由地址选中唯一层，重复时计 $n_r$ 次。截断外的 $d,x$ 由[式 (5)](3-12-growing-depth.md#sum)控制，角阶尾再用 $\sum_{k>K}k^{-3/2}\to0$。极限和本身由[常数公式](3-12-growing-atoms.md#infinite)绝对控制，故得到 (2)。若每层恰有一块，(2) 给出 $F_0$，从而有下界。

<a id="repeat"></a>

## 三　重复层最多增加多少

固定 $d,t$ 和 $k,\ell$ 的奇数部分，写 $k=2^a k_0,\ \ell=2^e\ell_0$。$\omega_{d,\ell}$ 在 $\ell$ 翻倍下不变。对奇素数这是整除性不变，对 $p_{d+1}=2$ 则平方后的分子恒为一。令 $q=2^{-3/2}$。归一化后，$a,e$ 的联合权重为 $(1-q)^2q^{a+e}$，层号为 $\lfloor y+(a-e)/2\rfloor$，其中 $y$ 固定。

差值 $h=a-e$ 的质量是 $(1-q)q^{|h|}/(1+q)$。故中心层 $\lfloor y\rfloor$ 得到 $1-q$，距离 $j\ge1$ 的两侧质量分别为 $(1-q)q^{2j-1}$、$(1-q)q^{2j}$，两侧顺序可互换。因 $\beta<1/2$，相邻层不能同时重复。中心层若不重复，重复质量至多为 $q$。若中心层重复，两侧距离一都不能重复，各侧把距离 $(2,3),(4,5),\ldots$ 依次配对，每对最多取较大者。因此重复质量至多为
$$
 (1-q)\left(1+\sum_{j\ge1}(q^{4j-1}+q^{4j})\right)
 =\frac{(1-q)(1+q^3)}{1-q^4}<.686 .
$$
这给出 (3)。$\square$

当 $\alpha=1/(D+1)$，整数 $D\ge3$，$n_r=1+\mathbf1_{D\mid r}$，故 $\mathcal F$ 以 $D$ 为周期。在一个完整的对数周期上平均，$\mathcal F$ 的均值是 $(1+1/D)F_0$。

[§12.285　极限频率](3-12-growing-atoms.md#infinite) · [§12.287　相位复用](3-12-growing-reuse.md#main)
