# 第十二章 §12.102　增长分组仍留下四次根波动

[上一节](3-12-adjacent-band.md#isolation)在一个指定层给出了平均方差下界。仅靠二阶矩还可能有一种情形，即绝大部分路径的误差很小，只有极少量异常路径把二阶矩抬高。本节直接估计落入短区间的概率。即使把较早各层产生的偏移全部算进去，这个概率也不能接近一。

<a id="barrier"></a>

## 一　允许共用多少个相邻位置块

采用[§12.101 的分组规则](3-12-adjacent-band.md#groups)及[§12.99 的实际谱误差](3-12-adjacent-limits.md#actual) $E_H$。固定一条规则，孔位服从 Haar 概率。考虑下列两种上界，$\log$ 取自然底，条件只要求对充分大的 $M$ 成立。

| 情形 | 每组的块数上界 | $L_X$ | 参数 |
|---|---|---|---|
| I | $G_M\le C M^{1/2-\eta}$ | $\log X$ | $0<\eta<1/2$ |
| II | $G_M\le C\sqrt M/(\log M)^{1+\eta}$ | $\log\log X$ | $\eta>0$ |

置
$$
u_X=X^{1/4}\sqrt{L_X},\qquad v_X=X^{3/4}\sqrt{L_X}.
$$
对积分观测，考虑任意确定性窗长
$$
h/\sqrt X\longrightarrow\infty,\qquad h\log X=o(v_X).
\tag{1}
$$

**定理 12.281（增长分组下的反集中）。** 在上述任一情形，分别令
$$
U_X=\frac{E_H(X)}{u_X}\quad\text{或}\quad
U_X=\frac1{v_X}\int_X^{X+h} E_H(x)\,dx .
\tag{2}
$$
取充分大的固定 $C_1$，以 $\mathcal F_Q$ 表示 $p\le Q=\lceil C_1X\rceil$ 的所有孔位。存在与规则无关的 $c>0$，对每个固定 $t\ge0$，
$$
\boxed{\quad
\limsup_{X\to\infty}\ \sup_{\mathcal F_Q\text{ 的原子 }B}\,
\sup_{a\in\mathbb R}\Pr(|U_X-a|\le t\mid B)
\ \le\ 2\Phi(t/c)-1 .
\quad}
\tag{3}
$$
这里 $\Phi$ 为标准正态分布函数，$c$ 可依赖分组上界的参数和固定模型界。因而半宽为 $o(1)$ 的任何归一化区间所占概率趋于零。给定前述孔位后，两种未归一化观测的条件方差也分别 $\gg u_X^2,\gg v_X^2$。本定理不要求两种观测各自的完整分布有极限。

<a id="normal"></a>

## 二　只对保留下来的层作正态近似

**证明第一步，选大块。** 取下列范围内所有二次幂 $M$，记为 $\mathcal B_X$，
$$
\begin{array}{ll}
\mathrm I:& X^{1-\eta/2}\le M\le X^{1-\eta/4},\\[2pt]
\mathrm{II}:& X/(\log X)^\eta\le M\le X/(\log X)^{\eta/2}.
\end{array}
\tag{4}
$$
记 $N_X=\#\mathcal B_X\asymp L_X$。两种情形均有 $M=o(X)$、$M\gg X^{3/4}$ 及 $h/M\to0$，各界对所选块一致。第一种情形 $\epsilon_M=G_M\sqrt X/M\ll X^{-3\eta/4+\eta^2/2}$，第二种 $\epsilon_M\ll(\log X)^{-1-\eta/2}$，故满足[§12.101 式 (3)](3-12-adjacent-band.md#groups)。

先在固定速度的辅助公平模型中工作。只保留 $M_0\le M\le C_0X$ 的全部顶层块，$C_0$ 充分大，$M_0$ 为不小于 $Q^{1/4}$ 的首个二次幂。这包含 (4) 的全部块。记 $W_X$ 为这些块的中心化计数之和或中心化面积端点差之和，记相应单块尺度为 $w=X^{1/4}$ 或 $X^{3/4}$，故 $w\sqrt{L_X}$ 分别为 $u_X,v_X$。

**第二步，先给定可能造成大偏移的层。** 在 $\mathcal B_X$ 外揭示所有方向，在每个 $M\in\mathcal B_X$ 内只揭示 $D<D_*(M)$ 的方向。记这些信息为 $\mathcal H$。因规则不跨顶层块读历史，条件于 $\mathcal H$ 后各保留块剩余部分独立，已揭示层只贡献一个给定的平移 $b(\mathcal H)$。所选关键层的条件方差 $V_M=V_{M,D_*}$ 现在已知。

在揭示前，各 $V_M$ 相互独立。[引理 12.279 和 12.280](3-12-adjacent-band.md#isolation)给出 $0\le V_M\le Cw^2$ 及 $\mathbb E V_M\ge c_0w^2$。因此
$$
\Pr\left(\sum_{M\in\mathcal B_X} V_M<c_0 N_X w^2/2\right)
\ll 1/N_X=o(1).
\tag{5}
$$
这个论证允许单个块的关键层有时完全没有波动。

对面积端点差，保留各块从 $D_*$ 起的全部层。对计数，先只保留从 $D_*$ 起且 $s=d\sqrt X/M\le L$ 的层，其中 $L$ 固定并足以包含每个 $D_*$。记各保留块的新贡献为 $T_M$。由条件均值为零及不同层正交，
$$
\mathbb E(T_M\mid\mathcal H)=0,\qquad
\mathbb E(T_M^2\mid\mathcal H)\ge V_M,\qquad
\mathbb E(T_M^4\mid\mathcal H)\ll_L w^4 .
\tag{6}
$$
最后一式使用[§12.101 式 (6)](3-12-adjacent-band.md#tail)的逐路径界。对计数只有 $O_L(1)$ 层。对面积直接用总和。给定每层的过去，指数矩至多为 $\exp(t^2V_{M,D}/2)$，这是将各组的 $\cosh$ 界相乘得到的。逐层扣去条件方差项再迭代期望，总平方和上界给出 $\mathbb E(e^{tT_M}\mid\mathcal H)\le\exp(C_L t^2w^2)$，对尾界积分即得 (6)。

**第三步，任意平移都不能消去这部分。** 除去 (5) 的坏事件，条件方差和 $\tau^2=\sum_M\mathbb E(T_M^2\mid\mathcal H)$ 满足 $\tau\ge c w\sqrt{L_X}$，这里 $c$ 可独立于截断值 $L$ 选取。由 (6)，
$$
\sum_M\mathbb E(|T_M|^3\mid\mathcal H)/\tau^3\ll_L N_X^{-1/2}.
$$
将条件独立的 $T_M/\tau$ 逐块换为同方差的中心正态变量。对三阶导数有界的光滑函数作二阶 Taylor 展开，常数及前两阶相同，三阶余项总和为 $O_L(N_X^{-1/2})$ 乘导数上界。用宽度 $\delta$ 的平滑过渡从上方逼近任意区间的指示函数，代价 $O_L(\delta^{-3}N_X^{-1/2}+\delta)$，取 $\delta=N_X^{-1/10}$ 即可。这个界与区间中心无关。正态密度对称并在正半轴递减，给定长度时中心在零的区间质量最大。因此对每个 $\mathcal H$ 所给的偏移 $b$，在好事件上有
$$
\sup_{a\in\mathbb R}\Pr\left(
\left|\frac{b+\sum_M T_M}{w\sqrt{L_X}}-a\right|\le t
\ \middle|\ \mathcal H\right)
\le 2\Phi(t/c)-1+o_L(1).
\tag{7}
$$

取平均即完成面积部分的公平估计。计数还要恢复 $s>L$ 的层。记这些层的和为 $R_L$，按无条件的层间正交及[引理 12.280](3-12-adjacent-band.md#tail)，
$$
\frac{\mathbb E R_L^2}{w^2 L_X}
\ll L^{-1}+\max_{M\in\mathcal B_X}\epsilon_M\log X.
$$
把 (7) 中的 $t$ 增大 $\delta'>0$，再加 $\Pr(|R_L|>\delta' w\sqrt{L_X})$。先令 $X\to\infty$，再令 $L\to\infty$，最后令 $\delta'\downarrow0$。由此得到 $W_X/(w\sqrt{L_X})$ 的 (3)。无须假设余下各层与 $T_M$ 独立。

<a id="transfer"></a>

## 三　恢复实际谱只需一阶位移估计

**证明第四步，恢复筛孔。** 取 $C_1>8C_0+2$。给定 $\mathcal F_Q$，使用[§12.75 式 (9)–(10)](3-12-anticorrelation-limit.md#actual)的截层速度及原角度。分组虽可随历史变化，但沿每条允许路径，使用哪些族的新位均已逐层确定。首块方向可从路径读回，每一新位的条件概率与公平概率之比为 $1\pm1/(pr)$。总共至多使用每块 $(M/2)\log_2 M$ 个素数对，均有 $p,r>M^4$。因此任一大块路径事件的条件概率介于其公平概率的 $e^{\pm O(M_0^{-7}\log(2M_0))}$ 倍之间。第三步估计对所有允许的速度、排序数据及规则一致，故已传到真实筛孔上的截层大块表。

**第五步，有界谱线位移。** 记 $Z_Q(x)$ 为截层大块的中心化计数，$J_x$ 为这些块在 $[x-C_2,x+C_2]$ 内的参考计数增量，$C_2$ 略大于固定的位移界。对 $x\in[X,X+h]$ 或单点 $X$，由公平单行均匀、中点平均的主部估计及刚才的路径比较，
$$
\mathbb E(J_x\mid\mathcal F_Q)\ll\log X .
$$
确实，大块的公平平均增量至多为全表的平均增量，全表每个端点的中点平均只比主部相差 $O(\log X)$。单点时
$$
|E_H(X)-Z_Q(X)|\le J_X+O(M_0+\log X)
=o_{\Pr(\cdot\mid\mathcal F_Q)}(u_X).
$$
这里 $M_0/u_X\ll 1/\sqrt{L_X}\to0$。

对积分须避免逐点付出 $M_0$。从[§12.87 式 (9) 的平移夹逼](3-12-interval-long.md#long)出发，在各自平移后的区间上先删去小块的**中心化面积**，两端合计 $O(M_0^2)$，见[§12.85 式 (2)](3-12-interval-area.md#energy)。大块中心化计数在 $x\pm C_2$ 与 $x$ 的差至多为 $J_x+O(\log X)$，后一项是相应的中点平均增量。因此
$$
\left|\int_X^{X+h} E_H(x)\,dx-\int_X^{X+h} Z_Q(x)\,dx\right|
\ll M_0^2+h\log X+\int_X^{X+h}J_x\,dx .
\tag{8}
$$
由 (1)，条件期望为 $o(v_X)$。将公平表的区间半宽略为放大，使用 Markov 不等式再让放大量趋零，即得 (3)。取任一固定 $t>0$，把中心取成条件均值，区间外有一致正概率，故条件方差有相应下界。$\square$

<a id="cubes"></a>

## 四　对同一张筛图的含义

**推论 12.282（预定子列上的绝对偏差）。** 对任意预先给定的高度序列 $X_k\to\infty$，以及满足 (1) 的预定窗口，Haar 几乎每张图上，两种 (2) 均满足
$$
\limsup_{k\to\infty}|U_{X_k}|=+\infty .
\tag{9}
$$
特别地，若 $X=j^3$，$\overline E_{H,j}$ 为 $[j^3,(j+1)^3]$ 的平均误差，则对任何预定整数子列，几乎处处有
$$
\limsup\frac{|E_H(X)|}{X^{1/4}\sqrt{L_X}}=+\infty,\qquad
\limsup\frac{|\overline E_{H,j}|}{X^{1/12}\sqrt{L_X}}=+\infty .
\tag{10}
$$

**证明。** 对每个固定正整数 $m$，取 (3) 中 $a=0,t=m$，越过绝对值门槛的条件概率最终一致大于某个 $p_m>0$。任一有限孔位事件 $C$ 最终都属于给定的信息。由尾并取交，越过门槛无穷多次的事件与 $C$ 的交集至少有概率 $p_m\Pr(C)$。用有限孔位事件依概率逼近该无穷多次事件的补集，得补集概率为零。对所有 $m$ 取交。立方间隔长 $\sim3X^{2/3}$，满足 (1)，故得 (10)。$\square$

这里控制的是绝对值。较早各层的偏移可以很大，(3) 没有分别给出正负两侧的概率，也没有给出全表方差的同阶上界。定理针对每一条预先确定的规则，未断言同一满测集同时适用于所有规则。自然原点只有一张固定的筛图，仍须另证。

**下一项检验。** 孤立贡献的证明依赖两件事。一是同一新位只在相同父角格中复用，二是相邻范围内的未折回阈值总变化很小。可以保留相邻位置分组，让同一个新位在下一块对应不同的父格，例如按块号平移固定格数。此时即使处于同一折回段，两个响应也可能相遇。[下一节](3-12-shear-map.md#slope)用保面积剪切计算平移量与局部斜率能在多大一段尺度上匹配。

[§12.101　孤立贡献与尾部](3-12-adjacent-band.md#isolation) · [§12.99　固定配对的联合极限](3-12-adjacent-limits.md#actual) · [§11.23　数值检验的范围](3-11-adjacent.md#run)
