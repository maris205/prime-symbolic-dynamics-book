# 第十二章 §12.514　让两组短周期并行移动

<a id="main"></a>

## 一　同一份无穷日程

取 $I=b^{40},J=b^{42}$，$G_i=\prod_{v=1}^i p_{r-v+1}$，$p_n$ 为第 $n$ 个素数。沿用[记忆长度](3-12-recursive-lobes-grid.md#main) $L_m=\min(m,\lceil64(\log_2(2m))^{45}\rceil)$ 和最近 $L_m$ 个素数的积 $M_m$。对每个充分大的 $r=4^\ell$，在目标层 $r$ 选一块整块取绕数 $f=2^r G_J$，相位零。对 $0\le d<L=\lfloor\log_2 b\rfloor$ 取
$$
 h_A=6d+3,\quad h_B=6d+6,\quad i=I+4d,\qquad
 G=G_i,\quad P=p_{r-i},\quad Q=p_{r-i-1}p_{r-i-2}.
\tag{1}
$$
在早层 $r-h_A,r-h_B$ 各取一块整块分别用 $f/8,f$，相位零。每对指定一个不同的奇素数 $C\in(2^{b/3},2^{b/3+1})$，由素数定理足够，且与 $f$ 互素。按[上节式 (1)](3-12-moving-receivers-match.md#main)安排两端。

| 端 | 短周期 $D_i$（此表 $i=A,B$） | 活动绕数 $q'_i$ | 首块层号 |
|---|---|---|---|
| $A$ | $PG$ | $fC/(8PG)$ | $r-h_A+\lfloor\log_2(PG/C)\rfloor$ |
| $B$ | $QG$ | $fC/(QG)$ | $r-h_B+\lfloor\log_2(QG/C)\rfloor$ |

两端都读 $G$，$P$ 只进入第一端，$Q$ 只进入第二端。短周期互不整除。所有未指定列用绕数一、相位零。端部按原规则处理。

**引理 12.794（日程与整窗地址）。** 各接收层对互不相交，层距 $m-r\sim b^{41}$，均可使用指定短周期。令
$$
 X=b^{-1},\quad T=b,\quad p=b^{-38},\quad
 M=b^{72},\qquad Tp^2M X^{-3}=1 .
\tag{2}
$$
这里 $M$ 是包络宽度参数，与物理周期 $M_m$ 不同。取离 $2^{h_A}CX$ 最近的 $T$ 个不被 $C$ 整除的正整数 $j$ 组成 $\mathcal J$，等距时优先较小者。令
$$
 n_0=\operatorname{round}(2^{-h_B}GX/C),\qquad n=n_0+v,\quad |v|\le 2M-2 .
$$
则所有 $(n,j)$ 按上节式 (2) 给出的频率，在 $1\le t\le2$ 内两端各读一块，且 $\delta=X^2(1+O(b^{-\infty}))$。

**证明。** 这里 $O(b^{-\infty})$ 表示小于 $b$ 的任何固定负幂。因每个前缀因子的二对数为 $b+O(\log b)$，同对两端首层相差 $b+O(\log b)$，从本对第二端到下对第一端相差 $3b+O(\log b)$。所有接收层都有 $G_J\mid M_m$，且 $D_i\mid q_{h_i}$。不同 $r$ 的改动区间不交，其他批次落在本次[层截断](3-12-long-memory-rule.md#formula)外。这是一份预定返回。

由 $2^{h_B}\le b^6$、$C\asymp2^{b/3}$ 和 $\log_2G\sim b^{41}$，取整、避开倍数和带宽的相对误差均为 $O(b^{-\infty})$。于是
$$
 y\sim2^{-h_B}X,\quad z\sim2^{h_B}X,\quad
 W/\lambda_{h_i}=\sqrt{5t/4}\,(1+O(b^{-\infty})).
$$
前两式也有同样的相对精度。故 $\delta=yz$ 如所述，最后的比值一致落在 $(1,2)$。短表指标满足 $0<j_i<D_i/2$，角阶与周期的对数均为 $b$ 的多项式量级，换回物理指标后仍在截断内。$\square$

随着 $d$ 增长，$\lambda_{h_i}=2^{-6d-6}$ 向零移动。与此同时所有接收块的实际层距却渐近等价。[这两种位置的区别](3-12-moving-receivers-weight.md#main)对完整谱很重要。

[§12.513　相遇条件](3-12-moving-receivers-match.md#main) · [§12.515　共享符号](3-12-moving-receivers-table.md#main)
