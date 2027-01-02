# 第十二章 §12.504　两个中心和两段邻波同时核算

<a id="main"></a>

## 一　把同频读数全部合并

令 $\Theta_h=\sum_\lambda A_\lambda\theta_{\lambda,h}$。目标、整数端和接收端共用位置函数 $\vartheta_r$。给定同一投影和 $t$，它们的平移因子均为 $e(\tau y\vartheta_r(w,V_0))$。故作相消或模方计算时均可去掉。

**定理 12.784（联合邻带）。** 对 $h=1,3$，有
$$
 \mathcal P_h=(151/140+o(1))\,C_c h^{-3}\Theta_h .
\tag{1}
$$
中心合计能量为 $O(b^{-\infty})$。即使不同物理块的抽样结果完全相关，这两式仍成立，只要各块内的联合律不变。

**证明。** 理想读数按[递归式](3-12-joint-modes-grid.md#main)从后向前相加。在第 $h$ 阶每组只剩
$$
 z=h,\qquad y=h(1+vP/G_i),\qquad
 A_\lambda\widehat J_{m_h}(v),\qquad |v|\le2m_h-2.
\tag{2}
$$
所有中间频率和 (2) 均处在所取邻带内，$w\in(1,2)$。中心 $\sum_\lambda A_\lambda=1$ 恰消去目标的 $(-1)^h=-1$。非零 $v$ 处，$h|v|$ 小于所有筛孔，$P$ 与它们互素，故既约分母为 $G_i$。同一 $i$ 的不同组的 $P$ 两两互素且大于一切 $|v|$，故不同组的这些余项互不重合。不同 $h$ 则由 $z$ 分离。

恢复两侧余弦的 $1/4$ 和高度积分。支撑内 $(hy)^{-3/2}=h^{-3}(1+O(b^{-\infty}))$。由 Parseval 和[平方包络常数](3-12-recursive-lobes-product.md#constant)，理想贡献为
$$
 (1+o(1))C_c h^{-3}\sum_\lambda A_\lambda^2
       \left(\int J_{m_h}^2-1\right)
 =(151/140+o(1))C_c h^{-3}\Theta_h .
$$
取整损失 $\ll\max A_\lambda=o(S^{-2})$。

## 二　任意跨块相关下，哪些随机读数可能相遇

下面把 $z$ 为正整数的全部中心化读数一起估计。[确定误差](3-12-joint-modes-budget.md#main)已为 $O(b^{-\infty})$。对一个非整数接收标签，$z=v$ 要求 $j=Cv$，$k\asymp av$，谱权 $\asymp v^{-3}$。按[任意权重方差界](3-12-recursive-lobes-sampling.md#main)，每项的均方 $\ll A/G$。所以每类的总贡献
$$
 \ll\sum_{v\ge1}v^{-3}(1+av)A/G\ll A/C .
$$
因 $C\gg 2^{b/4}$，即使把范数直接相加仍可忽略。

整数端 $C=1$。取 $\pi_i=G_i/G_{i-1}$。在 $\pi_i\mid k$ 的项上，上式的角阶个数改为 $O(1+G_i v/\pi_i)$，故代价 $\ll A/\pi_i$。其余项的 $y=k/G_i$ 的既约分母含 $\pi_i$，与更早前缀分离。同一前缀同绕数的全部细类在每个给定地址只读一个块，故可用块内条件独立。由[地址上界](3-12-joint-modes-budget.md#main)，余下的中心化能量至多为
$$
 O\left(\beta_0^s\sum_\lambda A_\lambda/\sqrt{\theta_{\lambda,-}}\right)
 +O(b^{-\infty})\ll S\beta_0^s .
$$
这里 $\theta_{\lambda,-}=\min_h\theta_{\lambda,h}$。因 $s\ge48\log b$，上界比 $S$ 的每个固定负幂还小，足以得到 (1)。若仅取精确中心，$k=hG_i$，已经包含在整除项内，故给出更小的 $O(b^{-\infty})$。$\square$

要把 (1) 用到完整方差，还须计算 $C\nmid j$ 的部分。它们全都避开刚才的平方和。

[§12.503　预算](3-12-joint-modes-budget.md#main) · [§12.505　分数空间模](3-12-joint-modes-fraction.md#main)
