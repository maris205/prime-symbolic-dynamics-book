# 第十二章 §12.424　递归消去中心旁瓣

<a id="main"></a>

## 一　这次要求整个第一阶频段都小

[上一组的完整方差](3-12-difference-network-total.md#main)指出了损失的位置。第一中心可以消去，但中心两侧比 $z$ 的任意固定负幂还窄的旁瓣使方差增大。现在同时重做整数端和接收端。让前者的相位密度带有一列乘积因子，每层接收端负责消去其中一个因子产生的两支波。

沿用[逐块原权重平均有界的模型](3-12-sync-rule.md#model)，$0<\alpha<1/3$，$c=\nu/2$，$V_*=\mathscr V_R/\sqrt R$。用[完整展开](3-12-long-memory-rule.md#formula)的截断，先去宽度。取第一阶的两侧投影
$$
 (\delta,\omega)=(y,\pm fy),\qquad |y-1|<1/64,\quad fy\in\mathbb N .
$$
将正侧角系数乘二、同频相加记为 $Z_y(t)$，包括原目标。置
$$
 \mathcal P_1=\int_1^2\mathbb E_V\sum_{|y-1|<1/64}|Z_y(t)|^2dt .
\tag{1}
$$
不乘三角权。负侧有同一估计。这里 $y$ 同时决定两个频率，其他空间指标产生的投影仍在完整方差里。

**定理 12.703（第一频段和完整谱的不同尺度）。** 在[下节的稀疏高度窗](3-12-recursive-lobes-grid.md#main)上，令 $S\asymp\log b\to\infty$。对每组预定的参数 $S^{-2}\le\theta\le1$，存在一个非自治返回，逐块原权重平均有界，保持单行角度均匀、可逆保面积、自伴接合及紧预解式。沿此列一致有
$$
 \boxed{\displaystyle
 \mathcal P_1=(151/140+o(1))\,\theta,\qquad
 V_*\asymp\theta^{-1/2}.}
\tag{2}
$$
取 $\theta=S^{-2}$ 时，第一中心和全部第一阶邻波的合并能量为 $O(S^{-2})$，完整均方根却为 $\asymp R^{1/4}\sqrt S$。这一结论包含列舍入及面积坐标上的抽样。

## 二　上下界各在说什么

- [逐层抵消](3-12-recursive-lobes-product.md#main)是有限 Fourier 恒等式。[实际第一阶估计](3-12-recursive-lobes-band.md#main)还需要核算所有抽样误差。
- 完整方差的[下界](3-12-recursive-lobes-lower.md#main)来自同一批活跃列上未瞄准的空间模。这里用到特定的块内随机置换。[跨块权衡](3-12-recursive-lobes-trade.md#main)还允许不同物理块任意相关。[旧模板下界](3-12-recursive-lobes-old.md#main)有另外一组假设。
- 这组返回没有突破四次根。它说明，即使把先前遗留的整个第一阶频段降到零，完整谱仍可能发生反向变化。

[§12.423　出发点](3-12-difference-network-limits.md#next) · [§12.425　层距](3-12-recursive-lobes-grid.md#main) · [§11.58　图与复算](3-11-recursive-lobes.md#figure)
