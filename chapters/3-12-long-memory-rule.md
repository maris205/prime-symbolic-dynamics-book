# 第十二章 §12.290　记忆长度随筛层增长

<a id="model"></a>

## 一　新筛孔进入，旧筛孔逐步退出

[固定记忆的证明](3-12-growing-permutation.md#next)里有两个依赖记忆长度的常数。一个来自避开后续角阶的同余条件，另一个来自筛孔乘积的因子数。现在让它们一起增长。

取 $0<\alpha<1/2,\ p=\alpha/(1-\alpha),\ \nu>0,\ c=\nu/2$。用 $p_i$ 表示第 $i$ 个素数。物理块 $B=2^{a+1}$ 的组数为 $X=2^r$，其中 $r=a-\lfloor\alpha a\rfloor$，宽度为 $h_B=B/X\asymp X^p$。取预定的整数日程
$$
 M_r=\prod_{i=0}^{L_r-1}p_{r-i},\qquad
 1\le L_r\le r,\quad L_r\longrightarrow\infty,\quad
 L_r\log(2r)=o(\sqrt r).
\tag{1}
$$
初始有限块可沿用旧规则。例如可取 $L_r=\min(r,2+\lfloor\log_2 r\rfloor)$。以下不要求单调。给定
$$
 N=\sqrt R,\quad n_0=\lfloor\log_2 N\rfloor,\quad m=p_{n_0},\quad
 T=\max_{n_0/2\le j\le 2n_0}L_j,\quad H=\exp(\sqrt{\log N}),
\tag{2}
$$
有 $T\log n_0=o(\sqrt{n_0})$。$T$ 只在证明中使用，返回不读取 $R$。

保留[调和速度、端部与计数](3-12-wind-return.md#read)。对 $X\le n<2X$ 写 $s=n\bmod M_r,\ u=n/X$，令
$$
 x_n=\{q_{B,s}U+f_{B,s}(u,V)+\theta_n^{\rm end}\}.
\tag{3}
$$
$q_{B,s}$ 为任意正整数。$f$ 对 $V$ 可测，对 $u$ 光滑，各固定正阶导数一致有界。允许用与均匀面积坐标 $U,V$ 和分列端部表独立的预留筛除记录决定标号。先固定记录，最后也可对它平均。给定 $V$、记录与表后，每行仍有均匀角分布。由[分条变换](3-12-dual-rule.md#model)逐行实现保面积双射，物理行、自伴接合和紧预解式保持不变。

<a id="main"></a>

## 二　完整谱还能降低多少

**定理 12.569（增长记忆的指数界）。** 记 $\mathscr V_R=\int_1^2\mathbb E|Y(\nu Rt)-S_v(\nu Rt)|^2dt$。在 (1)–(3) 下，对每个固定 $\varepsilon>0$ 和所有充分大的实数高度窗，
$$
 \boxed{\displaystyle
 \frac{2^{-(1+\varepsilon)T}}{T}\ll_{\varepsilon,\alpha,\nu}
 \frac{\mathscr V_R}{N}\le H^{o(1)},\qquad
 \|Y-\mathcal M\|_2=R^{1/4+o(1)}.}
\tag{4}
$$
充分大的起点可依赖日程和统一光滑界。以下任一条件还给出 $\mathscr V_R/N\gg1$。

- 跨层绕数的正整数商有统一上界，见[§12.291](3-12-long-memory-bands.md#main)。
- $1/3<\alpha<1/2$，见[§12.294](3-12-long-memory-width.md#main)。
- $\alpha=1/3$，见[§12.295](3-12-long-memory-critical.md#main)。

在 $0<\alpha<1/3$ 且整数商无界时，(4) 排除了任何固定正幂的节省。它仍允许 $\|Y-\mathcal M\|_2/R^{1/4}$ 缓慢趋零。后文另给出[实际降低方差常数的构造](3-12-long-memory-gain.md#main)。若进一步控制各块的低频能量，[§12.301](3-12-cross-chain-rule.md#main)给出与记忆长度无关的正下界。

<a id="formula"></a>

## 三　把展开的精度保留到记忆损失以下

写 $M=M_r,\ e(x)=\exp(2\pi\mathrm i x)$。沿用[分列公式](3-12-growing-rule.md#formula)，
$$
\begin{aligned}
 D_{B,k,j}(u)&=\frac1M\sum_{s=0}^{M-1}
 \cos(2\pi k(q_{B,s}U+f_{B,s}(u,V)))e(-js/M),\\
 A_\delta(t)&=\sum_{\substack{B,k,j\ {\rm retained}\\kj/M_r=\delta\\X\le w_k<2X}}
 e(-j/(2M_r)+\Delta_{B,k,\delta})D_{B,k,j}(w_k/X),\\
 w_k&=kN\sqrt{ct/\delta}.
\end{aligned}
\tag{5}
$$
留取 $N/H\le X\le NH,\ 1\le k\le H^4,\ 1\le j\le H^{10}$。宽度修正 $\Delta$ 按[真实驻相值](3-12-joint-poisson.md#main)计算。有
$$
 \frac{\mathscr V_R}{N}
 =\frac{\sqrt c}{\pi^2}\sum_{\delta>0}\delta^{-3/2}
 \int_1^2\sqrt t\,\mathbb E|A_\delta(t)|^2dt
 +O(H^{-1/3}).
\tag{6}
$$

事实上，由 (1) 和 $p_i\asymp i\log(2i)$，全部活跃块 $r=O(\log R)$ 的周期最大值为 $H^{o(1)}$。在[统一截断](3-12-mobile-tail.md#main)中逐列使用角阶正交，再用三角不等式合并列，额外代价至多是最大周期的固定次幂。于是除以 $\sqrt N$ 后的截尾范数为 $H^{-1/2+o(1)}$，保留范数为 $H^{o(1)}$。这给出 (4) 的上界，换成模方的误差为 $H^{-1/2+o(1)}$。[驻相误差](3-12-mobile-rational.md#stationary)和[不同有理频率的分离](3-12-mobile-rational.md#gap)只用到周期的多项式上界，合计 $O(N^{-\eta}H^{O(1)})$，其中 $\eta>0$。这就得到 (6)。其误差小于 (4) 左端的任一固定正次幂。

[§12.289　降幅的周期](3-12-growing-profile.md#main) · [§12.291　共同分母](3-12-long-memory-bands.md#main) · [§11.48　数值](3-11-memory-overlap.md#figure)
