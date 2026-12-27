# 第十二章 §12.200　全包逐位分散的对数首项

<a id="main"></a>

## 一　临界包和整块给出同一个系数

**定理 12.459（全包分散的极限）。** 在[§12.199](3-12-near-variance.md#full)的模型中，设 $|m_P|\le C$，$cB^{1/2-\alpha}\le K\le X$，所有包用独立地址的逐位表。对任意正整数包绕数，有
$$
\boxed{\displaystyle
 \lim_{R\to\infty}\frac{\mathscr V_R}{\sqrt R\log_2 R}
 =\left(1-\frac1{2(1-\alpha)}\right) A_\nu,\qquad
 A_\nu=\sqrt{\frac{\nu}{2}}\,
 \frac{16}{15}(1-2^{-1/2})\,
 \frac23(2\sqrt2-1)\,\frac8{15}(2\sqrt2-1).}
\tag{1}
$$
例如 $\alpha=1/4,\ \nu=1$ 时，右端约为 $0.08753154$。这里的对数以二为底。

<a id="tent"></a>

## 二　两条移动边界的贡献

**证明。** 先取满足 $T=X/\sqrt R\to\infty$ 且 $B/R\to0$ 的任意块序列。此时 $K/T\gg\sqrt{R/B}\to\infty$。令
$$
\tau(u)=\max(0,\min(u,1-u)),\qquad
H(a)=\int_{\mathbb R}|\tau(u)-\tau(u-a)|^2\,du .
$$
由两段直线相乘后积分，$a\ge0$ 时
$$
H(a)=\frac16-\frac13\left((1-a)_+^3-4(1/2-a)_+^3\right).
\tag{2}
$$
特别地 $H(a)\ll\min(a^2,1)$。

只取 $b=D/T$ 在固定正紧区间内的层。每个 $F(z,x+u)$ 关于 $u$ 的两个跳点在 $-x\pm z/2$ 模一处，方向相反。一个单位跳在[半格差向量](3-12-near-variance.md#energy)中给出一顶带符号的帐篷，其横坐标放大 $D$ 倍。对两个同向跳点，位置相差 $a/D$，平均均匀平移 $x$ 后，向量差的平方恰为 $H(a)$。这是把各格上的积分依次接成实线积分，跨越圆周原点时用周期延拓。此处 $a$ 有界而 $D\to\infty$。

对一个长 $2D$ 段，所有 $z_i$ 相差 $O(1/D)$。若 $z_i$ 距整数超过充分大的 $C/D$，正负跳点所占的格互不相交。因此一对组的平方差在 $x$ 上的平均为 $2H(D|z_i-z_j|/2)$。例外高度的测度是 $O(1/D)$，因为 $dz_i/dt\asymp R/X$ 且 $R/X\to\infty$。例外部分用向量范数有界控制。

设左半、右半的相对位置分别为 $u,v\in[0,1)$，于是 $j-i=D(1+v-u)$。写 $s=(X+i)/X$。对 (1) 所用的[真实调和速度](3-12-near-return.md#scale)，一致有
$$
\frac D2(z_i-z_j)
 =\frac{\nu t b^2}{2s^2}(1+v-u)+o(1).
\tag{3}
$$
确实，连续组序号上的倒速度导数为 $-h$ 乘组内倒数平方平均，即 $-(1+o(1))h/(Bs)^2$。平方根微分带来的因子为 $1+O((B/R)^2)$，而 $D/X\to0$。

<a id="sum"></a>

## 三　二进层求和以后没有对数周期起伏

该层有 $X/(2D)$ 段。将[分层方差式](3-12-near-variance.md#energy)除以 $\sqrt R$，段数与两条边界合给 $1/b$。用 (3) 作黎曼和，得到这一层的归一化贡献
$$
\int_1^2\!\int_0^1\!\int_0^1\!\int_1^2
 \frac1b H\!\left(c\,b^2/s^2\right)ds\,du\,dv\,dt+o(1),
\qquad c=\nu t(1+v-u)/2 .
\tag{4}
$$
误差对上述紧区间内的 $b$ 一致。由[层上界](3-12-near-variance.md#full)，$b$ 在 $[1/M,M]$ 外的两尾合计 $O(1/M)$，包尾项为 $O(T/K)=o(1)$。所以可把主项延长到整个二进等比序列 $b=2^d/T$，$d\in\mathbb Z$。

对每个 $b$ 令 $w=b/s$，则 $ds/b=-dw/w^2$。相邻的 $[b/2,b]$ 恰好拼满正半轴。于是
$$
\sum_b\int_1^2 H(cb^2/s^2)\frac{ds}b
 =\int_0^\infty H(cw^2)\frac{dw}{w^2}
 =\sqrt c\int_0^1 H'(a)\frac{da}{\sqrt a}.
\tag{5}
$$
最后一步用分部积分，$c=0$ 时两端为零。由 (2)，末积分等于 $\frac{16}{15}(1-2^{-1/2})$。另两个因子分别来自 $[1,2]$ 上的 $\sqrt t$ 和单位方形上的 $\sqrt{1+v-u}$。故每个这样的块都贡献 $(A_\nu+o(1))\sqrt R$。

最后取 $T\ge\log R$ 且 $B\le R/\log R$，上述收敛在这批块上一致，否则可选一条违反收敛的块序列。这样的块有
$$
\left(1-\frac1{2(1-\alpha)}\right)\log_2 R+O(\log\log R)
$$
个。$T<1$ 的所有块合计 $O(\sqrt R)$，其余被排除的活跃块合计 $O(\sqrt R\log\log R)$。由[公共坐标截断](3-12-near-variance.md#freeze)得 (1)。$\square$

同频重数增大到整块仍留下相同系数。原因是每个中间尺度的块内都有 $D\asymp T$ 的层，恰好看到两条跳变边界移动了约一个角格。下面尝试只让一小部分组使用逐位分散。

[§12.199　方差式](3-12-near-variance.md#energy) · [§12.201　端部选角](3-12-near-taper.md#rule) · [§11.38　复算](3-11-nearby.md#figure)
