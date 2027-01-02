# 第十二章 §12.522　共享分母可以覆盖多少层距

<a id="main"></a>

## 一　把分母的大小按筛孔尺度取余

很多层可以共用同一个素数 $C$。也可以让它们选择不同的 $C$，只要求大小相近。这种共享会不会使[定理 12.799](3-12-moving-receivers-weight.md#main)中的加权原权重充分分散？

保留该定理的早层条件 $q\mid f$。对后层任一 $q\nmid f$，约分
$$
 f/q=D/C,\qquad (D,C)=1,\qquad D\mid f .
$$
这里 $C=q/\gcd(q,f)$ 可以是合数。写 $\Lambda=\log_2 p_r\sim b$，把所有 $\log_2 C$ 按周期 $\Lambda$ 投到长度 $\Lambda$ 的圆上。只计 $r\le m\le r+D_{\max}$ 中可能出现的分母。令 $K_b$ 为覆盖这些点所需的最少单位长圆弧数，无点时取零。覆盖须对几乎所有记录同时有效，可随 $b$ 改变。只知道每份记录各自能用几段弧，不能直接把下面的期望按块估计。

**推论 12.802（分母尺度的必要条件）。** 存在只依赖固定模型参数与逐块原权重界的正常数 $c_1,c_2$，使
$$
 \boxed{V_*\ge c_1\,2^{-c_2\min\{K_b,\log(2b)\}}.}
\tag{1}
$$
因此即使用遍所有允许的物理层距，只要分母的二对数按 $\Lambda$ 取余后落在固定个数的单位弧内，仍有四次根下界。

若进一步存在固定 $0<\epsilon<1/2$，使每个分母都满足
$$
 \operatorname{dist}(\log_2 C,\Lambda\mathbb Z)\ge\epsilon\Lambda ,
\tag{2}
$$
那么沿任何 $V_*\to0$ 的子列都必须有
$$
 K_b\gg_\epsilon b/\log(2b).
\tag{3}
$$

## 二　每一档分母只能在相隔约一个筛孔的位置出现

**证明。** 固定[候选集](3-12-moving-receivers-cover.md#main) $\mathcal C_s$ 和 $h=h_s$。写 $f/q_s=2^{e_s}d_s$，$d_s\mid K_*$。由二指数相等，$C$ 为奇数，$D=2^{e_s}d$，$d\mid K_*$。所以
$$
 A=q_s/q=d/(d_s C),\qquad
 \log_2 A=l\Lambda-\log_2 C+o(1),\qquad
 l=\omega_0(d)-\omega_0(d_s).
\tag{4}
$$
其中 $\omega_0$ 计不同素因子数。误差由[前缀子积估计](3-12-integer-growth-grid.md#main)给出，对记录和列一致。实际位置条件又给出 $|m-r+h-\log_2 A|\le 2$。

给定单位弧的一个实中心 $x$，所有可能的整数层距 $n=m-r+h$ 都满足
$$
 h\le n\le D_{\max}+h,\qquad
 |n-(a\Lambda-x)|\le 3\quad\text{对某个 }a\in\mathbb Z .
\tag{5}
$$
每个中心至多容纳七个整数。第一个可能的区间对 $\sum 1/n$ 贡献 $O(1/h)$，随后各区间从该区间起至少每步前进 $\Lambda$，共有 $O(b^{43})$ 个，故余项合计 $O(\log(2b)/b)$。在 (2) 下选用与分母集合相交的弧即可，第一段也从 $\gg_\epsilon b$ 起步。

这些候选层在对记录取期望之前已固定。于每个候选物理块先合计全部绕数的权重，再用[式 (2) 的逐块界](3-12-moving-receivers-weight.md#main)，得到
$$
 D_s\ll B_* K_b\left(\frac1h+\frac{\log(2b)}b\right).
\tag{6}
$$
在 (2) 下可删去 $1/h$，常数允许依赖 $\epsilon$。

当 $K_b\le\log(2b)$，从允许的单块早层中取 $h$ 在 $A_0(1+K_b)$ 与 $A_0(1+K_b)+4$ 之间，其中 $A_0$ 为充分大的固定数。对充分大 $b$，$h\le b/2$，且 (6) 使[多窗下界](3-12-moving-receivers-guard.md#main)中的 $C_0 D_s\le c_0/2$。仅用这一项就有 $V_*+O(r^{-10})\gg 2^{-h}$。此处 $h=O(\log b)$，故可吸收误差。当 $K_b>\log(2b)$，直接用定理 12.799 的幂次下界。合起来即 (1)。

若有 (2)，取一个固定的允许位置 $h$。沿 $V_*\to0$ 的子列，命题 12.801 要求 $D_s\gg1$。结合改进后的 (6) 即得 (3)。$\square$

## 三　分母个数与分母大小的区别

- 本次 $C\in(2^{b/3},2^{b/3+1})$，故 $K_b=1$。即使该区间中所有素数都参与，仍然只占一档。
- 若容许 $C$ 落在很多区间 $[T p_r^a,2T p_r^a]$ 内，$a$ 为不同整数，取余后也只占一档。
- 若 $\log_2 C$ 遍历 $[b/4,b/2]$ 中间距二的许多位置，可能有 $K_b\asymp b$。这时 (3) 允许这些位置，是否能共同消去奇数行仍需另证。

[§12.521　多窗下界](3-12-moving-receivers-guard.md#main) · [§12.523　下一步](3-12-moving-receivers-limits.md#main)
