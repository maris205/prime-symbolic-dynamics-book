# 第十二章 §12.529　整个整数空间谱的能量可以趋零

<a id="main"></a>

## 一　从关闭到逐轮开启

保留全部整数端。以深度 $l$ 表示已经开启第 $s,s-1,\ldots,l+1$ 轮的奇分母支路，未开启的块使用普通整块。记 $\mathcal I_l$ 为[整数空间模的全部贡献](3-12-odd-scale-rule.md#main)。对 $\mathcal R$ 内的每对指标定义
$$
 W_{ad}=\frac{\sqrt c}{2\pi^2}(ad)^{-3/2}
 \int_1^2\sqrt t\,\mu\left(\sqrt{5ta/(4d)}\right)^2dt .
$$
记 $\mathcal E_{\rm tail}$ 为所有接收端关闭的基准表中，除 $(y,z)=(a,d)\in\mathcal R$ 以外的贡献。

**定理 12.808（全部整数行）。** 一致于 $0\le l\le s$，
$$
 \begin{aligned}
 \mathcal I_l&=\mathcal E_{\rm tail}
 +\sum_{a,d\le N} W_{ad}\!
 \sum_{(i,g)\mapsto(a,d)} A_i^2
 \left[(3/2)^l\int_0^1 J_{M_i'}^2-1\right]
 +o(S^{-2/9}),\\
 \mathcal E_{\rm tail}&\asymp N^{-1/2},\qquad
 \mathcal I_l\asymp N^{-1/2}+(3/2)^l N^4/S^2 .
 \end{aligned}
\tag{1}
$$
特别地，$\mathcal I_0\asymp S^{-2/9}$，而 $\mathcal I_s\asymp(3/2)^sS^{-2/9}$。

**证明。** 基准整块只有两种绕数 $f,1$，短周期一。给定绕数、角阶和空间指标，任一高度最多读取两个物理块。对角阶和空间指标均不超过 $N$ 的波，实际层距只有 $O(\log N)$，故全部属于绕数 $f$ 的区域。其余按 $(kj)^{-3/2}$ 求和得 $O(N^{-1/2})$。反向取角阶一、空间指标 $N+1$ 至 $2N$，每条都有整块读数。普通绕数一因 $f$ 超过角阶截断，不能相遇。此即尾部下界，也说明 $V_{\rm base}\asymp1$。

对 $(a,d)\in\mathcal R$，整数端在 $y=a$ 的总系数为 $\sum_{i,g\mapsto(a,d)}A_i=1$，奇分母端在中心没有读数。由[位置乘子](3-12-odd-scale-table.md#main)，合并目标后仅剩带符号的 $\mu-\mu_b$，其均方为 $O(2^{-b})$。在非零偏移 $n$ 上，[递归和分离](3-12-odd-scale-crt.md#main)表明只剩一个组的 $\widehat U_l(n)$ 乘位置因子与 $A_i$，没有基准读数。两角侧各付余弦平方因子 $1/4$。

所有出现的 $|n|/G\ll D_0/G$。用 $\mu_b$ 的导数界，可在高度积分内把 §12.527 式 (4) 的 $y$ 换为 $a$，误差 $O(2^b D_0/G)$。再把 $\mu_b$ 换回 $\mu$，积分损失 $O(2^{-b})$。这两项即使乘上 $b$ 的固定次幂仍可忽略。由 Parseval，非中心偏移的平方和为 $\int U_l^2-1$，得到 (1) 的主项。这里所有原基准整块在接收层被替换的影响已计入[高空间尾部](3-12-odd-scale-budget.md#main)。

## 二　哪些抽样误差可能同频

奇分母端的整数行误差已由[式 (1)](3-12-odd-scale-budget.md#main)控制。对整数端，先单列 $\pi_i\mid k'$ 的部分，$\pi_i=G_i/G_{i-1}$。对 $j=v$，角阶个数至多常数乘 $1+NG_i v/\pi_i$，实际权重 $\ll N^{3/2}v^{-3}$。由单项方差界，合计每类 $O(A_i N^3(1/G_i+1/\pi_i))$，故所有这类读数按范数相加也可忽略。其余 $y=k'/G_i$ 约分后含 $\pi_i$，不同 $i$ 之间不相遇。同一 $i$ 的整数端各标签共用物理块，同一投影只读其中一块，故块内中心化方差可直接相加。总能量 $\ll S\beta^s+O(b^{-\infty})$。抽样误差与确定读数在平均下正交。其余确定误差按范数估计即可。

最后 $\int J_{M_i'}^2=(151/140)M_i'+O(1)$，见[卷积常数](3-12-moving-receivers-energy.md#main)。由[式 (3)](3-12-odd-scale-plan.md#main)及 $\sum_{a,d\le N}W_{ad}\asymp1$ 得 (1)。取 $N\asymp S^{4/9}$ 是为了平衡尾部与余波两项。$\square$

## 三　为什么它也覆盖了先前的奇数行检验

在[提前检验](3-12-moving-receivers-cover.md#main)的每个单块早层，主绕数都是 $f$。检验要求 $z=j/M_0$，其中 $j$ 为奇数。所有新支路的 $z$ 都是整数或既约分母为 $C$ 的分数，且 $\gcd(C,M_0)=1$。因此进入检验的只可能是整数行。不同提前位置的 $\delta$ 区间互不相交，故这些检验的合计贡献至多为 $\mathcal I_0$，已经趋零。这是对实际角阶、全部允许偏移和整个检验空间区间的估计。

[§12.528　误差](3-12-odd-scale-budget.md#main) · [§12.530　分数空间谱](3-12-odd-scale-fraction.md#main)
