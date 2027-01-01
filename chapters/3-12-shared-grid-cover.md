# 第十二章 §12.394　分母的素因子与完整谱下界

<a id="main"></a>

## 一　允许任意大的分母及稠密的后层

回到[任意逐块原权重平均有界的模型](3-12-sync-rule.md#model)。不再指定常数表作基准。采用[单平移目标](3-12-relay-harmonic.md#setup)和[共同频率图](3-12-offcenter-graph.md#setup)，令 $D$ 为充分大的固定二次幂，按历史习惯 $\Lambda=\max_{|m-z|\le z^{0.51}}L_m$，$z=\log_2\sqrt R$。只需研究 $0<\alpha<1/3$。

**定理 12.675（分母的素因子判据）。** 沿一列窗取 $Q\ge D$，假设 $\Lambda\le2z^{19/40}$。对几乎每份记录、位置和 $V$，可以选有限素数集合 $\mathcal S$，不依赖合成角。假设在与目标相连的分量中，每个顶点的既约分母 $C_i$ 满足
$$
 C_i\le Q\quad\text{或者}\quad (C_i)_{\mathcal S}>D .
\tag{1}
$$
沿用[平移数](3-12-shared-grid-filter.md#remove)，若有确定的上界 $B(\mathcal S)\le B_z$ 使
$$
 \boxed{\displaystyle
 \sqrt{B_z}\,\epsilon_z\longrightarrow0,\qquad
 \epsilon_z=\frac{\log(2Q)\log(2+\Lambda)}{\log z},}
\tag{2}
$$
则沿该窗列 $V_*\gg1$，完整均方根 $\gg R^{1/4}$。这里 $D$ 可先根据统一预算及固定模型常数选定。使用全部顶点代替目标分量也是充分条件。

<a id="near"></a>

## 二　保留一批非零中心

**证明。** 固定目标位置、记录和 $V$。允许的素数表由可数名单按序选第一个满足要求的，故可测。对每一阶 $1\le n<D$，把[合成检测](3-12-relay-packet.md#setup)的三角权半宽缩成 $\rho=1/(128D)$。只取目标分量内的顶点，记
$$
 T_n(x)=\sum_{|y-n|<\rho}W_\rho(y-n)Z_{n,y}e((y-n)fx),\qquad
 W_\rho(s)=(1-|s|/\rho)_+ .
$$
这里 $Z_{n,y}$ 取正侧、乘二、去宽度，同一频率已合并。原图用半宽 $1/64$，故在窄段内不会有分量外的项漏进保留频率。由[投影换元](3-12-mixed-network-cut.md#setup)，
$$
 \mathbb E_0\sum_{n<D}\|\mathcal L_nT_n\|_2^2
 \ll\mathbb E_0\sum_{n<D}\|T_n\|_2^2\ll_D V_*+z^{-2}.
\tag{3}
$$

写 $a_i=f/q_i=T_i/C_i$，记 $d_i=(T_i,M_i)$。空间整数条件给出 $T_i/d_i\mid n$。对 $d_i=1$ 有 $T_i\le n<D$，而 $y\in(C_i/T_i)\mathbb Z$。因此 $|y-n|<\rho$ 时只能 $y=n$。把这些顶点对 $T_n$ 的贡献记为常数 $b_n$，包含目标。每个 $\mathcal L_n$ 完整保留 $b_n$。

有与 $z$ 无关的 $p_0,c_D>0$，使
$$
 \mathbb P_0\{\max_{1\le n<D}|b_n|\ge c_D\}\ge p_0 .
\tag{4}
$$
确实，按[目标保留集](3-12-relay-guard.md#main)，目标对 $2\Re\sum_{n<D}(1-n/D)\overline{P_n} b_n$ 的贡献在固定正概率上至少为 $c\log^2D-2$。其余能命中中心的 $d_i=1$ 顶点满足 $1/D\le a_i\le D$，仅占 $O(\log(2D))$ 个层距。对它们先用[补零非负核](3-12-relay-positive.md#main)，再对合成角积分，所得正是中心和，每块负贡献至多一。所有能命中的顶点都与目标同属一个分量。取 $D$ 充分大使合计仍大于一，由 $|P_n|\le1$ 得 (4)。这一步在平移筛选前完成，避免给不同阶施加不同权重后再使用正核。

<a id="far"></a>

## 三　剩余远层的集中不能被少数平移抹平

由 (1) 和[平移引理](3-12-shared-grid-filter.md#remove)，$C_i>Q$ 的项在 $\mathcal L_n$ 下全部消失。于是
$$
 \mathcal L_nT_n=b_n+\mathcal L_n F_n ,
$$
其中 $F_n$ 是 $d_i>1,C_i\le Q$ 的原始合成和，尚未平移。由[小分母层距估计](3-12-mixed-network-flow.md#layers)，这些顶点在 $h\gg\log z$，可能层距的倒数和为 $O_D(\epsilon_z)$。这个确定上界不依赖于素数表。

在每个 $F_n$ 上应用[集中估计](3-12-shared-grid-cost.md#main)。其证明照用，只需将角核中心由 $a_i$ 换成 $na_i$，宽度为固定的 $\rho$，空间条件为 $nM_i/a_i\in\mathbb N$。取 $\sqrt L=\gamma/\epsilon_z$，$\gamma>0$ 固定。则存在角集 $E_n$，满足
$$
 \mathbb E_0|E_n|\ll_D\epsilon_z^2/\gamma,\qquad
 \mathbb E_0\int_{E_n^c}|F_n|\ll_D\gamma .
$$
把 $E_n$ 按 $\mathcal L_n$ 用到的所有平移反向移动，取并为 $E'_n$。由复合算子的系数绝对值和上界，
$$
 \mathbb E_0|E'_n|\ll_D B_z\epsilon_z^2/\gamma=o(1),\qquad
 \mathbb E_0\int_{(E'_n)^c}|\mathcal L_n F_n|\ll_D\gamma .
\tag{5}
$$
第二式没有平移数的因子，因为各平移的系数绝对值之和一致有界。

对 (4) 中每份输入选模最大的 $b_n$。在该阶的 $(E'_n)^c$ 上积分 $|\mathcal L_n T_n|$。由 (5)，再对输入平均，所得至少为 $c_D(p_0-o(1))-O_D(\gamma)$，其中对选阶的损失按固定的 $D$ 项求和。先取小 $\gamma$，再取大窗，得到统一正下界。用 Cauchy 不等式和 (3) 完成证明。$\square$

[§12.393　两点平移](3-12-shared-grid-filter.md#main) · [§12.395　稠密例子与必要条件](3-12-shared-grid-dense.md#main)
