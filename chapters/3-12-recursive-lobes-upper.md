# 第十二章 §12.432　递归以后完整谱还剩三部分

<a id="main"></a>

## 一　中心节省、剩余包络与抽样方差

记 $V_0$ 为保留目标块、把本次新增端点恢复成绕数一相位零时的基准，$C_c=\sqrt c\int_1^2\sqrt t\,dt/(2\pi^2)$。在[完整谱范数](3-12-mixed-network-noise.md#main)中，按短表的正空间指标 $j$ 令 $x=j/G$。将每一新增块、每个细类在 $0<x<1/2$ 的读数减去其相位均值。记这些中心化读数之和的谱范数平方为 $\mathcal R$，保留两侧的余弦因子。

**定理 12.711（完整方差上界与分解）。** 一致于所选参数，
$$
 \begin{aligned}
 V_* &= V_0-C_c+C_c(151/140+o(1))\theta+\mathcal R,\\
 V_0&\asymp1,\qquad 0\le\mathcal R\ll\theta^{-1/2}.
 \end{aligned}
\tag{1}
$$
把 [§12.431](3-12-recursive-lobes-band.md#main) 中第一阶两侧的中心化读数从 $\mathcal R$ 扣去，只改变 $o(\theta)$。

**证明。** 基准有界及全谱截断、去宽度误差与[上一组构造](3-12-difference-network-total.md#main)相同。基准独占第一中心，故 $V_0\ge C_c-O(b^{-\infty})$。新表的短周期未变。由[理想读数](3-12-recursive-lobes-table.md#read)，所有低空间非零理想波都在第一阶两侧。中心 $-1$ 的消失节省 $C_c$，非整数点不与基准重合。各组余波的 $y^{-3/2}$ 可换为一，损失 $O(b^{-\infty})$。乘回两侧各 $1/4$ 及高度积分，由[式 (2)](3-12-recursive-lobes-band.md#main)得到 (1) 中的包络项。

<a id="other"></a>

## 二　对所有空间指标求和

地址要求 $k/x\asymp a^2$，因为
$$
 \frac{w_k}{2^r}=\sqrt{\frac{5tk}{4x}},\qquad
 2^{\lfloor\log_2 a\rfloor}\le w_k/2^r<2^{\lfloor\log_2 a\rfloor+2}.
$$
对 $x\ge1/2$ 有 $k\gg a^2$。每角阶按周期用 Parseval 后，空间加权模方和 $O(1)$，故每类谱范数平方 $O(1/a)$。对 $0<x<1/2$ 则 $k\gg G/C^2$。通过[逐块证明中的前缀估计](3-12-recursive-lobes-budget.md#main)，确定舍入误差按角阶求和再多出因子 $O(C/\sqrt G)$。两界也控制从原绕数一表中扣去的活动列，因整块活动概率为空间常数。$C\le 2^{b/2+1}$，而 $\log_2 G\gg b^{41}$，故所有这些误差合计仍是 $O(b^{-\infty})$。

固定细类及一个方向，不同 $k$ 的 $\omega$ 互异，固定 $k$ 时不同 $j$ 的 $\delta$ 互异。细类之间用条件均值为零和独立性，哪怕投影重合也没有协方差。故[地址估计](3-12-recursive-lobes-energy.md#main)的上界可以直接相加，
$$
 \mathcal R\ll \sum_{i,g}\sqrt{A_i/m_i}
 \left(\beta^s+\sum_{l=1}^s\beta^{l-1}\right)
        +O(b^{-\infty})\ll1/\sqrt\theta .
$$
中心化和确定读数正交，前述微小余项乘上这一范数仍为 $o(\theta)$。最后一句由[第一阶抽样估计](3-12-recursive-lobes-band.md#actual)得到。$\square$

[§12.431　指定频段](3-12-recursive-lobes-band.md#main) · [§12.433　其他空间模的下界](3-12-recursive-lobes-lower.md#main)
