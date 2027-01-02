# 第十二章 §12.512　两个接收端跟随不同早层时，分数模能否相消

<a id="main"></a>

## 一　移动以后比较哪两个量

[上一组的最后一个问题](3-12-joint-modes-limits.md#next)从提前三层和六层开始。两个接收端各自跟随一个早层。让它们共享大部分旧筛孔，另有各自的筛孔，并使用同一个新素数作分母。它们可以在同一高度读到同一条分数波。再把共有筛孔上的一个符号反向使用，整段波的条件均值就逐项相消。

保留[增长记忆与完整展开](3-12-long-memory-rule.md#formula)、[逐块原权重](3-12-sync-rule.md#model)和[预定日程](3-12-recursive-lobes-grid.md#main)的尺度
$$
 0<\alpha<1/3,\quad c=\nu/2,\quad r=4^\ell,\quad
 b=\log_2 r,\quad R=5\cdot4^r/(4c),\quad
 V_*=\mathscr V_R/\sqrt R,\quad f=2^rG_J .
$$
对角频率 $\omega$、高度频率参数 $\delta$，写 $y=|\omega|/f,\ z=\delta/y$。记 $\mathcal F$ 为 $z\notin\mathbb Z$ 的全部投影对 $V_*$ 的贡献，按[去宽度公式](3-12-sync-test.md#setup)计算。记 $V_{\rm base}$ 为保持早层和目标表、把新增接收块恢复为普通整块后的归一化方差。

**定理 12.792（保持每块分布的跨层抵消）。** 令
$$
 L=\lfloor\log_2 b\rfloor,\qquad
 C_c=\frac{\sqrt c}{2\pi^2}\int_1^2\sqrt t\,dt,\qquad
 E_0=\frac{151}{140}\frac{C_c}{16}.
$$
存在 $L$ 对[随早层移动的接收端](3-12-moving-receivers-grid.md#main)。每对用两个公平符号，相关系数为 $\rho\in[-1,1]$。改变 $\rho$ 时，每个物理块内所有列的联合分布不变。对包括 $\rho=\rho_b$ 在内的全部选择一致有
$$
 \boxed{\begin{aligned}
  \mathcal F_\rho &=2(1+\rho)L E_0+o(1),\\
  V_{*,\rho} &= V_{\rm base}+2(1+\rho)L E_0+o(1),
  \qquad V_{\rm base}\asymp1 .
 \end{aligned}}
\tag{1}
$$
所有返回都保持单行角度均匀、可逆保面积、原自伴接合与紧预解式，逐块原权重有公共上界。

| 同一对的两个符号 | 分数空间模贡献 | 完整归一化方差 |
|---|---:|---:|
| 相同 | $4LE_0+o(1)$ | $\asymp L$ |
| 独立 | $2LE_0+o(1)$ | $\asymp L$ |
| 相反 | $o(1)$ | $\asymp1$ |

抵消发生在专门设计的共有频带。[原来分层抽样的涨落](3-12-moving-receivers-thin.md#main)通常只有很少一部分进入这条频带。式 (1) 没有把上一组联合表的分数模代价直接降到零。

## 二　若把所有列重新设计

把 $m<r$ 的绕数限制为 $f$ 的因数，后层则允许任意正整数绕数、任意共享筛孔和列间关联。[定理 12.799](3-12-moving-receivers-weight.md#main)给出另一种必要条件。若所有非整数商接收块的层距 $1+m-r$ 落在固定个数、固定倍率的区间内，仍有 $V_*\gg1$。即使放开这些区间，逐块原权重有界仍推出 $V_*\gg b^{-C}$。后一结论允许缓慢趋零。进一步把分母的二对数按筛孔尺度取余，若余数只占固定个数的单位区间，[§12.522　分母尺度](3-12-moving-receivers-scales.md#main)给出常数下界。

[§12.511　问题](3-12-joint-modes-limits.md#next) · [§11.65　有限表](3-11-moving-receivers.md#figure) · [§12.513　相遇条件](3-12-moving-receivers-match.md#main) · [§12.517　完整方差](3-12-moving-receivers-energy.md#main) · [§12.523　结论与下一步](3-12-moving-receivers-limits.md#main)
