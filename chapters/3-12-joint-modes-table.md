# 第十二章 §12.502　四类符号，一次取角，同时读两个空间模

<a id="main"></a>

## 一　把两路信号放在同一列

目标层一整块用绕数 $f$ 和[共同相位](3-12-integer-growth-packet.md#main) $\vartheta_r(w,V_0)$。其余未指明的列用绕数一、相位零。固定[一组](3-12-joint-modes-grid.md#main)，省略 $\lambda$。每个标签取以下参数。

| 标签 | $C$ | 载频 $K$ | 深度 $d$ | 列比例 $p$ |
|---|---|---|---|---|
| 整数端 | $1$ | $G$ | $s$ | $8A$ |
| 第 $l$ 层第 $\varepsilon$ 支 | $C_l^\varepsilon$ | $(G+\varepsilon d_l)/C$ | $l-1$ | $4A$ |

$U_{h,d}$ 的频率均为 $C$ 的倍数，故有唯一的实偶三角多项式 $D_h$ 使 $D_h(Cx)=U_{h,d}(x)$。它非负、积分一，次数为 $G^{o(1)}$，远小于 $K$。以下 $e(x)=\exp(2\pi\mathrm i x)$，$c(x)=\cos(2\pi x)$，$s_1=s_3=1$。两个下标保留，供[其他倍角](3-12-joint-modes-ladder.md#main)选符号。

**构造 12.782（四类联合返回）。** 对每个短表半格点 $x_v=(v+1/2)/G$，用 $\sigma_1,\sigma_3\in\{-1,1\}$ 标记四类。取
$$
 \begin{aligned}
 p_\sigma(v)&=\frac p4\prod_{h=1,3}(1+\sigma_h c(hCx_v)),\\
 \rho_\sigma(u)&=\frac12\sum_{h=1,3}
       D_h(hu)\,[1+s_h\sigma_h c(hKu)] .
 \end{aligned}
\tag{1}
$$
这里的乘积和求和都只取两个指定的 $h$。四类概率合计为 $p$。每类密度非负，载频与包络支撑分离给出积分一。同块所有标签和不活动类一起做[最大欠额舍入](3-12-offcenter-table.md#main)。在每类内用[两次随机化](3-12-recursive-lobes-sampling.md#main)对整个 $\rho_\sigma$ 的分位数抽样。每个活动列只产生一个 $\eta_v$，全部角阶共用它。

层距 $l'$、位置参数 $u_{\rm pos}$ 的列角取
$$
 qU+\eta_v+\vartheta_r(2^{l'}u_{\rm pos}/a,V_0)/a\pmod1.
\tag{2}
$$
$V_0$ 独立于细类抽样。给定其余坐标，均匀 $U$ 保证单行角度均匀。由 $2^{l'}/a\in[1/2,2]$ 得一致导数界。[分条双射](3-12-dual-rule.md#model)和[自伴接合](3-12-merge-return.md#operator)保持不变。日程和抽样规则不读取运行中的谱。

## 二　交叉项为什么消失

记 $a_h=c(hCx_v)$，$B_h=D_h(hu)$，$b_h=s_h B_h c(hKu)$。展开四类和，
$$
 \sum_\sigma p_\sigma(v)\rho_\sigma(u)
   =\frac p2(B_1+B_3+a_1b_1+a_3b_3).
\tag{3}
$$
乘积掩码中的 $\sigma_1\sigma_3$ 与常数及两个单符号均正交。式 (3) 没有 $a_1b_3$、$a_3b_1$，也没有乘积空间模 $2C,4C$。同一列的两阶读数可以高度相关，这个计算只用了边缘均值。

换成概率和条件均值后，正空间范围 $0<j<G/2$ 只剩 $j=hC$。角侧 $\tau=\pm1$ 上去掉余弦前的 $1/2$，在 $k=h(K+v')$ 的振幅为
$$
 \frac{p\,s_h}{8}\,\widehat D_h(v')\,e(\tau y\vartheta_r(w,V_0)).
\tag{4}
$$
其中 $\widehat D_h(u)=\int_0^1D_h(t)e(-ut)\,dt$。空间余弦与载频余弦各付 $1/2$。半格点与空间指数相消，$h$ 不整除 $k$ 时角积分为零。等式 (4) 对应的偏移是 $hCv'$ 加上接收支路的 $\varepsilon h d_l$。因此整数端给出 $s_h A U_{h,s}(hx)$，接收端给出 $s_h A e(\varepsilon h d_l x)U_{h,l-1}(hx)/2$，这里省去了共同的相位因子。

[§12.501　相对偏移](3-12-joint-modes-grid.md#main) · [§12.503　逐块原权重](3-12-joint-modes-budget.md#main) · [§11.64　核验](3-11-joint-modes.md#figure)
