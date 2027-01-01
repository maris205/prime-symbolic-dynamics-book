# 第十二章 §12.338　整窗的原权重总能量有界时

<a id="main"></a>

## 一　去掉共同尺度的额外限制

[定理 12.611](3-12-sync-energy.md#main)把每个后层的一段角阶加起来。现在考虑更直接的总量，保留所有角阶。令 $H=\exp(\sqrt{\log N})$，定义
$$
 \mathcal A(z)=
 \sum_{m:\,N/H\le2^m\le NH}
 \ \sum_{B\text{ 属于 }m}\ \sum_{l\ge1} l^{-3/2}E_{B,l}.
\tag{1}
$$
这恰是[驻相截断](3-12-long-memory-rule.md#formula)涉及的全部物理块在同频合并前的非零低空间频率能量。不同块之间不能先抵消再算 (1)。

**定理 12.619（整窗总量判据）。** 沿用[原模型和逐块界](3-12-sync-rule.md#model)，仅对记忆保留 $L_m\log(2m)=o(\sqrt m)$、$L_m\to\infty$。在任意高度子列上，若
$$
 \mathcal A(z)=O((\log z)^2),
$$
则该子列的所有充分大窗满足
$$
 \boxed{\displaystyle V_*(z)\gg1,\qquad
        \|Y-\mathcal M\|_2\gg R^{1/4}.}
\tag{2}
$$
不要求 $I(z)$ 或 $P(z)$ 另有上界。特别地，若整窗总量一致有界，稀疏子列也不能突破四次根。若所有高度都满足 (1) 一致有界，逐块有界自动成立，因为可取 $N=2^m$。

<a id="small"></a>

## 二　小能量块的分箱界

**证明。** 以下只需处理 $\alpha<1/3$。记 $b_B=\sum_{l\ge1}l^{-3/2}E_{B,l}$。先对[尺度和](3-12-critical-scale.md#sum)稍加改进。对后层块，令 $T=2^{\lfloor h/2\rfloor}$。有
$$
 \langle F_T\rangle\ll 2^{-h/10}+b_B/h .
\tag{3}
$$
事实上，按该节式 (3)，只合计 $\sqrt T\le T'\le T$ 的二进尺度。常数项总和 $\ll T^{-1/4}$。其余项照旧交换非负求和，总和 $\ll b_B$。由单调性，左边总和至少为常数乘 $h\langle F_T\rangle$。这就得到 (3)。这里把原来与块能量无关的 $1/h$ 换成了指数小量。

<a id="split"></a>

## 三　较近的尺度数因子，较远的尺度用总量

固定倍角上限 $D$，沿用[逐窗检测](3-12-sync-test.md#main)。先令 $A\ge1000$ 取固定量级，具体大小仍在 $D$ 之后选择。分界取
$$
 G_0=(\log_2 z)^3 .
$$

**较近部分。** $d=1$ 和 $g<4\log_2 z$ 的负贡献如[定理 12.610](3-12-sync-floor.md#main)至多为 $C\log(2D)$。对 $4\log_2 z\le g\le G_0$，每个出现的 $d$ 至多含 $O((\log z)^2)$ 个素因子。只对这个范围用[乘积宽度估计](3-12-sync-scale.md#main)，便有
$$
 \sum_{g\le G_0,\ g\in\mathcal G_z}g^{-1}\ll1,\qquad
 \sum_{g\le G_0,\ g\in\mathcal G_z}g^{-2/3}\ll1 .
$$
因此这一段的代价至多为 $C\log(2D)+C_D A^{-1/6}+o_D(1)$。范围之外的因子数从未用来估计这两个和。

**较远部分。** 对 $g>G_0$，层距 $h\ge g/2$。令 $F_h^*=\langle F_T\rangle$，由 (3) 和整窗假设，
$$
 \sum_{h>G_0/2,B}F_h^*\ll 2^{-G_0/20}+\mathcal A(z)/G_0
 \ll 1/\log z,\qquad
 \sum_{h>G_0/2,B}\langle E_h\rangle\le 8\mathcal A(z).
\tag{4}
$$
这里只加截断内的块。固定 $h$ 时，所有可能的 $g$ 对 $p_{g,h}^{1/3}$ 的和为 $O_D(1)$，见[双向几何和](3-12-sync-energy.md#main)。

在[单块估计的证明](3-12-sync-block.md#main)中保留 $F_h^*$，先不代入 $O(1/h)$。取
$$
 L=A^{5/3}p^{2/3}(\log z)^2,\qquad p=p_{g,h}.
$$
只在可能命中的组上取值，故 $p\ge1/A$，$L\ge1$。由 (4)，原来使用峰值的部分 $\sum Cp F_h^*$ 是 $o_D(1)$。空间非零频率的误差和仍由 $2^{-3h/8}$ 控制。疏箱均值和密箱两项分别至多为
$$
 \begin{aligned}
 C_D\sum_{g,h,B}\frac{\sqrt L}A F_h^*
 &\ll_D A^{-1/6}(\log z)\sum_{h,B} F_h^*
 \ll_D A^{-1/6},\\
 C_D\sum_{g,h,B} A^{1/4}\sqrt p L^{-1/4}
       \sqrt{F_h^*\langle E_h\rangle}
 &\ll_D A^{-1/6}(\log z)^{-1/2}
       \sqrt{\sum_{h,B}F_h^*\sum_{h,B}\langle E_h\rangle}
 \ll_D A^{-1/6}.
 \end{aligned}
$$
两行都在对 $g$ 求和时保留了 $p^{1/3}$。这里的常数允许依赖整窗总量上界。

合计后
$$
 \mathcal T\ge c_1(\log D)^2-1-C\log(2D)-C_D A^{-1/6}-o(1).
$$
先定大 $D$，再定大 $A_0$，每个窗取 $A_0\le cR/4^r<4A_0$。按[检测不等式](3-12-sync-test.md#main)及主部偏差界得到 (2)。$\square$

<a id="necessary"></a>

## 四　突破至少需要怎样的代价

取逆否命题并允许再取子列。若在逐块界下 $V_*(z_j)\to0$，则必有
$$
 \frac{\mathcal A(z_j)}{(\log z_j)^2}\longrightarrow\infty .
$$
[同步反相表](3-12-sync-construction.md#leak)在选定窗中只有 $2H_r$ 个块的非零空间模有贡献，因此 $\mathcal A(z)\asymp(\log z)^2$。这个代价足以消去第一对投影，仍达不到突破完整谱的必要条件。对任意长记忆，只假设逐块有界而允许整窗能量增长得更快，仍是开放情形。

[§12.324　问题](3-12-sync-rule.md#model) · [§12.337　第一对投影](3-12-sync-threshold.md#main) · [§11.51　实验](3-11-sync-focus.md#figure) · [§12.339　邻阶匹配](3-12-relay-resonance.md#main)
