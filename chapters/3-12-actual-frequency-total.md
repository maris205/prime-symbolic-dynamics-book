# 第十二章 §12.406　每一侧的能量都发散，合并后还剩什么

<a id="main"></a>

## 一　比较同一目标窗的四套返回

保留目标块，未启用的端点整块改回绕数一、相位零。记 $V_0$ 为两端都关闭的归一化方差，$V_{\rm large},V_{\rm int}$ 各只开一端，$V_{\rm pair}$ 为同时开启。各模型均用原谱权重，期望包含两个面积坐标。这里 $s=|\mathcal A|$。

**定理 12.687（完整谱的抵消量）。** 对[§12.404 的构造](3-12-actual-frequency-table.md#main)，令
$$
 \mathfrak c=\frac{\sqrt c}{32\pi^2}
 \int_1^2\sqrt t\int_0^\infty y^{-3/2}
       |e(y g(\sqrt{5ty/4}))-1|^2\,dy\,dt>0 .
$$
沿所选稀疏窗列，
$$
 \begin{aligned}
 V_{\rm large}&=V_0+\mathfrak c\,s+o(1),\\
 V_{\rm int}&=V_0+\mathfrak c\,s+o(1),\\
 V_{\rm pair}&=V_0+o(1),\qquad V_0\asymp1 .
 \end{aligned}
\tag{1}
$$
因而两侧独立计算时各自发散的部分，在合并时抵消到 $o(1)$。第一阶目标波保留下来。

<a id="principal"></a>

## 二　先计算理想主项

**证明。** 使用[完整谱范数](3-12-mixed-network-noise.md#main)，恢复两侧余弦因子。基准只含整数空间模，由[整数频率求和](3-12-shared-grid-compare.md#truncate)得 $V_0\asymp1$。目标的第一阶在整窗有效。各大分母端的非零理想波[彼此分离](3-12-actual-frequency-waves.md#real)，也不与基准相交。事实上其角频率绝对值远超绕数一所能达到的截断，且支撑内 $k<C_h$ 并且 $k<G_h$，$kC_h/G_h$ 不可能为整数。整数端给出同一组反相波。

由[读数公式](3-12-actual-frequency-waves.md#main)，单独开启一端后，每个 $h$ 增加的理想能量恰是将 $\mathfrak c$ 的内积分换为步长 $1/a_h$ 的 Riemann 和。系数来自每侧的 $1/4$、振幅中的 $1/16$ 和两侧求和。被积函数一致光滑且支撑于 $[2/5,16/5]$，误差 $O(1/a_h)$，按 $h$ 合计为 $o(1)$。在 $y=1$ 附近它严格为正。两端同时开启时按 (1) 的[理想反相](3-12-actual-frequency-waves.md#main)逐频率相加为零。

<a id="errors"></a>

## 三　其余项必须在平方之前控制

去掉宽度与层外截断的[全谱误差](3-12-sync-test.md#setup)小于 $b$ 的任意固定负幂。只需估计新旧表之差。固定单块，分绕数、角阶和正负侧处理。给定绕数和一侧时，不同角阶在 $U$ 中正交，固定角阶的不同空间指标又有不同 $\delta$。位置依赖只有有限类前面的模一系数，即使各空间指标读取的位置不同，对每类先取模平方再相加也只损失固定倍数。

1. **高空间模。** 写 $x=j/G\ge1/2$，地址条件给出 $k/x\asymp\kappa^2$，故 $k\gg\kappa^2$。每类系数在 $j$ 上按完整周期求平方和至多一。按周期再用 $x^{-3/2}$ 求和，每阶空间和为 $O(1)$。因而单块谱范数平方 $O(1/\kappa)$。这也适用于从原绕数一表中扣掉的活动列。
2. **低空间模的确定舍入误差。** 在 $0<x<1/2$ 只用[前缀偏差估计](3-12-actual-frequency-table.md#proof)。每个角阶的空间加权平方和 $O(\sqrt A)$，角阶从一开始求和，单块仍为 $O(\sqrt A)$。这里不能对大分母端假设 $G/C^2$ 很大。扣掉活动列的绕数一读数同界，因为总活动概率为空间常数。
3. **整数端的随机项。** 只有整数端使用分层序列。因 $\kappa=G$ 且 $x\ge1/G$，地址强制 $k\gg G$。用[抽样估计](3-12-actual-frequency-table.md#proof)的 $O(A\sqrt G)$ 界求和，得单块期望谱范数平方 $O(A)$。

因此上述误差的总范数，即便一律用三角不等式，也至多
$$
 O\left(\sum_{h\in\mathcal A} a_h^{-1/8}\right)=O(2^{-b/4}).
$$
理想总范数为 $O(1+\sqrt s)$，所以恢复误差后平方范数只改变 $o(1)$。这证明了 (1)。$\square$

[§12.405　两端的波](3-12-actual-frequency-waves.md#main) · [§12.407　精确和近似的差距](3-12-actual-frequency-exact.md#main)
