# 第十二章 §12.332　聚焦需要多少跨层总能量

<a id="setup"></a>

## 一　原权重不变，改变求和范围

[逐窗定理](3-12-sync-rule.md#main)只要求每个物理块的加权总量有界。若要看同一个目标获得的全部帮助，定义
$$
 \mathcal B(z)=
 \max_{\substack{s\in\mathbb Z\\ |s-z|\le 3\log_2 z}}
 \sum_{\substack{m>s\\|m-z|\le z^{0.51}}}
 \sum_{B'\text{ 属于 }m}
 \sum_{2^{m-s}\le l<2^{m-s+1}} l^{-3/2} E_{B',l}.
\tag{1}
$$
$E_{B',l}$ 沿用[块内定义](3-12-critical-rule.md#model)。固定 $s$ 后，每个后层只取一个随层距翻倍的角阶区间，空间仍取全部非零低频。这里不加入额外的角阶幂，不使用合并以后的方差代替块内能量。若所考察层的块内低频总量加起来也有界，当然有 $\mathcal B(z)=O(1)$。反向推论不在假设中。

<a id="main"></a>

## 二　共同尺度少时，所需的能量更大

**定理 12.611（跨层能量代价）。** 仍假设[逐块原权重界](3-12-sync-rule.md#model)。对每个充分大且 $P(z)\le P_0$ 的窗，有
$$
 \boxed{\displaystyle
 V_*(z)\gg_{P_0}
 \frac1{1+\min\{S(z)^3,\ P(z)^2\mathcal B(z)\}} .}
\tag{2}
$$
因此当 $P(z)$ 和 $\mathcal B(z)$ 同时有界时，即使 $S(z)$ 无界，仍有一致四次根下界。这覆盖 $I(z)\le z^\theta$、任一固定 $\theta\le19/40$ 且 $\mathcal B(z)=O(1)$ 的稀疏子列。

**证明。** 回到[单块估计](3-12-sync-block.md#main)，对每个后层物理块记 $e_h=\langle E_h\rangle$，块标暂略。目标层由 $1000\le A\le z$ 确定，故 $|r-z|\le\log_2 z$ 对充分大 $z$ 成立。对 $h\ge2\log_2 z$ 有
$$
 \sum_{h,B'} e_h\ll_D\mathcal B(z).
\tag{3}
$$
确实，角阶区间 $(2^{h-2},3D\,2^h)$ 只需用 $[2^{h+j},2^{h+j+1})$ 覆盖，其中 $-2\le j\le\lceil\log_2(3D)\rceil$。对每个 $j$ 用 (1) 的 $s=r-j$，此时 $m-s=h+j>0$。正角阶、双侧空间和与原权重的常数换算见[分列恒等式](3-12-critical-labels.md#notation)。无需将 $D$ 放入 $\mathcal B$ 的定义。

对于 $g\ge4\log_2 z$，改取
$$
 L=\max\{A^{2/3}p^{2/3},\
           A^{5/3}p^{2/3}h^{2/3} e_h^{2/3}\}.
$$
第一项保证 $L\ge1$。原来含 $L$ 的两项之和现在至多为常数乘
$$
 A^{-2/3}p^{1/3} h^{-1}
 +A^{-1/6}p^{1/3} h^{-2/3} e_h^{1/3}.
\tag{4}
$$
第一项总和 $O_D(A^{-2/3}P(z))$。第二项用 Hölder 不等式。固定 $g$ 时 $h\ge g/2$ 且 $\sum_h p^{1/3}\ll_D1$。反过来，固定 $h$ 时 $g\le h+1+\log_2 D$，故由[同一几何估计](3-12-sync-divisors.md#cost)也有 $\sum_g p^{1/3}\ll_D1$。因此
$$
 \sum_{g,h,B'}p^{1/3} h^{-2/3} e_h^{1/3}
 \le\left(\sum_{g,h,B'}p^{1/3}/h\right)^{2/3}
     \left(\sum_{g,h,B'}p^{1/3}e_h\right)^{1/3}
 \ll_D P(z)^{2/3}\mathcal B(z)^{1/3}.
$$
这里两个和都只涉及允许的组，并未把每个 $e_h$ 无权复制到所有 $g$。

在[选取目标层](3-12-sync-floor.md#choose)时，令
$$
 U=\min\{S(z)^3,\ P(z)^2\mathcal B(z)\},\qquad
 A_0(1+U)^2\le A<4A_0(1+U)^2 .
$$
由 $U\le S(z)^3$ 知仍有 $A\le z$。第一项较小时用原证明，第二项较小时用 (4)。两种情形均先定 $D$，再用足够大的固定 $A_0$ 吸收含 $A$ 的项。最后 $V_*(z)\gg A^{-1/2}$ 即得 (2)。$\square$

<a id="cost"></a>

## 三　判断一次聚焦有没有可能成功

若 $P(z)\le P_0$ 而某子列上 $V_*(z)\to0$，则沿该子列必须同时有
$$
 S(z)^3\longrightarrow\infty,\qquad
 P(z)^2\mathcal B(z)\longrightarrow\infty .
$$
例如 $I(z)\le(\log z)^a$，$a>2$ 固定，则[尺度估计](3-12-sync-scale.md#main)迫使 $\mathcal B(z)/(\log z/\log\log z)^2\to\infty$。每个块的能量仍可分别有界，但能同时对准同一目标的角阶区间必须累积越来越大的合并前能量。

[§12.331　同窗合计](3-12-sync-floor.md#main) · [§12.333　相位表构造](3-12-sync-table.md#main) · [§12.338　全部角阶](3-12-sync-total.md#main)
