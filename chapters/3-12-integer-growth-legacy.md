# 第十二章 §12.493　原有的非整数接收端会不会填上检验窗

<a id="main"></a>

## 一　排除误用整除关系

固定[变步长日程](3-12-growth-exponent-grid.md#main)的 $0<\beta<1$。允许保留原 $C_l^\pm$ 支路及其[整组平移复制](3-12-shared-denominator-spectrum.md#main)，包括[三叉递归](3-12-growth-exponent-negative.md#main)。这些列沿用既定表、掩码及其抽样律。其他列可在物理位置容许的范围内重做整数端，仍假定逐块原权重有界。

**命题 12.772（旧支路在两种检验中的贡献）。** 在[第三倍角窄窗](3-12-integer-growth-cost.md#main)和[两组奇数空间模](3-12-integer-growth-moving.md#main)上，这批支路合计的谱范数为 $O(b^{-\infty})$。允许其与整数端共用记录。

**证明。** 先看一个原件。其短表周期为 $G=G_i$，绕数为 $fC/G$。若记短表空间指标为 $j_0$，则
$$
 y=k C/G,\qquad z=j_0/C=j/M .
$$
由于 $\gcd(C,M)=1$，$z$ 必为整数。所取 $j$ 为奇数，故 $z$ 为奇整数。在第三倍角窗只有三。在第二、第四角阶的窗中，分别只有三和七、九。所有这些值都大于一。

[旧表的理想均值](3-12-recursive-lobes-table.md#read)在低空间模中仅有 $j_0=C$。这里 $j_0=zC<G/2$，故理想均值为零。实际掩码经分部求和的误差每项 $O(bC/G)$，参见[实际列估计](3-12-recursive-lobes-band.md#actual)。各固定 $z$ 只有 $O(G/C)$ 个候选角阶，权重一致有界。中心化读数每项的期望模方为 $O(A_i/G)$，由[任意权重界](3-12-recursive-lobes-sampling.md#main)得到，其中 $A_i$ 为旧表分配参数。所以一个细类的能量至多
$$
 O(b^2 C/G+A_i/C).
$$
因 $C\gg2^{b/4}$ 且 $G\ge G_I$，按范数求和仍可忽略。

对复制表，用[合并公式](3-12-shared-denominator-spectrum.md#main)回到原件。每个读数至多乘以复制数 $D$，替换合计只付 $O(b^{-\infty})$ 的谱范数。这个估计只用复制支路自身和它所占列的处理，可以把其他列另行叠加。最后用三角不等式，无须与整数端独立。$\square$

## 二　为何不测第一倍角

在 $z=1$ 上，原件的理想均值确实可以进入。即使 $C$ 不整除 $K$，也可能整除 $K+v$，因而能接收中心旁瓣。只检验 $v=0$ 的整除条件不足以判定整段。选第三倍角的原因，就是同时保留奇数指标并避开这个空间模。

对任意重排的 $C$ 表，上述均值和中心化界不再自动成立。后文给出一族只靠整数端就能达到[旁瓣下界量级](3-12-integer-growth-cost.md#main)的构造。

[§12.492　目标两阶](3-12-integer-growth-moving.md#main) · [§12.494　双向校正](3-12-integer-growth-packet.md#main)
