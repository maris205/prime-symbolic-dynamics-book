# 第十二章 §12.515　一份共享筛孔记录怎样改变交叉项

<a id="main"></a>

## 一　控制耦合，保持每个接收端的分布

在[每对接收端](3-12-moving-receivers-grid.md#main)取两个公平符号 $S_A,S_B$。一种具体做法是从预留输入中为 $G$ 的每个素因子取两份独立均匀余数，用中国剩余定理拼成两个 $[0,G)$ 内的整数。比较大小得到 $S_A$，平局取一个独立公平位。另取独立符号 $\epsilon$，使 $\Pr(\epsilon=1)=(1+\rho)/2$，令 $S_B=\epsilon S_A$。于是
$$
 \mathbb E S_A=\mathbb E S_B=0,\qquad \mathbb E S_A S_B=\rho .
$$
这些随机量也可全由面积坐标 $V$ 的互不相交的位串生成，与 $U$ 独立。均匀余数可用独立均匀数乘相应素数再向下取整。这个比较规则是构造的一部分。共享筛孔本身不强迫负相关。

每端两块共用该端符号。条件于符号以后，各细类、各块的抽样使用独立位串。不同对也可独立。以下只写一端，令
$$
 (\ell_A,\ell_B)=(8P,Q),\qquad (j_A,j_B)=(j,8j),\qquad
 x_s=(s+1/2)/D_i,\quad 0\le s<D_i,\quad i=A,B .
$$
定义 $c_1(x)=\cos(2\pi x)$，$F_M(x)=M^{-1}|\sum_{a=0}^{M-1}e(ax)|^2$，$J_M=F_M^2/\int_0^1 F_M^2$。

## 二　每列只取一个角

对每个 $j\in\mathcal J$ 设两类 $\sigma=\pm1$，列分配概率与条件相位密度分别为
$$
 \begin{aligned}
 p_{i,j,\sigma}(s)&=\tfrac p2(1+\sigma c_1(j_i x_s)),\\
 d_{i,\sigma}(\eta)&=J_M(\ell_i\eta)
       (1+\sigma S_i c_1(\ell_i n_0\eta)).
 \end{aligned}
\tag{1}
$$
所有活动概率和为 $Tp<1$。密度非负，因 $n_0>4M$，载频超出包络次数，密度积分为一。把所有类连同概率 $1-Tp$ 的普通类一起做[最大欠额舍入](3-12-offcenter-table.md#main)。对每个活动类按[分位数与树置换](3-12-recursive-lobes-sampling.md#main)取得 $\eta_s$，列角取 $q'_i U+\eta_s$。短表在物理块中周期重复。

给定 $V$ 和记录，正整数绕数保证逐行均匀。所有相位对块内位置的正阶导数为零。[分条保面积双射](3-12-dual-rule.md#model)和[自伴接合](3-12-merge-return.md#operator)照旧适用。任何一个块只看见一个公平符号，改变 $\rho$ 不改变该块的联合律。

**引理 12.795（理想振幅）。** 以概率代替舍入掩码，以条件均值代替抽样角指数。在正空间指标小于短周期一半的范围内，理想活动表仅在
$$
 k_i=\ell_i(n_0+v),\quad |v|\le2M-2,\qquad j_i\quad(j\in\mathcal J)
$$
有非零读数。在任一角侧去掉余弦前的 $1/2$，该读数等于
$$
 Z_i(v,j)=\frac p4 S_i\,\widehat J_M(v),\qquad
 \widehat J_M(v)=\int_0^1J_M(x)e(-vx)\,dx .
\tag{2}
$$

**证明。** 对 (1) 的两个符号求和得
$$
 p J_M(\ell_i\eta)
 [1+S_i c_1(j_i x_s)c_1(\ell_i n_0\eta)].
$$
第一项在低非零空间模消失。第二项的半格空间和在 $j_i$ 给 $1/2$，各标签的正指标互异且不与负指标混叠。角积分要求 $\ell_i\mid k_i$，正角阶只命中一边的载频，给出另一个 $1/2$。包络实偶，两角侧读数相同。由[同频条件](3-12-moving-receivers-match.md#main)，对应的 $(v,j)$ 在两端给出同一个 $(|\omega|,\delta)$。$\square$

这里的理想振幅还没有包含舍入和抽样误差。下一节在取整后的物理块上估计这两项。

[§12.514　日程](3-12-moving-receivers-grid.md#main) · [§12.516　逐块原权重](3-12-moving-receivers-budget.md#main) · [§11.65　半格核验](3-11-moving-receivers.md#figure)
