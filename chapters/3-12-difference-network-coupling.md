# 第十二章 §12.418　同一端点同时补偿中心和邻波

<a id="main"></a>

## 一　把两个物理块合计

设 $\varepsilon=\pm1$。在[去宽度的展开](3-12-long-memory-rule.md#formula)中先不乘余弦因子 $1/2$，定义
$$
 \begin{aligned}
 D_\varepsilon(y,t)&=\sum_{j=0}^7\tau_j e(\varepsilon yj/8)
       \left[1-e\left(\varepsilon y g(\sqrt{5ty/4})\right)\right],\\
 \beta_F(y)&=\frac1F\sum_{l=0}^{F-1}e(ly).
 \end{aligned}
\tag{1}
$$
$D_\varepsilon$ 支撑于 $2/5<y<16/5$。由八点 Fourier 变换及 $g$ 的平台，$D_\varepsilon(1,t)=1$，$D_\varepsilon(2,t)=D_\varepsilon(3,t)=0$。

**引理 12.698（合并公式）。** 在 $0<j'/G<1/2$ 内，理想读数只在空间指标 $j'=P$ 处出现。此时 $y=k/\kappa$，$(\delta,\omega)=(y,\varepsilon fy)$，合计本端两块的结果如下。

| 来源 | 网格条件 | 读数 |
|---|---|---|
| 大分母端 $C$ | $Gy\in C\mathbb Z$ | $-D_\varepsilon(y,t)/\sqrt{La_C}$ |
| 整数端标签 $C$ | $Gy\in C\mathbb Z$ | $+D_\varepsilon(y,t)/\sqrt{La_C}$ |
| 整数端标签零 | $Gy\in\mathbb Z$ | $t_i D_\varepsilon(y,t)\beta_{F_i}(\varepsilon y)$ |

**证明。** 将[相位表](3-12-difference-network-table.md#main)的分类换成概率，整数平移换成均值。正的空间指数消去半格相位，留下 $-\sigma A_a D_\varepsilon/4$ 乘[整数平均](3-12-difference-network-budget.md#main)（负侧取共轭）。角阶 $k$ 在大分母端对应整数端的角阶 $Ck$。两端的地址均为 $2^r\kappa\sqrt{5ty/4}$，在各自两层的并内，$1\le v<2$ 恰好读一次。超出时差为零。由 $\log G=O(b^{43})$，所需角阶、空间指标全在截断内。$\square$

<a id="real"></a>

## 二　理想波与实际列的区别

取 $|y-1|\le1/64$，$1\le t\le2$，此时 $g=1/2$ 且 $|D_\varepsilon|\asymp1$。大分母端每条实际读数的舍入误差由前缀分部求和得 $O(L^2/a_C)$。对应的整数端标签 $C$ 在 $C\mid k'$ 时逐列消去 $\psi_C$，误差 $O(L^2/G)$。因此每一对确有非零振幅。不同大分母端若同频，理想振幅同向，舍入误差相对于各自振幅一致趋零。所有这些频率均经整数端连到目标分量。

中心 $y=1$ 处，所有大分母端都没有对应角阶，标签零的整数平移逐列消去。非零标签 $C$ 的均值消失，实际读数还含抽样波动。对每个细类以[连续编号方差界](3-12-sync-table.md#strata)中的段长上界估计，归一化和的均方至多 $O(1/G)$。标签零的舍入仍为 $O(L^2/G)$。各组合计后，中心为 $-1+\lambda$ 加上在 $L^2(V)$ 中小于 $b$ 的任意固定负幂的误差。这里没有声称每个 $V$ 上均精确消零。

[§12.417　预算](3-12-difference-network-budget.md#main) · [§12.419　加权平移](3-12-difference-network-resistance.md#main)
