# 第十二章 §12.300　同一条波穿过任意多层

<a id="main"></a>

## 一　把相邻配对延长

[两层配对](3-12-long-memory-pair.md#main)有界绕数商的性质限制了相遇距离。现在让商也增长。取 $0<\alpha<1/3$，沿用[增长记忆](3-12-long-memory-rule.md#model)，只改变标签、绕数和平移的读法。

**定理 12.579（长链的定向抵消与末层代价）。** 存在一套预定日程，依次使用长度 $d+1\to\infty$ 的连续筛层段，$d$ 为奇数。每行角度均匀。每段有一个 $\delta\asymp1$ 和一个高度窗 $R_0$，使该段每层首块都在此频带相遇。对整窗 $1\le t\le2$，各项的角二范数有统一正下界，相邻项的归一化实内积一致趋于 $-1$，该段在指定公共角频率上的合振幅却一致趋零。另一方面，取 $R_1=2^dR_0$，有
$$
 \boxed{\displaystyle
 \frac{\mathscr V_{R_1}}{\sqrt{R_1}}\gg2^{3d/2}.}
\tag{1}
$$
因此，甚至能让一整段在选定频带上相消的日程，也可能使完整方差在另一列窗上增大。

<a id="construction"></a>

## 二　由共同筛孔安排地址与相位

**证明。** 从充分大层 $r$ 开始，取满足 $2d+2\le L_{r+i}$ 对 $0\le i\le d$ 均成立的最大正奇数 $d$，用完这段后从 $r+d+1$ 再开始。由 $L_r\to\infty$，段长趋于无穷，且 $d\le L_r/2$。取
$$
 b=\gcd(M_r,\ldots,M_{r+d}),\qquad X_i=2^{r+i}.
$$
$b$ 至少包含 $p_{r-d},\ldots,p_r$，为奇数，且 $\log b=o(\sqrt r)$。在区间
$$
 b/(4\cdot2^d)\le j_*\le b/(3\cdot2^d)
$$
中选最小的与 $b$ 互素的整数。它存在，因为长 $W=b/(12\cdot2^d)$ 的区间中，不能取的数至多 $W\sum_{l\mid b,\ l\ {\rm prime}}1/l+O(L_r)=o(W)$。这里每个素因子均为 $\asymp p_r$，而 $b\ge(p_r/2)^{d+1}$。

令
$$
 j_i=2^{d-i}j_*,\quad x_i=j_i/b,\quad
 k_i=2^i,\quad \delta=2^d j_*/b\in[1/4,1/3].
\tag{2}
$$
每个 $j_i$ 在模 $b$ 下可逆。选 $a_i\bmod b$ 使
$$
 \left\|(a_i+1/2)x_i-i/2\right\|_{\mathbb R/\mathbb Z}
 \le 1/(2b).
\tag{3}
$$
这是在间距 $1/b$ 的圆周网格上取最近点。令 $H_1(y)=\mathbf1_{0\le y<b/3}$，$H_0=1-H_1$，在标准代表元上读取
$$
 D_i(n)=H_1(j_i(n-a_i)\bmod b),\qquad
 \theta_i(n)=2^{d-i}(Z_{D_i(n)}+T_{\rm seg})\pmod1 .
\tag{4}
$$
$Z_0,Z_1$ 沿用[两标签角度](3-12-long-memory-pair.md#main)。每段首块共享一份独立均匀平移 $T_{\rm seg}$，其含义是段内每层的第一块使用同一份。每个重复块另取独立平移。加回原有端部表。这样每行有正整数绕数，给定预留记录和 $V$ 后仍然均匀。所有选取都先于高度窗。标签一的数量与 $b$ 互素，故每层均实际使用整个共同模数。

<a id="cancel"></a>

## 三　同一条波上每一项都不小

取 $N_0=\sqrt{R_0}=(6/5)X_0\sqrt{\delta/c}$。由 (2)，$w_{k_i}=(6/5)\sqrt t\,X_i$ 在整窗属于第 $i$ 层。以 $T_{\rm seg}$ 的正负频率 $2^d$ 作正交投影，段内每层只有角阶 $k_i$ 被保留，其他段与重复块均消失。它在频带 $\delta$ 读取空间频率 $x_i$，在该层真实周期 $M_{r+i}$ 上的指标为 $j_i M_{r+i}/b$。

将 $y=j_i(n-a_i)$ 模 $b$ 换元，结合[半格公式](3-12-long-memory-rule.md#formula)，第 $i$ 项为
$$
 e\big(-(a_i+1/2)x_i+\Delta_i\big)\,W_d,\qquad
 W_d=\sum_{\tau=0}^1\widehat H_\tau(1)
 \cos\big(2\pi 2^d(Z_\tau+T_{\rm seg})\big).
\tag{5}
$$
帽号按 $b$ 归一化。两个角函数在 $U$ 上正交，且 $\widehat H_0(1)=-\widehat H_1(1)$，所以
$$
 \mathbb E|W_d|^2=|\widehat H_1(1)|^2
 \longrightarrow\left|\int_0^{1/3}e(-y)\,dy\right|^2
 =3/(4\pi^2).
\tag{6}
$$
$2^d$ 和全部周期均为 $H^{o(1)}$，故这些项均在截断内。由[宽度展开](3-12-joint-poisson.md#width)，$\max_i|\Delta_i|\le N_0^{2p-1+o(1)}$。由 (3)，各相位因子与 $(-1)^i$ 的误差至多为 $O(b^{-1}+N_0^{2p-1+o(1)})$。相邻项的归一化实内积遂趋于 $-1$。因 $d$ 为奇数，交替和为零，剩余合振幅至多为
$$
 O\big((d+1)(b^{-1}+N_0^{2p-1+o(1)})\big)=o(1).
$$

<a id="last"></a>

## 四　在完整谱里找回另一条波

现在只看末层的角阶一。它的空间指标仍为 $j_d$，频带却是 $\delta_1=x_d=\delta/2^d$。取
$$
 N_1=\sqrt{R_1}=(6/5)X_d\sqrt{\delta_1/c}=2^{d/2}N_0 .
$$
此时整个窗的地址都在末层。因 $2^{d/2}=H^{o(1)}$，该项仍在截断内。对 $T_{\rm seg}$ 的正负频率一作投影，前面所有层的平移乘数至少为二，末层只有角阶一留下。其他段和重复块使用独立平移。投影后的能量恰为 (6) 中的 $|\widehat H_1(1)|^2$，真实宽度相位不改变其模。将这一条带放回[完整展开](3-12-long-memory-rule.md#formula)，
$$
 \frac{\mathscr V_{R_1}}{N_1}\ge
 C_*\,\delta_1^{-3/2}|\widehat H_1(1)|^2-O(H^{-1/3})
 \gg2^{3d/2}.
$$
这里 $C_*=\sqrt c\int_1^2\sqrt t\,dt/\pi^2$，$H$ 用 $N_1$ 计算。证毕。$\square$

<a id="next"></a>

## 五　剩下的问题

这条长链把大角阶的空间频率压到 $2^{-d}$ 量级。末层使用最小平移乘数，同一列标签又把相当大的权重交给角阶一。负相关发生在指定投影，代价则出现在另一个投影。式 (1) 只针对本构造和指定子列。

当多条链共用历史输入时，末层角阶一的能量能否被其他链接走，同时保持低频能量有界？[交错长链](3-12-cross-chain-bridge.md#main)给出一对成功相消的末层波及另一条独立波。[定理 12.580](3-12-cross-chain-rule.md#main)在块内低频受控时证明完整谱仍有四次根下界。更弱的[原权重条件](3-12-cross-chain-edge.md#endpoint)仍然开放。

[§12.298　两层的收益](3-12-long-memory-gain.md#main) · [§12.299　相对降幅](3-12-long-memory-profile.md#main) · [§11.48　实验](3-11-memory-overlap.md#run)
