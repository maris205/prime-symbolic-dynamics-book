# 第十二章 §12.530　同一个奇分母跨越许多前缀，能接走多少抽样涨落

<a id="main"></a>

## 一　相同空间比还需要相同角频率

**定理 12.809（共享分母的分数代价）。** 在本组的全部奇分母支路开启时，任意保持[块内联合律](3-12-odd-scale-table.md#main)的跨块耦合都满足
$$
 \mathcal F\asymp S .
\tag{1}
$$
更精确地，所有分数行的中心化能量与把不同物理块独立时的值相差 $O(b^{-\infty})$。

**证明。** 理想活动表只有整数空间行。分数行上只须计低空间中心化项，其他误差由[命题 12.807](3-12-odd-scale-budget.md#main)控制。若 $C\nmid j$，则 $z=j/C$ 的既约分母为 $C$，不同 $g,l,\epsilon$ 之间不相遇。相同 $C$ 的两端若用 $G_{i_1}\mid G_{i_2}$，$i_1<i_2$，则角阶必须满足
$$
 k_2=(G_{i_2}/G_{i_1})k_1 .
\tag{2}
$$
所以在较长前缀上，必须 $\pi_{i_2}\mid k_2$。对每个前缀先去掉这类角阶。固定 $j$，实际 $k'\asymp(a/d)G_i j/C^2$，读数方差 $\ll A_i/G_i$，谱权 $\ll N^{3/2}(C/j)^3$。去掉的单类能量至多为
$$
 \ll\frac{A_i}{G_i}\sum_{j\ge1}
 N^{3/2}(C/j)^3\left(1+\frac{NG_i j}{C^2\pi_i}\right)
 \ll A_i N^{5/2}\left(C^3/G_i+C/\pi_i\right).
\tag{3}
$$
因 $C\le 2^{b/2+1}$、$\pi_i=2^{b+o(b)}$，这些项即使按所有类的范数相加也为 $O(b^{-\infty})$。剩下的投影在不同前缀间不相遇。同一前缀同一 $C$ 只读一块，故剩余能量与独立时一致。由[地址估计](3-12-odd-scale-budget.md#main)按深度求几何和，上界为 $\ll\sum_{i,g}H_i^{-1}=S$。加回 (3) 即得所述差值界。

## 二　在实际地址上保留一整片分数行

只须在独立情形证明下界。每组取第一轮正支一个细类。写 $G=G_i,\ M=M_i',\ C=C_{g,1}^+$，令
$$
 X=1/(64S_{ad}),\quad \lambda=\sqrt{a/d},\qquad
 \frac{G\lambda X}{C}\le k'\le1.01\frac{G\lambda X}{C},\qquad
 \frac{CX}{\lambda}\le j\le1.01\frac{CX}{\lambda},\quad C\nmid j .
\tag{4}
$$
在 $1\le t\le2$ 内，地址与 $2^r(G/C)w_0$ 的比值介于 $1/\sqrt{1.01}$ 和 $\sqrt{2.02}$，故始终恰读一块。两区间长度均趋于无穷，排除 $C\mid j$ 后仍有 $\asymp GX^2$ 对指标。每项权重 $\asymp X^{-3}$。

在这条支路，包络是 $B_C(\eta)=J_M(DP\eta/C)$，上确界 $O(M)$，导数绝对积分 $G^{o(1)}$。选不超过 $\epsilon_0 k'/M$ 的最大二次幂 $L_0$，$\epsilon_0$ 充分小。因 $k'/K\ll X/\sqrt{ad}=o(1)$，对密度的分位段在 $k',k'\pm K$ 分部积分，得到
$$
 \|E_{L_0}g\|_2^2\le\|E_{L_0}g\|_1
 \ll(L_0 M+G^{o(1)})/k'<1/2 .
$$
这里 $g(v)=e(k'F^{-1}(v))$，$F$ 为该类相位分布函数，$E_{L_0}$ 取等长分位段平均。由[随机树的正交性](3-12-recursive-lobes-sampling.md#haar)，每个长度 $L_0$ 的对齐编号段的单位 Haar 系数均方至少为 $1/2$。

该类列数 $\asymp A_iG$，列概率 $O(A_i)$，循环偏差 $O(b)$。有
$$
 \frac{L_0}{A_iG}\ll\frac{\lambda S_{ad}}{C}=o(1),\qquad
 \frac{jL_0}{A_iG}\asymp
 \frac{\epsilon_0 X^2}{A_i M}\asymp\frac{\epsilon_0}{64^2}.
$$
因此[列跨度与短弧投影](3-12-recursive-lobes-lower.md#phase)的证明一致适用。具体地，至少固定比例的完整段跨度 $O(L_0/A_i)$，前后半对应列的间距 $\gg L_0/A_i$。短弧上的切向差同号，空间权的 Haar 内积模方 $\gg_{\epsilon_0} L_0$。对这些段求和并除以 $G^2$，每项方差 $\gg A_i/G$。公共相位不改变单类模方。

把 (4) 的指标和谱权乘回，每组至少贡献常数乘 $A_i/X\asymp1/H_i$。对全部组求和即得 (1)。$\square$

由[整数谱公式](3-12-odd-scale-integer.md#main)，关闭奇分母支路时只剩整数行，全部开启后 $\mathcal I_0=o(1)$ 而 $\mathcal F\asymp S$。这就证明了[定理 12.803](3-12-odd-scale-rule.md#main)。本定理依赖每块的抽样律。若允许重做块内振幅，把能量主动集中到 (2) 的倍数上，单项方差估计未必成立。

## 三　位置加权的必要预算也实际用到了

本组还有
$$
 \mathscr D\asymp S ,
\tag{5}
$$
其中 $\mathscr D$ 是[第 12.519 节式 (3)](3-12-moving-receivers-weight.md#main)的后层原权重按层距加权之和。上界由逐块界和 $\log b\asymp S$ 得到。为证下界，固定每组第一轮正支的一块，对原权重使用 (4) 的长方形，分别把角阶区间乘 $2^{-t}$，把空间指标区间乘 $2^t$，其中 $0\le t\le\lfloor H_i/3\rfloor$ 为整数。此处在块内位置积分，不施加实际驻相地址限制。

这些长方形互不相交，$k'\ge G^{2/3-o(1)}$，$j\le G^{1/3+o(1)}<G/2$，正好都在原权重内。每档 $k'j/G$、指标对数目以及 $jL_0/(A_iG)$ 的量级不变，$L_0$ 按各自的新角阶重选，仍远大于 $b$。因而上述分位段和短弧下界逐档成立。对位置积分时，公共平移只改变单类相位。由块内独立性和角侧正交，每档为这个绕数的原权重贡献 $\gg1/H_i$，合计 $\gg1$。

该支路的 $q=fC/G_i$ 不整除 $f$，层距为 $H_i-g+O(\log N)$，在 $\mathscr D$ 的求和范围内。各组所选块互异，再按层距收费并相加，得到 $\sum_{i,g}1/H_i=S$ 的下界。因此本次确实用到了发散的加权预算，仍然有 (1) 的分数模代价。

[§12.529　全部整数行](3-12-odd-scale-integer.md#main) · [§12.531　共有素因子](3-12-odd-scale-filter.md#main)
