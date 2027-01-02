# 第十二章 §12.541　同一张旧表和十一张长表

<a id="main"></a>

## 一　把十二个位置放进筛层日程

沿用[奇分母日程](3-12-odd-scale-plan.md#main)的 $0<\alpha<1/3$、$r=4^\ell$、$b=\log_2r$、$c=\nu/2$、$R=5\cdot4^r/(4c)$。令
$$
 I=b^{40},\quad J=b^{42},\quad G_i=\prod_{v=1}^i p_{r-v+1},
 \quad H_i=\log_2 G_i,\quad f=2^rG_J .
$$
$|m-r|\le b$ 的物理块仍取整块绕数 $f$、相位零。其余块除指定列外用绕数一、相位零，端部接合照旧。旧前缀只取 $i=I,I+12,\ldots\le J-11$，每个配 $g\in[b/4,b/2]\cap8\mathbb Z$。设
$$
 S=\sum_{i,g}H_i^{-1}\sim\frac{\log b}{192},\qquad
 N=\lfloor S^{4/9}\rfloor,\qquad \sigma=S/N^2 .
\tag{1}
$$
按 $(i-I)/12$ 的序号循环分给 $1\le a,d\le N$。令 $S_{ad}$ 为各标签分得的和，$A_i=1/(S_{ad}H_i)$，$M_i'=\lfloor H_i/S_{ad}\rfloor$。由[调和和计算](3-12-odd-scale-plan.md#main)，$S_{ad}\sim\sigma\asymp S^{1/9}$ 一致成立。

每组仍用[原来的偏移和包络](3-12-odd-scale-crt.md#main)，整数端不复制。对 $s=\lceil48\log b\rceil$ 轮的每个奇分母 $C=C_{g,l}^\pm$，写 $G=G_i$，安排
$$
 h=0,\ldots,11,\quad H=G_{i+h}/G_i,\quad L=HG,\quad
 A'_h=L/C,\quad q_h=fC/L,\quad w_0=\sqrt{5a/(4d)} .
\tag{2}
$$
每份在 $m_h=r+\lfloor\log_2(A'_h w_0)\rfloor$ 及其前后相邻层各取一个物理块。同一前缀、同一 $g$ 的不同 $C$ 可共用块。$h=0$ 是原件。各 $h>0$ 的 $H$ 是新添筛孔之积，$\log H=O(b)$。

## 二　列和角怎样一起搬动

固定 $i,g$，将全部奇分母的[四类表](3-12-odd-scale-table.md#main)在 $G$ 列上联合舍入一次，各细类独立取原来的分层样本。原件在三个指定层上使用同一张表，某层未启用的标签归普通列。一个 $C$ 的四类合计活动列数 $n=6A_iG+O(b)$，循环偏差 $O(b)$。按旧列序号记这 $n$ 个角为
$$
 \eta_v(w)=\eta_v^0+\epsilon_v\frac CG\psi_{ad}(w),
 \qquad \epsilon_v\in\{-1,1\},\quad 0\le v<n .
\tag{3}
$$
$\psi_{ad}$ 为[位置补偿函数](3-12-odd-scale-table.md#main)。同一位置 $w$ 同一支路的所有副本使用完全相同的样本。

给每份指定空间平移 $\tau_h$，$\tau_0=0$。固定 $h>0$，各 $C$ 在长表上的比例取 $p=n/G$，以[最大欠额舍入](3-12-shared-denominator-grid.md#columns)分列。普通类取余量。每个 $C$ 得到恰好 $Hn$ 列，偏差 $O(b)$，三层共用分列，闲置标签仍归普通列。由最接近 $L\tau_h$ 的列起循环扫描，按活动秩每 $H$ 个位置分一包。第 $v$ 包采用[确定编号](3-12-root-order-budget.md#choice) $\ell_{v,j}$，第 $j$ 个位置在物理层 $m$ 取角
$$
 q_h U+\frac{\eta_v(w)+\ell_{v,j}}H\pmod1,\qquad
 w=\frac{2^{m-r}u}{A'_h},\quad 1\le u\le2 .
\tag{4}
$$
相位先用 (3) 的实代表元再除以 $H$。整张短表重复到物理周期。各包的筛除重数按本表实际半格列号计算，因 $H\mid L$，加上整周期并不改变它。

**命题 12.821（可实现性及逐块预算）。** 对任意预定平移，(4) 维持单行角度均匀、可逆保面积、自伴接合与紧预解式，满足[逐块原权重](3-12-sync-rule.md#model)。

**证明。** 前缀每增一阶，层距增加 $b+O(\log b)$，而 $g$ 只跨 $b/4$，$\log_2 w_0=O(\log N)$。同前缀各 $g$ 至少隔八，故不指定相冲突的块。所有层距为 $O(b^{43})$，$G_J$ 整除这些层的[物理记忆周期](3-12-odd-scale-plan.md#main)，也整除 $f$。所有绕数为正整数。固定正阶 $j$ 的位置导数为 $O_j(2^{jb}/A'_h)$，一致有界。给定其余记录后 $U$ 均匀，[分条双射](3-12-dual-rule.md#model)与[原接合](3-12-merge-return.md#operator)照用。

原件按[原预算](3-12-odd-scale-budget.md#main)处理。副本的非倍数角阶每个 $C$ 只付 $O(\sqrt{A_i}\log(2H))$。对倍数角阶 $Hk$，先逐列重复旧表 $H$ 次（包括空列），整体平移到扫描起点。由[伸缩不等式](3-12-shared-denominator-budget.md#stretch)，空间费用放大的 $H^{3/2}$ 被角阶权重抵消。每个旧细类的位置平移只乘一个模一数，可分四类再用原预算。不同 $C$ 在同一块的绕数不同，按角侧正交相加，原预算中按深度的几何和仍有界。

真实活动列和逐列重复表的非零值次序相同，前缀计数差 $O(Hb)$。由[短和估计](3-12-shared-denominator-budget.md#main)式 (1)，差表每阶的空间费用至多 $O((Hb)^{3/2}\sqrt{A_i})$。乘 $(Hk)^{-3/2}$ 求和，搬动代价为 $O(b^{3/2}\sqrt{A_i})$。普通列扣去常数后，偏差至多 $O(b^2)$，活动比例误差的平均绝对值 $O(b A_i)$，同理费用 $O(b^3\sqrt{b A_i})$。每块至多 $O(b)$ 个标签且 $A_i\ll b^{-41}$，全部新增费用为 $o(1)$。$\square$

[§12.540　编号费用](3-12-root-order-budget.md#main) · [§12.542　实际地址](3-12-root-order-address.md#main)
