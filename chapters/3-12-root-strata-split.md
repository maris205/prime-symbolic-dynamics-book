# 第十二章 §12.471　每个后层能有多少质量接近旧角

<a id="main"></a>

## 一　第二次分层

在[粗分层](3-12-root-strata-cover.md#main)之外，独立等概率取 $[G^{.75},G^{.80}]$ 中的二次幂 $W$，用它重新计算 $p_t,D_t$。令 $\mathcal F$ 为整个细格都包含在[粗格并集](3-12-root-strata-axis.md#main) $F$ 中的格号。两种分格都是二进分格。取 $S^{-2}\le\tau\le1$。

**引理 12.749（可接近的质量与须避开的角带）。** 在粗事件 $\mathcal G$ 上，可将物理表原子分出一部分 $\sigma^{\rm near}$，并在 $E_l$ 上标出例外集合 $Z_l$，使得
$$
 \begin{aligned}
 \mathbb E\big[\mathbf1_{\mathcal G}\|\sigma^{\rm near}\|\big]
    &\ll SA\sqrt\tau,\\
 \mathbb E\big[\mathbf1_{\mathcal G}|Z_l|\big]
    &\ll SA/\sqrt\tau .
 \end{aligned}
\tag{1}
$$
这里 $|Z_l|$ 为角带总长度。$\eta\in E_l\setminus Z_l$ 到所有未选原子的角距离至少为 $1/W$。可用 $O(W+G^{o(1)})$ 个区间描述 $Z_l$。

**证明。** 对 $\tau\le z\le G^{.01}$，取 $\beta$ 为 $\mathcal F$ 内 $D_t(W)\le z$ 的所有原子。用[矩形检验](3-12-root-strata-kernel.md#main)、[空间轴估计](3-12-root-strata-axis.md#main)及对 $W$ 的平均，有
$$
 \mathbb E\!\left[\mathbf1_{\mathcal G}
       \sum_{t\in\mathcal F,\ D_t\le z}p_t\right]
 \ll SA\sqrt z+(A^{7/5}+G^{-.1})/z\ll SA\sqrt z .
\tag{2}
$$
最后一步用 $z\ge S^{-2}$ 和 $A^{2/5} S^2=o(1)$。$\mathcal G$ 与 $W$ 的选择无关。按 $z=2^h\tau$ 分层，如[粗带求和](3-12-root-strata-cover.md#main)一样得到
$$
 \mathbb E[\mathbf1_{\mathcal G} Q_\tau(\mathcal F)]\ll SA\sqrt\tau .
\tag{3}
$$
$\sigma^{\rm near}$ 取 (2) 中 $z=\tau$ 的那一部分，得第一式。

## 二　给相邻格留出距离

从 $E_l$ 先删去粗密度大于一的格及其左右各两格。由[全圆覆盖](3-12-root-strata-cover.md#main)及 $\mathbb E Q\ll SA$，所删长度的期望为 $O(SA)$。

令 $\mathcal A$ 为接触余下集合的细格及左右各两格。取 $L=\lfloor W/H\rfloor$。有 $\mathcal A^{+L}\subset\mathcal F$。确实，这些格距 $E_l$ 不超过 $4/H$，所在粗格与一个粗密度至多一的格相距至多三格。由 (2) 的[邻格比较](3-12-root-strata-cover.md#main)，粗密度至多 $4^8<10^8$。端点可一律按半开区间分配。

再删去 $\mathcal A$ 中 $D_t(W)>\tau$ 的格及左右各两格。由[局部覆盖](3-12-root-strata-cover.md#main)和 (3)，这次删去长度在 $\mathcal G$ 上的期望至多
$$
 O\!\left(\frac{SA\sqrt\tau+L^{-7}}{\tau}\right)
 \ll SA/\sqrt\tau .
$$
把两次删去的部分与 $E_l$ 取交，得到 $Z_l$。未删点的本格和相邻格都属于 $\mathcal F$ 且密度不超过 $\tau$，其中所有原子都已选入 $\sigma^{\rm near}$。这证明距离结论。区间数由两层网格及 $E_l$ 的端点数得到。$\square$

两项随门槛的变化相反。门槛减小，可能接触的新增质量减少，须避开的角带却增多。下一节用旧表自身的密度选择门槛。

[§12.470　空间轴](3-12-root-strata-axis.md#main) · [§12.472　保留旧原子](3-12-root-strata-test.md#main)
