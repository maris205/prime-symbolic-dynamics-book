# 第十二章 §12.549　从第一张表共同生成基础角、根编号与物理列

<a id="main"></a>

## 一　把上一轮不能移动的点也放开

[上组的限制](3-12-root-order-floor.md#main)允许后层任意重排，保留了一批旧物理列和它们的分层联合律。这一次把同一张小表放到很多分开的空间扇区里。相隔很远的列只要来自同一颜色和同一局部位置，就读取完全相同的角。于是单行角度仍均匀，同一角值的出现次数却能趋于无穷。

一个最简单的对照是只用一种颜色。此时扇区的完整旋转抹去所有分数空间行，抽样波动全部回到整数行。为了既保住整数补偿又压低整数行的波动，我们让颜色数随筛层增长，并改变优先补偿的标签集合。

**定理 12.828（从第一张表起共同生成的返回）。** 在[增长记忆模型](3-12-long-memory-rule.md#model)中取 $0<\alpha<1/3$，$r=4^n,\ b=\log_2r,\ R=5\cdot4^r/(4c)$，采用[第 12.550 节的日程](3-12-sector-joint-plan.md#main)。令 $S\sim(\log b)/16$。将[完整谱](3-12-odd-scale-rule.md#main)按空间比 $z=\delta f/|\omega|$ 是否为正整数，分成 $\mathcal I$ 和 $\mathcal F$。存在一份预定的非自治返回，保持[逐块原权重](3-12-sync-rule.md#model)一致有界、单行角度均匀、可逆保面积、自伴接合及紧预解式，并满足
$$
 \boxed{\begin{aligned}
 \mathcal I&\asymp S^{-1/4}\log S,\\
 \mathcal F&\asymp S^{3/4}(\log S)^3=o(S^{5/6}),\\
 V_*=\mathscr V_R/\sqrt R&\asymp S^{3/4}(\log S)^3 .
 \end{aligned}}
\tag{1}
$$
在[异色独立抽样的分组族](3-12-sector-joint-optimal.md#main)内，若要求 $\mathcal I=O(S^{-1/4}\log S)$，任意预先划分扇区、重新选择允许的标签列表，都不能把最后一行降到更小的量级。

**证明。** 选择 $ad\le\lfloor\sqrt S\rfloor$ 的标签。奇分母 $C$ 支按 $H=dC$ 取空间根，[筛除记录](3-12-sector-joint-table.md#main)同时决定基础角的生成、载频根编号和物理配位的优先顺序。[联合匹配](3-12-sector-joint-place.md#main)实现无冲突列，[短窗和长窗估计](3-12-sector-joint-budget.md#main)给出逐块预算。[弧段恒等式](3-12-sector-joint-arc.md#main)结合[连续角阶的条件方差](3-12-sector-joint-variance.md#main)把配色变成真实频率费用。[定理 12.838](3-12-sector-joint-balance.md#main)求和得 (1)，[定理 12.839](3-12-sector-joint-optimal.md#main)给出所述下界。$\square$

## 二　这次改变了几个条件

- **标签选择。** 采用乘积截断，优先补权重大的整数行。[固定标签的对照](3-12-sector-joint-geometry.md#main)另算了只换第一张表的效果。
- **二维点的分布。** 同一角值的多次出现破坏了旧的局部点数上界。因而 (1) 绕开了保留旧列的限制，未推翻该条件下界。
- **独立性。** 同色共享，异色独立。基础角由模型的预留筛除记录生成。没有把实际素数序列当作独立随机源。放开异色独立性后，[加权核检验](3-12-sector-joint-kernel.md#main)仍给出必要的聚集条件。

当前 $V_*$ 仍发散，未突破稀疏高度子列的四次根障碍。关键的剩余费用已可定位到 $j$ 靠近 $H/L$ 的一批分数空间行，其中 $L$ 为共用组数。

[§12.548　上一个问题](3-12-root-order-limits.md#next) · [§11.68　复算](3-11-sector-joint.md#figure) · [§12.550　日程](3-12-sector-joint-plan.md#main) · [§12.564　下一步](3-12-sector-joint-limits.md#main)
