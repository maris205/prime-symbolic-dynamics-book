# 第十二章 §12.560　允许每条支路任意划分共用组

<a id="main"></a>

## 一　一个去掉极低频后的不等式

保留[第一张表的生成方法](3-12-sector-joint-table.md#main)和密度，允许每支每个细类使用任意预定扇区划分，不限制颜色数，也不规定同色扇区的位置。不同颜色的树仍相互独立，跨支路、标签和细类亦独立。分组、匹配等可以依赖共同记录，要求在给定这些选择后树仍有上述条件联合律。高阶尾和舍入、搬动的[误差估计](3-12-sector-joint-budget.md#main)不使用轮排条件。任意分组未必满足逐块原权重，以下下界尤其适用于其中满足逐块界的返回。

**定理 12.839（给定整数精度的最小量级）。** 用[第 12.550 节](3-12-sector-joint-plan.md#main)允许的一般标签集，$P=\lfloor\sqrt S\rfloor,\ \sigma\ge S^{1/4}$。若固定 $C_0$，且
$$
 \mathcal I\le C_0 P^{-1/2}\log P ,
$$
则
$$
 \boxed{\displaystyle
 V_*\gg_{C_0} S^{3/4}(\log S)^3,\qquad
 \mathcal F\gg_{C_0} S^{3/4}(\log S)^3 .}
\tag{1}
$$
轮排达到这个量级。这里同时允许重新选择补偿标签和每一支的分组。

**证明。** 固定颜色划分，写 $p=w_0\in[1/H,1]$。对 $Q\ge1$，定义
$$
 B(Q)=\sum_{j=1}^{H}w_j\min\{(H/j)^2,Q^2\}.
$$
有
$$
 B(Q)\gg (p+1/Q)^{-1}.
\tag{2}
$$
若 $p>1/2$，取 $j=H$。否则取 $t=\lfloor\min(Q,1/(2p))\rfloor$，有 $1\le t\le H/2$。由[弧段公式](3-12-sector-joint-arc.md#main)，$D_t\ge t/2$。对几何和用 $\min(t,H/(2\min(j,H-j)))$，再用 $w_j=w_{H-j}$ 折回前半区，得 $D_t\ll B(Q)$。由于 $t\gg(p+1/Q)^{-1}$，(2) 成立。这个估计防止把弧段费用全部塞到很低的几个指标上来逃避实际地址。

## 二　沿用了哪一批标签

由[整数行分解](3-12-sector-joint-integer.md#main)，在 $ad\le P$ 内未选的基准行能量至多为 $(C_0+1)P^{-1/2}\log P$。所以存在固定 $\epsilon>0$，在 $\epsilon P/2<ad\le\epsilon P$ 的已选标签至少有常数乘 $P\log P$ 对。只取这些标签和 $l\le\lfloor\log_2\sigma\rfloor$，每轮取正支一个细类。给每项记权 $t_\nu=A_i/\sqrt{ad}$，则
$$
 \sum_\nu t_\nu\asymp_{C_0} T_P=\sqrt P\log P\log S.
$$
因为每个标签下的 $A_i$ 总和为一，而 $\log\sigma\asymp\log S$。令 $Q=c_1 P\sigma$，$c_1$ 为充分小的固定正数。对这些项，[第 12.557 节](3-12-sector-joint-variance.md#main)的 $Q_l$ 都不小于 $Q$。

令 $p_\nu$ 为该细类的零余数权重。对 $j=H$ 单独求和，再对全部 $1\le j\le H$ 用 (2)，分别得到
$$
 E_{\rm I}\gg\sum_\nu t_\nu\mathbb E p_\nu,\qquad
 E_{\rm I}+E_{\rm F}\gg
       \sum_\nu t_\nu\mathbb E(p_\nu+1/Q)^{-1}.
$$
两式都按独立树的条件方差求和。对指标与记录共同使用 Cauchy 不等式，
$$
 \boxed{\displaystyle
 (E_{\rm I}+T_P/Q)(E_{\rm I}+E_{\rm F})\gg T_P^2 .}
\tag{3}
$$
由 $T_P/Q\ll P^{-1/2}\log P\cdot(\log S)/\sigma$，第一因子至多为常数乘 $P^{-1/2}\log P$。于是第二因子至少为常数乘 $P^{3/2}\log P(\log S)^2$。$E_{\rm I}$ 趋零，代回实际谱即得 (1)。$\square$

同一证明只取标签 $(1,1)$ 和第一轮时，若该标签被选，(2) 已给出固定正下界。若未选，基准行本身有正能量。因此即使放弃指定的整数精度，在这些独立树方案内也不能达到 $V_*=o(1)$。

[§12.559　达到的量级](3-12-sector-joint-balance.md#main) · [§12.561　旧几何条件](3-12-sector-joint-geometry.md#main)
