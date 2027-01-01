# 第十二章 §12.421　频段能量很大，参与的列却很少

<a id="main"></a>

## 一　单列能传递多少补偿

仍取[第一阶合成](3-12-shared-grid-rule.md#setup)的固定半宽。将一批远层列分为两组，分别记合成和为 $F,H$。第一组的候选物理块满足 $\eta=\sum_B1/h_B$，记 $M=\mathbb E_0|\int F|$。第二组不命中中心。记 $\mu$ 为第二组实际参与列的平均总质量，在各块内按列数归一化，再跨块相加。选择可以随输入改变，但一列要整段选取。设 $\mathcal P=\mathbb E_0\int |F+H|^2$。

**定理 12.701（列质量与中心代价）。** 假设逐块原权重平均有界，所有参与层距至少为十。则
$$
 M\ll \mu+\eta+(\eta^2\mathcal P)^{1/3}.
\tag{1}
$$
这里允许 $H$ 有任意大的平方积分。若 $M$ 有正下界，$\eta,\mu\to0$，则合并后仍有 $\mathcal P\gg\eta^{-2}$。

**证明。** 由[单列核界](3-12-shared-grid-cost.md#main)，每列的绝对积分至多为其列质量的常数倍，故 $\mathbb E_0\int|H|\ll\mu$。同节集中引理给 $F$ 一个集合 $E$，满足 $\mathbb E_0|E|\ll\eta/s$，$\mathbb E_0\int_{E^c}|F|\ll s\eta$，其中 $s\ge1$。在 $E$ 上写 $F=(F+H)-H$，故
$$
 M\ll s\eta+(\eta\mathcal P/s)^{1/2}+\mu .
$$
若 $\eta>0$，取 $s=\max(1,(\mathcal P/\eta)^{1/3})$。$\eta=0$ 时 $F=0$。$\square$

<a id="apply"></a>

## 二　允许重新安排相位和组内配额

保留[日程与目标](3-12-difference-network-schedule.md#grid)，指定整数端为第一组。允许重做两组的相位、在原有绕数之间重分活动列，仍要求模型条件和逐块预算。只需大分母端参与总质量 $\mu=o(1)$，无须固定八点相位或标签配额。因为 $C\nmid G_i$，第二组不能命中第一中心。实际构造中甚至有
$$
 \mu\ll\sum_i\sum_{C\in\mathcal C_i}
 (A_C+L/G_i)=O(b^{-\infty}).
$$
整数端 $\eta\sim2\xi$。若合并后目标中心在均方中消失，则 $M\ge1-o(1)$，由 (1) 得 $\mathcal P\gg\xi^{-2}$。基准在此段只有目标中心，范数有界，故[投影换元](3-12-shared-grid-cover.md#near)给出 $V_*\gg\xi^{-2}$。对任意重排也有 $V_*\gg1$，否则抽出趋零子列，其目标中心必在均方中消失，矛盾。

所以[完整方差计算](3-12-difference-network-total.md#main)在全补偿时达到了这类表所需的量级。这里真正用到的额外条件是第二组参与列的总质量趋零。若让它有正下界，则不能直接套用这个排除结论。

[§12.420　完整方差](3-12-difference-network-total.md#main) · [§12.422　缩窗检验](3-12-difference-network-window.md#main)
