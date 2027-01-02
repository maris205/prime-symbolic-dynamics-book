# 第十二章 §12.459　旧波投影中新增质量和剩余能量的同阶界

<a id="main"></a>

## 一　对整段斜率求和

用[上节的锥和旧测度](3-12-column-scales-relax.md#main)。对每组的 $\mu,\nu$ 先合并读数，再定义
$$
 \mathcal E_{\rm cone}(\nu)=
 \sum_{i,g}\sum_{\varepsilon=\pm1}
 \sum_{(k,j)\in\mathcal D_C}
 (kj/G)^{-3/2}\,\mathbb E\left|
       \widehat{\mu+\nu}(\varepsilon k,j)\right|^2 .
\tag{1}
$$
这里省去固定的余弦与高度积分因子。在该斜率范围，旧表对所有 $1\le t\le2$ 均有[公共地址](3-12-shared-denominator-grid.md#main)。各组只测 $C_1^+$，由 $C\nmid j$，比值 $j/C$ 已约分，不同组不会重合。(1) 在锥内包括任意高的角阶与空间模。

**定理 12.738（放松问题的质量与能量）。** 允许新增任意与共同位置无关的正测度，保持原来的旧表抽样。对 $2\le T\le S^2$，一致有
$$
 \boxed{\displaystyle
 \inf_{\nu\ge0,\ \sum_{i,g}\mathbb E\|\nu\|\le T}
     \mathcal E_{\rm cone}(\nu)\asymp\frac S T .}
\tag{2}
$$

**证明。** [质量下界](3-12-column-scales-bound.md#main)的检测只用锥内的正角侧，斜率落在 $[1.01,1.05]$。在这里可直接以每组的 $\widehat{\mu+\nu}$ 代入该检验。非负性、旧表的分层计数和新增质量的平均上界仍然成立。共同位置的平均不改变任何系数，Cauchy 不等式中检测项的加权模方和直接由 (1) 控制，无需估计实际列的截断和宽度误差。由此得 $\mathcal E_{\rm cone}(\nu)\gg S/(1+T)$。

为证上界，先取 $2\le U\le S^2$，以 $U$ 代替[引理 12.737](3-12-column-scales-relax.md#main)中的参数 $T$。固定一组和一个角度层 $l$。由乘子公式，本层只需估计 $j\ge C U X_l/2$ 的旧读数，且其振幅没有放大。写 $\|\cdot\|_{\mathcal D_C}$ 为 (1) 中单组的平方和开方。

<a id="variance"></a>

## 二　尾部方差随角度层的质量缩小

对单个符号细类 $\sigma$，令 $F$ 为其相位分布函数，在[两次随机化](3-12-recursive-lobes-sampling.md#main)中取
$$
 g(v)=\mathbf1_{E_l}(F^{-1}(v))\,e(\varepsilon kF^{-1}(v)),
 \qquad \int_0^1|g(v)|^2\,dv=p_{l,\sigma}\ll 2^{-3l}.
$$
长 $R$ 的对齐二进编号段上，中心化和的方差至多 $R p_{l,\sigma}$。确实，固定决定分位小区间的硬币，每个小区间中有一个条件独立的均匀点，条件总均值固定，条件方差之和不超过各点的条件二阶矩之和。取两个半段的差并除以 $\sqrt R$，得到每个单位 Haar 系数的均方 $\ll p_{l,\sigma}$。整段常数系数同界。

再用[输入树置换的正交性](3-12-recursive-lobes-sampling.md#haar)，任意确定权重的中心化和，其方差至多为权重模方和乘 $O(p_{l,\sigma})$。每类有 $AG+O(b)$ 列，空间指数模为一，除以 $G$ 后两类合计满足
$$
 \operatorname{Var}\widehat\mu_l(\varepsilon k,j)
       \ll A\,2^{-3l}/G .
\tag{3}
$$

固定 $j$，锥内有 $O(aj/C)$ 个角阶，因 $a/C\to\infty$。每个权重为 $O((C/j)^3)$，故按 (3) 求和，中心化部分的单组单层能量至多
$$
 \ll \frac{A\,2^{-3l}}G\,aC^2
        \sum_{j\ge C U X_l/2} j^{-2}
 \ll \frac{A\,2^{-3l}}{U X_l}
 \ll \frac{AS}{U}\,2^{-l}.
\tag{4}
$$
这里用到了 $aC=G$ 和 $X_l\asymp S^{-1}2^{-2l}$。

<a id="mean"></a>

## 三　均值项要计入短表的全部重复频率

写 $Q_\sigma(s)$ 为该细类的列指示，$p_\sigma(s)$ 为[原分类权重](3-12-recursive-lobes-table.md#main)。在频率 $(\varepsilon k,j)$，本层该类的均值为 $\int g$ 乘
$$
 Z(j)=G^{-1}\sum_{s<G}Q_\sigma(s)e(-j(s+1/2)/G).
$$
当 $0<j<G/2$ 且 $C\nmid j$ 时，$p_\sigma$ 的读数为零，因为其非零空间指标只在 $\pm C\bmod G$。因此这里用 $Q_\sigma-p_\sigma$ 代替 $Q_\sigma$。扣去差表的常数后，循环原函数的模为 $O(b)$，即从起点到每一列的累加和均由[前缀偏差](3-12-offcenter-table.md#main)控制。对原函数用 Parseval，差分的 Fourier 乘子模为 $|1-e(j/G)|\le2\pi j/G$，得到
$$
 \sum_{\substack{0<j<G/2\\C\nmid j}}j^{-2}|Z(j)|^2\ll b^2/G^2 .
\tag{5}
$$
在 $j\ge G/2$ 上，$|Z(j)|$ 以 $G$ 为周期，每个完整周期的模方和至多一，故这一段的加权和为 $O(G^{-2})$。用 $|\int g|\le1$，按 (4) 同样计数，均值部分的单层能量为 $O(b^2aC^2/G^2)=O(b^2/a)$。这一步包括 $j$ 与 $\pm C$ 模 $G$ 同余而本身不被 $C$ 整除的高频项。

## 四　把各层放回同一张表

层间不需要独立。由三角不等式、(4) 和 (5)，
$$
 \|\mu+\nu\|_{\mathcal D_C}
 \ll \sqrt{AS/U}\sum_{l\ge0}2^{-l/2}
        +\frac{b\log(2m)}{\sqrt a}
 \ll\sqrt{AS/U}.
\tag{6}
$$
最后一步由 $a=G^{1-o(1)}$ 及 $U\le S^2$ 得到。按组平方相加，用 $\sum A=1$ 得 $\mathcal E_{\rm cone}(\nu)\ll S/U$。新增总质量至多 $K_0 U$，其中 $K_0\ge1$ 固定。若 $T\ge2K_0$，取 $U=T/K_0$。若 $2\le T<2K_0$，取 $\nu=0$，[旧表地址估计](3-12-recursive-lobes-upper.md#other)给出 $\mathcal E_{\rm cone}(0)\ll S$，在这一有界范围内足够。这就证明了 (2)。$\square$

取 $T=S$，旧锥能量可保持有界。取 $T=S^2$，它可降到 $O(1/S)$。式 (1) 没有计入 $C\mid j$、其他支路、锥外斜率及新周期独有的角阶。上节给出的是连续密度，尚未把它排进真实列并核对逐块原权重。因此 (2) 不能推出完整谱突破四次根。

[§12.458　正密度构造](3-12-column-scales-relax.md#main) · [§12.460　真实列](3-12-column-scales-round.md#main)
