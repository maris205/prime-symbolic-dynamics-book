# 第十二章 §12.321　共同素因子把例外层距限制在窄区间

<a id="main"></a>

## 一　从因子个数估计层距

**引理 12.600（稀疏层距的加权和）。** 固定 $A_1$。对每个后层 $m$ 的至多两个物理块分别使用[分箱量](3-12-critical-dense.md#setup)，有
$$
 \sum_{Y_0/2\le m\le3Y_0}\sum_{B'\text{ 属于 }m}
 \sum_{h\in\mathcal X_m}\langle F_{2^{h-2}}'\rangle=o_{A_1}(Y_0).
\tag{1}
$$
这里 $\mathcal X_m$ 只含 $2^h>8A_1$ 的[例外层距](3-12-critical-grid.md#light)。

**证明。** 令 $\Lambda$ 为所考察层段中 $L_m$ 的最大值，则 $\Lambda\log Y_0=o(\sqrt{Y_0})$。写
$$
 b_m=\log_2 p_m,\qquad
 \eta_m=\Lambda(b_m-b_{m-\Lambda}).
$$
在考察区间求和，两列对消后只剩首尾的 $\Lambda$ 项。由 $p_n\sim n\log n$，首尾对数差有界，因此
$$
 \sum_m\eta_m\ll\Lambda^2=o(Y_0).
\tag{2}
$$
称 $\eta_m\le1$ 的层为正常层，其余层数为 $o(Y_0)$。没有使用逐个素数间隙的上界。

在正常层，若 $h\in\mathcal X_m$，取见证它的 $k$，令 $d=\gcd(k,M')$，则 $k=a_kd,\ 1\le a_k<A_1$。由于 $k>2^{h-1}>4A_1$，必有 $d>1$。$d$ 为记忆窗中某 $i$ 个不同素数之积，$1\le i\le\Lambda$。故
$$
 i b_m-1\le\log_2 d\le i b_m,\qquad
 h\in[i b_m-2,\ i b_m+1+\log_2 A_1].
\tag{3}
$$
无论能选多少组素因子，每个 $i$ 只给出这个宽度固定的区间。

<a id="weighted"></a>

## 二　前缀密度与单调性

当 $Y_0$ 充分大，(3) 对每个 $H\ge1$ 给出
$$
 \#\{h\in\mathcal X_m:h\le H\}
 \ll \frac{(1+\log A_1)H}{\log Y_0}.
\tag{4}
$$
确实，必须有 $i\le(H+2)/b_m$，每个 $i$ 至多贡献 $O(1+\log A_1)$ 个整数。用 $a_h=\langle F_{2^{h-2}}'\rangle$，从 $h=3$ 起它非负、不增且可和。把 $a_h$ 写成 $\sum_{l\ge h}(a_l-a_{l+1})$，应用 (4)，得
$$
 \sum_{h\in\mathcal X_m}a_h
 \ll\frac{1+\log A_1}{\log Y_0}\sum_{h\ge3}a_h
 \ll \frac{(1+\log A_1)(1+B_*)}{\log Y_0}.
$$
其余层不使用稀疏性，直接由[跨尺度界](3-12-critical-scale.md#main)逐块得 $O(1+B_*)$。配合 (2) 即证 (1)。$\square$

此处用到了两个互补事实。对数因子区间控制的是能发生高重数重复的层距，分箱的单调性控制的是这些层距能分到的能量。只知道每层全部尺度的和有界，还不足以使用 (4)。

[§12.320　重复网格](3-12-critical-grid.md#main) · [§12.322　高度分布](3-12-critical-density.md#main)
