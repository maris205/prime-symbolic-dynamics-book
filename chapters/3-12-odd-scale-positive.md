# 第十二章 §12.534　用两个 Fejér 核同时检验目标的全部列

<a id="main"></a>

## 一　取消所有早层的绕数限制

[位置加权下界](3-12-moving-receivers-weight.md#main)要求每个早层绕数都整除同一个基准数。这里将目标的角阶从一阶增加到 $N-1$ 阶，每个角阶都用一段空间指标对准原列。空间正核分开目标的各列，角正核限制其他列能给出的负贡献。

**定理 12.814（双 Fejér 下界）。** 取 $0<\alpha<1/3$、$r=4^\ell$、$b=\log_2r$、$R=5\cdot4^r/(4c)$，沿用[普遍网格的模型条件](3-12-odd-scale-grid.md#main)。只要逐块原权重一致有界，所有层的绕数均可为任意正整数，早层也不再要求 $q\mid f$。允许目标和接收端共用记录、相位任意相关。在这些高度窗上，
$$
 \boxed{\displaystyle
 V_*=\frac{\mathscr V_R}{\sqrt R}\gg(\log(2b))^{-4},
 \qquad
 \|Y(\nu Rt)-S_v(\nu Rt)\|_2
       \gg\frac{R^{1/4}}{(\log(2b))^2}.}
\tag{1}
$$
隐常数可依赖固定模型参数、统一光滑界和逐块原权重上界。这里 $Y(\nu Rt)$ 表示原计数。

**证明。** 使用[引理 12.812](3-12-odd-scale-grid.md#main)的网格与提升测度。记目标列 $s\in\mathcal S_0$ 的半格位置和相位为
$$
 x_s=(s+1/2)/M_0,\qquad \phi_s=\phi_{B_0,s}(u,V),
$$
其中 $B_0$ 是单块早层的物理块。目标在 $v=0$ 的读数为
$$
 T_{n,j}=\frac1{M_0}\sum_{s\in\mathcal S_0}
 e\big(n\phi_s-(nJ_0M_0+j)x_s\big).
\tag{2}
$$
令 $F_d(x)=\sum_{|a|<d}(1-|a|/d)e(ax)$。它非负，在零处为 $d$，在其他模一的 $d$ 等分点为零，故
$$
 \frac1{M_0}\sum_{s=0}^{M_0-1}F_{M_0}(x-x_s)=1,\qquad
 \sum_{|j|<M_0}(1-|j|/M_0)|T_{n,j}|^2=\varrho .
\tag{3}
$$
第一式对全部半格位置求和。第二式展开 (2) 后，任意两个不同目标列的交叉项都因核值为零而消失。因此各列的相位无需相同。

## 二　每个接收原子的负贡献至多为它留下的质量

用[引理 12.813](3-12-odd-scale-mask.md#main)的角窗 $g$，置 $w=1-g$，$\widehat w(v)=\int_0^1w(\eta)e(-v\eta)\,d\eta$。逐样本定义实数
$$
 \mathcal T=2\Re\sum_{n=1}^{N-1}(1-n/N)
 \sum_{|j|<M_0}(1-|j|/M_0)\overline{T_{n,j}}
 \sum_{|v|\le\epsilon q_0}\widehat w(v)P_{n,v,j}.
\tag{4}
$$
这里 $P$ 已把所有同频的实际读数合并。将[提升公式](3-12-odd-scale-grid.md#main)代入 (4)，先对 $v$ 求和恢复 $w(\eta)$，再对 $j$ 求和。最后利用
$$
 2\Re\sum_{n=1}^{N-1}(1-n/N)e(n\xi)=F_N(\xi)-1
$$
得到
$$
 \begin{aligned}
 \mathcal T&=\int \frac{w(\eta)}{M_0}
 \sum_{s\in\mathcal S_0}F_{M_0}(x-x_s)
 \big[F_N(\xi_s)-1\big]\,d\mu(\eta,x),\\
 \xi_s&=q_0\eta-\phi_s-J_0M_0(x-x_s).
 \end{aligned}
\tag{5}
$$
空间载频的负号来自实际指数 $e(-(nJ_0M_0+j)x)$。取实部已经补齐角核的负指标，没有把另一角侧的能量重复计入。

对目标列 $s$ 的原子，$x=x_s$ 且 $q_0\eta=\phi_s\bmod1$。故只留下本列，方括号等于 $N-1$。在该列的 $q_0$ 个角根上，$w$ 的平均恰为 $1-\int g$，因为 $\deg g<q_0$。对任意其他原子，方括号至少为 $-1$。由 (3) 第一式和空间核非负，每单位质量对 (5) 的贡献至少为 $-w(\eta)$。因此
$$
 \mathcal T\ge
 (N-1)\varrho\left(1-\int g\right)
 -\|\mu_{\rm near}\|-\int(1-g)\,d\mu_{\rm far}.
\tag{6}
$$
该式已包括目标块中所有其他绕数。一个接收原子即使同时命中很多角阶和空间模，也只扣一次质量。

## 三　先选密度门槛，再选角阶数

记 $L=\log(2b)$。由[遮罩估计](3-12-odd-scale-mask.md#main)，取 $\tau=(C_2L)^2$，先使固定的 $C_2$ 充分大，从而对充分大 $b$ 有 $\mathbb E\int g\le c_*/4$。因 $0\le\varrho\le1$ 和 $\mathbb E\varrho\ge c_*$，(6) 给出
$$
 \mathbb E\mathcal T\ge
 \tfrac34 c_*(N-1)
 -O(\log(2N)+\log L)-O(B_* C_2 L^2)-o(1).
$$
近层估计用[引理 12.812 后的式 (6)](3-12-odd-scale-grid.md#main)。取 $N=\lceil C_1 L^2\rceil$，使固定的 $C_1$ 充分大，便有 $\mathbb E\mathcal T\gg N$。两个常数都先于 $b$ 的极限选定。

另一方面，$\sum_v|\widehat w(v)|^2\le1$。由 (3) 第二式，空间权再平方只会减小左边，故 (4) 的测试系数按倒谱权求和满足
$$
 \sum_{n=1}^{N-1} n^3(1-n/N)^2
 \sum_{|j|<M_0}(1-|j|/M_0)^2|T_{n,j}|^2
 \sum_v|\widehat w(v)|^2\ll N^4.
$$
先逐样本作 Cauchy，再取期望并用[网格能量界](3-12-odd-scale-grid.md#main)，得到
$$
 N\ll\mathbb E\mathcal T
 \ll N^2\left(\mathbb E\sum_{n,v,j}n^{-3}|P_{n,v,j}|^2\right)^{1/2}
 \ll N^2\left(V_*+O(r^{-10})\right)^{1/2}.
$$
于是 $V_*\gg N^{-2}$，因为 $r^{-10}=o(N^{-2})$。代入 $N$ 并对原方差开平方即得 (1)。$\square$

这个下界也适用于跨尺度的奇分母联合返回。它限制了归一化方差可能下降的速度，仍允许 $V_*$ 缓慢趋零。

[§12.533　角窗估计](3-12-odd-scale-mask.md#main) · [§12.535　适用范围](3-12-odd-scale-limits.md#main)
