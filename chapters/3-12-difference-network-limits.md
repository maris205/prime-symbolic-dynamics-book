# 第十二章 §12.423　从共同频率到共同补偿

<a id="main"></a>

## 一　这次同时做到了哪些事

| 检验 | 结果 |
|---|---|
| 不同绕数能否在中心附近产生整数关系 | [三个分母](3-12-difference-network-relation.md#main)可给出 $d_1+d_2=d_3$。[有限例子](3-11-difference-network.md#data)中是 $8+18=26$ |
| 仅用少数平移能否消去大分母一侧 | 在固定宽度的第一阶频段，[最小加权残差](3-12-difference-network-resistance.md#main)为 $\asymp N/m$，适用于 $m\le L/(4K^2)$ |
| 接收邻波的整数端还能否补偿原始中心 | [同一对物理块](3-12-difference-network-table.md#columns)只用一个活动绕数。配对的理想邻波逐频率抵消，取 $\lambda=1$ 时原始第一中心的均方误差趋零 |
| 完整谱是否下降 | [剩余旁瓣](3-12-difference-network-total.md#main)使 $V_*\sim C_c/\xi^2$。若大分母端总列质量仍趋零，[重新安排相位](3-12-difference-network-floor.md#apply)也不能突破 |

整数关系约束的是平移筛选。中心读数来自确实命中中心的角阶。两者共用同一批筛层，但仍由不同标签分担。逐块原权重与完整方差都按面积平均。绕数比分母经过设计，尚未推出自然筛除记录会选择这些分母。[Lean 文件](../lean/DifferenceNetwork.lean)只覆盖整数关系、相位误差和清分母后的若干推论。核估计、矩阵秩和渐近方差仍由正文证明。

<a id="next"></a>

## 二　下一个可证伪的目标

把[缩窗检验](3-12-difference-network-window.md#main)用在本例。即使第一阶大分母端单独在固定宽度内有 $\asymp N$ 的能量，缩至 $z^{-1/2}$ 后只剩 $o(1)$。再把小分母列中专门接收配对波的那些列并回大分母一侧，配对部分的期望能量在固定窗内也趋零。这来自[完整谱误差](3-12-difference-network-total.md#errors)中非零标签的 $\sum A_C=o(1)$。消掉这部分后，新的旁瓣没有接收者。

下一步可要求一个新网络同时满足两件事。第一，大分母端在合成角上的绝对积分不趋零，因而必须调动足够的列。第二，把所有已经配对的列先合并后，越来越窄的中心邻域仍有足够强的非零读数。可以从[式 (1) 的中心波形](3-12-difference-network-total.md#main)反向设计，直接询问哪些分母能接住 $1+s/G_i$，以及它们是否也会在别处生成同等代价。只列出整数关系无法回答后一个问题。

一般长记忆网络能否在稀疏高度子列上突破四次根下界仍开放。自伴算子的谱能否与全部黎曼零点对应是另一项未完成的工作。

[§11.57　图与复算](3-11-difference-network.md#run) · [§12.413　主定理](3-12-difference-network-rule.md#main) · [§12.422　一般必要条件](3-12-difference-network-window.md#main) · [全书路线图](../roadmap.html#ch12) · [§12.424　递归构造](3-12-recursive-lobes-rule.md#main)
