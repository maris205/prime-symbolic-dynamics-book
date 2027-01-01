# 第十二章 §12.438　新增筛孔与均匀分列

<a id="main"></a>

## 一　给每个分母留出一串后层

保留[原日程](3-12-recursive-lobes-grid.md#main)的 $r=4^\ell$，$b=\log_2 r$，$R=5\cdot4^r/(4c)$，$I=b^{40}$，$J=b^{42}$，记忆长度、前缀 $G_i$、$H_i=\log_2G_i$、$h_i=\lfloor H_i\rfloor$ 及 $f=2^rG_J$。取充分大的 $b$，令
$$
 L=\lfloor\log_3((\log b)^{1/3})\rfloor,\quad D=3^L,\qquad
 i=I,I+D,\ldots\le J-D+1,\quad
 g\in[b/4,b/2]\cap4\mathbb Z .
\tag{1}
$$
只用这些 $(i,g)$ 作为原组。照旧定义
$$
 S=\sum_{i,g}1/H_i\sim\frac{\log b}{8D},\quad
 A_i=1/(S H_i),\quad \theta=S^{-2},\quad
 m_i=\lfloor\theta/A_i\rfloor,\qquad X=1/(64 S).
\tag{2}
$$
这是因为 $H_i\sim ib$，所取 $g$ 有 $\sim b/16$ 个，而等差子列上 $\sum_i1/i\sim2(\log b)/D$。特别是 $S\asymp D^2$，$DX=o(1)$，$\sum_{i,g}A_i=1$。下文省去组下标。

原组整数端和 $2s$ 个接收分母均按[旧表](3-12-recursive-lobes-table.md#main)选取，$s=\lceil48\log b\rceil$。原分母在不同支路间仍互异。一对相邻物理块使用同一张原表，各原细类独立抽样。固定一个接收分母 $C$，设 $G=G_i$，$a=G/C$。给这条支路安排
$$
 0\le d<D,\quad P_d=G_{i+d}/G_i,\quad
 G'=P_dG,\quad q'=fC/G',\quad a'=P_d a,\quad
 h'=\lfloor\log_2 a'\rfloor .
\tag{3}
$$
$d=0$ 是原件。此处 $P_d$ 只表示新增物理筛孔的乘积，与[相位包络](3-12-recursive-lobes-product.md#main)中的辅助素数积不同。每步把一个此前未用的前缀素数 $p_{r-i-d+1}$ 加入本支短表。它属于该物理层的记忆，未要求它恰在该层首次出现。

**引理 12.717（层对及投影）。** 每支使用层距 $h',h'+1$，不同 $(i,g,d)$ 的接收块互不相交。对同一组里的不同 $C$，同块可以共同分列。$G'$ 整除所用物理周期和 $f$。沿 $(k',j)=(P_d k,j)$，两种频率不变。若
$$
 1<\sqrt{(5t/4)(k/a)/(j/C)}<2 ,
\tag{4}
$$
则每份复制恰有一个地址有效。

**证明。** $C/(G2^{-(h_i-g)})$ 在 $(0.6,0.9)$，故 $h'-(h_{i+d}-g)$ 只能为 $-1,0,1$。同一前缀下相邻 $g$ 相差至少四，三个可能起点连同第二块至多占四层。不同前缀的间距 $\sim b$，整数端也在空隙外。层距为 $O(b^{43})$，加上前缀长度仍远小于[物理记忆](3-12-recursive-lobes-grid.md#main)的长度。又 $i+d\le J$，故绕数为正整数。直接代入[频率公式](3-12-shared-denominator-rule.md#main)。驻相地址除以 $2^r$ 等于 $a'$ 乘 (4) 的根式，故落在 $[2^{h'},2^{h'+2})$。$\square$

<a id="columns"></a>

## 二　一列拆成一组根，再排回真实的列

对 $d>0$ 写 $P=P_d$。把同一个 $C$ 的两个符号细类合在一起，按原列递增记其相位为 $\phi_0,\ldots,\phi_{n-1}$。总掩码在循环区间上的计数为 $2A$ 乘区间长度加 $O(b)$，故 $n=2AG+O(b)$。指定该份的空间平移 $\tau_d$、角平移 $\beta_d$，原件两者为零。

在每个物理块中，给出现的每个 $C$ 恒定比例 $n/G$，剩余列给绕数一。各类相加小于一。用[最大欠额舍入](3-12-offcenter-table.md#main)，各类循环区间偏差 $O(b)$，且每类恰得 $Pn$ 列。确实，终点所有欠额都是大于 $-1$ 的整数，总和为零。

从最接近 $PG\tau_d$ 的整数列开始，循环扫过该类位置。把第 $r_0P+v$ 个位置的相位取为
$$
 \phi'_{r_0,v}=(\phi_{r_0}+\beta_d+\lambda v)/P\pmod1,
 \qquad 0\le v<P,\quad 0\le r_0<n .
\tag{5}
$$
$\lambda$ 是[下节选出的单位](3-12-shared-denominator-budget.md#main)。每份在两块中用同一顺序、相位和起点，分类位置可因同块其他分母而略有不同。对给定 $V$，列角为 $q'U+\phi'$，故逐行均匀。没有位置导数。依[分条双射](3-12-dual-rule.md#model)和[原接合](3-12-merge-return.md#operator)，保留可逆保面积、自伴性及紧预解式。所有日程、平移和列分配都在测量以前确定。

[§12.437　结论](3-12-shared-denominator-rule.md#main) · [§12.439　原权重](3-12-shared-denominator-budget.md#main)
