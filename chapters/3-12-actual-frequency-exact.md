# 第十二章 §12.407　同一批实际频率，精确与近似相差多少

<a id="main"></a>

## 一　在同一张物理表上比较

采用[§12.404 的构造](3-12-actual-frequency-table.md#main)，取第一阶和固定半宽 $0<\rho\le1/64$。沿用[实际加权残差](3-12-actual-frequency-rule.md#setup)。令 $m_{\rm ex}$ 为在全部 $w_d>0$ 处要求 $p(d)=0$ 时最少的平移数，只规定 $p(0)=1$，系数可为复数。

**定理 12.688（指数与两点）。** 对每份输入，大分母侧的第一阶读数满足
$$
 \sum_{d\ne0}w_d\asymp_\rho s,\qquad
 2^{s_+}\le m_{\rm ex}\le2^s,\qquad
 \frac{\log_2 m_{\rm ex}}s\longrightarrow1 .
\tag{1}
$$
但是两个取值、系数绝对值和有界的平移滤子可以达到
$$
 \mathcal R_1\ll_{\rho,\theta}s\,2^{-2b^6/3}=o(1).
\tag{2}
$$
单个取值连相对能量也不能降低。因此若要求绝对残差趋零，沿这个族两个取值已经最少。

**证明。** 对每个 $h$，所有满足 $|k/a_h-1|<\rho$ 的整数角阶都出现，且大分母端的实际读数模为 $\asymp a_h^{-1/2}$，见[逐列估计](3-12-actual-frequency-waves.md#real)。移动投影上 $v=u$，取 $u\in[6/5,7/5]$ 就有 $g=1/2$。三角权在 $|y-1|\le\rho/2$ 内至少为 $1/2$，而各 $h$ 的频率彼此分离。因此每个 $h$ 贡献 $\asymp_\rho1$。由[两点乘子](3-12-actual-frequency-sieve.md#main)得 (2)。单点时 $p(d)$ 的模恒为一。

<a id="exact"></a>

## 二　连续角阶把有限条件延拓到整类

精确上界直接用[各素数的两点平移](3-12-shared-grid-filter.md#main)，因为 $C_h\nmid f$ 且 $C_h\mid q_h$，其中 $q_h=f C_h/G_h$。

反设精确滤子仅含 $m<2^{s_+}$ 项。对上半段每个 $h$，要求
$$
 0=p(kq_h-f)=\sum_{j=1}^m c_j e(-ft_j)e(kq_h t_j)
$$
在一整段连续 $k$ 上成立，段长至少 $2\rho\,2^{H/2}-1>2^{s_+}$，因为 $s_+=H/4+1$。按相同的 $e(q_ht_j)$ 合并，余下至多 $m$ 个互异非零底数。连续 $m$ 个零点通过 Vandermonde 矩阵使各组合并系数全部为零。因此上式对所有整数 $k$ 成立。

特别地取 $k=lG_h$，得到 $p(f(l C_h-1))=0$，$l\in\mathbb Z$。将平移位置送到 $ft_j\bmod1$ 后合并重合点，质量仍为一，支撑至多 $m$。新滤子以一为中心，精确消去 $s_+$ 个不同素数的全部倍数类。由[最小支撑命题](3-12-shared-grid-dense.md#optimal)至少需要 $2^{s_+}$ 个点，矛盾。结合 $s_+/s\to1$ 得 (1)。$\square$

这里精确条件也只施加在实际出现的有限段。连续零点的延拓是严格等式的后果。底数可以非常接近，不能把同样的推理用于近似零点。

[§12.406　完整方差](3-12-actual-frequency-total.md#main) · [§12.408　近整数条件](3-12-actual-frequency-window.md#main)
