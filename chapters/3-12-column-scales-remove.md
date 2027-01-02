# 第十二章 §12.456　消去整数频率比上的混合

<a id="main"></a>

## 一　对数级与线性级只需确定性计数

**引理 12.735（删去整倍数行）。** 在只依赖旧表且概率 $1-o(1)$ 的事件上，[斜率核下界](3-12-column-scales-kernel.md#main)删去 $C\mid j$ 后仍成立，允许改变常数。事件可对全部组、$w$、新测度以及 $2\le R_0\le b^{100}$ 共用。当 $R_0\le S^B$、$B$ 为任意固定数时，不需要概率例外。

**证明。** 对 $j=nC>0$，由上节 (1) 分离 $h$ 与 $k-hj$。该行的合成核为
$$
 J^{-1}\alpha_n e(-nCx)g_n(u),\qquad
 g_n(u)=\left[\frac1W\sum_l\rho(l/W)e(lu)\right]
        \left[\frac1{H_0}\sum_h\psi(h/H_0)e(hnCu)\right],
\tag{1}
$$
其中 $|\alpha_n|\le1$，$1\le n\le R_0 X$。在 $\|u\|\le1/(2nC)$ 上，对后一个因子反复差分，在其余位置对前一个因子差分。因 $W/(nC)\ge G^{1-o(1)}$，对 $t=0,1$ 有
$$
 |g_n^{(t)}(u)|\ll (an)^t(1+an\|u\|)^{-4}.
\tag{2}
$$
对导数使用同样差分，只需先把各频率除以 $an$。特别地，圆周总变差一致有界。

对[旧表角区间计数](3-12-shared-denominator-mass.md#measure)用 (2)，每行对任意平移的 $\mu$ 的绝对积分至多为 $O((1+C\theta/n)/(GJ))$。全加至多
$$
 \ll G^{-1}\left[R_0/C+(\theta/X)\log(2+R_0 X)\right].
\tag{3}
$$
若 $R_0\le S^B$，此量是 $O(1/G)$。再对 $\mu+\nu$ 积分，损失可计入上节 (2) 的负项。特别地，处理 $\mathcal M_{\rm add}=O(\log S)$ 不需要下述加强。

<a id="uniform"></a>

## 二　更长的检验区间需要保留空间符号

以下证明 $R_0\le b^{100}$ 的统一版本。$n=1$ 仍用 (3) 中的单项。对 $n\ge2$，固定旧表一个符号细类，按出现次序记 $M_0=AG+O(b)$ 个列位置为 $x_t=(s_t+1/2)/G$。除去公共因子 $1/(GJ)$ 和单位相位，在角平移 $v$ 处要估计
$$
 Z_n(v)=\sum_{t<M_0}f_t z_{\pi(t)},\quad
 f_t=e(nC x_t),\qquad
 z_s=g_n(v-F_\sigma^{-1}(Y_s)).
\tag{4}
$$
按[原树抽样](3-12-recursive-lobes-sampling.md#main)先固定全部 $Y_s$，$\pi$ 为独立输入树置换。令 $p=m/(an)$。对每个长度 $Q$ 的对齐二进段 $I$，
$$
 \sum_{s\in I}|z_s|\ll1+Qp,\qquad
 \left|\sum_{s\in I}z_s-Q\int_0^1 g_n(v-u)\rho_\sigma(u)\,du\right|\ll1 .
\tag{5}
$$
这是因为分位数小格中各有一点，分层求积误差乘 $Q$ 后不超过函数总变差。分位数逆单调，(2) 给出统一变差界，密度上界 $O(m)$ 给出积分绝对值 $O(p)$。

取覆盖前缀的最小二次幂 $Q_0$，把 $f$ 补零至 $Q_0$，先固定它被送到的输出段。该段中每个位置条件等可能。由[旧分类概率](3-12-recursive-lobes-table.md#main)只含 $0,\pm C$ 且 $2\le n\le b^{100}$，几何和与前缀分部求和给 $\left|\sum f_t\right|\ll bnC$。故初始条件期望至多 $O((p+1/Q_0)bnC)$。

## 三　把固定平移的界变成一致界

从上到下逐个揭开这棵子树的交换。每个节点的条件期望增量为
$$
 \pm \tfrac12(\bar f_{\rm left}-\bar f_{\rm right})
       \left(\sum_{\rm left} z_s-\sum_{\rm right} z_s\right).
$$
横线是输入两个子段的平均，括号是对应输出父段两半的和差。由 (5)，增量模为 $O(1)$，也至多为常数乘输出父段的 $\sum|z_s|$。故每层可预知的增量模平方之和 $\ll1+Q_0p$，全树为 $O((1+Q_0p)\log G)$。对实、虚部逐次用 $\cosh t\le\exp(t^2/2)$ 并优化指数参数，得到
$$
 |Z_n(v)-\mathbb E_{\rm init} Z_n(v)|
 \ll\sqrt{1+Q_0p}\log G
\tag{6}
$$
的失败概率至多 $G^{-12}$，取充分大的固定隐常数即可。

在含 $\lceil G^4\rceil$ 个点的等距网上取并集，(2) 给出 Lipschitz 常数 $O(M_0an)$，网间损失 $o(1)$。再对两类、全部组及 $n\le b^{100}$ 取并集，概率仍为 $1-o(1)$。因 $Q_0p\ll C\theta/n$、$C\gg2^{b/4}$ 且 $\log G$ 仅为 $b$ 的多项式量级，将 (6) 与初始均值除以 $J=CX$ 后对 $n\ge2$ 求和为 $o(1)$。恢复 $1/G$，得到删项的卷积一致界 $O(1/G)$。所以即使新列按旧抽样结果选取，也可再对其正测度积分。$\square$

[§12.455　斜率核](3-12-column-scales-kernel.md#main) · [§12.457　完整谱下界](3-12-column-scales-bound.md#main)
