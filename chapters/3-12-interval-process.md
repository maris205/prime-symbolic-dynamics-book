# 第十二章 §12.83　从有限个计数到整条误差曲线

[上一节](3-12-interval-primitive.md#mean)在比较窗口平均与逐点计数时遇到了长度 $\sqrt X$。在这个尺度上，[§12.78](3-12-interval-decorrelation.md#separation)已经算出了两个高度的协方差。本节让观测点连续移动，证明整条误差曲线有高斯极限。再把极限曲线的一小段放大，可以看到标准布朗运动。

回到[§12.73 的纯筛孔规则](3-12-anticorrelation-sieve.md#rule)，不使用反馈。所有孔位 $H=(H_p)_p$ 按直积 Haar 概率抽取一次，同一组孔位同时决定速度和返回角。模型参数与[§12.78 的实际谱](3-12-interval-decorrelation.md#cubes)相同。第一阶符号奇分量中，按重数计入不超过 $\kappa x$ 的正频率，令
$$
\begin{aligned}
E_H(x)&=\mathcal N_H(\kappa x)-x\big(\log x+\gamma+\log(2/\nu)-1\big),\\
\sigma(X)^2&=K(0)\sqrt X\,\log_2 X,\qquad
K(0)=\frac{16(5\sqrt2-6)}{225},\qquad
\rho(c)=K(c)/K(0).
\end{aligned}
\tag{1}
$$
这里 $K$ 是[§12.78 式 (12)](3-12-interval-decorrelation.md#separation)的临界间距协方差核。$\log$ 为自然对数，$\log_2$ 为以二为底的对数。固定 $A>0$，下文取 $X\to\infty$。

<a id="tail"></a>

## 一　短区间增量的尾概率

先在[§12.79 式 (1)](3-12-interval-increments.md#cross)的固定速度条件下使用公平交换概率 $\mathbb P_0$。对任意一组完整的顶层块 $\mathcal B$，写 $Z_{\mathcal B}(x)$ 为这些块的参考计数减去逐行中点平均后的和。它在公平交换下的均值为零。

**引理 12.238（实端点的增量尾界）。** 设 $X/2\le a\le b\le2X$，$h=b-a$，$D=Z_{\mathcal B}(b)-Z_{\mathcal B}(a)$。则对 $v>0$ 有
$$
\Pr_0(|D|\ge v)\le 2\exp\left(-c_1\min\left(
\frac{v^2}{(1+h)\log X},v\right)\right),\qquad
\mathbb E_0|D|^4\ll(1+h)^2\log^2 X .
\tag{2}
$$
常数对给定的速度界、$\nu$ 一致，不依赖保留哪些块。两端使用同一组交换位。

**证明。** 沿用[§12.80 式 (3)](3-12-interval-feedback.md#drop)的二次式。对每行，把区间参考计数减去它在该行网格上的最小值，得到实表 $0\le y_n\le2$。记每行当前格内的均值为 $m$，把 $m(2-m)$ 在所有行上相加，记为 $V$。最初有
$$
0\le V_{\rm start}\le 2\sum_n\operatorname{avg}_{\mathcal G_M} y_n
\ll (1+h)\log X .
\tag{3}
$$
事实上，减去的最小值非负，各行区间计数也非负，可先用全部块的中点平均控制。由[§12.79 式 (8)、(10)](3-12-interval-increments.md#increment)，中点与连续平均每块相差至多一，且连续平均的增量和为 $O((1+h)\log X)$。若 $b>2a$，先在 $2a$ 处分段，至多需要两段。

按层揭示各族的公平位。令 $S$ 为当前行均值之和，在一步中写
$$
\Delta S=\sum_i f_i\xi_i,\qquad
\Delta V=-P+\sum_i d_i\xi_i,\qquad
P=\sum_n u_n^2 .
$$
$u_n$ 为该行在正号选择下的均值改变量。给定过去后，$\xi_i$ 是各族独立的公平符号。每个符号只影响两行，故[引理 12.231](3-12-interval-feedback.md#drop)中允许至多四行的界仍然成立，即 $\sum_i f_i^2\le4P$、$\sum_i d_i^2\le16P$。

取 $B_*=64$、$|\lambda|\le1/256$。由 $\cosh z\le\exp(z^2/2)$，给定过去后
$$
\begin{aligned}
\log\mathbb E_0\!\left(\exp(\lambda\Delta S+B_*\lambda^2\Delta V)\mid
                  \text{过去}\right)
&\le -B_*\lambda^2P+\tfrac12\sum_i(\lambda f_i+B_*\lambda^2d_i)^2\\
&\le(-B_*+4+16B_*^2\lambda^2)\lambda^2P\le0 .
\end{aligned}
$$
只涉及 $M\ll X$ 的有限多个块。迭代条件期望，利用 $V_{\rm end}\ge0$ 及 $S_{\rm end}-S_{\rm start}=D$，得到
$$
\mathbb E_0\exp(\lambda D)\le
\exp(B_*\lambda^2 V_{\rm start})
\le\exp(C\lambda^2(1+h)\log X).
$$
分别对两个方向取 $|\lambda|=\min(1/256,v/(2C(1+h)\log X))$，即得 (2) 第一式。将尾界乘 $4v^3$ 积分，两段分别由高斯尾和指数尾控制，得到第二式。$\square$

<a id="process"></a>

## 二　实际谱的函数中心极限定理

在 $0\le t\le A$ 上定义
$$
Y_X(t)=\frac{E_H(X+t\sqrt X)}{\sigma(X)} .
$$
在 $t_k=k/\sqrt X$，$0\le k\le\lceil A\sqrt X\rceil$ 处用同一公式取值。相邻点间直线连接，再限制到 $[0,A]$，记为 $\widetilde Y_X$。这样每一步在原高度上恰好长一，最后一段允许只取一部分。

**定理 12.239（平方根窗口上的高斯过程）。** 存在连续的中心平稳高斯过程 $G$，使
$$
\boxed{\quad
\widetilde Y_X\ \Longrightarrow\ G\quad\text{于 }C[0,A],\qquad
\mathbb E G(s)G(t)=\rho(t-s).
\quad}
\tag{4}
$$
函数空间取一致范数。原计数误差与折线还满足
$$
\|Y_X-\widetilde Y_X\|_\infty\xrightarrow{\Pr}0 .
\tag{5}
$$
给定所有 $p\le Q=\lceil2X\rceil$ 的孔位后，(4)–(5) 对这些孔位的取值一致成立。(4) 的条件版本指对每个固定有界连续泛函，其条件期望一致趋于相应的高斯期望。

**证明第一步，在同一批大块上比较整段。** 记已给出的信息为 $\mathcal F_Q$，取不小于 $Q^{1/4}$ 的最小二次幂 $M_0$。用[§12.75](3-12-anticorrelation-limit.md#actual)的方法，只把速度截到 $p\le Q$，保留原来的角度。记 $N_Q^{\rm big}(x)$ 为 $M\ge M_0$ 的截层参考计数，$\overline N_Q^{\rm big}(x)$ 为逐行中点平均，$Z_Q(x)$ 为两者之差。

给定 $\mathcal F_Q$ 后，截层速度固定。在 $[X/2,2X]$ 内只需考虑 $M_0\le M\le C X$ 的块。由[引理 12.214](3-12-anticorrelation-sieve.md#law)，这些块上任何角度事件的条件概率都介于其公平概率的 $1-\epsilon_X$ 和 $1+\epsilon_X$ 倍之间，其中 $\epsilon_X\to0$。比较一次就适用于由这些角度算出的整条参考曲线，也适用于非负函数的条件期望。下文的条件界均对给定孔位一致。

用 $Z_Q(X+k)/\sigma(X)$ 在上述同一网格上插值，记作 $F_X$。取固定整数 $C_3$ 大于[§12.75 式 (10)](3-12-anticorrelation-limit.md#actual)中的位移界 $C_2$ 加二。考察所有左端点为 $X+k$ 的单位区间，其中
$$
-C_3\le k\le \lceil A\sqrt X\rceil+C_3,\qquad k\in\mathbb Z .
$$
每段的 $\overline N_Q^{\rm big}$ 增量是 $O(\log X)$，证明同 (3)。令 $U_X$ 为上述所有单位区间上 $Z_Q$ 的增量绝对值的最大值。对 $v\ge\log X$，由 (2) 对 $O_A(\sqrt X)$ 个事件取并，再作概率比较，得
$$
\Pr(U_X>v\mid\mathcal F_Q)\ll_A\sqrt X\,e^{-c_2 v}.
$$
从充分大的 $C_4\log X$ 起积分这一尾界，得 $\mathbb E(U_X^4\mid\mathcal F_Q)\ll_A\log^4 X$。因此所有这些单位区间上 $N_Q^{\rm big}$ 的增量同时是 $O(\log X+U_X)$，且以趋于一的条件概率同时是 $O(\log X)$。

对 $x=X+t\sqrt X$，$0\le t\le t_{\lceil A\sqrt X\rceil}$，由[§12.75 式 (9)–(11)](3-12-anticorrelation-limit.md#actual)，有
$$
Z_Q(x-C_2)-C_5(M_0+\log X)
\le E_H(x)\le
Z_Q(x+C_2)+C_5(M_0+\log X).
\tag{6}
$$
这些夹逼使用同一个 $Q$。因为 $x\asymp X$ 且 $x\le Q$，截层带来的逐支位移仍是 $O(1)$，删去的小块共 $O(M_0)$ 行，主部在固定长度内只变动 $O(\log X)$。由计数及其中点平均的单调性，$Z_Q(x\pm C_2)$ 与邻近两个网点的 $Z_Q$ 都至多相差 $O(\log X+U_X)$。故
$$
\|Y_X-F_X\|_\infty+\|\widetilde Y_X-F_X\|_\infty
\ll \frac{M_0+\log X+U_X}{\sigma(X)} .
\tag{7}
$$
右端的条件四阶矩为 $O_A((\log X)^{-2})$，这就得到 (5)。这里原曲线右连续，取上确界时只需有理点及区间右端点。

**第二步，控制插值后的短距变化。** 在两个不同的网点 $t_i,t_j$ 上，(2) 的条件版本给出
$$
\mathbb E\!\left(|F_X(t_j)-F_X(t_i)|^4\mid\mathcal F_Q\right)
\ll \frac{(1+|j-i|)^2\log^2 X}{X(\log_2 X)^2}
\ll |t_j-t_i|^2 .
$$
设网距为 $\Delta=X^{-1/2}$。一个网格段内相距 $l\le\Delta$ 的两点，其增量的四阶矩至多为 $O((l/\Delta)^4\Delta^2)=O(l^2)$。跨格时，分成两端的残段和中间由网点限定的整段，至多三项相加。由 $(|a|+|b|+|c|)^4\le27(|a|^4+|b|^4+|c|^4)$ 得
$$
\mathbb E\!\left(|F_X(t)-F_X(s)|^4\mid\mathcal F_Q\right)
\ll |t-s|^2 \qquad (0\le s,t\le A).
\tag{8}
$$

**第三步，从有限维收敛到整条曲线。** 由[定理 12.228](3-12-interval-decorrelation.md#cubes)，任意有限组 $t$ 上的 $Y_X$ 在给定 $\mathcal F_Q$ 后趋于中心高斯向量，协方差为 $\rho(t-s)$。由 (7)，$F_X$ 也有同一有限维极限。下面直接证明这些极限给出连续过程，并验证一致范数下的收敛。

在 $[0,A]$ 的全部二进分点上先构造高斯变量。核 $\rho(t-s)$ 的每个有限矩阵都是非负定的，因为它是协方差矩阵的极限。取形式向量 $e_t$，规定 $\langle e_s,e_t\rangle=\rho(t-s)$，除去零范数向量后依次正交归一化。按得到的正交基取独立标准正态变量，用每个 $e_t$ 的坐标作线性组合，即得所需的 $G(t)$。枚举分点后按此顺序构造，每个已列向量只用有限个基向量。

由[§12.78 式 (14)](3-12-interval-decorrelation.md#separation)，
$$
1-\rho(v)\sim q|v|,\qquad
q=\frac{\log 2}{4K(0)} .
\tag{9}
$$
因此在分点上 $\mathbb E|G(t)-G(s)|^4=3[2(1-\rho(t-s))]^2\ll_A|t-s|^2$。对 $G$ 和 $F_X$ 都可用下面的同一个二进估计。令 $\Pi_j f$ 为在 $kA/2^j$ 上取值的折线，$D_j(f)$ 为该网上相邻值之差的最大绝对值。由四阶矩界，
$$
\mathbb E D_j(f)^4\ll_A 2^j(A/2^j)^2,\qquad
\|\Pi_{j+1}f-\Pi_j f\|_\infty\le D_{j+1}(f).
$$
对 $F_X$，期望仍可取为条件期望。因为 $\sum_j\mathbb E D_j(f)<\infty$，高斯折线几乎处处一致收敛，给出连续版本。用 $\rho$ 的连续性逼近任意实数分点，所得过程仍为中心高斯过程，协方差如 (4)。它的有限维分布在同时平移时间时保持不变。对不同的 $A$，这些分布相容。对已经连续的 $F_X$，折线按一致范数收敛到原函数。两种情形都有
$$
\mathbb E\|f-\Pi_j f\|_\infty\ll_A 2^{-j/4}.
\tag{10}
$$

取任意有界 Lipschitz 泛函。由 (10)，其在原函数与第 $j$ 层折线上的期望相差 $O(2^{-j/4})$。固定 $j$ 后只涉及有限个观测点，故先令 $X\to\infty$ 再令 $j\to\infty$，得到 $F_X$ 的条件期望极限。由 (7) 和泛函的有界性，$\widetilde Y_X$ 的极限也相同。

这已经蕴含有界连续泛函的结论。确实，对任意非空闭集 $D$，用 $(1-\operatorname{dist}(f,D)/\epsilon)_+$ 从上逼近其指示函数，得到闭集概率的上极限界。取补集给出开集的下极限界。把这两条界用于有界连续泛函的各个水平集，在极限分布没有原子的水平处得到概率收敛，再对水平积分即可。此证明对任意依赖 $X$ 选取的已知孔位都成立，所以条件收敛一致。再对已知孔位平均得到无条件结论。$\square$

**整段平均的二阶矩。** [§12.78 式 (19)](3-12-interval-decorrelation.md#cubes)给出 $F_X(0)$ 的条件四阶矩一致有界。又有 $\|F_X\|_\infty\le |F_X(0)|+\sum_{j\ge0}D_j(F_X)$，其中各 $D_j$ 的条件四范数为 $O_A(2^{-j/4})$。由四范数三角不等式及 (7)，$\mathbb E(\|Y_X\|_\infty^4\mid\mathcal F_Q)\ll_A1$。因此对固定的可积权 $\varphi$，$\int_0^A\varphi(t)Y_X(t)\,dt$ 收敛到相应高斯积分的分布，一阶矩和二阶矩也收敛。事实上积分在折线上是一致范数下的连续泛函，(7) 允许换回原曲线，而一致四阶矩界允许截去二阶矩的远尾。

<a id="brownian"></a>

## 三　极限曲线在一点附近的形状

**推论（布朗运动的局部极限）。** 固定 $0\le t_0<A$ 及 $L>0$。当 $\delta\downarrow0$ 时，在 $\mathbb R\times C[0,L]$ 中有
$$
\left(G(t_0),\ \frac{G(t_0+\delta t)-G(t_0)}{\sqrt{2q\delta}}\right)
\ \Longrightarrow\ (Z,B(t)).
\tag{11}
$$
这里 $Z$ 是标准正态变量，$B$ 为标准布朗运动，两者独立。取 $\delta$ 充分小使 $t_0+\delta L\le A$。

**证明。** 两个放大后增量的协方差为
$$
\frac{\rho(\delta(t-s))-\rho(\delta t)-\rho(\delta s)+1}{2q\delta}
\longrightarrow\frac{t+s-|t-s|}{2}=\min(s,t).
$$
它们各自与 $G(t_0)$ 的协方差为 $O_L(\sqrt\delta)$。联合向量为高斯向量，因此有限维极限给出独立的基点值与布朗运动。由 (9)，放大后的过程在 $s,t$ 间的增量方差为 $O_L(|t-s|)$，四阶矩为 $O_L(|t-s|^2)$。对它和协方差为 $\min(s,t)$ 的高斯极限重复 (10) 的折线论证，便得 (11)。$\square$

对实际误差折线，先固定 $\delta$，再由 (4) 取 $X\to\infty$，最后令 $\delta\downarrow0$，就有同样的联合极限。换回未归一化的误差，若 $\widetilde E_X(t)=\sigma(X)\widetilde Y_X(t)$，第二个分量为
$$
\frac{\widetilde E_X(t_0+\delta t)-\widetilde E_X(t_0)}
     {\sqrt{\delta\sqrt X\,\log X/2}} ,
\tag{12}
$$
因为 $2q\sigma(X)^2=\sqrt X\,\log X/2$。这一步使用两次依次取极限，没有给出任意 $\delta=\delta(X)\to0$ 时的结论。

**例子，平均与剩余量的相关方向。** 取极限曲线的单侧平均 $A_h=h^{-1}\int_0^h G(t)\,dt$，记 $D_h=G(0)-A_h$。由 (9)，
$$
\begin{aligned}
\mathbb E A_h G(0)&=h^{-1}\int_0^h\rho(t)\,dt
=1-qh/2+o(h),\\
\mathbb E A_h^2&=2h^{-2}\int_0^h(h-t)\rho(t)\,dt
=1-qh/3+o(h).
\end{aligned}
$$
故 $\operatorname{Cov}(A_h,D_h)=-qh/6+o(h)$，$\operatorname{Var}(D_h)=2qh/3+o(h)$，相关系数趋于零。若改用内点 $t_0$ 及其两侧各长 $h/2$ 的居中平均，第一式变成 $1-qh/4+o(h)$，第二式不变，协方差变为 $qh/12+o(h)$。仅改变窗口放在观测点的哪一侧，相关方向就可能改变。

这些结论描述孔位总体上的分布。每次观测整条误差曲线时只用一个算子。它们没有指定自然原点的误差曲线，也没有证明[加入反馈的选角](3-12-interval-feedback.md#uniform)具有同样的随机极限。

[§12.78　临界间距的相关核](3-12-interval-decorrelation.md#separation) · [§12.80　区间表的二次式](3-12-interval-feedback.md#drop) · [§12.82　立方区间的平均](3-12-interval-primitive.md#mean) · [§12.84　相关核的积分与尾部抵消](3-12-interval-cancellation.md#zero)
