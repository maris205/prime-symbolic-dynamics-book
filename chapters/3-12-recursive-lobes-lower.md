# 第十二章 §12.433　其他空间模确实接走了能量

<a id="main"></a>

## 一　找到一段一定会出现的抽样方差

[上界](3-12-recursive-lobes-upper.md#main)中出现 $\theta^{-1/2}$。为判断这个因子是否只是估计损失，每组只取 $l=1$ 的正支、$\sigma=+1$ 的细类。它用 $C=C_1^+$，$a=G/C$，$K=(G+d_1)/C$，密度
$$
 \rho(u)=B(u)(1+\cos(2\pi K u)),\qquad
 B(u)=J_m((P/C)u).
$$
$B$ 的平均为一，$\|B\|_\infty\ll m$，$\int|B'|\le G^{o(1)}$，后两条由[核定义与次数](3-12-recursive-lobes-product.md#main)得到。

**定理 12.712（独立分层抽样的匹配下界）。** 对[本文的两次随机化](3-12-recursive-lobes-sampling.md#main)，有
$$
 \mathcal R\gg\theta^{-1/2}.
\tag{1}
$$
只用所选细类及一侧就够，所选波满足 $k/a\asymp\sqrt\theta$ 和 $j/C\asymp\sqrt\theta$，且 $j<C/2$。它们不属于第一阶投影。

**证明。** 取 $X=\sqrt\theta/64$。在每组的这条支路，只取
$$
 aX\le k\le 1.01aX,\qquad
 CX\le j\le1.01CX .
\tag{2}
$$
两个区间长度均趋于无穷，因为 $C\gg2^{b/4}$，$X\gg1/\log b$。短表指标 $j$ 换回物理指标为 $jM_{\rm phys}/G$，角阶和空间指标的对数都是 $O(b^{46})$，仍在原截断内。对所有 $1\le t\le2$，
$$
 1<\sqrt{\frac{5t}{4}\frac{k/a}{j/C}}<2.
$$
故本端两块中恰有一块的地址有效。下面的界在两块都成立。

<a id="variance"></a>

## 二　长度合适的 Haar 系数有正方差

取固定的充分小常数 $\epsilon>0$，令 $L$ 是不超过 $\epsilon aX/m$ 的最大二次幂。它趋于无穷。分位数变量上的函数 $g(v)=e(k F^{-1}(v))$ 满足 $|g|=1$。设 $E_Lg$ 为它在 $L$ 个等长小区间上的分段平均，则
$$
 \|E_Lg\|_2^2\le\|E_Lg\|_1
  =\sum_{I}\left|\int_{I} e(ku)\rho(u)\,du\right|
 \ll \frac{Lm+\int|B'|}{k}<1/2 .
\tag{3}
$$
这里 $I$ 是相位圆上相邻的等质量区间。将余弦拆开，在频率 $k,k\pm K$ 分部积分，三者模都 $\gg k$。每个区间付出 $O(m/k)$ 的端点误差，导数只积分一次。于是 (3) 对全组一致。

对于任一长度 $L$ 的对齐二进编号段，固定输入置换及决定输出前 $\log_2 L$ 位的硬币。每个小区间内剩一个条件独立的均匀点。用该段单位 Haar 向量作权，所有权重模都是 $1/\sqrt L$，故条件方差恰为 $1-\|E_Lg\|_2^2$。从而每个这种长度的 Haar 系数均方至少 $1/2$。这里的条件方差只使用分位数区间中的独立余位。解除输入置换的条件后，不同 Haar 系数的二阶矩[彼此正交](3-12-recursive-lobes-sampling.md#haar)。

<a id="phase"></a>

## 三　空间权重能看见这些系数

按顺序记细类占据的列为 $v_0<v_1<\cdots<v_{n-1}$，$n=AG+O(b)$。该类列概率是 $A(1+\cos(2\pi C(v+1/2)/G))$，至多 $2A$。用不重叠、长度 $L$ 的对齐编号段分割，舍去末尾不足一段的部分。因
$$
 \frac{L}{AG}\asymp\frac{\epsilon X}{C\theta}=o(1),
$$
完整段数 $\sim n/L$。所有段的列跨度总和不超过 $G$，所以至少一半的段跨度至多 $4L/A$。又由计数上界 $2A$ 及区间偏差 $O(b)=o(L)$，每一段内前半与后半对应两列都相距至少 $L/(8A)$。

现在将 $a_t=e(-jv_t/G)$ 在 $t\ge n$ 补零。对每个上述短跨度段 $Q$，全段所转的圈数至多 $4jL/(AG)$。由 (2) 和 $mA\sim\theta$，
$$
 \frac{jL}{AG}\asymp\frac{\epsilon X^2}{\theta}=\frac{\epsilon}{64^2}.
$$
故可将全段旋转到零附近的一小段圆弧，使沿切线的投影单调，且对圈数的导数绝对值有正下界。每对列的投影差同号，模至少为 $c jL/(AG)$。于是
$$
 |\langle a,h_Q\rangle|^2\gg L\left(\frac{jL}{AG}\right)^2
 \gg_\epsilon L .
$$
对至少常数乘 $n/L$ 个段求和，以 (3) 和正交性得
$$
 \mathbb E|\widehat Z_k(j)|^2\gg AG/G^2=A/G .
\tag{4}
$$

## 四　按原权重计费

(2) 提供 $\asymp GX^2$ 个不同的 $(k,j)$，且 $(kj/G)^{-3/2}\asymp X^{-3}$。由 (4)，计入地址、余弦和高度积分后单组贡献 $\gg A/X$。不同细类在面积平均下独立，故这些中心化项与其他细类没有负协方差。按组相加用 $\sum A=1$ 得 (1)。$\square$

下界使用了输入置换给出的 Haar 正交性，也使用了各细类独立。改变这些关联后，不能直接沿用 (4) 或最后的跨类求和。

[§12.432　上界](3-12-recursive-lobes-upper.md#main) · [§12.434　权衡](3-12-recursive-lobes-trade.md#main)
