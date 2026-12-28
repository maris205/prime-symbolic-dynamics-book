# 第十二章 §12.208　按乘积频率重排全谱能量

<a id="main"></a>

## 一　保留所有能在首项相遇的波

对 $y>0$，记 $\mathcal B(y)=\{B:X_B\le y<2X_B\}$。因 $X_B=2^{b-\lfloor\alpha b\rfloor}$，每个二进区间只对应一块或两块。小于一时取空集。令
$$
Y=N\sqrt{ct},\qquad
A_d(t)=\sum_{k\mid d}(-1)^{d/k}
 \sum_{B\in\mathcal B(kY/\sqrt d)}
 C_{B,k}\,e(\Delta_{B,k,d}).
\tag{1}
$$
这里 $C_{B,k}$ 是[公共角的余弦](3-12-joint-scale.md#setup)，$\Delta$ 用[真实驻相值](3-12-joint-poisson.md#main)。$d$ 称为乘积频率，因它是角谐波阶数 $k$ 与格点对偶频率 $j$ 的乘积。

**定理 12.472（全谱首项公式）。** 在[§12.206 的条件](3-12-joint-scale.md#setup)下，允许任意整数绕数 $q_B>0$ 和实标号 $m_B,\eta_B$，有
$$
\boxed{\displaystyle
\frac{\mathscr V_R}{\sqrt R}=
\frac{\sqrt c}{\pi^2}
\sum_{d\ge1}d^{-3/2}\int_1^2\sqrt t\,
 \mathbb E |A_d(t)|^2\,dt +o(1).}
\tag{2}
$$
右侧的主和可随 $R$ 变化。不同 $d$ 的能量相加，同一个 $d$ 的各项须先按符号和相位相加再取模方。$o(1)$ 对绕数、踢动和平移一致。

**证明。** 先作[统一截断](3-12-joint-scale.md#cut)，固定 $H,K$ 后代入[引理 12.471](3-12-joint-poisson.md#main)。以 $A^{H,K}_d$ 表示 (1) 中仅保留这些块和谐波的部分。则
$$
\frac{M_{H,K}}{\sqrt N}=
\frac{\sqrt2}{\pi}(ct)^{1/4}
 \sum_d d^{-3/4}\operatorname{Im}
 \left[e(2N\sqrt{cdt}+1/8)A_d^{H,K}(t)\right]+o_{L^2}(1).
\tag{3}
$$
此时只有有界多个 $d$。每个指示函数的活跃集是一个区间。展开平方，两个不同 $d$ 的和频及差频、同一 $d$ 的和频，都含导数模 $\gg_{H,K} N$ 的相位。由[相位修正式 (8)](3-12-joint-poisson.md#width)，修正的前两阶导数均为 $o_{H,K}(N)$。在各区间交上分部积分一次，所有这些项为 $o(1)$。余弦系数不依赖 $t$ 且模至多一。剩下同一 $d$ 的差频，给出 $\tfrac12\mathbb E |A^{H,K}_d|^2$。这解释了 (2) 的归一化。

令 $\tau(d)$ 为正约数个数。所有截断和完整的系数都满足 $|A_d|\le2\tau(d)$，且
$$
\sum_{d\ge1}\frac{\tau(d)^2}{d^{3/2}}<\infty.
$$
例如用[约数函数的小幂上界](3-12-chain-collisions.md#count)，取幂次小于 $1/4$ 即可。任取固定 $D$，在 $d\le D$ 上所需的 $X_B/N$ 一致有正下界和有限上界。先取大 $D$ 控制级数尾部，再取大 $H$，最后取充分大的 $K$，低频部分便完全保留。由[原谱的二范数上界](3-12-near-floor.md#main)和截断误差 (4)，归一化平方范数的差可任意小。端部余项同样消失。$\square$

<a id="regimes"></a>

## 二　同一个公式中的三种宽度

**推论 12.473（宽度与相干性）。** 若 $0<\alpha<1/3$，(2) 中可将所有 $\Delta$ 置零。若 $\alpha=1/3$，可用[§12.207 式 (8)](3-12-joint-poisson.md#width)的第一项。若 $1/3<\alpha<1/2$，有
$$
\frac{\mathscr V_R}{\sqrt R}=
\frac{\sqrt c}{2\pi^2}
 \sum_{d\ge1}d^{-3/2}\sum_{k\mid d}
 \int_1^2\sqrt t\,|\mathcal B(kY/\sqrt d)|\,dt+o(1).
\tag{4}
$$
这时同一乘积频率下不同项的交叉贡献也离开了首项。

**证明。** 按 (2) 的可和上界，只须看固定 $d$。前两种情形直接用宽度修正。第三种情形考虑同一个 $d$ 中同时活跃的两项 $(B,k),(B',k')$。若 $k'>k$，则 $X_{B'}\ge X_B$。严格大时 $h_{B'}\ge h_B$。相等时可以有两块，但两个宽度至多相差一倍，而 $k'/k<2$。即使 $h_{B'}=h_B/2$，也不能有 $k'h_{B'}=kh_B$。若 $k=k'$ 而块不同，两者宽度相差一倍。由 $k,k'\le d$ 及宽度为二次幂，一律有
$$
|(k'h_{B'})^2-(kh_B)^2|\gg_d N^{2p},\qquad p=\alpha/(1-\alpha).
$$
故差相位的一阶导数模 $\gg_d N^{2p-1}$，二阶导数为 $O_d(N^{2p-1})$。分部积分一次即得交叉项趋零。对角项用 $\mathbb E C_{B,k}^2=1/2$。$\square$

<a id="law"></a>

## 三　下一层怎样接住第一谐波

设前块第一阶与后块第 $a$ 阶相遇。对偶指标必须从 $aj$ 变为 $j$，驻点的有效序号放大到 $a$ 倍。若
$$
q_B=a q_{B'},\qquad m_B=a m_{B'},\qquad
\eta_B\equiv a\eta_{B'}\pmod1,
$$
两个角余弦一致。当 $\alpha<1/3$ 时，首项的相对符号为 $(-1)^{(a-1)j}$。取 $a=2$，奇 $j$ 抵消，偶 $j$ 增强。取奇 $a$ 则同号，须另调平移。这个变换给出了联合重整化的具体内容。它作用于整块求和后的波，不能把每个原始格点也当作已经配对。

[§12.207　驻相展开](3-12-joint-poisson.md#main) · [§12.209　四次根下界](3-12-joint-floor.md#main) · [§12.210　相邻配对](3-12-joint-pair.md#rule)
