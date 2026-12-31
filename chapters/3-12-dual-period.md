# 第十二章 §12.254　任意固定采样周期下，第二条频带就够了

<a id="main"></a>

## 一　各块可以独立选波形

保留[八类模型](3-12-dual-cycle.md#main)的速度、端部平滑、公共面积坐标、零位置势和组内分配。固定任意整数 $M\ge2$，用
$$
\begin{aligned}
\Theta_n&=2\pi\big(n/M+P_B(n/X_B)\big),\\
x_n&=\{q_BU-m_BV^2+\eta_B+F_B(\Theta_n)/(2\pi)+\theta_n^{\rm end}\}.
\end{aligned}
\tag{1}
$$
$M$ 是快速转动的采样周期。因为叠加了 $P_B$，整列返回角可以不周期。绕数仍为任意预定正整数，踢动标号和角平移为任意预定实数。对轮廓只作以下要求。

- $F_B(2\pi x)=\sum_{0<|r|\le H_0}f_{B,r}e(rx)$ 是实三角多项式，次数有固定上界，系数一致有界，$|f_{B,1}|\ge a_0>0$。常数项可并入角平移。
- $P_B$ 是实多项式，次数和系数一致有界，$P_B'(1)\ge p_0>0$。其余位置的导数可变号。
- 允许两套多项式的系数分别为块、筛表及 $V$ 的预定可测函数，不读 $U$、端部翻转位与观测高度。所有界一致。重复层的两块可各自选取。

**定理 12.531（固定采样周期的下界与上界）。** 固定 $0<\alpha<1/2$ 和 $\nu>0$，按本节第二部分的分余数端部规则。对 (1)，每个充分大的高度窗都满足
$$
\boxed{\displaystyle
 \mathscr V_R\asymp \sqrt R,\qquad
 \left(\int_1^2\mathbb E|Y(\nu Rt)-\mathcal M(\nu Rt)|^2dt\right)^{1/2}
 \asymp R^{1/4}.}
\tag{2}
$$
下界只用乘积频率 $d=2$。结论适用于表平均，也适用于每个给定日程下几乎每张固定表。常数可依赖 $M$ 及上述统一界。特别地，无须双谐波的两个振幅保持[八点实例的间隔](3-12-dual-quarter.md#main)，也无须重复块读取同一轮廓。

<a id="formula"></a>

## 二　一般周期的展开

**证明。** 条件于 $V$ 以及各表，$q_BU$ 仍均匀。采用[分条前的水平剪切](3-12-dual-rule.md#model)，可逆保面积性和单行均匀性不变。对筛孔给出的原双谐波还可直接沿用二次踢动。一般轮廓使用的是可测剪切。

端段按 $n\bmod M$ 分列，每列使用独立翻转表。列长为零时直接略去。若列长不是二的幂，向上补至最近的二次幂，补位函数取零，不添加物理行。在[逐位方差式](3-12-near-variance.md#energy)中，每个二进尺度至多有一个跨过补位分界的段。该段由式 (3) 的粗界只多花 $O(1)$，所有尺度合计 $O(\log(2L))$，可由 $\sqrt L$ 吸收。其余段内相距 $D$ 个地址对应 $MD$ 个原格点，慢变相位差为 $O_M(D/X_B)$。故[端部误差和截尾](3-12-dual-cycle.md#ends)不变。具体地，步长改为 $M$ 后小导数截断取决于 $M$，各列的慢变相位前两阶导数仍为 $O(k/X_B),O(k/X_B^2)$，有限次分部所需的更高阶界也由多项式条件保证。

令 $N=\sqrt R,\ c=\nu/2,\ y=N\sqrt{ct}$，沿用[八点系数和地址](3-12-dual-poisson.md#formula)，改为
$$
\begin{aligned}
D_{B,k,j}(u)&=D_{F_B,k,j}(P_B(u)),\qquad x_B=q_BU-m_BV^2+\eta_B,\\
B_{B,k,j}(u)&=\tfrac12\big(e(kx_B)D_{B,k,j}(u)+
                  e(-kx_B)\overline{D_{B,k,-j}(u)}\big),\\
\delta&=d/M,\qquad w_k=ky/\sqrt\delta,\\
A_d(t)&=\sum_{kj=d}\sum_{B\in\mathcal B(w_k)}
 e\big(-j/(2M)+\Delta_{B,k,\delta}(t)\big) B_{B,k,j}(w_k/X_B).
\end{aligned}
\tag{3}
$$
这里 $k,j$ 均取正整数，首行右侧用[§12.253 式 (1)](3-12-dual-separation.md#main)。在步长 $M$ 上作 Poisson 求和，格点因子是 $e(-j(s+\kappa_h)/M)/M$，$\kappa_h\to1/2$。其余驻相计算只含 $j/M$，因此[命题 12.528 的证明](3-12-dual-poisson.md#formula)给出
$$
\frac{\mathscr V_R}{\sqrt R}
 =\frac{M^{3/2}\sqrt c}{\pi^2}
 \sum_{d\ge1}d^{-3/2}\int_1^2 \sqrt t\,\mathbb E|A_d(t)|^2\,dt+o(1).
\tag{4}
$$
$|A_d|\le2\tau(d)$ 给出上界。现在只证明第二项的积分有统一正下界。

<a id="small"></a>

## 三　相邻层恰好读到同一相对位置

$d=2$ 只有 $(k,j)=(1,2),(2,1)$。令 $w=y\sqrt{M/2}$，两处地址分别是 $w,2w$。只要 $X\le w<2X$，就有
$$
2X\le2w<4X,\qquad u=\frac wX=\frac{2w}{2X}.
\tag{5}
$$
两处地址同时换层。整个窗内 $w$ 只放大 $\sqrt2$ 倍，故可选长度 $1/2$ 的子窗使两层固定，忽略端点即可。其上 $u=\xi\sqrt t$，$\xi$ 落在固定正紧区间。换元到 $u$ 后，区间长度有正下界，积分权重也有正下界。[独立 Lean 文件](../lean/DualShear.lean)核对乘积二的分解、模 $M$ 的两个余数和二进地址倍增的整数版本。

先取 $0<\alpha\le1/3$。每三个物理步内 $\lfloor\alpha b\rfloor$ 至多增加一，所以两个相邻的组数层不可能都重复。选其中一个只有一块的层，记它的列为 $*$。固定 $V$，将 $A_2$ 投影到正的公共角频率 $k_*q_*$。由 (3)，该列的系数模因子为 $1/2$，另外至多两列可以留下，而且全属于另一个 $j$。因为 $1,2$ 模任何 $M\ge2$ 都不同，单块形成[孤立余数类](3-12-dual-separation.md#main)。

[宽度展开](3-12-joint-poisson.md#width)在此范围一致给出
$$
\Delta_{B,k,2/M}(t)
 =-\frac{c^{3/2}k^2h_B^2\,\xi}{2\sqrt{2/M}\,N}\frac1u+o(1).
\tag{6}
$$
当 $\alpha<1/3$ 时系数趋零。临界 $\alpha=1/3$ 时该系数仍有界。把每列的常相位吸收进 $b_i$，投影正好是[引理 12.530 的式 (2)](3-12-dual-separation.md#main)加一致小量。由[积分下界](3-12-dual-separation.md#compact)，在这个子窗上的投影二范数有正下界。该界与 $V$ 和绕数无关，故先对 $U$ 用 Parseval，再对 $V$ 积分，得到所需结论。

<a id="large"></a>

## 四　组宽较大时，第二带的所有宽度修正都分开

若 $1/3<\alpha<1/2$，允许两个相邻层都重复。按物理块先后列出 (5) 中的至多四项。同一层的两个组宽相差一倍，而从 $X$ 到 $2X$，组宽不减且 $k$ 从一变为二。因此各项的 $kh_B$ 依次至少翻倍。

置 $p=\alpha/(1-\alpha)$。任意两项宽度修正之差 $\Delta$ 满足
$$
|\Delta'(t)|\asymp N^{2p-1}\to\infty,\qquad
|\Delta''(t)|\ll N^{2p-1}.
$$
事实上[相位展开](3-12-joint-poisson.md#width)的首项差正比于 $((kh_B)^2-(k'h_{B'})^2)/(N\sqrt t)$，余项与前两阶导数均小一个 $O(N^{2p-2})$ 的相对因子。各 $B_{B,k,j}$ 在子窗内部连同一阶导数一致有界。故在该子窗对 $|A_2|^2$ 积分时，所有交叉项均由一次分部积分成为 $o(1)$。

任一对角项在 $U$ 上的均方至少为 $|D_{B,k,j}(u)|^2/4$。对单列用[引理 12.530](3-12-dual-separation.md#compact)，其在子窗上的积分有统一正下界。代回 (4)，两种组宽范围都给出 $\mathscr V_R\gg\sqrt R$。由[主部偏差](3-12-wind-return.md#read)及[固定表的二进覆盖](3-12-near-floor.md#fixed)得到 (2)。$\square$

<a id="scope"></a>

## 五　适用范围与下一道问题

这说明在固定采样周期、非退化的第一谐波及上述多项式条件下，即便每个重复块独立选择剪切，第二条频带仍在整窗留下波动。允许振幅很大，前提是所选模型有统一上界。证明不提供跨所有周期的统一常数。若 $M$ 随层增长，(4) 的截尾、余数投影及紧致性都要重新估计。

[下一节](3-12-mobile-rule.md#model)改用最新的素数作采样周期，追踪随周期移动的频带，并保留整数频带。这里的四次根是返回模型的谱计数均方根，不能据此推出素数误差项或黎曼零点谱的结论。

[§12.252　八点特例](3-12-dual-quarter.md#main) · [§12.253　余数类分离](3-12-dual-separation.md#main) · [§11.43　实算](3-11-dual.md#eight) · [§12.255　新素数周期](3-12-mobile-rule.md#main)
