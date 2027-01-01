# 第十二章 §12.427　用真实列角实现递归

<a id="main"></a>

## 一　把一支频谱写成非负密度

对[一组](3-12-recursive-lobes-grid.md#sizes)的整数端分配一个标签，对每个接收端也分配一个标签。表内 $p$ 是该标签的列比例，$K$ 是正整数。

| 标签 | $C$ | $K$ | $D$ | $p$ |
|---|---|---|---|---|
| 整数端 | $1$ | $G$ | $U_s$ | $4A$ |
| 第 $l$ 层第 $\varepsilon$ 支 | $C_l^\varepsilon$ | $(G+\varepsilon d_l)/C$ | $U_{l-1}$ | $2A$ |

右列在各块内相加小于一。由[同余](3-12-recursive-lobes-product.md#main)，$D(x)=D_C(Cx)$，$D_C$ 是非负偶三角多项式，积分一，次数至多 $D_0/C\ll K$。每标签分成 $\sigma=\pm1$ 两类。对短表的列 $v=0,\ldots,G-1$，令
$$
 p_\sigma(v)=\frac p2\left(1+\sigma\cos(2\pi C(v+1/2)/G)\right),\quad
 \rho_\sigma(u)=D_C(u)\left(1+\sigma\cos(2\pi K u)\right).
\tag{1}
$$
$\rho_\sigma$ 非负且积分一。对所有类及剩余不活动类同时做[最大欠额舍入](3-12-offcenter-table.md#main)，每类的循环区间偏差 $O(b)$。在每个细类内按列出现次序连续编号，按[下一节的抽样](3-12-recursive-lobes-sampling.md#main)取相位 $\phi_v$，单点密度为 $\rho_\sigma$。不同块及细类用 $V$ 的独立二进位。

每个活动列只用角 $qU+\phi_v$，$q=fC/G$。给定 $V$ 后 $U$ 均匀，$\phi_v$ 不依赖物理位置，故单行角度均匀，位置导数为零。按[分条保面积变换](3-12-dual-rule.md#model)和[原自伴接合](3-12-merge-return.md#operator)处理，保留可逆性、自伴性及紧预解式。

<a id="read"></a>

## 二　验算频率和系数

**引理 12.706（逐频率实现）。** 先将列分类换成概率，相位读数换成期望。低空间模 $0<j/G<1/2$ 只有 $j=C$ 能产生非零读数。去掉余弦因子 $1/2$ 后，两侧在 $y=kC/G=1+n/G$ 的读数均为
$$
 \frac p4\widehat D(kC-KC),\qquad
 \widehat D(v)=\int_0^1 D(x)e(-vx)\,dx .
\tag{2}
$$

**证明。** 按 $\sigma$ 求和后，空间常数不进入该范围。余弦的正空间指数消去半格，给 $p/4$ 乘两个密度的 Fourier 系数之差。此差为 $\widehat D_C(k-K)+\widehat D_C(k+K)$，因 $k+K$ 超过 $D_C$ 的次数，后一项为零，前一项等于 $\widehat D((k-K)C)$。实偶性使负角侧相同。支撑内 $|y-1|\le D_0/G$，投影为 $(y,\pm fy)$。驻相地址是 $2^r a\sqrt{5ty/4}$，其中 $a=G/C$。对 $1\le t\le2$，根号严格在 $(1,2)$，在指定的两块中恰读一次。所有指标均在截断内。$\square$

所以整数端产生 $A U_s$ 的频谱，每支产生 $(A/2)e(\varepsilon d_l x)U_{l-1}$ 的频谱。由 (1) 及前缀偏差，按每对物理块只计一次，全部接收端的活动列比例之和为 $4s+o(1)$，整数端为 $4+o(1)$。总量可以超过一，因为先在各块内分别归一化。上一轮[总列质量趋零](3-12-difference-network-floor.md#apply)的限制已经解除。

[§12.426　递归](3-12-recursive-lobes-product.md#main) · [§12.428　抽样](3-12-recursive-lobes-sampling.md#main)
