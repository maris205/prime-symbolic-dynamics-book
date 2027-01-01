# 第十二章 §12.389　多段复制的原权重预算

<a id="main"></a>

## 一　按实际进入短窗的列数求平均

**引理 12.670（去掉抽样中的对数损失）。** [上一节的表](3-12-shared-grid-table.md#main)逐块满足原权重上界。对于每条边的中心化抽样部分，角阶 $l$ 的[空间范数平方](3-12-sync-budget.md#main)满足
$$
 \mathbb E_V\mathcal H(Z_l)\ll
 \min\{A_j\sqrt H,\ \sqrt{A_j v_l}\},\qquad
 v_l=l w_j+\min(l,d),\qquad d=H/G .
\tag{1}
$$
常数允许依赖固定的 $D$。这里 $Z_l$ 只表示本节的中心化列序列。

**证明。** 对 $e(lJ_e(Y)/\kappa)$，每一段内的总变差加起来至多 $2\pi C l F/G$。段间跳跃至多 $d-1$ 次，按跳幅二或按总单调位移估计，合计 $\ll\min(d,Cl)$。故总变差 $\ll v_l$。由[连续编号分层抽样](3-12-sync-table.md#strata)的证明，任一类内连续 $x$ 个编号的中心化和的均方至多为常数乘
$$
 \psi_v(x)=\min\{x,\ v(1+\log_+(x/v))^2\},\qquad
 v=v_l,\quad \psi_v(0)=0 .
$$
这个函数凹且递增。事实上 $0\le x\le v$ 时等于 $x$，自 $v$ 起第二支的二阶导数为 $-2v\log(x/v)/x^2$，在右侧取两凹函数的较小者，靠近 $v$ 仍是直线。

长度 $Y$ 的循环短窗在每类内至多截出两段。将缺段补为零，所有段的长度之和对起点平均为 $Y(A_j+O_D(1/H))\ll A_jY$。用有限项平方和不等式，再对起点和段号用 Jensen 不等式，得到
$$
 \mathbb E_V\overline{|S_Y Z_l|^2}\ll_D\psi_{v_l}(C_D A_jY).
$$
把它代入[二进短和不等式](3-12-sync-budget.md#window)，以 $Y=v_l/(C_D A_j)$ 为界。左侧求和 $\sum A_j\sqrt Y\ll\sqrt{A_jv_l}$，右侧是可和的 $\sum_{k\ge0}(1+k)^2 2^{-k/2}$ 乘同一量。只用直线上界还给出 $O(A_j\sqrt H)$。这证明 (1)。相比[较粗的估计](3-12-offcenter-energy.md#fluct)，改进来自按实际段长平均。

<a id="all"></a>

## 二　求和到无穷角阶

$l\le H$ 用 (1) 的第二项，$l>H$ 用第一项，角阶带权合计
$$
 \ll \sqrt{A_j w_j}\log(2H)
     +\sqrt{A_j}\log(2d)+A_j .
$$
第一项为 $O(1)$，因为 $\log H\asymp jb$。$d$ 只含至多四个素因子，故第二项 $\ll b/\sqrt{jT}=o(1)$。

每边均值的整数相位平均 $\beta_l$ 以 $H$ 为周期。乘 $C$ 在模 $H$ 上可逆，$dF$ 个点互异，故
$$
 \sum_{l=1}^{H}|\beta_l|^2=H/(dF)\sim 1/w_j .
$$
每条边的相位类单独求和。[均值和舍入估计](3-12-offcenter-energy.md#mean)只用到类前缀偏差和相位类的总概率为常数，合计代价 $\ll_D\sqrt{A_j}+A_j^2/w_j$，含不活动列。两边可能相关，用二项平方和上界即可。最后
$$
 A_j^2/w_j\ll_D m^3 b^2/(jT^3)=o(1).
$$
短表在物理周期上重复不改变空间频率的归一化。负角阶同界。目标及普通块没有非零低空间模，故逐块上界成立。$\square$

[§12.388　返回表](3-12-shared-grid-table.md#main) · [§12.390　完整谱求和](3-12-shared-grid-total.md#main)
