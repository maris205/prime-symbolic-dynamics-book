# 第十二章 §12.559　轮排如何同时改进整数谱和分数谱

<a id="main"></a>

## 一　实际方差的两端估计

采用 $ad\le P=\lfloor\sqrt S\rfloor$。记
$$
 T_P=\sqrt P\log P\log S,\qquad L_*=P\log S .
$$
前 $l_0$ 轮各支用[筛除重数选出的素数](3-12-sector-joint-table.md#main) $L\asymp L_*$，以后的轮次取一色。

**定理 12.838（实际两部分能量）。** 在本组规定的物理返回上，
$$
 \boxed{\begin{aligned}
 E_{\rm I}&\asymp T_P/L_*, & E_{\rm F}&\asymp T_P L_*,\\
 \mathcal I&\asymp S^{-1/4}\log S, &
 \mathcal F\asymp V_*&\asymp S^{3/4}(\log S)^3 .
 \end{aligned}}
\tag{1}
$$
这里 $V_*=\mathscr V_R/\sqrt R$，$E_{\rm I},E_{\rm F}$ 为[奇分母中心化部分](3-12-sector-joint-integer.md#main)。

**证明。** 由[弧段恒等式](3-12-sector-joint-arc.md#main)和[实际地址上界](3-12-sector-joint-address.md#main)，每个浅轮细类对两项的贡献分别至多为常数乘
$$
 \frac{A_i}{L_*\sqrt{ad}},\qquad
 \frac{A_i L_*}{\sqrt{ad}} .
$$
第二个上界可以直接用全部行。对每对标签先按 $\sum A_i=1$ 求和，再用 $\sum_{ad\le P}(ad)^{-1/2}\asymp\sqrt P\log P$。浅轮有 $O(\log S)$ 轮，深轮贡献合计 $O(S^{-4})$，得所需上界。

反向只用 $P/2<ad\le P$ 和 $1\le l\le\lfloor\log_2\sigma\rfloor$。这些标签的倒平方根和仍有 $\asymp\sqrt P\log P$，轮数仍为 $\asymp\log S$。每轮只取正支一个细类。在整数行 $j=H$，有 $w_H=w_0\asymp1/L_*$。由[连续角阶下界](3-12-sector-joint-variance.md#main)得到第一笔同阶费用。

在分数行，令 $j_0$ 为离 $H/L$ 最近的整数。因为 $L>P\ge d$ 且本次 $L/d\gg\log S$，故 $1\le j_0<C$。单色有 $n_c=H/L+O(1)$ 个扇区，其相邻相位步长距整数至多 $L/(2H)$。由几何和公式，$|W_c(j_0)|\gg1/L$，因为总相位跨度以圈计至多 $1/2+o(1)$，归一化正弦比在此范围有固定正下界。于是
$$
 w_{j_0}\gg L^{-1},\qquad
 (H/j_0)^2\asymp L^2,\qquad
 ad\,\sigma\gg P\sigma\gg L .
$$
再用单行下界，每个细类至少贡献常数乘 $A_i L_*/\sqrt{ad}$。这就是第二笔下界。两笔都在完整高度窗中取得，不依赖对无穷多个理想空间行的外推。

代回[整数行分解](3-12-sector-joint-integer.md#main)。$\sigma\asymp\sqrt S/\log S$，所以 $\sigma^{-2}=o(P^{-1/2}\log P)$，而 $T_P/L_*=P^{-1/2}\log P$ 与未补偿尾部同阶。代入 $P$ 即得 (1)。$\square$

## 二　与原日程放在同一尺度比较

| 方案 | 整数空间能量 | 分数空间能量 |
|---|---:|---:|
| [原四类独立抽样](3-12-odd-scale-rule.md#main)，正方形标签 | $\asymp S^{-2/9}$ | $\asymp S$ |
| 本节的乘积标签与扇区轮排 | $\asymp S^{-1/4}\log S$ | $\asymp S^{3/4}(\log S)^3$ |

两处均用全部前缀，$S\sim(\log b)/16$。两个比值都趋零，但幂次优势很小，不能由此推断在某个可计算高度已经占优。新分数能量还满足 $o(S^{5/6})$。下文核对旧下界的哪项前提被移走，并检验改排颜色是否仍能改善 (1)。

[§12.558　整数补偿](3-12-sector-joint-integer.md#main) · [§12.560　同类方法的限制](3-12-sector-joint-optimal.md#main)
