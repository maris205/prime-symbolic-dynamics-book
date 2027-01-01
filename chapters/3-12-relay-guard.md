# 第十二章 §12.349　移去少量角度，保留强目标

<a id="main"></a>

## 一　目标在正比例的表和位置上足够强

用 $\mathbb E_0$ 表示记录、$V$ 和[目标位置](3-12-relay-packet.md#setup)的平均，用 $\mathbb E$ 再加入独立 $U_1$。记目标绕数的列比例为 $\mu$。将这些列按 $2D$ 个相位箱分为质量 $b_i$，令 $F^0_{2D}=\sum_i b_i/\sqrt{1+2Db_i}$。同一个目标块上
$$
 \mathbb E_0\mu\ge c_0>0,\qquad
 \sum_{D=2,4,\ldots}\mathbb E_0 F^0_{2D}\le C_*.
\tag{1}
$$
两式分别来自[最大绕数质量](3-12-critical-scale.md#mass)和[各尺度总和](3-12-critical-scale.md#main)。$F^0_{2D}$ 不大于整份表的分箱量，位置限制只损失固定倍数。允许把 $u$ 区间换为长度有统一正下界的子区间。

**引理 12.630（保留集）。** 存在与 $D$ 无关的 $p_0,c_1>0$，在概率至少 $p_0$ 的集合上，目标对 $\mathcal T$ 的贡献至少为 $c_1(\log D)^2-2$。

**证明。** $0\le\mu\le1$，故 $\mu\ge c_0/2$ 的概率有正下界。按[细分单调性](3-12-critical-labels.md#main)及 (1)，$\mathbb E_0 F^0_{2D}\ll1/\log D$。用 Markov 不等式可在上述集合的至少一半上要求 $F^0_{2D}\le C/\log D$。目标贡献独立于 $U_1$，也独立于 $J$。由[目标正和证明](3-12-sync-moment.md#main)中平均前的两式，它至少为
$$
 \frac{2}{\pi^2}\left(\frac{\mu^3}{(F^0_{2D})^2}-\mu\right)-\mu^2.
\tag{2}
$$
代入即得结论。$\square$

<a id="dense"></a>

## 二　密箱只在很小的角区需要回避

固定层距 $h$ 大于某个绝对常数，$K=2^h,\ T=2^{\lfloor h/2\rfloor}$。每个候选绕数 $q$ 按 $a=f/q$ 在位置 $v=au/K$ 读取自己的相位箱。只保留 $1\le v<2$，故 $K/2<a<2K$。用[平滑分箱](3-12-critical-labels.md#main)，记 $v_{qi}$ 为相应软质量。称 $T v_{qi}>L$ 的箱为密箱，$L\ge1$。一列按它所在的硬箱分类。令坏集为存在某个候选 $q$，使 $-qU_1$ 落在它的某个密箱或相邻箱中。

**引理 12.631（逐层移除代价）。** 每个物理块的坏集概率 $\ll1/(h\sqrt L)$。在坏集以外，该块全部密箱列的负贡献积分 $\ll 2^{-h/2}$。两式与 $D,A$ 无关。

**证明。** 对每个 $q$，$-qU_1$ 仍均匀，该部分概率至多为其密箱数的三倍除以 $T$。逐个 $q$ 把 $u$ 换成 $v$，再扩到 $[1,2]$。这样各 $q$ 的总和可用[同一份表的质量界](3-12-sync-block.md#setup)，得到
$$
 \ll L^{-1/2}\langle F_T\rangle\ll1/(h\sqrt L).
$$
此处尖括号含完整的后层位置平均。坏集外每条密箱列都满足 $\|qU_1+\phi_s\|\ge1/T$。由[零阶代价和核尾](3-12-relay-positive.md#decay)积分得 $O(T/a)$，按列质量相加即可。$\square$

<a id="light"></a>

## 三　剩下的列

记 $W_{q,L}$ 为密箱的平滑权重之和。若一条列属于疏箱，其本箱权重有绝对正下界，所以该列指示函数被 $C Q_q(1-W_{q,L})$ 控制。由[两档分箱](3-12-sync-block.md#setup)及 (2) 的[零阶代价](3-12-relay-positive.md#main)，该块疏箱列的负贡献积分至多为 $C\sqrt L/h$。在可能参与的层距很多时，还要利用整数 $J$ 平均来降低这一项。

[§12.348　非负核](3-12-relay-positive.md#main) · [§12.350　空间平均](3-12-relay-mask.md#main)
