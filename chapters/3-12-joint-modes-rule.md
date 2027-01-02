# 第十二章 §12.499　同一个接收端能否同时接走第一和第三倍角的旁瓣

<a id="main"></a>

## 一　先分清中心、邻带和分数空间模

[上一组](3-12-integer-growth-limits.md#next)的整数端可以消去很多倍角的中心，却在第三阶附近留下大笔能量。要把旁瓣也接走，必须区分保留旧表和两端共同演化。[固定原来的窄带整数表](3-12-joint-modes-fixed.md#main)，事后加大分母接收端仍要支付原先的第三阶主项。允许两端重做时，两条邻带可以同时趋零。

沿用 $0<\alpha<1/3$、$r=4^\ell$、$b=\log_2 r$、$R=5\cdot4^r/(4c)$、$V_*=\mathscr V_R/\sqrt R$。在[完整截断](3-12-long-memory-rule.md#formula)中去掉宽度，写
$$
 y=|\omega|/f,\quad z=\delta/y,\quad
 \mathcal P_h=\text{频带 }\{z=h,\ |y-h|<1/64\}\text{ 对 } V_* \text{ 的贡献}.
$$
$h$ 是正整数。每项均按同频合并、双侧余弦、$\delta^{-3/2}$、高度权及面积平均计费。记 $\mathcal F$ 为 $z$ 的既约分母是所用接收素数之一的全部投影的贡献。此处 $z$ 由频率决定，不能靠换表重新命名。

**定理 12.779（两条邻带与分数空间模）。** 在[指定日程](3-12-joint-modes-grid.md#main)上令 $S\sim(\log b)/4$。对 $h=1,3$ 分别给定 $S^{-2}\le\theta_h\le1$。存在同一物理接收端、同一批活动列、每列一个角度的[四类返回](3-12-joint-modes-table.md#main)，保持逐块原权重有界、单行角度均匀、可逆保面积、自伴接合与紧预解式。第一、第三中心的合计残差为 $O(b^{-\infty})$，且
$$
 \begin{aligned}
 \mathcal P_h&=(151/140+o(1))C_c h^{-3}\theta_h,\qquad
 C_c=\frac{\sqrt c}{2\pi^2}\int_1^2\sqrt t\,dt,\\
 \mathcal F&\asymp(\min(\theta_1,\theta_3))^{-1/2},\qquad
 V_*\asymp\mathcal F .
 \end{aligned}
\tag{1}
$$
这里 $O(b^{-\infty})$ 表示小于 $b$ 的每个固定负幂。允许不同物理块任意相关，块内保持[规定的联合抽样律](3-12-joint-modes-budget.md#main)。

## 二　两个不同强度的结论

取 $\theta_1=\theta_3=S^{-2}$，则两条邻带的能量之和为 $(151/140+o(1))(28/27)C_c S^{-2}$，分数空间模的代价却为 $\asymp S$。[成对推广](3-12-joint-modes-ladder.md#main)还可以让所有正整数 $h$ 的邻带能量之和趋零，包括未处理的尾部。

即使放弃这套抽样律，把接收表全部重排，只要非整数商都留在原来按绕数比预留的层对，仍有 $V_*\gg1$。[提前观测的证明](3-12-joint-modes-guard.md#main)不固定目标相位，不要求普通背景保持不动，也不依赖 (1) 的方差下界。[多位置检验](3-12-joint-modes-mass.md#main)还给出任意绕数在不同层之间重新分配时的必要质量条件。提前观测给出的是完整计数的四次根下界，没有断言任意抽样都必须支付 $\asymp S$。

[§12.498　问题](3-12-integer-growth-limits.md#next) · [§11.64　有限表](3-11-joint-modes.md#figure) · [§12.500　固定表](3-12-joint-modes-fixed.md#main) · [§12.506　取舍](3-12-joint-modes-balance.md#main) · [§12.511　边界](3-12-joint-modes-limits.md#main)
