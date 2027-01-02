# 第十二章 §12.528　逐块控制全部角阶，并分开整数行和分数行

<a id="main"></a>

## 一　物理块上的原权重

在[四类表](3-12-odd-scale-table.md#main)中令 $l'=s$ 表示整数端，$l'=l-1$ 表示第 $l$ 轮的一支。写 $\beta=23/24$。一个细类的中心化误差指实际角指数减去其相位均值，保留已舍入的列号。谱范数的平方按完整展开计算。

**命题 12.807（预算与两类误差）。** 两种开关状态都满足[逐块原权重](3-12-sync-rule.md#model)。在实际地址上，确定舍入和高空间尾部合计的谱范数为 $O(b^{-\infty})$。在低空间范围 $0<j/G<1/2$，单类中心化能量满足
$$
 \begin{aligned}
 \text{全部行}&\ll H_i^{-1}\beta^{l'}+O(b^{-\infty}),\\
 \text{奇分母端的整数行}&\ll A_i N^3/C .
 \end{aligned}
\tag{1}
$$
在第一式中，若按所有类求和，误差仍为 $O(b^{-\infty})$。

**证明。** 整数端每块有 $O(b)$ 个细类，奇分母端在同一轮每块只有有界个细类。按[前缀偏差估计](3-12-recursive-lobes-budget.md#main)，每阶全部掩码的确定舍入误差空间范数平方 $\ll b^4\sqrt{b A_i}$。这包括普通类。各类的共同位置相位可作为模一系数。理想部分对一个标签由 $k'j/G\asymp ad\ge1$ 和 Parseval 得上界
$$
 O(A_i^2 M_i'(3/2)^s)\ll A_i b^{20}.
$$
即使把同一块的范数先相加再平方，乘上 $O(b^2)$ 仍为 $o(1)$。

对一个细类，以 $Q=\lceil(2D_0)^8\rceil$ 等分角圆，质量为 $u_j$。由 $\rho_\sigma\le2B_C$、包络导数 $O(D_0^2)$ 和[平方根积分](3-12-odd-scale-crt.md#main)，
$$
 \sum_j\sqrt{u_j/Q}
 \ll (M_i')^{-1/2}\beta^{l'}+D_0/\sqrt Q
 \ll (M_i')^{-1/2}\beta^{l'} .
$$
这里不对载频求导。由[整块抽样估计](3-12-recursive-lobes-energy.md#main)，该类中心化原权重
$$
 \ll \sqrt{A_i}\log(2Q)+A_i+
 \sqrt{A_i/M_i'}\,\beta^{l'}\log(2G)
 \ll b^2\sqrt{A_i}+\beta^{l'} .
$$
同块独立，按方差相加。整数端 $b\beta^s=o(1)$，奇分母端按深度求几何和，故有逐块界。

## 二　把地址尺度改成该块的真实位置

记 $x=j/G$，$k'$ 为物理角阶，$\gamma=(G/C)\sqrt{a/d}$。实际地址要求 $k'/x\asymp\gamma^2$，比较常数与 $a,d$ 无关。因此低空间模必须 $k'\gg G/(NC^2)$。舍入项乘角阶尾和 $O(\sqrt N C/\sqrt G)$ 后可忽略。对 $x\ge1/2$ 则 $k'\gg\gamma^2$，按空间周期使用 Parseval 后，尾部能量 $O(1/\gamma)$。原普通整块被替换的部分也按此估计，见[高空间尾项](3-12-recursive-lobes-upper.md#other)。

低空间模对单类直接用[地址估计](3-12-recursive-lobes-energy.md#main)式 (3)，把该式的尺度换为 $\gamma$。其中按 $k'/\gamma$ 分组的非空范围为 $\gamma/G\ll k'/\gamma\ll\gamma$，仍只有 $O(\log G)$ 档。误差 $Q\log^2(2G)/\gamma$ 小于 $b$ 的任意负幂。主项 $\sqrt{A_i/M_i'}\beta^{l'}\ll\beta^{l'}/H_i$。额外平移对每个单类只乘模一数。得到 (1) 第一式。

奇分母端 $z=j/C$ 为整数时，令 $j=Cv$。每项中心化读数均方由[任意权重界](3-12-recursive-lobes-sampling.md#main)至多 $O(A_i/G)$，实际 $k'\asymp (a/d)Gv/C$。用 $\delta\asymp (a/d)v^2$ 得总和
$$
 \ll\frac{A_i}{G}\sum_{v\ge1}
 (1+NGv/C)N^{3/2}v^{-3}\ll A_i N^3/C .
$$
所有标签只有 $b$ 的多项式个，且 $C>2^{b/4}$。这些误差即使跨块按范数相加也可忽略。$\square$

[§12.527　实际返回](3-12-odd-scale-table.md#main) · [§12.529　全部整数行](3-12-odd-scale-integer.md#main)
