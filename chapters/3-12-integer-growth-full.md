# 第十二章 §12.497　整条倍角射线变小以后，完整谱有多大

<a id="main"></a>

## 一　按组算出主项

**定理 12.777（完整方差与分组）。** 对[双向列角构造](3-12-integer-growth-packet.md#main)，设 $Z_\infty=\sum_{N=1,2,4,\ldots} W_N^{1/3}<\infty$，则
$$
 V_*=(151/140+o(1))C_c\sum_{N\in\mathcal N}\frac{W_N}{\kappa_N^2}
     \sim\frac{151}{140}\,C_c\,\frac{Z_\infty^3}{\kappa^2}.
\tag{1}
$$
在保持[第 12.494 节式 (2)](3-12-integer-growth-packet.md#main)的 $p_i,m_i$ 选法并满足下列一致误差估计的分组中，按 $W_N^{1/3}$ 分配使所列主项渐近最小。

**证明。** 对每个前缀记 $a=G_i$，短表空间指标为 $j$，$x=j/a$。由地址条件 $k/x\asymp a^2$，即 $k\asymp aj$。在 $0<x<1/2$，低角阶 $k\le2m_i$ 不出现。对 $k=na+v$、$|v|\le 2m_i-2$，先把倾斜因子换成 $e(\tau\sigma n x_s)$。按[逐块估计](3-12-integer-growth-budget.md#main)，替换误差合计的谱范数为 $O(b^{-\infty})$。主项只有 $j=n$，即 $z=n$，$y=n+v/a$。此时 $w=\sqrt{5ty/(4n)}$ 在整个高度窗内都属于 $(1,2)$，每对块恰读一次。由[角系数](3-12-integer-growth-ray.md#main)，单前缀两侧振幅分别为
$$
 -(-1)^n\,\frac{p_i}{4N}\widehat J_{m_i}(v)\,e(\tau y\theta_r(w,V_0)).
\tag{2}
$$
非零 $v$ 的绝对值小于最小筛孔，故 $y$ 的既约分母为 $G_i$。不同前缀的这些主项不相遇，也不碰到目标或绕数一背景。零偏移则按组抵消。

保留双侧、余弦因子和高度积分后，用 $(ny)^{-3/2}=n^{-3}(1+O(m_i/a))$。由 Parseval 和[平方包络常数](3-12-recursive-lobes-product.md#constant)，每组全部非中心主项贡献为
$$
 \begin{aligned}
 &(1+o(1))C_c\sum_{n=N}^{2N-1}n^{-3}
 \sum_{i\in\mathcal I_N}\left(\frac{p_i}{4N}\right)^2
             \left(\int J_{m_i}^2-1\right)\\
 &\hspace{12mm}=(151/140+o(1))C_c\, W_N/\kappa_N^2 .
 \end{aligned}
$$
这里 $\min_i m_i\to\infty$，且 $\sum_{i\in\mathcal I_N}m_i/(\kappa_N H_i)^2\sim N/\kappa_N^2$。

## 二　补齐其余所有空间模

保留目标、其余全部恢复成普通块时，谱范数有界。目标的每个角阶和整数空间频率只多一个单位相位，可直接用 $\sum_{k,j\ge1}(kj)^{-3/2}<\infty$。普通块用[常数表求和](3-12-mixed-network-noise.md#background)。以下在共同截断内核对改变的部分。虽然读到的位置会随 $j$ 改变，同块同绕数的目标平移只产生全列共同的单位因子。先取掉该因子，再对空间指标使用 Parseval 和短和估计。

1. $x\ge1/2$ 时 $k\gg a^2$。每阶按空间周期 Parseval 后，全部 $x^{-3/2}$ 加权和 $O(1)$，再对角阶求尾和是 $O(1/a)$。这也控制从普通背景中扣掉的列。
2. $0<x<1/2$ 时 $k\gg a$。按[舍入估计](3-12-integer-growth-budget.md#main)，每阶空间代价 $O(N^2\sqrt{p_i})$，实际角阶尾再乘 $O(a^{-1/2})$。扣除普通活动列时概率为空间常数，只剩同样受控的舍入偏差。前两项按范数加遍各块仍是 $O(b^{-\infty})$。
3. 对中心化项，每个 $(k,j)$ 的均方 $\ll p_i/a$。给定 $j$，有 $O(aj)$ 个候选角阶，每项权重 $O(j^{-3})$。于是单块总贡献 $\ll p_i\sum_{j\ge1}j^{-2}\ll p_i$。同一角侧的单块内，$(\omega,\delta)$ 唯一确定 $k,j$。不同块、不同类的中心化项在给定 $V_0$ 后独立且均值为零。合计 $O(\sum_i p_i)=O(L)=o(\kappa^{-2})$。

所有这些余项的范数合计为 $o(1/\kappa)$。这一步包括可能命中其他前缀主项的抽样误差。去宽度和截尾仍按[完整展开](3-12-integer-growth-lift.md#main)处理，得到 (1) 首式。

最后 Hölder 给出
$$
 \left(\sum_N W_N^{1/3}\right)^3
 \le\left(\sum_N W_N/\kappa_N^2\right)\left(\sum_N\kappa_N\right)^2 .
$$
由[分组比例](3-12-integer-growth-packet.md#main)一致达到渐近等号，证明完成。$\square$

系数 $151/140$ 依赖选用的包络。[第三倍角下界](3-12-integer-growth-cost.md#main)和 (1) 匹配的是阶数，没有求出所有可能返回的最佳常数。

[§12.496　中心](3-12-integer-growth-ray.md#main) · [§12.498　与旧网络合用](3-12-integer-growth-limits.md#main)
