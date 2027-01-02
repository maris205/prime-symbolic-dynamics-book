# 第十二章 §12.449　用同一份筛除记录分配各列

<a id="main"></a>

## 一　先读筛孔，再选尺度

仍用[原层号和前缀](3-12-shared-denominator-grid.md#main) $r=4^\ell$、$b=\log_2r$、$G=G_i$、$D=3^{\lfloor\log_3((\log b)^{1/3})\rfloor}$，每组 $A=1/(SH_i)$、$m=\lfloor\theta/A\rfloor$，$S\asymp D^2$。撤去上组的整表复制。只给原支 $C_1^+$ 增设后层，其他原端保持不动。

把该支旧列相位 $\phi\in[0,1)$ 按 $\ell_0=\lfloor15\phi\rfloor$ 分格。取与[重复层](3-12-repeat-rule.md#phase)相同的两个筛孔，预先读取连续十五个地址上的重数
$$
 c_l=\mathbf1_{3\mid 2(2^r+l)+7}
     +\mathbf1_{5\mid 2(2^r+l)+7},\qquad 0\le l<15 .
\tag{1}
$$
对 $h=0,\ldots,N-1$，这一对后层中该列读取的尺度编号为
$$
 d(h,\ell_0)=1+((h+c_{\ell_0})\bmod N).
\tag{2}
$$
同一份记录贯穿各组及后层。格号是相位的符号编码，查的是共同的十五格记录，并没有假定当前物理列的整数标号本身恰被这两个素数筛除。

**引理 12.728（实际参与的列）。** 每列遍历 $1,\ldots,N$ 各一次。同一对后层中，三种重数占原活动列的比例分别趋于 $8/15,6/15,1/15$，一致于所用组。

**证明。** (2) 是循环平移。由中国剩余定理，十五格中同时命中一次，仅命中一个筛孔六次。两个符号细类的相位密度为
$$
 \rho_\sigma(v)=B(v)(1+\sigma\cos(2\pi K v)),\qquad
 B(v)=J_m(Qv),\quad Q=P_{\rm aux}/C,\quad K=(G+d_1)/C ,
\tag{3}
$$
见[原相位表](3-12-recursive-lobes-table.md#main)。$P_{\rm aux}$ 为一组全部辅助素数的乘积。$B$ 在每段长 $1/Q$ 的完整周期上平均为一，余段总质量 $O(1/Q)$。载频项在每格分部积分为 $G^{-1+o(1)}$，因 $\|B\|_\infty+\int|B'|\le G^{o(1)}$。每类有 $AG+O(b)$ 列。将所用编号前缀拆成 $O(\log G)$ 个对齐二进段，[分层性](3-12-recursive-lobes-sampling.md#haar)给出每格计数与期望相差 $O(\log G)$。这证明所述比例。$\square$

<a id="law"></a>

## 二　配对平移的概率律

取 $T=\lfloor aX\rfloor$。选用下列任一排法，整张表预先固定。
$$
 K_d=(d+1)T\quad\text{或}\quad K_d=2^dT,\qquad 1\le d\le N .
\tag{4}
$$
$K_d$ 是接收的角阶中心，与 (3) 中的载频 $K$ 分开。在每组内为每个 $(h,c)$ 从面积坐标 $V$ 的预留独立位取一个平移 $\beta_{h,c}$，这里略去组下标，同组同重数的列共同读取。其密度为
$$
 \Phi_T(v)(1-\cos(2\pi K_{1+((h+c)\bmod N)}v)),\qquad
 \Phi_T(v)=\frac1T\left|\sum_{t=0}^{T-1}e(tv)\right|^2 .
\tag{5}
$$
这里 $e(v)=\exp(2\pi\mathrm i v)$。因 $\Phi_T$ 的次数小于 $T$，(5) 非负、积分一。取位与旧样本独立，可用分布函数的分位数逆实现。给定这些位以后，整列所有角阶都用同一平移。

第 $h$ 对用前缀深度 $2h+1,2h+2$，填入[根表](3-12-shared-denominator-grid.md#columns)以前，把旧相位改为
$$
 \phi+\beta_{h,c_{\ell_0}}\ \pm 1/(4a) .
\tag{6}
$$
正负号各用一个前缀。每份仍占相邻两块，每个共同地址只读其中一块。$2N<D$ 最终成立，故都有空位。各份比例为 $2A+O(b/G)$，在[计费区间](3-12-shared-denominator-mass.md#main)全部出现。相加得到 $\mathcal M_{\rm add}=4N+o(1)$。本设计的随机性来自共同面积坐标，记录、绕数和读法都不读取观测高度。

[§12.448　结论](3-12-column-scales-rule.md#main) · [§12.450　原权重](3-12-column-scales-budget.md#main) · [整数核验](../lean/ColumnScales.lean)
