# 第十二章 §12.128　局部可以完全相消，全谱首项却不变

[§11.28 的整数例子](3-11-fold.md#witness)中，两处孤立的变化可以相抵。在全部地址上，许多交汇都被送到很远的地方，但很少有一对恰好两端都有计数变化。本节把这个区别传递到实际算子。

<a id="actual"></a>

## 一　同一张筛图上的两个极限

采用[§12.125](3-12-fold-rule.md#match)的非局部返回，给定排序孔位后使用精确公平取位。允许任意满足[定理 12.337](3-12-fold-variance.md#comparison)的日程，特别包括两步 Hénon 规则，以及[引理 12.333](3-12-fold-contact.md#fold)的参数和步数范围。取[§12.99](3-12-adjacent-limits.md#actual)的二通道交换和固定势参数，只计第一阶符号奇分量。写
$$
\begin{aligned}
E_H(X)&=\mathcal N_H(\kappa X)-X(\log X+\gamma+\log(2/\nu)-1),\\
s_X&=X^{1/4}\sqrt{\log_2 X},\qquad b_X=\sqrt X\,s_X,\\
k_0&=16(5\sqrt2-6)/225,\qquad a_0=64(17\sqrt2-12)/11025 .
\end{aligned}
\tag{1}
$$
两个常数分别是[独立模型的单点和长窗积分方差首项](3-12-cross-kernel.md#constants)。

**定理 12.338（非局部折叠后的实际谱）。** 给定 $p\le Q_0=\lceil C_1X\rceil$ 的孔位，$C_1$ 为充分大的固定常数。以下结论对给定孔位一致成立，并有前两阶矩收敛。

1. 二通道的单点和长窗积分，在 $h/\sqrt X\to\infty$、$h=o(X^{3/4}/\sqrt{\log X})$ 时满足
$$
\boxed{\qquad
\frac{E_H(X)}{s_X}\Longrightarrow\mathcal N(0,k_0),\qquad
\frac1{b_X}\int_X^{X+h}E_H(t)\,dt\Longrightarrow\mathcal N(0,a_0).
\qquad}
\tag{2}
$$
对固定个数的高度 $T_j/X\to1$，若 $|T_i-T_j|/\sqrt X\to c_{ij}\in[0,\infty]$，则计数向量按 $s_X$ 归一化后的联合极限为中心高斯，协方差是[§12.78 的独立核](3-12-interval-decorrelation.md#separation) $K_0(c_{ij})$，其中 $K_0(\infty)=0$。

2. 三通道采用[§12.111 的接合](3-12-henon-unitary.md#operator)，位置势为零，固定酉矩阵 $V$ 的不同本征相位重数为 $m_j$。取 $3/4<\alpha<\beta<1$，令 $\mathcal B_X$ 为 $X^\alpha\le M\le X^\beta$ 中全部完整二进块的组号。用 $\mathcal N_{H,n}$ 记第 $n$ 组实际计数。则
$$
\frac1{s_X}\sum_{n\in\mathcal B_X}
 \left[\mathcal N_{H,n}(\kappa X)-3\sqrt{(X/(3n))^2-\nu^2}\right]
\Longrightarrow\mathcal N\left(0,\frac{4(\beta-\alpha)}{\sqrt6}
  \left(\sum_jm_j^2\right) k_0\right).
\tag{3}
$$

**证明第一步，参考计数和原函数。** 先固定速度与排序孔位。由[上一节的协方差比较](3-12-fold-variance.md#comparison)和[§12.78 的两高度极限](3-12-interval-decorrelation.md#separation)，参考计数的极限协方差就是 $K_0$。对积分，直接比较中心化原函数 $P(X)$、$P(X+h)$ 的方差和协方差。由[§12.87 式 (2)](3-12-interval-long.md#ends)，两端除以 $b_X$ 后的方差各趋于 $a_0/2$，协方差趋于零。两端相减给出 $a_0$。[§12.127 第四节](3-12-fold-variance.md#normal)给出两种正态极限。这里比较的是实际增长的窗长，无须把固定长度的极限核积分到随 $X$ 增长的区间。

**第二步，二通道的速度与位移。** 对大块 $M\ge Q_0^{1/4}$，截到 $Q_0$ 的速度已知，所有参与计数的排序孔位均已知，首次交汇位，包括任何备用位，都在给定素数以外。故这些块的方向在条件下严格服从上述模型。其余小块的中心化读数逐行有界，原函数行极差为 $O(M)$，合计代价分别为 $O(Q_0^{1/4})=o(s_X)$ 和 $O(Q_0^{1/2})=o(b_X)$。

按[§12.75 式 (9)–(11)](3-12-anticorrelation-limit.md#actual)，真实频率和截层参考频率的比较只需把观测高度向两端平移固定常数。用 $Z$ 记截层大块中心化参考计数。任取固定常数 $C>0$，两个移位高度的放大距离趋零。第一步的协方差极限给出
$$
\|Z(T+C)-Z(T-C)\|_2=o(s_X),\qquad T/X\to1 .
\tag{4}
$$
中点平均在该固定区间的增量为 $O(\log X)$，见[§12.93 的移位比较](3-12-sharing-limits.md#actual)。小块在该段的代价仍是 $O(Q_0^{1/4})$。因此 (4) 足以把参考计数的矩和分布传给真实计数。

对积分，先把整个积分区间左右平移，再取两端短区间的差。按[§12.87 的两端夹逼](3-12-interval-long.md#long)，二范数代价为 $O(h\log X+s_X+\sqrt X)=o(b_X)$，其中短区间只需计数的二阶矩上界。由此得到 (2)。

<a id="triple"></a>

## 二　三通道如何避免对两行联合概率的额外假设

**第三步，等速三通道。** 用 $3n$ 代替组内速度。[§12.117 式 (7)](3-12-cross-spectrum.md#triple)给出的跳点分支是
$$
-\phi_j/(2\pi)\ \pm\sqrt{((X/6)/n)^2-\nu^2/4}\pmod1 .
$$
独立基准下的相位平均、分支分离和重数权重见同节定理 12.314 的证明。为说明尺度，分支权重合计 $2\sum_j m_j^2$，高度换为 $X/6$ 给出 $1/\sqrt6$，顶层块对数长度的比例为 $2(\beta-\alpha)$。由定理 12.337，乘积所得的方差常数在新返回下不变。相差 $o(\sqrt X)$ 的两高度也有相同的极限协方差，因为保留尺度上的分支位移放大后为 $o(1)$。此处保留同一组号集合 $\mathcal B_X$。原先使用连续角均值代替中点均值的代价仍为每块 $O(1)$。

**第四步，整体夹住所有高编号组。** 这里不沿用旧配对的 $4/M^2$ 两秩概率界。由实际速度 $s_j=3n+O(1)$ 在第 $n$ 组一致成立，取 $\Delta=C X^{1-\alpha}$，$C$ 充分大。按[§12.111 式 (7)](3-12-henon-unitary.md#operator)的极小极大比较，在同一套真实角度下，
$$
\sum_{\mathcal B_X}\mathcal N_{n}^{\rm eq}(\kappa(X-\Delta))
\le\sum_{\mathcal B_X}\mathcal N_{H,n}(\kappa X)
\le\sum_{\mathcal B_X}\mathcal N_{n}^{\rm eq}(\kappa(X+\Delta)).
\tag{5}
$$
因为 $\Delta=o(\sqrt X)$，等速两端的中心化差为 $o(s_X)$，这里用的是二范数。连续均值的移动至多 $O(\Delta\log X)=o(s_X)$，末步用 $\alpha>3/4$。于是夹逼给出 (3)。$\square$

**结论的范围。** 两步 Hénon 配对保留了单行角度均匀性，也能改变有限块的读数，二通道的两个方差首项却都回到了独立基准。三通道包括由[模 105 筛轮](3-12-henon-unitary.md#test)驱动的接合，(3) 只给出高编号组。全部组的下界由[§12.129](3-12-fold-average.md#average)另证。若坚持每位只读一次首选交汇，沿用[命题 12.319](3-12-cross-barrier.md#retry)，以上无条件极限与一、二阶矩仍成立。

[§12.126　折叠的重数](3-12-fold-contact.md#fold) · [§12.127　协方差比较](3-12-fold-variance.md#comparison) · [§11.28　有限数据](3-11-fold.md#figure)
