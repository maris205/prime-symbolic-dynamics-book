# 第十二章 §12.505　两个精度要求，哪一个决定分数模代价

<a id="main"></a>

## 一　分数空间模不能跨不同素数相遇

写
$$
 \theta_{\lambda,-}=\min_h\theta_{\lambda,h},\qquad
 B=\sum_\lambda A_\lambda/\sqrt{\theta_{\lambda,-}} .
$$
本节允许不同物理块共用全部输入，保持[块内条件律](3-12-joint-modes-budget.md#main)。

**定理 12.785（分数模的同阶估计）。** 对[四类联合表](3-12-joint-modes-table.md#main)有
$$
 \boxed{\mathcal F\asymp B,\qquad V_*=\mathcal F+O(1).}
\tag{1}
$$
下界只使用每组第一个正支中一个细类的一个角侧。

**证明。** 当 $C\nmid j$，$z=j/C$ 的既约分母为素数 $C$。不同标签的接收素数互异。整数端和目标的 $z$ 都是整数，绕数一的角频率又达不到这个范围。固定该投影，角阶和空间模唯一，给定位置只会读取该层对中的一个块。故不能在其他块找到同频伙伴。每个块内可按条件方差相加。对[式 (1)](3-12-joint-modes-budget.md#main)按深度求几何和，得 $\mathcal F\ll B$。

剩下的整数 $z$ 读数中，中心化部分由[上一节](3-12-joint-modes-bands.md#main)控制。合并后的理想补偿只在所选邻带内。目标其他读数和普通背景的能量均 $O(1)$，可用[常数表求和](3-12-mixed-network-noise.md#background)及 $\sum_{k,j\ge1}(kj)^{-3/2}<\infty$。活动掩码在普通背景上造成的改动谱范数是 $O(b^{-\infty})$。由[去宽度展开](3-12-sync-test.md#setup)可得 (1) 的第二式。

## 二　混合密度中只需一半质量能分散

固定一组的 $C=C_1^+$，$a=G/C$，$K=(G+d_1)/C$。取 $\sigma_1=\sigma_3=1$ 的细类，令 $m_-=\min_h m_h$，
$$
 X=\sqrt{\theta_{\lambda,-}}/64,\qquad
 aX\le k\le1.01aX,\qquad CX\le j\le1.01CX .
\tag{2}
$$
此时 $0<j<C/2$，全高度窗均有实际地址。令 $L$ 为不超过 $\epsilon aX/m_-$ 的最大二次幂，$\epsilon>0$ 为充分小的常数。对密度 $\rho$ 的分布函数 $F$，令 $g(v)=e(kF^{-1}(v))$，$E_Lg$ 为按 $L$ 个分位段取条件均值。则
$$
 \|E_Lg\|_2^2\le\|E_Lg\|_1
 \le\frac12+O\left(\frac{L m_-+G^{o(1)}}{k}\right)\le\frac34 .
\tag{3}
$$
为证此式，取达到 $m_-$ 的分量 $h$。其包络为 $J_{m_-}(h(P/C)u)$，上确界 $O(m_-)$，导数绝对积分 $G^{o(1)}$。在整份混合密度所定的每个分位区间上，对频率 $k,k\pm hK$ 分部积分，三者绝对值都 $\gg k$。端点共付 $O(Lm_-/k)$，导数只积分一次。另一分量无需任何振荡估计，直接付总质量 $1/2$。这一步使常数与两个包络次数之比无关。

## 三　把剩余的条件方差读到空间指标上

由[随机树置换的 Haar 正交性](3-12-recursive-lobes-sampling.md#haar)，类内长度 $L$ 的每个对齐编号段的单位 Haar 系数均方至少为 $1-\|E_Lg\|_2^2\ge1/4$。这是因为给定高位后，每个分位段恰有一个点，其余位条件独立。不同 Haar 系数的二阶矩交叉项为零。

所选细类的列数为 $AG+O(b)$，因为 $p=4A$，两个余弦及其乘积都没有常数项。各列概率至多 $4A$，循环计数偏差 $O(b)$。有
$$
 L/(AG)\asymp\epsilon X/(C\theta_{\lambda,-})=o(1),\qquad
 jL/(AG)\asymp\epsilon X^2/\theta_{\lambda,-}=\epsilon/64^2
$$
其中第二个比较式按常数倍理解。取完整的对齐段，至少固定比例的段跨越不超过 $4L/A$ 列。在这样的段内，前半和后半对应的列相距至少 $L/(16A)$，由列数上界和 $b=o(L)$ 得到。于是相位 $-jx_v$ 在段内走过一段短弧，每一对列在弧中点切线上的投影差同号，绝对值 $\gg jL/(AG)$。故空间权在该 Haar 向量上的系数模方 $\gg_\epsilon L$。这是[单模证明的跨度估计](3-12-recursive-lobes-lower.md#phase)在四类掩码上的版本。

对 $\gg AG/L$ 个段合计，除以 $G^2$，每个 $(k,j)$ 的归一化读数方差 $\gg A/G$。矩形中有 $\asymp GX^2$ 项，每项权重 $\asymp X^{-3}$，得到 $\gg A/X$。按所有组相加即得 $\mathcal F\gg B$。$\square$

这一证明依赖块内的联合律。完全重排同一块的四类角度时，(3) 本身不足以推出 Haar 系数的正交性。

[§12.504　邻带](3-12-joint-modes-bands.md#main) · [§12.506　共同代价](3-12-joint-modes-balance.md#main)
