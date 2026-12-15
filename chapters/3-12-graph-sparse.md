# 第十二章 §12.55　没有周期平均时，远距离连接仍能保留共振

一个大素数的孔可以同时连接许多距离，但这些距离彼此相隔很远。一个位置若避开了所有小素数的孔，从它出发的边就只有长边。以下先用这样的行在整数附近找到足够多的速度，再用有限个相位检测这些速度。整个论证不要求速度列在任何非零 Fourier 频率上有平均值。

<a id="sparse"></a>

## 一　从共孔关系到没有短边的行

采用[§12.51](3-12-graph-operator.md#operator)的算子、[§12.52](3-12-graph-trace.md#trace)的计数及记号。仍取 $D e_i=i e_i$，$S=D+V$，$V=-K+C$，$C=K(D+K)^{-1}K$ 紧，$L=\|V\|$。对 $Q>1$，设 $\mathcal I_Q$ 为一批没有长度小于 $Q$ 的邻边的行号，即
$$
i\in\mathcal I_Q,\quad |j-i|<Q
\quad\Longrightarrow\quad K_{ji}=0 .
\tag{1}
$$
不要求选择所有这样的行。假定所选集合有自然密度 $p_Q$，且沿一列 $Q\to\infty$ 有 $Q p_Q\to\infty$。

**定理 12.171（任意有界强度的远距离连接）。** 在上述条件下，存在一个固定的 $\Lambda>1$，使所有充分大的 $X$ 都满足
$$
\boxed{\quad
\frac1X\int_X^{\Lambda X}E_\pm(x)\,dx\gg X^{1/4},\qquad
\frac1X\int_X^{\Lambda X}|E(x)|^2\,dx\gg X^{1/2}.
\quad}
\tag{2}
$$
反周期和四分之一圈返回均成立，后者使用对应的两项主部。这里允许 $K$ 的范数很大，仍需 $K$ 有界自伴、对角为零且 $D+K\ge\delta D$，以及[共同对角化后的频率公式](3-12-graph-operator.md#operator)。$\Lambda$ 可依赖耦合及所选行的密度。

特别地，若每个奇素数有一个指定孔 $H_q\bmod q$，仅当存在某个 $q$ 使 $i\equiv j\equiv H_q\bmod q$ 时才允许 $K_{ji}\ne0$，就可取
$$
\mathcal I_Q=\{i:i\not\equiv H_q\bmod q\ \text{对全部奇素数 }q<Q\},
\qquad
p_Q=\prod_{3\le q<Q}(1-1/q)\asymp 1/\log Q .
\tag{3}
$$
这里的乘积只取素数。密度由中国剩余定理给出，渐近阶来自[第二章的 Mertens 乘积](1-2-wheel-and-window.md)。从所选行发出的边，其两端之差必须是某个 $q\ge Q$ 的非零倍数，故 (1) 成立。孔的位置固定后，允许对每条合格的边分别赋权，也允许舍去其中任意一些边。若另加对角归一化或跨孔连接，需要重新核对假设。

<a id="anchors"></a>

## 二　避开小孔的行迫使速度靠近整数

**证明第一步。** 写 $\sigma=1+L\|K\|$。选 $Q$ 足够大，使
$$
M=\left\lfloor\frac{Q}{2\sigma}\right\rfloor\ge 2,\qquad
\frac{4M}{\pi^2}p_Q\ge 3 .
\tag{4}
$$
此后 $Q,M$ 都固定。对 $i\in\mathcal I_Q$，构造
$$
z_i=\sum_{j\ne i}\frac{K_{ji}}{j-i}e_j,\qquad
\|z_i\|\le \frac{\|K\|}{Q},\qquad
(D-i)z_i=K e_i .
$$
最后一式用到零对角，并说明 $z_i$ 属于 $D$ 的定义域。于是
$$
(S-i)(e_i+z_i)=C e_i+V z_i .
$$
因 $C$ 紧，所有充分大的 $i$ 都有 $\|C e_i\|\le1/Q$。又 $\|e_i+z_i\|\ge1$，按 $S$ 的本征基展开即得
$$
\operatorname{dist}(i,\operatorname{spec} S)\le\sigma/Q\le1/(2M).
\tag{5}
$$
这些整数附近的小区间两两不交。因此可以为每个充分大的所选行指定一个不同的速度本征值。

在[式 (5) 的测试函数](3-12-graph-trace.md#test)中取 $\lambda=2$，保留 $q(u)=\sqrt u\,w(u)$ 与 $J=\int q(u)\,du>0$。以下无下标的 $q(u)$ 表示测试权。取 Fejér 核
$$
P_M(s)=\frac1M\left|\sum_{l=0}^{M-1}\mathrm e(ls)\right|^2
=1+2\sum_{m=1}^{M-1}(1-m/M)\cos(2\pi m s).
$$
若 $s$ 到整数的距离至多 $1/(2M)$，几何和与正弦的弦界给出 $P_M(s)\ge4M/\pi^2$。故
$$
\liminf_{Y\to\infty}\frac1Y\sum_j q(s_j/Y)P_M(s_j)
\ge \frac{4M}{\pi^2}p_Q J\ge3J .
$$
确实，核非负，保留 (5) 选出的本征值即可。将其权重换为 $q(i/Y)$ 的总误差在除以 $Y$ 后趋零，再用 $\mathcal I_Q$ 的自然密度。另一方面，$s_j=j+O(1)$ 给出常数项极限 $J$。因 $2\sum_{m=1}^{M-1}(1-m/M)=M-1$，对所有充分大的 $Y$ 有
$$
\max_{1\le m<M}|F(m,Y)|\ge J/M,\qquad
F(f,Y)=Y^{-1}\sum_j q(s_j/Y)\,\mathrm e(-f s_j).
\tag{6}
$$
这里取到最大值的 $m$ 可以随 $Y$ 改变。

<a id="invert"></a>

## 三　从速度的有限个 Fourier 矩恢复振荡测试

**证明第二步。** [定理 12.163 式 (7)](3-12-graph-trace.md#test)中的测试 $Z(t,Y)$ 混入了 $F(t/h,hY)$。除频率的同时需乘上尺度。连续两次变换 $(t,Y)\mapsto(t/h,hY)$，效果只取决于两个正整数的乘积，这允许用 Dirichlet 卷积消去混合项。

令 $a_h=(-1)^{h+1}$，用 $\delta_j$ 表示只在 $j$ 处取一的算术函数，$\mathbf1$ 表示常数一，$\mu$ 为 Möbius 函数。对 $(a*b)_n=\sum_{d\mid n}a_{n/d}b_d$，有
$$
a=\mathbf1*(\delta_1-2\delta_2),\qquad
b=\mu*\sum_{r\ge0}2^r\delta_{2^r},\qquad
a*b=\delta_1 .
\tag{7}
$$
每个编号只涉及有限项，最后一式由 $\mu*\mathbf1=\delta_1$ 和几何和相消得到。对整数 $D_0\ge1$，
$$
\sum_{d>D_0}\frac{|b_d|}{d^2}
\le\sum_{r\ge0}2^{-r}\sum_{l>D_0/2^r}\frac1{l^2}
\le\frac{2\lfloor\log_2 D_0\rfloor+6}{D_0}=:\tau(D_0).
\tag{8}
$$
对 $2^r\le D_0$ 的部分用 $\sum_{l>x}l^{-2}\le2/x$，另一部分用 $\sum_{l\ge1}l^{-2}<2$。

取 $D_0\ge M$，记 $\kappa_\infty=\limsup_i\|K e_i\|^2$。对每个 $1\le m<M$，我们有
$$
\limsup_{Y\to\infty}
\left|F(m,Y)+\tfrac12\sum_{d\le D_0} b_d Z(m/d,dY)\right|
\le 2\pi^2 J\,\kappa_\infty m^2\zeta(2)\tau(D_0).
\tag{9}
$$

为证明 (9)，先固定整数 $H>D_0$。将每个 $-Z(m/d,dY)/2$ 用[带权谐波展开](3-12-graph-trace.md#test)截到 $h\le\lfloor H/d\rfloor$。对固定的 $m,D_0$，先让 $Y\to\infty$，截断误差的上极限为 $O_{m,D_0}(1/H)$，此处及以下隐常数可依赖固定模型和测试函数。按 $n=dh\le H$ 合并后，$F(m/n,nY)$ 的系数为
$$
\sum_{\substack{d\mid n\\d\le D_0}} b_d a_{n/d}
=\mathbf1_{n=1}-\sum_{\substack{d\mid n\\d>D_0}}b_d a_{n/d}.
$$
最后一项只在 $n>D_0$ 时可能非零。此时 $0<m/n<1$，由[定理 12.163 式 (6)](3-12-graph-trace.md#test)，对应的 $F$ 的模的上极限至多为 $2\pi^2 J\,\kappa_\infty m^2/n^2$。合计只需估计
$$
\sum_{n>D_0}n^{-2}\sum_{\substack{d\mid n\\d>D_0}}|b_d|
=\zeta(2)\sum_{d>D_0}|b_d|/d^2 .
$$
令 $H\to\infty$，再用 (8) 得 (9)。这一步始终先对有限个速度矩取上极限，没有假定它们分别收敛。

**证明第三步。** 固定一个足够大的 $D_0\ge M$，使 $2\pi^2\kappa_\infty M^2\zeta(2)\tau(D_0)<1/(4M)$。结合 (6) 和 (9)，对所有充分大的 $Y$ 都有
$$
\max_{\substack{1\le m<M\\1\le d\le D_0}}
|Z(m/d,dY)|\ge\frac{J}{M\sum_{d\le D_0}|b_d|}>0 .
\tag{10}
$$
这里的最大值只涉及固定有限个测试。对其中一个达到下界的测试，[推论 12.164 的证明](3-12-graph-trace.md#small)给出两种符号的积分下界。对应的频段起点为
$$
R^2=2(m/d)(dY)^2=mdX,\qquad X=2Y^2 .
$$
因此所用区间 $[mdX,2mdX]$ 总在 $[X,\Lambda X]$ 中，其中可取 $\Lambda=2(M-1)D_0$。正负部分及平方都非负，故 (2) 成立。四分之一圈返回由同一节末尾的缩放与有界势比较得到。$\square$

**结论的尺度。** 这里允许检测相位随频段在固定的有限表中切换。若另有[§12.53 的周期逼近](3-12-graph-periods.md#periods)，则[定理 12.166](3-12-graph-periods.md#detect)给出一个固定相位，对每个 $\lambda>1$ 都有相应的下界。只用 (1)，本节给出的是某个可能很大的固定倍数。即使如此，(2) 已足以排除计重数的对数余项。它没有给出观测投影下每个频率的可见性，也没有断言小孔以外的任意稠密矩阵都满足 (1)。

[§12.56　交汇如何改变谱](3-12-graph-interaction.md#fourth) · [§11.17　图与复算](3-11-graph.md#checks) · [§12.53　周期逼近](3-12-graph-periods.md#periods)
