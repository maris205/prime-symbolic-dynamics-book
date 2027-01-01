# 第十二章 §12.362　只检验与中心相连的绕数

<a id="setup"></a>

## 一　从整张绕数表中选出一个连通分量

现在放弃固定原链。采用[单平移检测](3-12-relay-harmonic.md#setup)的目标层、位置区间和 $J=1$。固定记录、位置 $u$ 和 $V$，暂不固定合成变量 $U_1$。对每个截断内物理块的每种绕数各设一个顶点 $i$，要求地址 $1\le a_i u/2^{h_i}<2$。写
$$
 a_i=f/q_i=T_i/C_i,\quad (T_i,C_i)=1,\qquad \rho=1/64 .
$$
顶点带有下列频率集合，$M_i$ 是所在块的周期，
$$
 S_i=\{y>0:\ \exists\,1\le n<D,\ |y-n|<\rho,\
             a_i y\in\mathbb N,\ n M_i/a_i\in\mathbb N\}.
\tag{1}
$$
$n$ 取整数，$D$ 为二次幂。若 $S_i\cap S_j\ne\varnothing$ 就连边。目标顶点 $q=f$ 含有全部整数 $1,\ldots,D-1$。记其连通分量为 $\mathcal C$。判边可先用
$$
 (C_i/T_i)\mathbb Z\cap(C_j/T_j)\mathbb Z
 =\frac{\operatorname{lcm}(C_i,C_j)}{\gcd(T_i,T_j)}\mathbb Z .
\tag{2}
$$
对每个素数取两边赋值就能验证。若右端步长至少为 $D$，两点必定不相邻。反向仍须检验频率窗口和空间整数条件。

<a id="main"></a>

## 二　允许一部分记录或位置异常

对 $h_i>h_*$ 的顶点，在顶点自己的地址处读取[硬箱质量](3-12-critical-labels.md#main) $\mu_{ij}$，仅取这个顶点的绕数。记
$$
 \Xi_D=\sum_{\substack{i\in\mathcal C\\h_i>h_*}}
             \sum_{j=0}^{S_i'-1}\frac{\mu_{ij}}{\sqrt{1+S_i'\mu_{ij}}},
 \qquad S_i'=2^{\lfloor h_i/2\rfloor}.
\tag{3}
$$
这里 $h_*\ge10$ 固定。$\mu$ 仍为目标绕数在目标块的比例。概率 $\mathbb P_0$ 只对记录、$u,V$ 计算。

**定理 12.644（中心分量判据）。** 在逐块原权重有界的任意模型中，若沿一列窗存在固定 $m,p,C_0>0$，对每个固定二次幂 $D\ge2$，充分靠后均有
$$
 \mathbb P_0\{\mu\ge m,\ \Xi_D\le C_0\log(2D)\}\ge p ,
\tag{4}
$$
则沿此列 $V_*\gg1$。特别地，取任何包含中心分量可能层距的确定集合 $\mathcal R_z^\circ(D)$，只需
$$
 \sum_{h\in\mathcal R_z^\circ(D),\,h>h_*}1/h\ll\log(2D)
\tag{5}
$$
且常数与 $D$ 无关。允许用全部可能位置的并图取上界。

**证明。** 在[合成检测](3-12-relay-packet.md#setup)中只保留 $y=\omega/f\in\bigcup_{i\in\mathcal C}S_i$。这一步按固定记录、$u,V$ 做，在 $U_1$ 正交和中只删项。[检测范数](3-12-relay-harmonic.md#setup)仍至多为 $O(D^2(V_*+O(z^{-2}))^{1/2})$。每个保留顶点的整段和都还在，其他顶点全部消失。因而逐列[补零非负核](3-12-relay-positive.md#main)仍完整适用。只选若干条直接接到中心的边未必有此性质。

在 (4) 的集合上，按[分箱比较](3-12-critical-labels.md#main)及[密箱移除](3-12-relay-guard.md#dense)，给定记录、$u,V$ 后，密箱坏集的条件概率至多为 $C\Xi_D/\sqrt L$，疏箱负贡献的条件积分至多为 $C\sqrt L\,\Xi_D$。因为这些分箱比较在每个绕数内分别成立，此处不用换元。密箱在余集的尾积分每层 $\ll2^{-h/2}$，这是逐列用核尾再按列质量相加。其余小层距总代价 $O(h_*+\log D)$，因为 $a_i\gg1/D$ 才可能读到正角阶，每块的零阶代价至多一。

取 $L=C_2\log^2(2D)$，使坏集条件概率不超过 $1/2$。剩余总负部积分为 $O_{C_0,C_2}(\log^2(2D))$。固定小 $\epsilon>0$，由[目标的可求和性](3-12-relay-guard.md#main)，可预选有限的二次幂名单，使每窗至少有一个 $D$ 满足
$$
 \mathbb E_0 F^0_{2D}\le p\epsilon/(2\log D).
$$
否则对名单相加，与 $\sum_{j\ge1}1/j=\infty$ 矛盾。名单有限，故可同时使用 (4)。再要求 $F^0_{2D}\le\epsilon/\log D$，Markov 不等式使交集仍有概率至少 $p/2$。在其中目标正贡献至少为 $c m^3\epsilon^{-2}\log^2D-2$。移去密箱坏集后仍保留至少 $p/4$ 的概率。预先把 $\epsilon$ 取得足够小，则在此集合上检测量的积分至少为一，利用上述范数和名单的有限最大值即得下界。

若满足 (5)，对每个顶点换元到自己的位置，将非负上界扩至整块。[逐层分箱均值](3-12-critical-scale.md#main)给出 $\mathbb E_0\Xi_D\ll\log(2D)$。由 $\mathbb E_0\mu\gg1$ 及 Markov 不等式可选统一的 $m,p,C_0$ 得到 (4)。$\square$

<a id="example"></a>

## 三　旧层距和发散也可能无关

取稀疏的 $r=4^j$，使用[指定高度](3-12-offcenter-rule.md#model)，令 $P=p_r$，$f=2^rP$，记忆取 $\lceil\log_2^2(2m)\rceil$ 与 $m$ 的较小者。目标块取绕数 $f$。在 $h_*<h\le\frac12\log_2 P$ 的每个整数层距取一块，令
$$
 C_h=\lfloor P2^{-h}\rfloor,\qquad q_h=2^rC_h,\qquad a_h=P/C_h .
$$
其余块绕数一，所有相位取零，即满足原权重条件。$P\mid M_{r+h}$，这些顶点的地址在目标区间内部有效，可取 $k=2^h$ 进入 $n=1$ 的邻域。[旧候选层距和](3-12-relay-harmonic.md#main)至少按 $\log\log P$ 增长。但 $C_h\ge\sqrt P-1$，故对固定 $D$，充分大时没有一个能碰到中心整数。绕数一在目标窗口中地址无效。整个旁支与目标断开，(5) 的和为零。这个例子比较的是两个判据，即使邻域内的实际系数为零，旧判据仍按可能的层距计费。

[§12.361　固定原链](3-12-offcenter-lower.md#main) · [§12.363　移除集合的陷阱](3-12-offcenter-mask.md#main)
