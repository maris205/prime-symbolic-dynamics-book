# 第十二章 §12.453　低角阶回升决定完整方差

<a id="main"></a>

## 一　负交叉项留下的条件方差

记 $Z^{(c)}=\sum_{l:c_l=c}Z_l$，$b_k=\cos(\pi k/(2a))$，$p_d(k)=\Lambda(k/T)-\Lambda((k-K_d)/T)/2$。给定旧表，同一个 $(h,c)$ 内的列共用平移，不同 $(h,c)$ 独立。因此
$$
 \operatorname{Var}_\beta Z_{\rm add}
   =4b_k^2\left(\sum_{d=1}^N(1-p_d(k)^2)\right)
                   \sum_{c=0}^2|Z^{(c)}|^2 .
\tag{1}
$$
在[负响应窗口](3-12-column-scales-response.md#main)，$|p_d(k)|\le1/2$，而 $\sum_c|Z^{(c)}|^2\ge|Z|^2/3$。于是仅 (1) 就至少为 $Nb_k^2|Z|^2$。这一项说明，平移在不同层间独立抽取会直接抵消条件均值上的节省。

**定理 12.732（两种排法的完整量级）。** [连续和二进中心](3-12-column-scales-grid.md#law)均满足
$$
 V_*\asymp S N^2.
\tag{2}
$$

**证明。** 取 $0.49X\le k/a,j/C\le0.50X$，两变量各自取遍区间。在全部高度位置都有公共地址。由[条件乘子](3-12-column-scales-response.md#main)，$H(k)\gg N$。故合波条件模方至少为常数乘 $N^2|Z|^2$。这里 $0<j<C$，其他分母的投影不能进入。

将[旧表逐点证明](3-12-shared-denominator-cone.md#main)的下限 $X$ 换成 $0.49X$，只需再将其中 $\epsilon$ 缩小固定倍数，仍得 $\mathbb E|Z|^2\gg A/G$。该区域有 $\asymp GX^2$ 项，谱权重 $\asymp X^{-3}$，各组合计给出 (2) 下界。实际列误差由[原权重和复制估计](3-12-column-scales-budget.md#main)吸收。

## 二　不能让不同组的均值误差相干放大

中心化时先固定新增平移，对旧抽样取均值。不同原组的中心化部分正交，同一组最多 $2N$ 份新增波，每份平方范数 $O(AS)$。组内按三角不等式，组间按平方和，合计 $O(N^2 S)$。

理想均值只在 $j=C$。第一阶带内由[配对零点](3-12-column-scales-first.md#main)控制。带外若有地址，则 $k\asymp a$ 且 $|k-a|\ge a/64$，[格均值](3-12-column-scales-budget.md#mean)逐项 $G^{-1+o(1)}$，逐份求平方和仍为 $G^{-1+o(1)}$。因此即使各份地址不一致，总均值增量仍可忽略。加上原组 $O(S)$ 的完整能量和全部截断误差即得上界。$\square$

本例有一个额外的损失。即使重新关联各平移而保留每格的条件边缘律，(1) 可能改变，低角阶条件均值给出的下界仍在。

[§12.452　交叉项](3-12-column-scales-response.md#main) · [§12.454　直接控制振幅](3-12-column-scales-deterministic.md#main)
