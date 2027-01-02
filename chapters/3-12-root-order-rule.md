# 第十二章 §12.536　根编号和物理列能否一起消去分数涨落

<a id="main"></a>

## 一　先区分三种读数

[上一组](3-12-odd-scale-limits.md#next)把全部整数空间模压低以后，奇分母抽样留下了一批分数空间波。若把旧周期 $G$ 延长为 $HG$，旧绕数 $q$ 改成 $q/H$，同一角频率必须从角阶 $k$ 转到 $Hk$。一条旧列的相位 $\eta$ 有 $H$ 个可用的根 $(\eta+\ell)/H$。哪一个根落在哪个物理位置，可以逐包选择。

有三件事要分开算。首先是整包不带空间因子的角和。其次是按实际列坐标做 Fourier 变换以后，[逐块原权重](3-12-sync-rule.md#model)收取的费用。最后才是[实际高度窗](3-12-long-memory-rule.md#formula)选择地址、合并全部同频项后的能量。第一项可以严格为零，第二项有正下界，第三项中同一部分仍可小到任意负幂。

**定理 12.816（根编号的代价与跨尺度抵消）。** 沿用 $0<\alpha<1/3$、$r=4^\ell,\ b=\log_2 r,\ R=5\cdot4^r/(4c)$。令 $V_*=\mathscr V_R/\sqrt R$，按 $y=|\omega|/f,\ z=\delta/y$ 把[完整谱](3-12-odd-scale-rule.md#main)分成 $z$ 为正整数的 $\mathcal I$ 和其余的 $\mathcal F$。有以下三项结论。

1. **单个绕数的原权重。** 在 $HG$ 列上按活动秩分包，每包用齐 $H$ 个根。活动列比例为 $p$，任意循环区间上的计数偏差至多 $B\le H^{1-\epsilon}$，$\epsilon>0$ 固定。充分大的 $H$ 满足 $\inf_{\text{各包排列}}\mathcal B_\perp\asymp_\epsilon\sqrt p\log H$。$\mathcal B_\perp$ 是所有非倍数角阶的[有权空间和](3-12-root-order-bundle.md#main)。有确定的筛除重数规则达到这个量级，对所有包相位同时有效。
2. **一个具体的非自治返回。** 在[步长十二的日程](3-12-root-order-sieve.md#main)上，$S\sim(\log b)/192$。存在保持单行均匀、可逆保面积、自伴接合、紧预解式及逐块原权重有界的返回。副本的非倍数角阶在实际高度窗中的合计谱范数为 $O(b^{-\infty})$。一整片原有能量 $\asymp S$ 的分数投影也降到 $O(b^{-\infty})$。另有一片的振幅变为十二倍，最终 $\mathcal I\asymp S^{-2/9}$，$\mathcal F\asymp V_*\asymp S$。
3. **允许重排所有新增列。** 若保留[指定的旧物理列和抽样律](3-12-root-order-lift.md#main)，在所测投影上只允许同一奇分母 $C$ 的 $q_i=fC/G_i$ 系列，任意重排其新增列、根编号和跨块关联，仍有 $\mathcal F\gg S^{5/6}$。若每个所测分母的合计活动质量至多为原规模的常数倍，则 $\mathcal F\gg S$。

**证明。** 第一点合并[定理 12.818](3-12-root-order-lower.md#main)和[定理 12.820](3-12-root-order-budget.md#main)。第二点用[命题 12.821](3-12-root-order-sieve.md#main)核对模型，[引理 12.822](3-12-root-order-address.md#main)处理截尾和搬动，[定理 12.823](3-12-root-order-return.md#main)比较真实投影。第三点用[共同网格](3-12-root-order-lift.md#main)同时放入所有新旧列，在[定理 12.827](3-12-root-order-floor.md#main)中对合并后的振幅作下界。$\square$

## 二　这个限制落在哪里

在倍数阶 $Hk$ 上，根编号完全消失。让接收波与原波反相的是包所在的物理位置。根编号的任务是降低其余角阶的代价，使位置上的补偿可以实现。在规定的旧列条件下，即使允许新列使用比整包分根更一般的规则，完整谱仍不能达到 $V_*=o(1)$。若同时改变旧列，本组没有给出相同的下界。

[§12.535　上一个问题](3-12-odd-scale-limits.md#next) · [§11.67　有限复算](3-11-root-order.md#figure) · [§12.537　整包恒等式](3-12-root-order-bundle.md#main) · [§12.548　结论和下一步](3-12-root-order-limits.md#main)
