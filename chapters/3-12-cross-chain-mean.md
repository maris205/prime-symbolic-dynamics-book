# 第十二章 §12.306　两条链交叉后降低了多少完整方差

<a id="main"></a>

## 一　先对两套日程分别取平均

令 $z=\log_2 N$，以 $I$ 标记[三种日程](3-12-cross-chain-schedule.md#map)。记
$$
 \overline V_I=\lim_{Y\to\infty}\frac1Y
 \int_0^Y\frac{\mathscr V^{I}_{2^{2z}}}{2^z}\,dz,\qquad
 a=1-2^{-1/2},\qquad w=2^{-3/2}.
\tag{1}
$$
令层距集合 $\mathcal H_{\rm ind}=\varnothing,\ \mathcal H_{\rm par}=2\mathbb N_{>0},\ \mathcal H_{\rm all}=\mathbb N_{>0}$。

**定理 12.585（跨链收益）。** 上述极限存在，且
$$
 \boxed{\displaystyle
 \overline V_I=3C_*Z^2\left(\frac{1+p}{2}
             -a\sum_{h\in\mathcal H_I}w^h\right),}
\tag{2}
$$
其中 $C_*=\sqrt c\int_1^2\sqrt t\,dt/\pi^2$，$Z=\sum_{n\ge1}n^{-3/2}$。在 $\alpha=1/7$ 时，
$$
 1-\overline V_{\rm all}/\overline V_{\rm par}
 \approx21.85570\%,\qquad
 1-\overline V_{\rm all}/\overline V_{\rm ind}
 \approx27.46091\%.
\tag{3}
$$

**证明。** 由[一致尾界](3-12-cross-chain-sum.md#moving)，只须先算固定 $h,k,l,t$ 的平均。每层给出的 $z$ 区间长度为一。即便区间重叠也可逐层积分。由于 $y_r=r+O((\log(2r))^2)$，与直接计数 $1\le r\le Y$ 相比，端点只涉及 $O_{h,k,l,c}(1+\log^2(2+Y))$ 项，对 $1\le t\le2$ 一致。各层固定指标的权重趋于前节给出的极限，取算术平均不改变这个极限。

当 $h=0$ 时，每层有[物理块数](3-12-shared-memory.md#single) $1+\lfloor rp\rfloor-\lfloor(r-1)p\rfloor$，平均为 $1+p$。每个对角项有因子 $1/2$。当 $h>0$ 且 $h\in\mathcal H_I$ 时，每段只有末尾至多 $h$ 个左端无法在本段找到伙伴。因段长趋于无穷，丢失的层占比趋零。每个保留的左端贡献一对首块，重复块不计入交叉项。

按[空间和](3-12-cross-chain-sum.md#main)计入 $3Z$ 或 $-3aZ$，角阶求和给 $Z$，层距因子为 $w^h$，高度积分给 $C_*$。这就得到 (2)。偶数层距的和为 $w^2/(1-w^2)$，全部正层距的和为 $w/(1-w)$。代入 $p=1/6$ 得 (3)。$\square$

<a id="interpretation"></a>

## 二　交叉耦合实际改变了什么

两条链分别运行时，距离二、四、六等层的相遇已经存在。交叉以后新增奇数层距，故真正来自跨链的平均降幅由 $aw/(1-w^2)$ 决定，分母应使用双链的均值。表中数值取 $\alpha=1/7$。

| 日程 | $\overline V_I/(C_*Z)$ |
|---|---:|
| 各层独立 | 4.571657 |
| 奇偶两链各自共享 | 4.243737 |
| 两链接通 | 3.316238 |

这些比例是长对数区间上两个平均值之比，不承诺每个窗都有同一降幅。也不能据此比较另一种标签与本节标签的绝对优劣。由[上界](3-12-cross-chain-sum.md#main)、[逐角阶预算](3-12-cross-chain-schedule.md#main)及下文的一般下界，三种日程都满足 $\mathscr V_R\asymp\sqrt R$。

[§12.305　完整求和](3-12-cross-chain-sum.md#main) · [§12.307　绕数分布](3-12-cross-chain-mass.md#main) · [§11.49　复算](3-11-cross-chain.md#run)
