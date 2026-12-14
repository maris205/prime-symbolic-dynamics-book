# 第六章 §6.16　词数的精确递推与重整化轮廓

在 [§6.14](2-6-language-entropy.md#accumulation) 的临界参数列上，参数距离每缩小约 $\Lambda$ 倍，熵缺口减半。如果在两级之间也按同样规律缩放，会看到一条什么样的曲线？

本节先把整套语言的计数归结为端点的符号行程。由此可证明，在带合并点左侧，幂律前的系数按对数尺度重复，而且确实有起伏。最后把同一条曲线用到每一步都在变化的日程上。

<a id="triangular"></a>

## 一　只用端点行程计算全部词数

沿用 [§6.15 式 (1)](2-6-driven-language-phase.md#survival) 的偶映射 $Q_i$ 和区间 $A_i=[-a_i,a_i]$。在时刻 $i$ 从 $-a_i$ 的右侧出发，记前 $r$ 个符号的乘积为 $s_{i,r}$，其中 $s_{i,0}=1$。这里取**区间内部的单侧极限行程**。若端点恰好过零，先让初值从内部逼近再读符号。对任意有限 $r$，切点有限，所以定义无歧义。

取两个对角元为 $1$ 的上三角矩阵 $S,T$。在 $j>i$ 时，令
$$
S_{ij}=s_{i,j-i},\qquad
T_{ij}=\#\{x_i\in\operatorname{int}A_i:
       x_{j-1}=0,\ x_k\ne0\ (i\le k<j-1)\}.
$$
$T_{i,i+1}=1$ 数的就是起点本身为零。对任意有限时段取主子矩阵即可。

**命题 6.37（切点与端点的逆矩阵）。** 有
$$
TS=I,\qquad
N_L=\sum_{j=0}^L T_{0j}.
\tag{1}
$$
特别地，令 $b_j=T_{0j}$，则 $b_0=1$，并且
$$
b_n=-\sum_{k=0}^{n-1} b_k s_{k,n-k}.
\tag{2}
$$
只需 $O(L^2)$ 次映射求值和整数加减，就能计算 $N_1,\ldots,N_L$。这是运算次数，不含为判定符号而增加的位精度。

**证明。** 固定 $i<j$，按时刻 $i,\ldots,j-2$ 的全部内部切点分段。把 $x_i$ 送到 $x_{j-1}$ 的复合在每段上严格单调，方向是前 $j-i-1$ 个符号的乘积。该段内部新零点的个数等于
$$
\frac12\bigl(\text{右端的符号乘积}-\text{左端的符号乘积}\bigr),
$$
其中乘积含末位 $j-1$，两端均从段内取极限。这是把末值的变号方向乘以单调方向。

对全部区间求和。最外面两个端点首位相反、后续相同，共贡献 $-s_{i,j-i}$。若某内部切点首次在 $k-1$ 过零，走到这一位为止的符号乘积在切点左侧为 $-1$、右侧为 $+1$。因为这一位的符号随着前面复合的方向一同翻转。下一步两侧都从 $-a_k$ 的右侧接近，余下乘积相同，故该切点贡献 $-s_{k,j-k}$。相加即得
$$
T_{ij}=-\sum_{k=i}^{j-1} T_{ik}S_{kj}.
$$
这正是 (1) 的非对角等式。每个切点按第一次过零只计一次，加上最初的一段便得词数。$\square$

自治时矩阵沿每条对角线恒定，(2) 退化为幂级数的卷积求逆。用符号方向和临界行程计算单调段数的经典背景见 [Milnor 与 Thurston，On iterated maps of the interval，第 5 节](https://websites.umich.edu/~kochsc/MilnorThurston.pdf)。上三角形式保留了每段轨道各自的起始时刻。

<a id="loss-sum"></a>

## 二　从首次过零到完整的熵损失

对每个 $k$ 定义非负权重
$$
e_{k,r}=2^{-r}(1+s_{k,r})\quad(r\ge1),\qquad
D_k^{\rm end}=\sum_{r\ge1}e_{k,r}.
$$
在第一次非正像 $M_k$ 以前，从负端点出发的乘积为负。首次像为零时，正端点从内部接近，其非正像从负侧接近。因此 $e_{k,r}=0$ 对 $r\le M_k$ 成立，若 $M_k<\infty$ 则 $e_{k,M_k+1}=2^{-M_k}$。所以
$$
2^{-M_k}\le D_k^{\rm end}\le2^{1-M_k}.
\tag{3}
$$
$M_k=\infty$ 时两侧都按零算。这个权重还用到了过零以后的全部符号。

**定理 6.38（累积损失的首项）。** 若 $M_k\to\infty$ 且 $\sum 2^{-M_k}=\infty$，则
$$
-\log p_L\sim\frac12\sum_{k<L}D_k^{\rm end}.
\tag{4}
$$
在冻结二次族 $u\uparrow c$ 时，所有行的权重相同，记为 $D^{\rm end}(u)$，则
$$
\log2-h(u)\sim\tfrac12 D^{\rm end}(u).
\tag{5}
$$

**证明。** 置 $w_k=b_k/2^k$、$R_n=N_n/N_{n-1}$、$\lambda_n=1-p_n/p_{n-1}=1-R_n/2$。由 (2)，
$$
p_{n-1}-p_n=\sum_{k<n} w_k e_{k,n-k},
\quad
\lambda_n=\sum_{k<n}\frac{b_k}{N_k}\,
            \frac{p_k}{p_{n-1}}e_{k,n-k}.
\tag{6}
$$
每个严格词至少可延长一位，故 $1\le R_n\le2$。若最近 $m$ 行 $k=n-m,\ldots,n-1$ 有 $M_k\ge m$，则它们的贡献为零。用 $1+s_{k,r}\le2$ 得
$$
\lambda_n\le N_{n-m-1}/N_{n-1}\qquad(n>m).
\tag{7}
$$

先证 $R_n\to2$。由定理 6.34 的满熵结论，在任意晚的地方都能找到连续四项 $R_n\ge3/2$，否则每四项中至少一项使平均对数增长率严格低于 $\log2$。选到 $M_k\ge4$ 已经永久成立之后，用 (7) 归纳，因 $2(1-(3/2)^{-4})>3/2$，以后的每项也都至少为 $3/2$。再对任意固定 $m$ 使用 (7)，得 $\limsup\lambda_n\le(3/2)^{-m}$。于是 $b_k/N_k=1-1/R_k\to1/2$。

接下来不能直接将 (6) 中的 $p_k/p_{n-1}$ 换成 $1$，因为长行程会积累误差。固定 $m\ge4$，选 $K$ 使 $k\ge K$ 时 $M_k\ge m$ 且增长比都至少为 $3/2$。对于 $n>k\ge K$，
$$
0\le\frac{p_k}{p_{n-1}}-1
=\sum_{j=k+1}^{n-1}\lambda_j\frac{p_k}{p_j}
\le\sum_{j=k+1}^{n-1}\lambda_j(4/3)^{j-k}.
$$
令 $V_L=\sum_{n\le L,\ n\ge1}\lambda_n$。对 (6) 从 $1$ 加到 $L$，用上式并交换有限求和顺序。因为 $\sum_{r>l} e_{k,r}\le 2^{1-\max(m,l)}$，后段替换的总误差至多为
$$
V_L\sum_{l\ge1}(4/3)^l 2^{1-\max(m,l)}
\le C(2/3)^m V_L .
\tag{8}
$$
前 $K$ 行的总贡献对固定 $K$ 有界，因为 $p_k/p_{n-1}$ 至多按 $(4/3)^n$ 增长而 $e_{k,n-k}$ 按 $2^{-n}$ 衰减。替换后把各行补到无穷，遗漏权重之和不超过 $\sum_{k<L}2^{1-(L-k)}<2$。最后 $b_k/N_k\to1/2$，且 (3) 的和发散。先让 $L\to\infty$，再让 $m\to\infty$，得到 $V_L\sim\frac12\sum_{k<L}D_k^{\rm end}$。由 $\lambda_n\to0$ 和 $-\log(1-\lambda_n)\sim\lambda_n$ 得 (4)，零项按零处理。

对冻结参数，记 $M_k=M$。当 $u\uparrow c$ 时 $M\to\infty$。前 $M$ 个增长比均为 $2$。由 (7) 归纳，对 $M\ge4$ 有全部 $R_n\ge3/2$、$\lambda_n\le(3/2)^{-M}$，从而 $b_k/N_k=1/2+O((3/2)^{-M})$ 对 $k\ge1$ 一致。此时 (8) 可从第零行起用 $m=M$。第零行 $b_0/N_0=1$ 的例外只贡献有界误差。又因 $0\le-\log(1-\lambda_n)-\lambda_n\le C(3/2)^{-M}\lambda_n$，将 $V_L$ 换成 $-\log p_L$ 的相对误差也趋于零。先除以 $L$ 令 $L\to\infty$，再令 $M\to\infty$，即得 (5)。$\square$

<a id="renormalization"></a>

## 三　一个精确的尺度方程

在极限映射 $G=G_c$ 上，记 $P=P_c$ 为正逆支，$\psi=\psi_c$ 为 [§6.14 式 (8)](2-6-language-entropy.md#accumulation) 的线性化坐标，$D=\psi(0)>0$。于是
$$
\psi(b)=0,\qquad \psi'(b)=-1,\qquad
\psi(P(x))=\Lambda^{-1}\psi(x)\quad(0\le x\le b).
$$
给轨道的方向序列以二进权重，令
$$
H(x)=1+\sum_{r\ge1}2^{-r}
\prod_{j=0}^{r-1}\operatorname{sgn}(G^j(x)),\qquad -b\le x\le b.
$$
取 $\operatorname{sgn}0=0$。这里可在撞零时截断，原因如下。由定义 $0\le H\le2$，并且
$$
H(x)=1+\tfrac12\operatorname{sgn}(x)H(G(x)),\qquad
H(-x)=2-H(x),\qquad H(b)=2,\quad H(-b)=0 .
\tag{9}
$$
没有撞零时，任意有限前缀在邻域内稳定，几何尾一致小。撞零时，下一步到达 $-b$，从这里出发的方向和为零，因此两侧极限也等于截断值。这就证明了 $H$ 连续。

定义
$$
Q(z)=2-H(\psi^{-1}(z)),\qquad 0\le z\le D .
$$
这里无下标的 $Q$ 是尺度函数，带下标的 $Q_i$ 仍表示两步映射。$Q(0)=0$、$Q(D)=1$。若 $H(x)=2$ 则每个方向乘积都为正，要求轨道始终为正，由 §6.14 式 (1) 只有 $x=b$ 可以做到。所以 $Q(z)>0$ 对 $z>0$ 成立。

**定理 6.39（重整化轮廓）。** 设 $\gamma=\log2/\log\Lambda$，则
$$
Q(z/\Lambda)=\tfrac12 Q(z),\qquad
Q(z)=z^\gamma\,\Phi\!\left(\log_\Lambda\frac{D}{z}\right),\qquad 0<z\le D ,
\tag{10}
$$
其中 $\Phi$ 连续、严格为正、周期为 $1$，且非常数。

**证明。** 正支关系 $H(P(x))=1+H(x)/2$ 与 $\psi(P(x))=\psi(x)/\Lambda$ 合起来给出第一式。在 $[D/\Lambda,D]$ 上定义 $\Phi(\log_\Lambda(D/z))=Q(z)/z^\gamma$，两端数值相同，周期延拓即得第二式。由紧性可知 $Q(z)\asymp z^\gamma$。

还须排除恰好为纯幂的可能。对 $x\downarrow0$，$G(x)=-b+O(x^2)$。对称性与 (9) 给出
$$
H(x)-1=\tfrac12 H(G(x))
=\tfrac12 Q(\psi(-G(x)))=O(x^{2\gamma}).
$$
因为 $\Lambda<4$，有 $2\gamma>1$，故 $H'(0+)=0$。若 $\Phi$ 为常数，则 $H(x)=2-(\psi(x)/D)^\gamma$，右导数在零处为 $-\gamma\psi'(0)/D>0$，与前式矛盾。$\square$

![熵缺口除以主幂后的对数周期轮廓](../figures/entropy-profile.png)

**图 6.16.1**　取 $0\le x\le P(0)$，横轴为 $\log_\Lambda(D/\psi(x))$。两端相接就是一个周期。1201 个样点的纵坐标约在 $1.54200$ 与 $1.63233$ 之间。改变计算精度、逆推步数和级数截断后，同一样点的最大变动小于 $3\cdot10^{-12}$。这只检验数值稳定性，图中的采样极值没有作为严格极值界使用。[绘图程序](../figures/entropy-profile.py)

<a id="same-profile"></a>

## 四　冻结熵和非自治词数共享哪一条曲线

沿用 $B=1+b^2/(1+2cb)$，$K=D/B$。以下各式在 $Bd$ 足够小时使用 $Q(Bd)$，求和时可略过有限多个较早的时刻。

**定理 6.40（冻结与漂移的首项）。** 当 $u=c-d\uparrow c$ 时，
$$
\boxed{\quad \log2-h(c-d)\sim \tfrac12 Q(Bd)
=\frac{B^\gamma}{2}\,d^\gamma\,
 \Phi\!\left(\log_\Lambda\frac{K}{d}\right).\quad}
\tag{11}
$$
对[定理 6.35](2-6-driven-language-phase.md#quadratic-drift) 的任意单调日程，若 $\sum_i d_i^\gamma=\infty$，则
$$
\boxed{\quad -\log p_L\sim\frac12\sum_{i<L} Q(Bd_i)
\sim\sum_{i<L}\bigl(\log2-h(u_{t_i-1})\bigr).\quad}
\tag{12}
$$
这里 $d_i=c-u_{t_i-1}$。第二个等价式比较真实非自治轨道的组合计数与逐时冻结的熵缺口之和。

**证明第一步，确定离开不动点时的位置。** 先取冻结参数 $u=c-d$。当 $d\downarrow0$ 时，选整数 $k=k(d)$ 使
$$
z=\Lambda^k Bd\in[D/\Lambda^2,D/\Lambda].
$$
则 $k\to\infty$ 且 $kd\to0$。对 $x$ 在 $(0,b)$ 的任一固定紧子区间中，由 §6.14 的一致线性化有
$$
P_u^k(x)=p(u)-\Lambda^{-k}\bigl(\psi(x)+o(1)\bigr),\qquad
\Lambda^k(a-P_u^k(x))=\psi(x)-z+o(1).
\tag{13}
$$
由于 $\psi$ 严格递减且导数远离零，选 $x$ 在 $\psi^{-1}(z)$ 的两侧夹住它。由 (13) 和正支单调性，从 $a$ 出发的前 $k$ 个像都为正，且第 $k$ 个像为 $\psi^{-1}(z)+o(1)$。事实上，用上下两个 $x$ 回拉的初值夹住 $a$，两条界轨道在这段内均为正。此处只需代数延拓的正支，比较轨道可暂时越过 $a$。

同一结论适用于一列越来越晚的起点 $i$，只要沿该列有
$$
d_{i+j}/d_i\to1\qquad\text{对每个固定 }j\ge0 .
\tag{14}
$$
令 $d=d_i$，冻结值取 $u_{t_i-1}$。把 $P_u^k(x)$ 换为 $P_i\circ\cdots\circ P_{i+k-1}(x)$。逐支替换时，第 $j$ 支的误差至多为 $C\,0.65^j(d_i-d_{i+j+1})$，因为该支所用的两个参数介于 $u_{t_i-1}$ 和 $u_{t_{i+j+1}-1}$ 之间。由 (14) 及几何尾，误差总和为 $o(d_i)$，所以 (13) 仍成立。

**第二步，用符号权重读出离开后的轨道。** 从正端点 $a_i$ 的内侧开始，把方向乘积按 (9) 的方式求和，记为 $H_i(a_i^-)$。同样可在其他点取相应侧的行程。由偶性，正负端点从第二位起行程相同，故 $D_i^{\rm end}=2-H_i(a_i^-)$。前 $k$ 位均为正时，连续使用递推得到
$$
D_i^{\rm end}=2^{-k}\bigl(2-H_{i+k}(x_k^-)\bigr),
$$
其中 $x_k$ 是从正端点经过 $k$ 步后的像，本式也适用于冻结日程。

当起点趋于某个 $x\in[-b,b]$，且后续每个固定步的映射趋于 $G_c$，这些单侧权重和趋于 $H(x)$。若极限轨道不撞零，由前缀稳定和几何尾即得。若首次撞零，下一步的极限为 $-b$，后续权重和趋于 $H(-b)=0$，所以撞零位选哪一侧都给出同一极限。对紧区间中的 $z$ 逐子列使用这一结论和第一步可得
$$
D_i^{\rm end}=2^{-k}(Q(z)+o(1))\sim Q(Bd_i).
\tag{15}
$$
其中用到 $Q(z)$ 在所选紧区间上有正下界。冻结情形把左边换成 $D^{\rm end}(c-d)$，右边换成 $Q(Bd)$。结合 (5) 得到 (11)。特别地，沿 $v_m$ 有 $\log_\Lambda(K/\delta_m)=m+o(1)$，与 §6.14 的系数完全一致。

**第三步，在求和后去掉局部慢变假设。** 给定 $\varepsilon>0$，存在整数 $J\ge2$，使所有充分晚且 $d_{i+J}\ge(1-1/J)d_i$ 的位置都满足
$$
|D_i^{\rm end}/Q(Bd_i)-1|<\varepsilon .
$$
否则取 $J\to\infty$ 选出越来越晚的反例，单调性使该子列满足 (14)，与 (15) 矛盾。在余下的位置有
$$
\sum_{i:\ d_{i+J}<(1-1/J)d_i}d_i^\gamma
\le\frac{\sum_{i\ge0}(d_i^\gamma-d_{i+J}^\gamma)}
           {1-(1-1/J)^\gamma}
\le\frac{Jd_0^\gamma}{1-(1-1/J)^\gamma}<\infty .
$$
由 (3)、§6.15 式 (6) 以及 (10)，这些位置对两种和都只贡献有界量。总和发散时令 $\varepsilon\downarrow0$，即得 $\sum D_i^{\rm end}\sim\sum Q(Bd_i)$。再用 (4)、(11) 得 (12)。$\square$

**用冻结系统的熵独立检查两个相位。** 令 $d=\delta_m/q$，取 $q=1.3,2.5$。两列都趋向同一参数 $c$，但 (11) 的相位模 $1$ 分别趋于 $0.253275$ 和 $0.884546$。下表直接从冻结系统的符号行程计算 $2(\log2-h(c-d))/(Bd)^\gamma$，没有用图 6.16.1 的采样值。

| $m$ | $q=1.3$ | $q=2.5$ |
|---:|---:|---:|
| 8 | 1.65765128 | 1.56030091 |
| 16 | 1.63245812 | 1.54660395 |
| 24 | 1.63227272 | 1.54649954 |
| 32 | 1.63227166 | 1.54649894 |
| 40 | 1.63227166 | 1.54649894 |

为说明算法，记冻结时的 $S(z)=\sum_{r\ge0}s_{0,r}z^r$。由 (1) 的卷积形式，收敛圆内有
$$
S(z)(1-z)\sum_{L\ge0}N_L z^L=1.
$$
所以 $S$ 的最小正根恰为 $e^{-h}$，这里 $h>0$。事实上在词数级数的收敛半径 $e^{-h}$ 处，由次乘性 $N_L\ge e^{hL}$，级数沿实轴从左发散，$S$ 在该点解析且必须取零。更小的正数处由等式可知没有零点。

[冻结熵的独立程序](../examples/entropy_profile_check.py) 外包前 112 项符号。表中各例的前八个非恒定项系数都为 $-1$，$S$ 在 $[0,0.51]$ 严格递减，因为 $\sum_{r\ge9}r(0.51)^{r-1}<1$。用尾界 $0.51^{113}/0.49$ 配合二分，将根夹在宽度小于 $10^{-29}$ 的区间内。最后的对数和幂以高精度小数显示。

<a id="log-drift"></a>

## 五　回到原来的对数漂移

**推论 6.41。** 对 $u_t=c-\kappa/\log^2(t+2)$，$\kappa>0$ 固定，
$$
-\log p_L\sim
\frac{L}{2}\,Q\!\left(\frac{B\kappa}{(\log L)^2}\right)
=\frac{(B\kappa)^\gamma L}{2(\log L)^{2\gamma}}\,
\Phi\!\left(\log_\Lambda\frac{K(\log L)^2}{\kappa}\right).
\tag{16}
$$
因此把 $-\log p_L$ 除以 $L/(\log L)^{2\gamma}$ 后，余下的量以 $\log\log L$ 为变量呈渐近周期变化，周期可取 $\frac12\log\Lambda$。

**证明。** 固定 $0<\eta<1$，在 $\eta L\le i<L$ 上 $d_i/(\kappa/(\log L)^2)\to1$ 一致。由 $\Phi$ 的周期性、一致连续性和正下界，(12) 中这些项都渐近等于同一个 $Q(B\kappa/(\log L)^2)$。前 $\sqrt L$ 项只贡献 $O(\sqrt L)$，从 $\sqrt L$ 到 $\eta L$ 的部分贡献 $O(\eta L/(\log L)^{2\gamma})$。令 $\eta\downarrow0$ 得 (16)。相位单调趋于无穷且相邻增量趋于零，故整数 $L$ 也能逼近每个相位。由定理 6.39，归一化量没有单一极限。$\square$

**推论 6.42（临界幂次上的平均）。** 若 $c-u_t\sim\kappa t^{-1/\gamma}$，仍要求日程非递减，则
$$
p_L=L^{-\zeta+o(1)},\qquad
\zeta=\frac{(B\kappa)^\gamma}{4}\int_0^1\Phi(v)\,dv .
\tag{17}
$$

**证明。** 在 (12) 中，$d_i\sim \kappa(2i)^{-1/\gamma}$。相位等于 $\log_2 i$ 加一个常数和 $o(1)$，而 $\frac12(Bd_i)^\gamma\sim (B\kappa)^\gamma/(4i)$。对固定相移 $\theta$，每一块 $2^j\le i<2^{j+1}$ 都有黎曼和极限
$$
\sum_{i=2^j}^{2^{j+1}-1}\frac{\Phi(\log_2 i+\theta)}{i}
\ \longrightarrow\ \int_1^2\frac{\Phi(\log_2 x+\theta)}{x}\,dx
=(\log2)\int_0^1\Phi(v)\,dv .
$$
最后一块的贡献有界，完整块数为 $\log_2 L+O(1)$。相加得到 (17)。对数漂移在首项中保留了相位，临界幂次则恰好平均了整条曲线。$\square$

<a id="waiting-time"></a>

## 六　等到什么时候，所有同长词都允许

每次改变起点 $t_i=t_0+2i$，都允许在相应的 $A_i$ 中重新取初值。记 $T_m$ 为长度 $m+1$ 的**全部**词第一次都能实现的时刻，$T_m^{\rm all}$ 为从该时刻起每个后续同相位起点都能读全这些词的最早时刻。两个定义不能预先假定相同。

**推论 6.43（读全词典的时间）。** 设参数从下方单调趋于 $c$ 且始终小于 $c$。令 $K=\psi_c(0)/B$，与 §6.14 的临界参数聚集常数相同。对于两类日程有
$$
\begin{aligned}
c-u_t\sim\kappa t^{-\alpha}
&\quad\Longrightarrow\quad
 T_m\sim T_m^{\rm all}\sim(\kappa/K)^{1/\alpha}\Lambda^{m/\alpha},\\
c-u_t\sim\kappa/(\log t)^2
&\quad\Longrightarrow\quad
\log T_m\sim\log T_m^{\rm all}\sim\sqrt{\kappa/K}\,\Lambda^{m/2}.
\end{aligned}
\tag{18}
$$
其中 $\alpha,\kappa>0$。第二行只比较时间的对数。对原日程，词长每多一位，等待时间的对数约乘 $\sqrt\Lambda\approx1.67857$。

**证明。** 根据[推论 6.33a](2-6-driven-language-phase.md#all-words) 和 §6.15 式 (8)，在 $t_i$ 能读全长度 $m+1$ 恰好等价于 $a_i>W_{i,m}$。每个固定起点的 $M_i$ 有限，因在保持正值时，轨道被限制在 $[0,a_i]$，且 $Q_j(x)\le G_{u_{t_j}}(x)<x$ 在这个固定区间上有统一的正下降量。这由 $a_i<b$ 及 §6.14 式 (1) 的紧性给出。另一方面 $M_i\to\infty$，所以两种时间都存在且随 $m$ 趋于无穷。

两类日程均满足 (14)。当 $d_i\Lambda^m$ 落在任意固定的正紧区间时，(13) 在 $x=0$ 同样成立，因为 §6.14 的逆支乘积极限在零处也一致。因此
$$
\Lambda^m(a_i-W_{i,m})=D-B\Lambda^m d_i+o(1).
$$
若 $d_i\Lambda^m$ 趋于零或无穷，§6.15 式 (6) 已分别给出可读全或不能读全。故对每个固定 $0<\varepsilon<1$，充分大的 $m$ 满足
$$
d_i\le(1-\varepsilon)K\Lambda^{-m}\ \Longrightarrow\ M_i>m,\qquad
d_i\ge(1+\varepsilon)K\Lambda^{-m}\ \Longrightarrow\ M_i\le m .
$$
用单调的 $d_i$ 在两个阈值上的到达时刻夹住 $T_m$ 与 $T_m^{\rm all}$。代入给定的参数律并令 $\varepsilon\downarrow0$ 即得 (18)。$\square$

**对原日程，两种时间实际相同。** 若 $u_t$ 有连续可微的延拓，$u_t'>0$ 且导数非增，则每个有限正前缀条件一旦成立就持续成立。为证这一点，将起点 $t$ 连续移动。当前输入为 $x(t)$，两步参数为 $u=u_{t+2j}$、$v=u_{t+2j+1}$。从 $x_0'=u_{t-1}'$ 开始，假设 $x'\ge u_{t+2j-1}'$。若当前正支的两步像 $Y=1-v(1-ux^2)^2$ 非负，则 $x>0.33$，且
$$
Y'=(1-ux^2)\bigl(4uvx x'+2v x^2 u'-(1-ux^2)v'\bigr)
\ge (1-ux^2)(4uvx+2v x^2+ux^2-1)v'>v'.
$$
末个不等式和 §6.14 的导数估计相同，用 $1.5\le u,v\le1.544$、$0.33<x\le0.544$ 即可。归纳可知，在保持此前正号的区域内，每一位取零时都向上横截。因此全正词一旦允许便不再消失。原式 $u_t=c-1/\log^2(t+2)$ 满足这些条件。

从 $t_0=1000$ 开始，只取偶数起点，每次允许在 $[-(u_{t-1}-1),u_{t-1}-1]$ 重新选初值。下表按全正词做整数二分，再由 (2) 独立核对分界两侧的词数。

| 词长 $m+1$ | 第一个读全的偶数起点 $T_m$ | $T_m-2$ 的词数 | $T_m$ 的词数 |
|---:|---:|---:|---:|
| 5 | 107904 | 30 | 32 |
| 6 | 335406192 | 62 | 64 |
| 7 | 232592730669116 | 126 | 128 |
| 8 | 1427841086397051533219986 | 254 | 256 |
| 9 | 37367523874822194841182223116264566793802 | 510 | 512 |

由此可以同时理解两个现象。向后移动起点，每个固定词长最终都会允许全部词。保持起点不动，沿原对数日程不断延长词，允许词比例却趋于零。式 (16) 与式 (18) 给出这两个实验各自的尺度。

**有限长度的核对。** 取 $t_0=1000$，$d_0=1/\log^2(1001)$，初值区间为 $[-a_0,a_0]$。除原日程外，另设两条对照日程 $c-u_{999+j}=d_0(16/(16+j))^\alpha$。下表列出 $N_L/2^L$，所有 $N_L$ 都由整数算出，显示值经过舍入。

| 两步符号数 $L$ | 原对数漂移 | $\alpha=1$ | $\alpha=2$ |
|---:|---:|---:|---:|
| 16 | 0.392181 | 0.486084 | 0.592682 |
| 32 | 0.102757 | 0.291055 | 0.464777 |
| 64 | 0.00712039 | 0.150394 | 0.380898 |
| 128 | $3.64395\cdot10^{-5}$ | 0.0633182 | 0.325832 |
| 256 | $1.32999\cdot10^{-9}$ | 0.0223540 | 0.286803 |

[精确计数程序](../examples/driven_language_phase.py) 使用分母 $2^{640}$ 的整数区间。对数通过二进分解与 $\operatorname{atanh}$ 级数外包，逐位核验端点符号，遇到无法判定的零即停止。程序还对每个 $L\le256$ 核对 §6.15 的两条有限乘积界。折回 §6.13 的五个代表时刻时，第一行改从 $-0.54$ 内侧出发，其余行仍从临界值 $-a_i$ 出发。13 个偶步符号之间有 12 个固定正号，所得完整词数依次为 $6754,6756,6760,6762,6764$，与[逐根排序](2-6-word-opening-census.md#census)一致。表中短时数据无法单独验证极限或一个完整的对数周期。

**复算。** 在书稿根目录用 Python 3.10 或更新版本运行。三份核验程序只需标准库，图另需 NumPy 和 Matplotlib。Windows 可用 <code>py -3.10</code>。Lean 文件只覆盖 §6.14 的布尔词计数。

~~~sh
python examples/critical_entropy.py
python examples/driven_language_phase.py
python examples/entropy_profile_check.py
python figures/critical-entropy.py
python figures/entropy-profile.py
lean lean/RunEntropy.lean
~~~

本节的尺度方程来自极限映射的一条排斥逆支和二元符号权重。它描述加算术筛孔以前、允许初值变化的语言。实际素数筛词使用指定整数起点；把这里的等权词数换成由筛法决定的分布，还需要另行证明。

式 (17) 只保留了 $\Phi$ 的平均值。把式 (1) 的端点矩阵送入第三篇，还能恢复一整周期的 $\Phi$。[§10.6 的加权端点算子](3-10-endpoint-spectrum.md#weighted-endpoints) · [§10.8 的临界反演](3-10-entropy-recovery.md#profile-inverse) · [§11.7 的两条计算路径](3-11-endpoint-experiment.md#curve)

[§6.17　从一维到保面积 Hénon 映射](2-6-henon-lift.md) 检验升维后能否继续保留词数和熵。[§10.9](3-10-loss-measure.md) 与 [§10.10](3-10-quadratic-realization.md) 研究放宽日程单调性后，离散的损失能否取代连续周期函数。
