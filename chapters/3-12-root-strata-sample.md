# 第十二章 §12.465　同一次多重筛除怎样给整包根分层

<a id="main"></a>

## 一　一包内每个分位层恰用一次

只加第一个后层，$P=G_{i+1}/G_i$ 为素数，$M=PG$。取 $2\le T\le S^2$，用[正密度补偿](3-12-column-scales-relax.md#kernels)及[空间边缘补足](3-12-column-scales-round.md#sample)。活动列总数改为
$$
 n_0=P\lceil K_2 T A G\rceil,\qquad B=n_0/M\asymp TA .
$$
相应把补足密度改为 $B-m_x(x)$。仍将空间圆等分为 $n_0$ 格，每格取最近中点的一列，按次序每 $P$ 列组成一包。包号 $t$ 从零开始，根号 $0\le v<P$。以 $F_{t,v}$ 表示对应空间格内补足后角分布的归一化分布函数。

读[十五格筛除重数](3-12-column-scales-grid.md#main) $c_{t\bmod15}\in\{0,1,2\}$。取包内共用的均匀整数 $\xi_t\in\{0,\ldots,P-1\}$ 和各根独立的均匀数 $U_{t,v}\in[0,1)$，令
$$
 \begin{aligned}
 z_{t,v}&=((1+c_{t\bmod15})v+\xi_t)\bmod P,\\
 u_{t,v}&=F_{t,v}^{-1}((z_{t,v}+U_{t,v})/P),&
 \phi_{t,v}&=(v+u_{t,v})/P .
 \end{aligned}
\tag{1}
$$
这里 $F_{t,v}^{-1}$ 取广义逆。条件于旧表和记录，各包互相独立，包内平移独立于各根的小格抽样。所有新随机数来自 $V$ 的预留位，与行角用的 $U$ 分开。因 $P>3$，乘数 $1,2,3$ 都是单位。一次重数选择决定整包根的相对次序。各根边缘分布正确，且无论平移多少，每层恰出现一次。

**命题 12.743（原有投影的精度）。** 对任一组，记 $Z(k,j)$ 为真实列在新角阶 $Pk$ 的读数，按 $1/M$ 归一化。用 $\widetilde\nu$ 表示空间边缘已补足的连续测度，$\mathbb E_0$ 只平均新抽样。则
$$
 \sum_{\varepsilon=\pm1}\sum_{(k,j)\in\mathcal D_C}
 (kj/G)^{-3/2}\mathbb E_0
 |Z(\varepsilon k,j)-\widehat{\widetilde\nu}(\varepsilon k,j)|^2
 \ll BC/P+G^{-1+o(1)} .
\tag{2}
$$
这里 $\mathcal D_C$ 为[旧锥](3-12-column-scales-relax.md#main)。合入旧读数再对所有组求和，能量为 $O(S/T)$。

## 二　共用平移带来的方差

**证明。** 固定旧表。空间边缘为常数，且补足后的密度关于空间变量为次数 $N_x\ll 1+TC$ 的三角多项式。对每个角坐标，其空间 Fourier 系数模至多为空间常数项，因为密度非负。因此归一化条件角密度在空间变动 $\Delta x$ 时的 $L^1$ 差至多为 $O(N_x^2|\Delta x|)$。同包两格的角概率律相差至多
$$
 \epsilon_0=O(N_x^2 P/n_0)=G^{-1+o(1)} .
$$
对相同的分位层限制后再归一化，两法的积分差对模至多一的函数为 $O(P\epsilon_0)$。确实，先换底测度，再移动分位层两端。分布函数一致差至多 $\epsilon_0$，两个端点各至多多收或少收 $\epsilon_0$ 质量。这里各律都有密度。

给定平移，各格独立，故归一化读数的条件方差至多 $B/M$。再看条件均值。因角阶为 $Pk$，根号因子恒为一。若暂以包首列的空间位置和分位律代替各列，整包条件均值与平移无关。换回实际列后，未归一化的包均值变化至多
$$
 O\!\left(P\left[P\epsilon_0+\min(1,jP/n_0)\right]\right).
$$
共有 $n_0/P$ 个独立包。由全方差公式和边缘分布，得到
$$
 \begin{aligned}
 \operatorname{Var}_0 Z
 &\ll B/M+(B/G)\big[(P\epsilon_0)^2+\min(1,jP/n_0)^2\big],\\
 |\mathbb E_0 Z-\widehat{\widetilde\nu}|
 &\ll B\min(1,j/n_0).
 \end{aligned}
\tag{3}
$$
第二行只用了每格内的空间搬移。[每行旧锥权重](3-12-column-scales-round.md#sample)为 $O(aC^2/j^2)$。对 (3) 求和时，包内空间误差付出 $O((B/G)aC^2 P/n_0)=O(C/G)$，分位律差更小。其余两项合计 $O(BC/P)$。两侧相同，故有 (2)。

由 $C/P\ll2^{-b/2}$、$\sum A_i=1$ 及[连续补偿上界](3-12-column-scales-tail.md#main)，得最后结论。$\square$

这给出了整包抽样的正面结果。共用平移在倍数角阶上几乎不增加费用。接下来保留完全相同的样本，只改变观测角阶。

[§12.464　共同周期](3-12-root-strata-lift.md#main) · [§12.466　新增角阶](3-12-root-strata-leak.md#main) · [§11.61　图](3-11-root-strata.md#figure)
