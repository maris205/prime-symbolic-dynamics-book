# 第十二章 §12.436　消去旁瓣以后，新接收端该选什么绕数

<a id="main"></a>

## 一　两次试验的分界

[旧中心](3-12-recursive-lobes-old.md#main)把相位连续排在一段短区间里。保持旧表，哪怕开放更多的列给很大分母的接收绕数，仍无法降低旁瓣的首项。新表从一开始就让相位分布带有由筛孔前缀和辅助分母共同决定的乘积结构。

- **已经实现。** [每层两支](3-12-recursive-lobes-product.md#main)逐频率接走一个因子。即使计入实际列的误差，[第一阶整个固定频段](3-12-recursive-lobes-band.md#main)也能趋零。接收端的总列质量增长，原逐块预算仍有界。
- **完整谱的限制。** [其他空间模](3-12-recursive-lobes-lower.md#main)产生了新的能量。对本文的分母表及块内分布，任意跨块共用随机输入仍满足 $V_*\sqrt{\mathcal P_1}\gg1$。[完整权衡](3-12-recursive-lobes-trade.md#main)的两个量均按面积坐标平均。
- **适用范围。** 辅助分母经过设计，尚未证明实际筛除记录会自发给出这张表。递归是合并频谱的顺序，所有物理返回都预先指定。这里没有用当前观测值反馈调节相位。[有限实验](3-11-recursive-lobes.md#run)只验理想递归。[Lean](../lean/RecursiveLobes.lean)验证整数同余条件下的命中、唯一性与递归恒等式，解析估计和完整方差仍为书面证明。

<a id="next"></a>

## 二　接收其他空间模的两个整除条件

**命题 12.715（新伙伴的必要条件）。** 对[产生下界的接收端](3-12-recursive-lobes-lower.md#main)，令 $C$ 为其素数分母，$0<j<C$。若 $k$ 与 $G_i$ 互素，另一个绕数 $q'$ 在物理周期 $M'$ 上命中同一投影，写 $f/q'=T'/C'$ 为既约分数。只要 $C\nmid M'$，就有
$$
 G_i\mid T',\qquad C\mid C',\qquad C'/C\mid k .
\tag{1}
$$
在本记忆日程的层截断内，所有 $M'$ 的素因子均大于 $C$。

**证明。** $y=kC/G_i$ 的既约分母是 $G_i$。新角阶 $k'=T'y/C'$ 是整数，故 $G_i\mid T'$。由共同的比值 $\delta/y=j/C$，物理空间指标必须为
$$
 j'=\frac{j M'C'}{C T'}.
$$
因 $C$ 为素数且不整除 $jM'$，故 $C\mid C'$。代回 $k'=k(T'/G_i)/(C'/C)$，用既约性即得末式。$\square$

加上 $(k,G_i)=1$ 不会改变[下界的量级](3-12-recursive-lobes-lower.md#phase)。角阶区间内被排除的比例至多为 $\sum_{p\mid G_i}(1/p+O(1/(aX)))=o(1)$，而原下界对每个余下角阶均成立。

因此下一组可以把 $C$ 直接带到新层，试取 $T'=G_i p$，$C'=C$，其中 $p$ 为新的物理筛孔且 $T'\mid f$。若 $T'\mid M'$，则 $k'=p k$，$j'=jM'/T'$，两个投影严格相同。还须安排对应地址，并让这些读数在原权重内真正反相。整除只给出接触的可能性。

一般长记忆模型在稀疏高度子列上能否突破四次根仍开放，算子谱与黎曼零点的对应也仍待证明。

[§11.58　图与复算](3-11-recursive-lobes.md#figure) · [§12.424　主定理](3-12-recursive-lobes-rule.md#main) · [§12.434　权衡](3-12-recursive-lobes-trade.md#main) · [全书路线图](../roadmap.html#research)

[§12.437　跨层复用同一分母](3-12-shared-denominator-rule.md#main) · [§12.446　逐列响应的代价](3-12-shared-denominator-cost.md#main)
