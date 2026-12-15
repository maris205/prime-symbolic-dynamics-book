# 第十二章 §12.51　共同筛除的距离图和倒速度算子

[定理 12.156](3-12-origin-universal.md#universal)把相邻配对的限制说清楚了。无论怎样改变一对内部的非对角元，只要保持那里的二元组和大小界，就有两个相位能读出累计偏差。现在换一条规则。先在每一层列出被同一个孔命中的全部距离，再把相邻两次命中连起来。不同层可以在同一距离相遇。

<a id="graph"></a>

## 一　重复筛除怎样把整张图连起来

顶点为奇数格距离 $l=1,2,\ldots$。每个奇素数 $q$ 对应一个孔 $H_q\bmod q$。原点 $t=0$ 时 $H_q=(q-1)/2$。取边
$$
l\longleftrightarrow l+q
\quad\Longleftrightarrow\quad l\equiv H_q\pmod q .
\tag{1}
$$
一个顶点被筛掉之后仍可参加下一层。原点处例如
$$
4\ \xleftrightarrow{\ 3\ }\ 7\ \xleftrightarrow{\ 5\ }\ 12,
\qquad
2\cdot4+1=9,\quad 2\cdot7+1=15,\quad 2\cdot12+1=25 .
$$
中间顶点的两个素因子分别给出一条边。若首个命中后就停止记录，第二条边会丢失。

**定理 12.159（原点图与有限截断）。** 在原点处，(1) 定义的无穷图连通且二分，任意 $i,j$ 之间都有长度不超过 $2(i+j)$ 的游走。只保留 $1\le l\le N$ 及两端均在其中的边时，孤点恰为
$$
2l+1\text{ 是素数},\qquad 3l+1>N .
\tag{2}
$$
其余顶点都与 $1$ 连通。特别地，$N\ge3$ 时孤点数为
$$
\pi(2N+1)-\pi((2N+1)/3).
\tag{3}
$$

**证明。** 取 $q\mid2l+1$ 为素数，沿 $q$ 链走 $(2l+1)/q$ 步就到 $3l+1$。该处的奇数为 $3(2l+1)$，沿 $3$ 链向下走 $l$ 步到达 $1$。两段合计不超过 $2l$ 步。每条边长度都是奇数，按顶点奇偶二分。[Lean 文件](../lean/SharedGraph.lean)核验了同孔平移、交汇、游走与奇偶翻转。

若 $2l+1$ 为素数，唯一可能的邻点是 $l+(2l+1)=3l+1$。若 $2l+1$ 为合数，取其一个素因子 $q$，则 $3q\le2l+1$。沿 $q$ 链向下可达首点 $r=(q-1)/2$，且 $3r+1\le l$。从 $r$ 再按上段的走法到 $1$，全过程不超过 $N$。若 $2l+1$ 为素数且 $3l+1\le N$，原来的走法本身就在截断内。这证明 (2)。写 $p=2l+1$，孤点恰好对应 $(2N+1)/3<p\le2N+1$ 中的奇素数，即得 (3)。$\square$

式 (3) 的素数信息来自边的定义。以后若在有限截断中看到许多未移位的速度，先核对截断本身制造了多少孤点。

<a id="weights"></a>

## 二　怎样让各素数层相加

在 $\ell^2(\mathbb N_{\ge1})$ 中记标准基为 $e_l$。令 $A_q$ 是第 $q$ 层边的无权邻接算子，取实权重 $a_q$，
$$
K=\sum_q a_q A_q,\qquad
\sum_q |a_q|<\infty .
\tag{4}
$$
每层的顶点度数至多为二。对有限支撑的 $u$，单边贡献的绝对值至多为 $|a_q|(|u_l|^2+|u_{l+q}|^2)$，故 $\|A_q\|\le2$，(4) 在算子范数下收敛，$K$ 自伴且对角为零。[有限边形式证明](../lean/SharedGraph.lean)给出了非负整数权情形的两个平方余项及按顶点求和的度数界。复数情形使用 $2|\overline u_i u_j|\le|u_i|^2+|u_j|^2$。

取
$$
a_q=q^{-2}.
\tag{5}
$$
这是后文的一个可复算基准。此时 $\|K\|\le2\sum_{m\ge3,\ m\text{ 奇}}m^{-2}=\pi^2/4-2<1/2$。多个 $q$ 的边长不同，故同一列中来自不同层的矩阵元互不重叠。每条链除开头以外每个顶点贡献两个邻点，因而
$$
\lim_{N\to\infty}\frac1N\sum_{l\le N}\|K e_l\|^2
=2\sum_q \frac{|a_q|^2}{q}.
\tag{6}
$$
先截到有限多层，逐层计数后用 $2\sum|a_q|^2$ 控制尾部。式 (6) 对任意固定孔位都成立。

**算术输入与模型选择。** 同一层的整除关系决定哪些位置一起被筛掉。只连相邻的两次命中、选用邻接矩阵、取 $q^{-2}$ 及下面倒速度中的两侧因子都是本节的选择。改变筛深时，(4) 只需加上新一层的边。这是把非自治筛的更新转成一列算子的具体方式。下文研究的是固定孔位下这列算子的极限。

<a id="operator"></a>

## 三　无穷矩阵的定义域

设 $De_l=l e_l$，$\mathcal D(D)=\{u:\sum l^2|u_l|^2<\infty\}$。接下来的结论适用于更一般的 $K$，只要求
$$
K=K^*\text{ 有界},\qquad K_{ll}=0,\qquad D+K\ge\delta D
\quad\text{对某个 }\delta>0 .
\tag{7}
$$
最后一式按二次型理解。$\|K\|<1$ 足以保证它。对一般的有界 $K$，也可先选 $N>2\|K\|$，只保留两端均大于 $N$ 的边。这样做是有限秩改动，此时 $D+K_{\rm new}\ge D/2$。定义
$$
W=D^{-1}+D^{-1}KD^{-1},\qquad S=W^{-1}.
\tag{8}
$$
原来的相邻配对只允许 $K_{2n-1,2n}$ 及其共轭非零。现在 $W_{ij}=K_{ij}/(ij)$ 对所有 $i\ne j$ 都使用同一规则。

**定理 12.160（自伴速度与紧预解式）。** $W$ 正、紧、单射，$S$ 是严格正的自伴算子，具有紧预解式。更具体地，
$$
\begin{aligned}
\mathcal D(S)&=\mathcal D(D),\\
S&=D+V,\qquad V=-K+C,\qquad C=K(D+K)^{-1}K\ge0 .
\end{aligned}
\tag{9}
$$
$C$ 紧。按重数递增列出 $S$ 的本征值 $s_j$，则 $|s_j-j|\le\|V\|$。对于下面定义的距离旋转，在[§12.32 的位置与符号空间](3-12-return-form.md#boundary)上，用这些速度构成的单点算子及其 Fock 空间提升均非负自伴且有紧预解式。

**证明。** 由 (7) 得 $W\ge\delta D^{-1}$，而 $D^{-1}$ 紧。故 $W$ 有完备的正本征值分解，其逆定义于 $\operatorname{Ran}W$。有界自伴扰动 $D+K$ 在 $\mathcal D(D)$ 上自伴且有有界逆，逆又由预解式恒等式得紧。写
$$
W=D^{-1}(I+KD^{-1}),\qquad
(I+KD^{-1})^{-1}=I-K(D+K)^{-1}.
$$
所以 $\operatorname{Ran}W=\mathcal D(D)$。将右式乘在 $D$ 左边，利用 $(D+K)^{-1}D=I-(D+K)^{-1}K$ 即得 (9)。本征值界由极小极大原理给出。所用算子基础可参阅 [Teschl 的谱理论与自伴扰动讲义](https://www.mat.univie.ac.at/~gerald/ftp/book-schroe/index.html)。

具体说明最后一项。在[归一化距离坐标](3-12-crt-coupling.md#speeds)上按 $S$ 的本征基作一次固定酉变换。令 $p=\alpha_0^{-2}$，$\alpha_0>1$ 是跨层比例，$D_p$ 是[跨层差算子](3-12-return-form.md#increment)，与这里的距离算子 $D$ 分开。定义
$$
L=\bigoplus_j L_j,\qquad L_j=4s_j^2(-\partial_y^2+cD_p),\qquad
\mathscr H_\varepsilon=\mathcal A+\varepsilon\,d\Gamma(L),
\quad c,\varepsilon>0 .
\tag{10}
$$
每个 $L_j$ 取 $H^2$ 域，端值和一阶端导都满足交换返回条件，直和域要求 $\sum_j\|L_j f_j\|^2<\infty$，并取 $\mathcal D(\mathscr H_\varepsilon)=\mathcal D(d\Gamma(L))$。距离旋转与位置微分、标记交换和 $D_p$ 对易。每块下界为 $4cs_j^2(1-\sqrt p)$，趋于无穷。[定理 12.103–104](3-12-return-form.md#fock)的逐块紧性及占据数证明适用。第一阶符号奇分量仍是 $4\varepsilon s_j^2(-\partial_y^2+c)+By$ 的直和。$\square$

这里用 $\mathscr H_\varepsilon$ 表示新算子。对角化只沿距离方向进行。上述证明没有给出热半群保正性，也没有断言所有谱点都能由原来的乘子差观测读出。

<a id="count"></a>

## 四　没有逐对守恒，还能保住计数的第二项吗

**定理 12.161（总倒速度差为零）。** 在 (7) 下，
$$
\boxed{\qquad \sum_{j\ge1}\left(\frac1{s_j}-\frac1j\right)=0,\qquad
\sum_{j\ge1}\left|\frac1{s_j}-\frac1j\right|<\infty .\qquad}
\tag{11}
$$
令 $X=T/(2\pi\sqrt\varepsilon)$。对第一阶奇分量按重数计，仍有
$$
N(T)=X\big(\log X+2\gamma+\log2+\Delta(c)-1\big)+O(\sqrt X).
\tag{12}
$$
其中 $\Delta(c)$ 同[定理 12.120](3-12-crt-counting.md#global)。

**证明。** $E=W-D^{-1}=D^{-1}KD^{-1}$ 是迹类，因为 $D^{-1}$ 为 Hilbert–Schmidt 算子，且 $\operatorname{Tr}E=0$。两个原算子各自的迹都发散，须证明排序后相减得到的级数确实给出该差的迹。设 $P_N$ 投影到前 $N$ 个坐标，$Q_N$ 投影到 $W$ 最大的 $N$ 个本征值对应的方向。由正紧算子前 $N$ 项和的变分原理，
$$
0=\operatorname{Tr}(P_NE)
\le\sum_{j\le N}(s_j^{-1}-j^{-1})
\le\operatorname{Tr}(Q_NE)\longrightarrow0 .
$$
变分原理直接来自在本征基上写投影的对角元，它们在 $[0,1]$ 内且和为 $N$。最后一步用 $Q_N\to I$ 强收敛与迹类的有限秩逼近。又由 (9)，每项差为 $O(j^{-2})$，得到 (11)。

于是 $\#\{j:s_j\le Y\}=Y+O(1)$ 且 $\sum_{s_j\le Y}s_j^{-1}=\log Y+\gamma+O(Y^{-1})$。将这两个式子代入[§12.37 的双曲线分割](3-12-crt-counting.md#global)即得自由计数的 (12)。加回 $By$ 再用极小极大原理即可。$\square$

作为截断校验，在有限矩阵上 $W_N=P_N W P_N$ 取前 $N$ 维限制，有 $\operatorname{Tr}W_N=\sum_{j\le N}1/j$。定理证明中的 $Q_N$ 则来自无穷算子的前 $N$ 个速度。有限矩阵的迹恒等式不能把这两种截断直接等同起来。

[§12.52　平方根相位的检验](3-12-graph-trace.md#test) · [§11.17　有限图与复算](3-11-graph.md#checks)
