# 第十二章 §12.277　完整谱的四次根下界与临界上界

<a id="main"></a>

## 一　有一批检测频带同时留下能量

**完成[定理 12.551](3-12-joint-rule.md#main)的下界证明。** 取[引理 12.554](3-12-joint-probes.md#main)给出的两个素数集合，删去碰撞后各有 $\gg A/\log A$ 项。将两批中数目较少的一批与另一批等量配对，每个频带只用一次。记归一化能量为
$$
 \mathcal E_R(\mathcal S)=
 \frac{\sqrt c}{\pi^2}\sum_{\delta\in\mathcal S}\delta^{-3/2}
 \int_1^2\sqrt t\,\mathbb E|A_\delta|^2\,dt .
$$
由[和差投影下界](3-12-joint-projection.md#main)，对每个足够大的固定 $K$，随后所有充分大的 $R$ 都有
$$
 \mathcal E_R\big([3A/5,9A/10]\big)
 \gg A^{-3/2}\frac A{\log A}
 \gg_\alpha\frac1{\sqrt K\log K},\qquad K\le A<4^L K .
\tag{1}
$$
这里先按记录取条件平均。目标层可按层号选择，不读随机平移。即使被删除的素数随记录变化，整个区间的能量也始终大于上述下界，故可以再对记录平均。

固定一个这样的 $K$，由[全谱展开](3-12-joint-rule.md#formula)得 $\mathscr V_R/N\gg1$。借助[主部偏差](3-12-wind-return.md#read)为 $o(R^{1/4})$，用二范数反三角不等式即得完整计数相对 $\mathcal M$ 的下界。式 (1) 没有断言 $K$ 可任意随 $R$ 同时增长。

<a id="upper"></a>

## 二　同一个素数可以被反复使用

**命题 12.556（允许重复读孔的统一上界）。** 在[一般模型](3-12-joint-rule.md#model)中，若 $\epsilon_a=O(p_r^{-s})$，$s\ge0$ 固定，则
$$
 \mathcal E_R(\tfrac12\mathbb N_{>0})\ll1,\qquad
 \mathcal E_R\big((0,\infty)\setminus\tfrac12\mathbb N_{>0}\big)
 \ll m^{(3-s)/2}.
\tag{2}
$$

**证明。** 若 $\delta=d/2$，将 $kj=b_a d$ 的所有解分成 $j=b_a n,\ kn=d$ 或 $k=b_a h,\ hj=d$，重复时只计一次。第一种固定 $k,n$ 后地址唯一，至多有四列。第二种固定 $h,j$ 后地址为 $\asymp_C Nm\sqrt{h/j}$，只有有界多个块可用。每列系数有界，故 $|A_{d/2}|\ll_C\tau(d)$，由[约数平方可和性](3-12-joint-energy.md#main)得第一式。

其余 $\delta$ 必有 $b_a\nmid j$。减去空间常数一，得到单项振幅界 $O(\min(1,k/K_0))$，其中 $K_0=m^s$。同一个素数可能被许多层选中，不能按素数的重复次数作粗估。取
$$
 X_*=N\sqrt{mK_0},\qquad
 W_X=(X/X_*)^{1/2}+(X_*/X)^{1/2}.
$$
令 $A_{\delta,a}$ 为列 $a$ 在该频带的总贡献。因每个二进层至多四列，$\sum_a W_X^{-1}\ll1$，故
$$
 |A_\delta|^2\ll\sum_a W_X |A_{\delta,a}|^2 .
$$
列内固定 $\delta,k$ 后 $j$ 唯一，不同 $k$ 在 $U$ 上正交。回到逐项平方求和。对固定 $k,j,t$，候选组数
$$
 X\asymp_C N\sqrt{mk/j},\qquad
 W_X\ll_C (k/(jK_0))^{1/4}+(jK_0/k)^{1/4},
$$
仍只有有界多个块。因此第二类归一化能量至多为常数乘
$$
 m^{3/2}\sum_{j,k\ge1}(jk)^{-3/2}\min(1,k/K_0)^2
 \left[(k/(jK_0))^{1/4}+(jK_0/k)^{1/4}\right].
$$
两个 $j$ 级数的指数依次是 $7/4,5/4$。在 $k=K_0$ 两侧求和，两个带权的 $k$ 级数均为 $O(K_0^{-1/2})$。得到 (2)。$\square$

令 $s=3$，两部分均有界。与第一节和全谱展开合起来，即完成定理 12.551 的上界证明。

<a id="scope"></a>

## 三　读数范围

这次的下界覆盖逐列选择任意同量级奇素数、无界正整数绕数、任意相关平移及非均匀的剪切强度。它仍使用两个固定的地址类、每列一个绕数、统一光滑的慢相位、原门槛和双谐波。它没有证明一般保面积映射都受同一下界。

若回到相邻层只共享一个素数的日程，还可以精确判断移动部分在什么条件下超过这条下界。以下两节单独证明这个加强结论。

[§12.276　和与差](3-12-joint-projection.md#main) · [§12.278　移动频带的伙伴](3-12-joint-partners.md#main)
