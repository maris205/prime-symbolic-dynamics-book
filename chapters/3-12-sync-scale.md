# 第十二章 §12.330　共同素因子的尺度有多少个

<a id="setup"></a>

## 一　只数不同的二进尺度

对[定理 12.603](3-12-sync-rule.md#main)中同一组 $r,m,q$，取所有满足
$$
 1<d\mid\gcd(q,M_m),\qquad m-r\ge\tfrac12\log_2 d
$$
的因子。对记录忽略零概率事件。将 $g=\lfloor\log_2 d\rfloor$ 去重后得到 $\mathcal G_z$，记
$$
 P(z)=\sum_{g\in\mathcal G_z}g^{-1},\qquad
 S(z)=\sum_{g\in\mathcal G_z}g^{-2/3}.
\tag{1}
$$
这里 $q$ 表示早层绕数。实际命中时它就是 $f$。对固定 $D$，由[位置关系](3-12-sync-divisors.md#cost)知 $h\ge\log_2 d-O_D(1)$，且 $d>1$ 时最小的筛孔已经趋于无穷。因此所有实际 $g$ 均已计入。层截断给出 $|m-z|\ll\sqrt z$，$A\le z$ 给出 $|r-z|\ll\log z$。这解释了为什么集合的定义只用高度附近的日程。

由增长记忆的原假设，一致地有
$$
 \log_2 z\le g\le o(\sqrt z),\qquad S(z)=o(z^{1/6}).
\tag{2}
$$
上界用 $\log M_m\ll L_m\log z$。第二式甚至允许每个整数尺度都出现。下界用 $p_j\sim j\log j$，因为所有相关素数的下标是 $z+O(z^{0.51})$。

<a id="main"></a>

## 二　一个素因子数只占常数个尺度

**引理 12.609（尺度计数）。** 固定 $0<\theta\le19/40$。若 $I=I(z)\le z^\theta$，则
$$
 P(z)\ll\frac{\log(2+I)}{\log z},\qquad
 S(z)\ll\frac{I^{1/3}}{(\log z)^{2/3}} .
\tag{3}
$$
即使不限制 $I$，$g<4\log_2 z$ 的尺度数仍为 $O(1)$。

**证明。** 若 $d$ 有 $i$ 个素因子，则 $\log_2 d\ge i\log_2 z$，所以按[共同因子及层距限制](3-12-sync-rule.md#main)有 $i\le I$。下面只对 $i\le z^\theta$ 估计乘积的相对宽度。

令 $x=p_{\lfloor z\rfloor}$。用 [Alweiss 与 Luo 推论 1.2](https://arxiv.org/pdf/1707.05437#page=4)，对充分大 $y$，区间 $[y-y^{21/40},y]$ 至少有 $\gg y^{21/40}/(\log y)^k$ 个素数，其中 $k$ 固定。这只用到该推论所计相邻素数对的较小端点。取 $y=x$ 和 $y=x+2x^{21/40}$，两侧素数数目都超过 $3z^{0.51}$。故对所需下标一致有
$$
 \log_2 p_j=\log_2 x+O(x^{-19/40}),\qquad
 \log_2 d=i\log_2 x+o(1).
\tag{4}
$$
第二式使用 $z^\theta x^{-19/40}=o(1)$，包括端点处的 $x\sim z\log z$。于是每个 $i$ 至多给出两个相邻整数 $g$，且 $g\asymp i\log z$。分别求和 $i^{-1}$ 和 $i^{-2/3}$ 即得 (3)。当 $g<4\log_2 z$ 时 $i$ 有绝对上界，只对这些 $i$ 用 (4) 即可。$\square$

(4) 是唯一需要短区间结果的地方。对于对数幂级的 $I$，也可用 [Axler 引述的第 $j$ 个素数的渐近展开，式 (1.2)](https://cs.uwaterloo.ca/journals/JIS/VOL22/Axler/axler17.pdf#page=1)，将展开阶数取得比该对数幂大两阶。在 $|j-z|\le2z^{0.51}$ 上，显式主项的相对变化为 $O(z^{-0.49})$，误差乘 $I$ 仍趋零。

[§12.329　块内界](3-12-sync-block.md#main) · [§12.331　逐窗下界](3-12-sync-floor.md#main)
