# 第十二章 §12.430　逐块支付全部角阶的代价

<a id="main"></a>

## 一　整数端有许多标签共用一个绕数

**命题 12.709（原权重有界）。** 对[本组相位表](3-12-recursive-lobes-table.md#main)，[逐块原权重](3-12-sync-rule.md#model)有统一上界，常数不依赖于 $\theta$。

**证明。** 在每块上用短周期 $G$，周期延拓不改变空间频率的归一化。令 $A_{\rm all}$ 为块内各标签活动比例之和，$A_{\rm all}\ll bA$。共有 $O(b)$ 个细类，循环偏差 $O(b)$。由[前缀偏差的空间估计](3-12-offcenter-energy.md#mean)，各类指示与概率之差乘任意模不超过一的类系数后相加，每阶空间范数平方至多
$$
 O(b^4\sqrt{A_{\rm all}})=o(1).
$$
乘 $k^{-3/2}$ 后可和，亦控制不活动列。与绕数有关的 $U$ 相位可以放入类系数。

再看理想均值。模 $G$ 的非零项仅在 $\pm C$。由[读数公式](3-12-recursive-lobes-table.md#read)，只在 $k\sim a$ 时出现，空间与角阶的权重乘积 $\asymp1$。每个标签的总和由 Parseval 至多为常数乘 $A^2\int D^2$。若把全块的标签先取范数再相加后平方，由[乘积平方积分](3-12-recursive-lobes-product.md#main)得
$$
 \ll b^2 A^2 m(3/2)^s
 \ll b^{22}A=o(1).
$$
这里 $s=\lceil48\log b\rceil$，$48\log(3/2)<20$，且 $A\ll b^{-41}$。故同一绕数内即使有交叉也能支付。

## 二　中心化抽样的预算

细类之间独立且均值为零，故期望中按类相加。由[整块估计](3-12-recursive-lobes-energy.md#main)，每类的首尾两项 $\sqrt A\log(2M)+A$ 乘 $O(b)$ 后仍趋零，因为 $\log M=O(b\log b)$。余下每类的代价为
$$
 \ll \sqrt{A/m}\,\beta^d\log G
 \ll \frac{\beta^d}{S\sqrt\theta}\le\beta^d .
$$
最后用到 $m\sim\theta/A$，$S\sqrt\theta\ge1$。接收端 $d=l-1$，每层的类数为常数，对 $l$ 求几何和即可。整数端各标签都有 $d=s$，且 $b\beta^s=o(1)$，故即使在一个块中合计所有 $g$ 也有界。负侧同界。目标及普通块没有非零低空间模。$\square$

逐块计算的要点在于 (3) 的[平方根积分](3-12-recursive-lobes-product.md#main)。只用相位密度的积分为一，无法为同块的这批标签得到上述界。

[§12.429　两个范数](3-12-recursive-lobes-energy.md#main) · [§12.431　第一频段](3-12-recursive-lobes-band.md#main)
