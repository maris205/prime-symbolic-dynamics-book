# 第十二章 §12.66　从筛孔生成一列确定的返回角

[§12.63](3-12-mixed-average.md#mean)把角度平均后的余项压到了对数尺度。[§12.64](3-12-mixed-random.md#variance)指出独立抽取角度的代价，许多组各自增加或减少一条谱线，方差相加后与计数阈值同阶。这里换一种做法。给每个组号指定一个角度，让一段连续组号在若干层上恰好各访问一次全部角格。以后阈值怎样变化，都使用同一列角度。

<a id="digits"></a>

## 一　直接读余类与逐位反读

令 $q_1=3,q_2=5,q_3=7,\ldots$ 依次取奇素数，$P_0=1$，$P_j=\prod_{i\le j}q_i$。第 $i$ 层的孔位为 $H_{q_i}$。先以原点 $H_q=(q-1)/2$ 为例。第 $n$ 个速度组取
$$
d_i(n)=(n-H_{q_i})\bmod q_i,\qquad
\beta_n=\sum_{i\ge1}\frac{d_i(n)}{P_i},\qquad
\theta_n=\pi\beta_n .
\tag{1}
$$
余数取在 $0,\ldots,q_i-1$。固定 $n$，当 $q_i$ 足够大，$d_i(n)=n+(q_i+1)/2$，故角度严格在 $(0,\pi)$，没有尾部全取最大数字造成的双重表示。一般孔位只要同样排除端点与双重表示，下述直接编码的结论仍成立。

另一种输入是 $d_i(n)=(\lfloor n/P_{i-1}\rfloor-H_{q_i})\bmod q_i$。这相当于先取混合进制的第 $i$ 位，再按孔位平移，依次放到小数点后。两种读法都均匀覆盖有限角格，只有 (1) 中每一位的零直接表示原组号命中该孔。

**定理 12.197（角格和筛轮）。** 对上述两种读法，令
$$
C_j(n)=\sum_{i=1}^j d_i(n)P_j/P_i,\qquad
C_{j+1}(n)=q_{j+1}C_j(n)+d_{j+1}(n).
\tag{2}
$$
每个角格 $[r/P_j,(r+1)/P_j)$ 对应恰好一个模 $P_j$ 的组号余类。任意连续 $P_j$ 组恰好各进一格。任意连续 $L$ 组构成的集合 $I$ 满足
$$
\mathcal D(I)=\sup_{0\le u\le1}
\left|\#\{n\in I:\beta_n\le u\}-L u\right|
\ll\log^2(2+L).
\tag{3}
$$
这里的偏差没有除以样本数。改为严格小于也有同一界。

**证明。** 对 (1)，给出格号就是依次给出 $n\equiv d_i+H_{q_i}\pmod{q_i}$，由中国剩余定理得到唯一余类。对逐位反读，逐位撤去平移后即得 $n\bmod P_j$ 的混合进制表示。公式 (2) 在两种读法中都把一个父格等分为 $q_{j+1}$ 个子格。若该格从窗口左端算起首次命中的偏移为 $r_0\in[0,P_j)$，则总命中数为
$$
\lfloor L/P_j\rfloor+\mathbf1_{\{r_0<L\bmod P_j\}} .
$$
[独立 Lean 文件](../lean/DeterministicReturn.lean)验证这两种有限编码的细分、同余与计数恒等式。Lean 中的平移量取 $(-H_q)\bmod q$。直接读余类的版本要求每个首模数在尾积下可逆，文件另给出 $3,5,7$ 的具体逆元证书。

取 $k$ 使 $P_k\le L<P_{k+1}$。沿 $u$ 所在的格逐层细分，取走其左侧各完整子格，每层至多 $q_i-1$ 个，每个格的误差小于一。最后剩余的一段包含在一个宽 $1/P_{k+1}$ 的格内，至多命中一次。由[第二章使用的素数定理](1-2-wheel-and-window.md)，$\log P_k\sim q_k$ 且 $q_{k+1}/q_k\to1$，故 $q_{k+1}\ll\log(2+L)$，$k+1\ll\log(2+L)$，得 (3)。$\square$

例如在原点取 $n=7$，前两位为 $(0,0)$，即落在第一格 $[0,1/15)$。这也说明，角度在整轮里很均匀，仍可以和组号的余类高度相关。这里把[第一篇的筛词](1-2-wheel-and-window.md)用于速度**组号**，是返回规则的选择。$n$ 与第 $n$ 对速度所涉及的原始整数距离有不同含义。

<a id="round"></a>

## 二　把谱误差化成移动端点的取整误差

取[§12.51 式 (7)](3-12-graph-operator.md#operator)的任意速度算子。沿用[两段交换返回](3-12-mixed-boundary.md#pair)，$0<\theta_n<\pi$，$c,\varepsilon>0$，$B\ge0$。计第一阶符号奇分量的正频率，按重数计。置
$$
\begin{aligned}
\nu&=\sqrt c/\pi,\qquad \kappa=2\pi\sqrt\varepsilon,\qquad X=T/\kappa,\\
m_n&=2/(1/s_{2n-1}+1/s_{2n}),\qquad
L_n(X)=2\sqrt{\big((X/m_n)^2-\nu^2\big)_+},\\
M(X)&=X\big(\log X+\gamma+\log(2/\nu)-1\big).
\end{aligned}
\tag{4}
$$
写 $z_+=\max(z,0)$。定义
$$
G(L,\beta)=\#\{l\in\mathbb Z:|2l+\beta|\le L\},\qquad
F(L,\beta)=G(L,\beta)-L .
$$

**命题 12.198（单组取整及总误差）。** 第 $n$ 组的参考计数是
$$
Y_n^0(X)=G(L_n(X),\beta_n)
=\left\lfloor\frac{L_n(X)+\beta_n}{2}\right\rfloor+
 \left\lfloor\frac{L_n(X)-\beta_n}{2}\right\rfloor+1 .
\tag{5}
$$
固定 $L\ge0$，写 $L=k+r$，$k$ 为整数，$0\le r<1$。则
$$
G(L,\beta)=k+
\begin{cases}
\mathbf1_{\{\beta\le r\}},& k\text{ 偶},\\
\mathbf1_{\{\beta\ge1-r\}},& k\text{ 奇}.
\end{cases}
\tag{6}
$$
特别地，$|F|\le1$ 且 $\int_0^1 F(L,\beta)\,d\beta=0$。令 $N^0(X)=\sum_n Y_n^0(X)$，则
$$
N^0(X)-M(X)=\sum_n F(L_n(X),\beta_n)+O(1).
\tag{7}
$$
若对全部充分大的整数 $X$，右侧的和是 $O(E(X))$，其中 $E$ 非降且 $E(2X)=O(E(X))$，则**同一个实际算子**满足
$$
N(\kappa X)-M(X)=O(E(X)+\log(2+X))
\tag{8}
$$
对全部充分大的实数 $X$ 成立。

**证明。** [参考频率](3-12-mixed-transfer.md#compare)为 $m_n\sqrt{(l+\beta_n/2)^2+\nu^2}$。列出整数 $l$ 的区间得 (5)，按 $\beta,2-\beta,2+\beta,4-\beta,\ldots$ 的次序数点得 (6)。特别地 $L=0$ 时计零。[§12.63 式 (6)–(7) 及其积分计算](3-12-mixed-average.md#mean)给出 $\sum_n L_n(X)=M(X)+O(1)$。这一步对角度没有任何要求。由[引理 12.194](3-12-mixed-vanishing.md#uniform)，实际计数夹在 $N^0(X-C)$ 和 $N^0(X+C)$ 之间。向外取相邻整数，$M$ 的改变量为 $O(\log(2+X))$，得到 (8)。$\square$

<a id="count"></a>

## 三　只控制角度偏差能推出什么

**定理 12.199（局部偏差给出的上界）。** 若每段连续组号都满足 (3)，则
$$
N(\kappa X)=M(X)+O\big(\sqrt X\log^2(2+X)\big).
\tag{9}
$$

**证明。** 对任意连续区间 $I$，令 $L_-,L_+$ 为其中 $L_n(X)$ 的最小和最大值。由 $G$ 对 $L$ 单调，分别冻结在两端，再用 (6)，得
$$
\left|\sum_{n\in I}F(L_n(X),\beta_n)\right|
\le \mathcal D(I)+|I|(L_+-L_-).
\tag{10}
$$
严格小于的偏差可从定义中的非严格端点取左极限。只需考虑 $n\ll X$，因为 $m_n=2n+O(1)$。前 $\lceil\sqrt X\rceil$ 组用 $|F|\le1$。其后把 $N\le n<2N$ 切成长度至多 $H=\lceil N\log(2+X)/\sqrt X\rceil$ 的连续小块，除最后一块外长度均为 $H$。因 $L_n(X)$ 非增，各块的端点差之和至多为 $L_N(X)\ll X/N$，包括越过截止位置的那一块。因此整段误差至多为
$$
O\left((1+N/H)\log^2(2+X)+HX/N\right)
=O(\sqrt X\log(2+X)).
$$
对 $O(\log(2+X))$ 个二倍区间相加，再用 (8) 即得。$\square$

(10) 逐块取了绝对值。要越过平方根尺度，需要估计不同块误差怎样相加。下面分别考察[无理旋转的指数和](3-12-deterministic-rotation.md#rotation)与[按筛轮逐层选择排列](3-12-deterministic-balance.md#split)。前者有显式角度公式，后者允许根据每个有限块的计数表作选择。

[§11.19　确定性选角复算](3-11-deterministic.md#run) · [§12.65　独立选角与平方根相位](3-12-mixed-vanishing.md#vanish)
