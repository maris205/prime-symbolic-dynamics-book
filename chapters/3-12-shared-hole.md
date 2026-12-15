# 第十二章 §12.40　同一道筛孔怎样改变谱计数的方差

[§12.36](3-12-crt-coupling.md#digits) 把一次兼容平移的提升数码分给不同距离，每个数码只用一次。实际加一道素数筛时，所有位置看的是同一个孔。一个位置还可能被好几道筛同时命中。本节保留每一层的全部命中记录，问这些相关性怎样传到频率计数。

<a id="coding"></a>

## 一　同一张筛表的两种读法

用 $t$ 表示兼容的整轮平移，用 $T$ 表示频率上限。对奇素数 $q$，在奇数格上写
$$
H_q=(q-1)/2-t\pmod q,\qquad
q\mid 2(t+j)+1\ \Longleftrightarrow\ j\equiv H_q\pmod q .
\tag{1}
$$
整轮均匀律下，各 $H_q$ 独立且在本层均匀，这是有限中国剩余定理的直接结果。本文所有环境概率均指此律。第 $n$ 行仍取 $d=2n-1,e=2n$。这一行按两个右端 $d,e$ 读取同一张表，
$$
A_{q,n}=\{d,e\}\bmod q,\qquad
B_{q,n}=\mathbf1_{H_q\in A_{q,n}},\qquad p_q=2/q .
\tag{2}
$$
每一行在每层占两个不同余类。即使某个右端早已被删除，仍记录它被后面的素数再次命中。这是原筛掩码产生之前的整除信息。若只保存逐层 AND 后的最终词，不能从一个已删除的格子读出所有这些位。

| 读法 | 第 $n$ 行读取的素数 | 同层关系 |
|---|---|---|
| 大素数层 | $q>2n$ | 各读取行的两个右端互不重合，一次最多命中一行 |
| 全部素数层 | 每个奇素数 $q$ | 较远的右端可能重合在同一个余类，一次可命中多行 |

两种读法都从 $[0,1]$ 出发，按所读素数从小到大细分。当前区间 $[a,a+l]$ 在 $B_{q,n}=0$ 时留下左段 $[a,a+l(1-p_q)]$，在 $B_{q,n}=1$ 时留下右段 $[a+l(1-p_q),a+l]$。令 $U_n$ 为嵌套闭区间的公共点。端点可对应两种无限字，各字仍只给出一个点。

每行的有限字概率等于对应区间长度。最大的区间长度至多为去掉有限个首项后的 $\prod_q(1-2/q)$ 乘一个常数，由[第二章的 Mertens 乘积](1-2-wheel-and-window.md)趋于零。故 $U_n$ 对每个起点都有定义，在整轮均匀律下每行都均匀分布于 $[0,1]$。给定全部素数直到 $Y$ 的孔位，单行的条件分布仍是当前区间上的均匀分布。不同的行通常有关联。

**模型的输入与选择。** (1)–(2) 由整除关系决定。将整除字映到区间，再把 $U_n$ 用于速度，是这里选用的编码。它保留[§12.36 的三点权重](3-12-crt-coupling.md#triples) $\beta_n\in(1/16,1/4)$ 与[速度配对](3-12-crt-coupling.md#speeds)，
$$
v_n(1+v_n)=\beta_n U_n,\quad v_n\ge0,\qquad
\frac1{s_{n,1}}=\frac1d+\frac{v_n}{de},\qquad
\frac1{s_{n,2}}=\frac1e-\frac{v_n}{de}.
\tag{3}
$$
每个环境内的自伴域、紧预解式、两项计数律及[反周期近配对](3-12-crt-doublets.md#doublets)均保持成立。这里改变的是各行的联合分布。

以下固定 $\varepsilon,c,B>0$，$B$ 是线性势斜率，带双下标的 $B_{q,n}$ 是筛位。取 $X=T/(2\pi\sqrt\varepsilon)$，$r_k=\sqrt{k^2+c/\pi^2}$，$k$ 遍历正奇数。记 $R(z)=\#\{k:r_k\le z\}$。只计第一阶奇分量，令
$$
f_{n,T}(u)=2\{R(X/s_{n,1})+R(X/s_{n,2})\}\big|_{U_n=u},
\qquad N^0(T)=\sum_n f_{n,T}(U_n).
\tag{4}
$$
$N(T)$ 是在每个反周期支上加回势 $By$ 之后的计数。两者均按重数计。与独立行对照时，每行边缘分布完全相同，总期望也相同。

<a id="variance"></a>

## 二　一个孔的负相关何时传到总读数

**定理 12.130（单孔协方差与逐层方差分解）。** 同层有
$$
\operatorname{Cov}(B_{q,n},B_{q,m})
=\frac{|A_{q,n}\cap A_{q,m}|}{q}-\frac4{q^2}.
\tag{5}
$$
对有限行的有界实读数 $Z=\sum_n f_n(U_n)$，在揭开素数 $q$ 前的全部信息记作 $\mathcal F_{<q}$。设
$$
\begin{aligned}
b_{q,n}&=\mathbb E[f_n(U_n)\mid\mathcal F_{<q},B_{q,n}=1]
       -\mathbb E[f_n(U_n)\mid\mathcal F_{<q},B_{q,n}=0],\\
L_q(r)&=\sum_n b_{q,n}\mathbf1_{r\in A_{q,n}},\qquad
\overline L_q=\frac1q\sum_{r\bmod q} L_q(r).
\end{aligned}
\tag{6}
$$
未读取的层将相应的 $b_{q,n}$ 置零。则
$$
\boxed{\quad
\operatorname{Var}Z=\sum_q \mathbb E\left[
\frac1q\sum_{r\bmod q}(L_q(r)-\overline L_q)^2\right]
=\sum_q \frac1{q^2}\mathbb E\sum_{0\le r<s<q}(L_q(r)-L_q(s))^2 .
\quad}
\tag{7}
$$
某一层贡献为零，当且仅当对几乎所有已揭开的孔位配置，该层所有余类上的**响应总和相等**。

**证明。** (5) 只需数同时命中的余类。给定过去，每行的两个条件均值就是当前小区间两段上 $f_n$ 的平均。未来各层独立于已知信息，所以揭开本层的条件均值增量为
$$
\mathbb E[Z\mid\mathcal F_{\le q}]-\mathbb E[Z\mid\mathcal F_{<q}]
=\sum_n b_{q,n}(B_{q,n}-p_q)=L_q(H_q)-\overline L_q .
$$
对过去取条件期望，该增量的均值为零。因此不同层的增量两两正交。有限层先求平方和，随后用有限数码柱函数在二次均值下的稠密性去掉截断。第二式来自
$q\sum_r a_r^2-(\sum_r a_r)^2=\sum_{r<s}(a_r-a_s)^2$。
[独立 Lean 证明](../lean/SharedHole.lean)验证了整数值列表的协方差与方差恒等式及单余类命中公式。$\square$

尤其在读取行互斥时，给定过去，该层方差为
$$
p_q\sum_n b_{q,n}^2-p_q^2\left(\sum_n b_{q,n}\right)^2 .
\tag{8}
$$
相对各行独自抽孔的条件方差 $p_q(1-p_q)\sum b_{q,n}^2$，差为 $-2p_q^2\sum_{n<m}b_{q,n}b_{q,m}$。两行若同向改变谱计数，互斥会减小方差。两行若反向改变谱计数，互斥反而增大方差。对全部素数层还要计入余类重合。例如 $q=5$ 时，第 1 行所读的位置为 $1,2$，第 2 行为 $3,4$，第 6 行又回到 $1,2$。第 1 行与后两行的命中协方差分别为 $-4/25$ 和 $6/25$。

还有一种可直接复算的读法。记 $P_z=\operatorname{Var}\mathbb E[Z\mid\mathcal F_{\le z}]$，$D_z=\sum_n\operatorname{Var}\mathbb E[f_n(U_n)\mid\mathcal F_{\le z}]$。前者是 (7) 截到 $z$ 的非负部分和，后者是各行自身的贡献。$P_z-D_z$ 是截至该层的两倍互协方差和。若只共享头几层，其后每行各自独立补齐，则总方差恰为
$$
V_{\rm ind}+P_z-D_z,\qquad V_{\rm ind}=\sum_n\operatorname{Var}f_n(U_n).
\tag{9}
$$
这是全方差公式。对后续仍共享的原模型，能无条件使用的下界是 $P_z$。

<a id="comparison"></a>

## 三　只读大素数层时，抵消有多强

**定理 12.131（互斥命中的总误差）。** 取第一种读法 $q>2n$。把[§12.38](3-12-crt-fluctuations.md#variance) 的独立行自由计数记为 $N^0_{\rm ind}(T)$，均值与方差记为 $M_T,V_T$。则
$$
\begin{aligned}
\operatorname{Var}N^0(T)&=V_T+O(\sqrt T/\log T),\qquad V_T\asymp\sqrt T,\\
\frac{N^0(T)-M_T}{\sqrt{V_T}}&\Longrightarrow\mathcal N(0,1).
\end{aligned}
\tag{10}
$$
加回 $By$ 后，$N(T)$ 满足同样两式。隐常数允许依赖固定模型参数。

**证明。** 第一步，找出可能波动的行。由 $R(z)=z/2+O_c(1)$ 和 (3)，每个 $f_{n,T}$ 的振幅一致有界。称在 $0\le u\le1$ 内能改变计数的行为活跃行。$d\le\sqrt X$ 的行至多有 $O(\sqrt X)$ 个。其余活跃行必有 $X/r_k$ 落入 $[d-1/4,d]$ 或 $[e,e+2/3]$，故 $k=O(\sqrt X)$ 且每个 $k$ 只对应有界多行。总数 $K\ll\sqrt T$。

第二步，估计一个素数的作用。设 $a_q$ 是读取该层的活跃行数，则 $a_q\le\min(K,(q-1)/2)$。把 (7) 与逐行使用 (7) 后的和相减。因单行的前缀分布未变，后者恰为 $V_T$。由 (8) 及 $|b_{q,n}|\ll1$，差的绝对值至多为常数乘
$$
\sum_q a_q^2p_q^2
\ll \#\{q\le K\}+K^2\sum_{q>K}q^{-2}
\ll\frac{1+K}{\log(2+K)} .
\tag{11}
$$
最后用素数计数的初等上界 $\pi(x)\ll x/\log x$，在尾部按二倍区间求和。此上界也可由 $(m,2m]$ 中的素数之积整除 $\binom{2m}{m}\le4^m$ 后按二倍区间求和得到。这就证明方差估计。

第三步，逐素数比较特征函数。先取有限数码前缀，用每行的条件均值替代其读数。把各层逐一换成独立行，在换某层时固定其他层。对实数 $t$，令 $z_n=\exp(it\Delta_n/\sqrt{V_T})-1$，其中 $\Delta_n$ 是固定其他位后把本位从零改为一造成的读数差，故 $|z_n|\ll |t|/\sqrt{V_T}$。略去公共的模一因子，本层的两个条件特征函数分别为
$$
1+\sum_n p_q z_n,\qquad \prod_n(1+p_q z_n).
$$
由于 $a_qp_q\le1$，对固定 $t$，高于一次的全部项合计为 $O_t(a_q^2p_q^2/V_T)$。用 (11) 求和再令前缀增长，两种中心化标准化特征函数的差为 $O_t(1/\log T)$。由独立行的高斯极限与特征函数连续性定理即得 (10)。

最后，不用独立性也能加回有界势。对任何具有相同均匀边缘的编码，所有速度的密度之和仍一致有界。沿用[§12.37 式 (5)](3-12-crt-counting.md#local)，
$$
0\le N^0(T)-N(T)\le W_T=N^0(T)-N^0(\sqrt{T^2-B}),\qquad
\mathbb E W_T\ll(\log T)/T .
\tag{12}
$$
由[一致的两项计数律](3-12-crt-counting.md#global) 得 $W_T=O(\sqrt T)$，因而 $\mathbb E W_T^2\ll(\log T)/\sqrt T$。标准差之差至多为两计数差的二次均值范数，代回 (10) 即可。$\square$

互斥模型中，每个素数最多同时受到约 $q/2$ 行的关注。尽管许多行共用它，累计的协方差修正仍比主方差小一个对数因子。若把小素数层也加回来，同一个孔能反复击中同一余类，(11) 的证明随之失效。

[§12.41　大素数层的局部极限](3-12-shared-late.md#local) · [§12.42　全部素数层](3-12-shared-full.md#full) · [§11.15　整轮复算](3-11-shared-holes.md#prefix)
