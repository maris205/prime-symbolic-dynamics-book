# 第十二章 §12.468　用逐块原权重限制角带中的质量

<a id="main"></a>

## 一　先在真实物理块上估计

固定[一个新层](3-12-root-strata-lift.md#main)及当时读到的物理块，写 $M'$ 为物理周期，$\sigma$ 为该绕数全部活动列的物理测度，质量 $B\le1$。每个空间格至多一个原子，质量为 $1/M'$。各式中的 $\mathbb E$ 按[共同位置](3-12-root-strata-lift.md#main)和模型输入取平均。下文 $G$ 始终为该组原前缀。写
$$
 \mathcal B=\sum_{k\ne0,\ 0<|j|\le M'/2}
       (|kj|/M')^{-3/2}|\widehat\sigma(k,j)|^2 .
\tag{1}
$$
有 $\mathbb E\mathcal B\ll1$。因为[余弦展开](3-12-cross-chain-mass.md#main)在 $U$ 上把各绕数和正负角侧正交分开，$j<0$ 由同时变号补出，半格相位不改模。再用[原权重](3-12-sync-rule.md#model)及共同位置的分段换元，两块相加只改变常数。此处没有假设 $\mathcal B$ 逐样本有界。

把角圆均分成 $W$ 带，令 $p_t$ 为第 $t$ 带的质量，定义
$$
 D_t(W)=W\sum_s\frac{p_s}{(1+\operatorname{dist}_W(s,t))^8}.
\tag{2}
$$
距离为循环格距，以下常省略 $W$。取平滑非负三角核 $L_N$，积分一，Fourier 系数实偶、非负且支撑于 $|k|\le N$，满足
$$
 L_N(y)\ll_m N(1+N\|y\|)^{-m},\qquad
 L_N(y)\gg N\quad(\|y\|\le 1/(2N)).
$$
可把频率系数为 $\psi(k/N)$ 的和取模方再归一化，$\psi$ 为非负偶光滑函数，支撑在 $(-1/8,1/8)$，在零附近为正。反复差分给出衰减，小区间内各项实部同号给出下界。令 $K_J=L_J*L_J$，也有同类界。

## 二　扣去两条坐标轴

**引理 12.746（矩形检验）。** 取 $G^{.02}\le W\le G^{.80}$，$S^{-2}\le z\le G^{.01}$，$J=\lceil K z M'/W\rceil$，$K$ 为充分大的固定常数。取 $\sigma$ 的任意一批完整原子构成 $\beta$，要求所在带均有 $D_t\le z$。记
$$
 r_J=L_J*\sigma_x-B,\qquad
 E_{J,W}=\sum_{0<|j|\le J,\ 0<|k|\le W}|\widehat\sigma(k,j)|^2 ,
$$
下标 $x$ 表示空间边缘。则
$$
 z\|\beta\|\ll E_{J,W}+
       \left(\int r_J(x)(L_J*\beta_x)(x)\,dx\right)_+ .
\tag{3}
$$
若 $z\ge1$ 可以删掉右端积分。

**证明。** 用核 $K_J\otimes L_W$ 记 Fourier 加权内积为 $[\ ,\ ]$。物理核非负，频率权重也非负且不超过一。故
$$
 H=[\beta,\sigma]\ge[\beta,\beta]\ge c JW\|\beta\|/M'
                       \ge cKz\|\beta\|.
\tag{4}
$$
第二步用原子对角。$j=0$ 轴含原点，按 (2) 及 $L_W$ 衰减至多 $O(z\|\beta\|)$。余下 $k=0,j\ne0$ 轴恰为 (3) 中的积分。因 $J<M'/2$，对整张空间网格卷积 $L_J$ 得一，故 $0\le L_J*\sigma_x\le1$。积分至多 $\|\beta\|$，在 $z\ge1$ 时亦可吸收。两轴以外由 Cauchy 至多 $\sqrt{H E_{J,W}}$。取大 $K$，用 $\sqrt{H E}\le H/4+E$ 即证。$\square$

<a id="sum"></a>

## 三　同一份原权重只付一次

对固定 $z$，在上述范围内取任一串互异的二次幂 $W$。有
$$
 \sum_W E_{J,W}\ll z^{3/2}\mathcal B .
\tag{5}
$$
确实，若一个非零指标被覆盖，须有 $|k|\le W\le 2KzM'/|j|$。令 $v=2KzM'/|kj|\ge1$，覆盖次数至多 $1+\log_2 v\ll v^{3/2}$。逐指标加总即得 (5)。当可选尺度有 $\asymp\log G$ 个时，平均每个矩形只分到 $O(z^{3/2}/\log G)$ 的期望能量。

[§12.467　独立包簇](3-12-root-strata-cluster.md#main) · [§12.469　角带覆盖](3-12-root-strata-cover.md#main)
