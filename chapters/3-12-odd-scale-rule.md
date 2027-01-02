# 第十二章 §12.524　跨尺度奇分母返回能否消去全部整数空间模

<a id="main"></a>

## 一　先在完整展开中划分两部分

[上一组](3-12-moving-receivers-limits.md#next)中，两端能把新加的分数波相消，原来的整数行仍有正能量。这一次把目标附近的整块常数表保留下来。先用许多不同层距的整数比接收端共同补偿这些表的中心，再让奇分母支路逐轮接走整数端的旁瓣。同一个奇素数会在相距很远的物理层上重复出现。

沿用[物理周期与高度](3-12-integer-growth-grid.md#main)和[逐块原权重](3-12-sync-rule.md#model)。设 $0<\alpha<1/3$，$r=4^\ell,\ b=\log_2 r,\ c=\nu/2,\ R=5\cdot4^r/(4c)$，$f=2^rG_J$。记 $V_*=\mathscr V_R/\sqrt R$，在[去宽度的完整展开](3-12-sync-test.md#setup)中固定
$$
 y=|\omega|/f,\qquad z=\delta/y,\qquad
 \mathcal I=\text{所有 }z\in\mathbb N\text{ 的贡献},\qquad
 \mathcal F=\text{所有 }z\notin\mathbb N\text{ 的贡献}.
$$
同频先加振幅，再取平方，计入两角侧、地址、高度积分和模型平均。于是 $V_*=\mathcal I+\mathcal F+O(b^{-\infty})$，余项比 $b$ 的任何固定负幂都小。$\mathcal I$ 没有限制 $y$ 是整数，也没有限制中心邻带的宽度。

**定理 12.803（整数空间模与分数空间模分离）。** 令 $S\asymp\log b$ 为[实际日程的倒层距和](3-12-odd-scale-plan.md#main)，$s=\lceil48\log b\rceil$。存在一份预定的非自治返回，保持逐块原权重一致有界、单行角度均匀、可逆保面积、自伴接合与紧预解式。对同一批整数端，分别关闭和开启奇分母接收端，得到
$$
 \boxed{\begin{aligned}
 V_{\rm off}&\asymp(3/2)^s S^{-2/9},\\
 \mathcal I_{\rm on}&\asymp S^{-2/9},\\
 \mathcal F_{\rm on}&\asymp S,\qquad V_{\rm on}\asymp S .
 \end{aligned}}
\tag{1}
$$
允许物理块之间任意共享抽样输入，须保持[指定的块内联合分布](3-12-odd-scale-table.md#main)。特别地，[提前观测](3-12-moving-receivers-cover.md#main)中全部选定早层的奇数空间指标合计贡献也趋零，见[第 12.529 节](3-12-odd-scale-integer.md#main)。

本次整数端与接收端一起设计。比较时固定整数端的列、相位和抽样，只把奇分母端改为普通表或恢复。若两类接收端都关闭，整块基准的 $V_{\rm base}\asymp1$。所以 (1) 大幅降低了整数端带来的代价，仍比这个基准高。

## 二　任意重新设计时的限制

[素因子筛选](3-12-odd-scale-filter.md#main)说明，若所有奇分母都能由很少几个共有素因子截住，在早层绕数整除 $f$ 的条件下仍有 $V_*\gg1$。分母个数及其大小可以都很大。

放开全部早层绕数限制，也放弃本次的分列、相位和抽样方式，[双 Fejér 核检验](3-12-odd-scale-positive.md#main)仍给出
$$
 V_*\gg(\log(2b))^{-4}.
\tag{2}
$$
这个下界适用于本书此处的物理记忆日程，仍容许 $V_*\to0$。式 (1) 与 (2) 分别是指定返回的计算和一般返回的限制。

[§12.523　问题](3-12-moving-receivers-limits.md#next) · [§11.66　有限复算](3-11-odd-scale.md#figure) · [§12.525　日程](3-12-odd-scale-plan.md#main) · [§12.535　结论与下一步](3-12-odd-scale-limits.md#main)
