# 第十二章 §12.501　同一接收端为何要把偏移也乘三

<a id="main"></a>

## 一　固定绝对偏移与固定相对偏移

保留[第 12.425 节日程](3-12-recursive-lobes-grid.md#main)。取 $I=b^{40}, J=b^{42}$，前缀 $G_i=\prod_{v=1}^i p_{r-v+1}$，$H_i=\log_2G_i$，$f=2^rG_J$。每组 $\lambda=(i,g)$ 的 $g$ 遍历 $[b/4,b/2]$ 中的偶数。写
$$
 S=\sum_\lambda H_i^{-1}\sim\frac{\log b}{4},\qquad
 A_\lambda=(SH_i)^{-1},\quad \sum_\lambda A_\lambda=1 .
$$
本组记 $G=G_i$。对 $s=\lceil48\log b\rceil$ 层各选两个接收素数 $C_l^\pm$，所有组之间也互异，$C_l^\pm\asymp2^g$。具体区间和物理记忆按原日程。整数端用 $C=1$，接收端用其中一个素数 $C$。两者都把短表 $G$ 重复到物理周期，用 $q=fC/G$、$a=f/q=G/C$。在层距 $\lfloor\log_2a\rfloor$ 及下一层各用一块。

**引理 12.781（共同地址）。** 固定一个素数接收端 $C>3$。在短表空间模 $j=hC$ 上取 $y=h(1+v/G)$，$v$ 为整数，$h=1,3$。所需角阶分别为 $(G+v)/C$ 和 $3(G+v)/C$。两条波能进入该接收端的条件相同，均为 $C\mid G+v$。在 $|v|/G<1/64$ 时两者在本端同读一块的同一个位置。相反，若把两条波改为 $y=1+v/G$ 与 $y=3+v/G$，则在同一素数接收端不能同时命中。

**证明。** $y=kC/G$，$z=j/C$。因 $C>3$ 且不整除 $G$，第一种取法的整除条件等价。第二种若同时命中则 $C\mid 2G$，矛盾。第一种的地址为
$$
 2^r a w,\qquad w=\sqrt{5ty/(4z)}=\sqrt{(5t/4)(1+v/G)}\in(1,2).
$$
故恰读一块。$\square$

## 二　为两个倍角分别预留宽度

对 $h=1,3$ 及每一组允许 $S^{-2}\le\theta_{\lambda,h}\le1$，取 $m_h=\lfloor\theta_{\lambda,h}/A_\lambda\rfloor$。记 $P=\prod_{l=1}^s C_l^+ C_l^-$。用[原同余](3-12-recursive-lobes-product.md#main)取 $|d_l|\le P/2$，使 $C_l^\varepsilon\mid G+\varepsilon d_l$，其余层的两个素数均整除 $d_l$。设
$$
 U_{h,l}(x)=J_{m_h}(Px)\prod_{u=1}^l(1-\cos(2\pi d_u x)),
 \quad J_m=F_m^2/\int F_m^2,\quad
 F_m(x)=m^{-1}\left|\sum_{j=0}^{m-1}e(jx)\right|^2 .
$$
第一下标只指定宽度。物理偏移的倍数由自变量 $hx$ 实现。因此递归式为
$$
 U_{h,s}(hx)+\sum_{l=1}^s\sum_{\varepsilon=\pm1}
 \tfrac12 e(\varepsilon h d_l x)U_{h,l-1}(hx)
 =J_{m_h}(hPx).
\tag{1}
$$
每步把本组该阶含中心的理想平方和乘 $2/3$。这是对单组、单阶、尚未加目标时的陈述。[乘积估计](3-12-recursive-lobes-product.md#main)中的积分在整倍数换元下不变。

[§12.500　冻结表](3-12-joint-modes-fixed.md#main) · [§12.502　同一列的四类分配](3-12-joint-modes-table.md#main) · [有限整除](../lean/JointModes.lean)
