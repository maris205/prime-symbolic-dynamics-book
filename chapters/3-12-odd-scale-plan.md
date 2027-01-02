# 第十二章 §12.525　在许多层距上重复使用同一批奇分母

<a id="main"></a>

## 一　让两个尺度都增长

记 $p_j$ 为第 $j$ 个素数，取
$$
 I=b^{40},\quad J=b^{42},\quad
 G_i=\prod_{v=1}^i p_{r-v+1},\quad H_i=\log_2 G_i,\qquad
 \mathcal G=[b/4,b/2]\cap8\mathbb Z .
$$
沿用[记忆日程](3-12-recursive-lobes-grid.md#main)，物理层 $m$ 取最近 $L_m=\min(m,\lceil64(\log_2(2m))^{45}\rceil)$ 个素数之积 $M_m$。在 $|m-r|\le b$ 的所有物理块上取整块绕数 $f=2^rG_J$、相位零。允许预先指定早层绕数，未要求其素因子都已进入该层。其他位置除下述接收块外，仍取绕数一、相位零。

将 $(i,g)$ 称为一组，其中 $I\le i\le J,\ g\in\mathcal G$。取
$$
 S=\sum_{i,g}H_i^{-1},\qquad N=\lfloor S^{4/9}\rfloor,\qquad
 \mathcal R=\{(a,d):1\le a,d\le N\}.
\tag{1}
$$
$a$ 为要补偿的角阶，$d$ 为空间指标。将 $i$ 按模 $N^2$ 的余数循环分配到 $\mathcal R$，同一 $i$ 的全部 $g$ 用同一对 $(a,d)$。对每一对分别置
$$
 S_{ad}=\sum_{(i,g)\mapsto(a,d)}H_i^{-1},\qquad
 A_i=\frac1{S_{ad} H_i},\qquad M_i'=\left\lfloor H_i/S_{ad}\right\rfloor .
\tag{2}
$$
$M_i'$ 只表示包络参数。每个 $g$ 取 $s=\lceil48\log b\rceil$ 对不同奇素数 $C_{g,l}^\pm\in(2^g,5\cdot2^{g-2})$，各 $g$ 间也互异。素数定理保证可取。对所有 $i$ **重复使用同一组** $C_{g,l}^\pm$。它们小于本窗物理周期的所有素因子。

**引理 12.804（尺度分配）。** 一致于各对 $(a,d)$，
$$
 \begin{aligned}
 S&\sim(\log b)/16,\qquad S_{ad}\sim S/N^2\asymp S^{1/9},\\
 \sum_{(i,g)\mapsto(a,d)} A_i&=1,\qquad
 \sum_{(i,g)\mapsto(a,d)}A_i^2 M_i'\sim S_{ad}^{-2}.
 \end{aligned}
\tag{3}
$$
**证明。** $H_i\sim ib$ 一致成立，$|\mathcal G|\sim b/32$，且 $\sum_{i=I}^J1/i\sim2\log b$。对任意同余类，单调性使相应调和和与平均值相差 $O(1/I)$。最后用 $A_i M_i'=S_{ad}^{-2}+O(A_i)$ 和 $\max A_i\ll b^{-41}$。$\square$

## 二　把每条支路放到实际物理层

每组用短周期 $G_i$。整数端用 $C=1$，奇分母端用上述 $C=C_{g,l}^\pm$。令
$$
 A'=G_i/C,\quad q=fC/G_i,\quad
 w_0=\sqrt{5a/(4d)},\quad m_*=r+\lfloor\log_2(A'w_0)\rfloor .
$$
每端在 $m_*-1,m_*,m_*+1$ 各取一个物理块。同一 $i$ 的所有整数标签共用这三个块。同一 $i,g$ 的不同奇素数若落到同层，也共用该层指定块。

因 $H_{i+1}-H_i=b+O(\log b)$，$\log_2 w_0=O(\log N)$，不同 $i$ 的层区间互不交叠。固定 $i$ 后相邻 $g$ 至少相差八，故不同 $g$ 的奇分母块也不相交。所有接收层距在 $(1+o(1))H_i$，从 $b^{41}$ 到 $b^{43}$ 量级，且 $G_J\mid M_m$。改变 $g$ 时，同一前缀下的物理层距还移动了 $\asymp b$ 的范围。不同 $r$ 的指定区间互不相交，其他批次不在当前层截断中。

对 $y=a+o(1),\ z=d$，令 $w=\sqrt{5ty/(4d)}$。实际地址 $2^rA'w$ 与 $2^rA'w_0$ 的比值在 $[1-o(1),\sqrt2+o(1)]$。三个连续层保证对每个 $t\in[1,2]$ 恰读一块，包括首层取整恰在边界的情形。

[§12.524　主结论](3-12-odd-scale-rule.md#main) · [§12.526　递归频率](3-12-odd-scale-crt.md#main)
