# 第十二章 §12.79　短区间里新增的谱线有多大波动

[上一节](3-12-interval-decorrelation.md#separation)比较了相隔较远的两个计数。把右端点慢慢移近左端点，两个读数中越来越多的波动会相消。在公平交换模型中，区间长度降到 $\sqrt X$ 以下以后，新增计数的方差还会怎样减小？

沿用[§12.74](3-12-anticorrelation-variance.md#pair)的辅助概率 $\mathbb P_0$。速度固定，满足
$$
m_n\ge c_*n,\qquad |m_n-2n|\le C,\qquad m_{n+1}\ge m_n
\tag{1}
$$
其中 $c_*>0$。固定 $\nu>0$。在每个二进顶层块 $[M,2M)$ 中，各族用独立公平位决定交换。**两个端点使用完全相同的选择位。** 记
$$
\begin{aligned}
Y&=X+H,\qquad 0<H\le X,\\
L_n(x)&=2\sqrt{\big((x/m_n)^2-\nu^2\big)_+},\\
g_n(u)&=G(L_n(Y),u)-G(L_n(X),u),\\
Z_M(x)&=\sum_{M\le n<2M}
\left(G(L_n(x),\beta_n)-\operatorname{avg}_{u\in\mathcal G_M}G(L_n(x),u)\right),\\
Z(x)&=\sum_{M=2,4,\ldots}Z_M(x),\qquad
\mathcal G_M=\{(r+1/2)/M:0\le r<M\}.
\end{aligned}
\tag{2}
$$
这里 $G$ 是[单组参考计数](3-12-deterministic-wheel.md#round)，$g_n$ 数的是 $(X,Y]$ 内新增的参考谱线。以下结果针对固定速度的参考谱。第一组角度固定，对方差没有贡献。

<a id="cross"></a>

## 一　两行都对同一父格敏感的机会

在宽为 $1/d$ 的父格 $a$ 上，把 $G(L_n(x),u)$ 的左右半格平均之差除以二，记作 $h_{n,a}(x)$，其中 $d=1,2,4,\ldots,M/2$。令
$$
u_{n,a}=h_{n,a}(Y)-h_{n,a}(X).
$$
本层的位置块 $I$ 长 $2d$，按 $2d$ 对齐，左右两半分别记作 $I_-,I_+$。由[命题 12.215](3-12-anticorrelation-variance.md#pair)，本层对 $\operatorname{Var}_0(Z_M(Y)-Z_M(X))$ 的贡献为
$$
\begin{aligned}
V_{M,d}^{\Delta}&=D_{M,d}+C_{M,d},\\
D_{M,d}&=\frac1d\sum_{n,a}u_{n,a}^2,\qquad
C_{M,d}=-\frac2{d^2}\sum_I\sum_{i\in I_-,\,k\in I_+}
\sum_{a=0}^{d-1}u_{i,a}u_{k,a}.
\end{aligned}
\tag{3}
$$
首项来自各行的平方，等于各行独立选中点时这一层的方差。总方差是各层各块的 $V_{M,d}^{\Delta}$ 之和。每项本身都是平方差之和，故 $0\le V_{M,d}^{\Delta}\le2D_{M,d}$。

**引理 12.229（交叉项与粗格的贡献）。** 取
$$
X^{5/8}\le M\le X^{7/8}.
\tag{4}
$$
当 $X$ 充分大时，对上述所有 $d$ 有
$$
|C_{M,d}|\ll\frac Md
\left(\frac1d+\frac X{M^2}+\frac{M^2}{Xd^2}\right).
\tag{5}
$$
若 $1\le H\le\sqrt X$，则另有
$$
D_{M,d}\ll\frac{dH^2}{M}.
\tag{6}
$$
常数只依赖 (1) 中的界与 $\nu$。

**证明。** 由[取整公式 (6)](3-12-deterministic-wheel.md#round)，在每个端点 $x$，一行至多有一个非零的 $h_{n,a}(x)$，且须有 $\operatorname{dist}(L_n(x),2\mathbb Z)$ 落入该父格的闭包。因此一行至多有两个非零的 $u_{n,a}$，且 $|u_{n,a}|\le1$。

固定 $i\in I_-$ 和一个这样的父格 $a$。对 $x=X,Y$ 分别考察 $k\in I_+$。在 (4) 的范围内，
$$
L_k(x)=f_x(m_k/2),\qquad
f_x(t)=\sqrt{(x/t)^2-4\nu^2},\qquad
|f_x'(t)|\asymp X/M^2
\tag{7}
$$
对 $[M,2M]$ 及其两端有界延长的区间一致成立。因 $m_k/2=k+O(1)$，位置块内 $L_k(x)$ 的极差为 $O(dX/M^2)$。映射 $L\mapsto\operatorname{dist}(L,2\mathbb Z)$ 在每个单位区间上斜率为 $1$ 或 $-1$，所以这个范围内能折到父格 $a$ 的部分至多由 $O(1+dX/M^2)$ 个长不超过 $1/d$ 的区间组成。由 (7)，每个区间至多对应 $O(1+M^2/(Xd))$ 个 $k$。这个估计也允许相邻速度相同。

两个端点合计，每个 $i$ 只需考虑
$$
O\!\left(\left(1+\frac{dX}{M^2}\right)
\left(1+\frac{M^2}{Xd}\right)\right)
$$
个 $k$。乘以 $O(M/d^2)$，展开即得 (5)。

现在取 $1\le H\le\sqrt X$。把 (7) 改对高度求导，可得
$$
L_n(Y)-L_n(X)\asymp H/M .
$$
所有 $|2l+u|$，$l\in\mathbb Z,\ u\in\mathcal G_M$，恰好列出正半轴上间距 $1/M$ 的中点。因此对任意块和任意 $0\le X\le Y$ 都有
$$
\sum_{u\in\mathcal G_M} g_n(u)
=\lfloor M L_n(Y)+1/2\rfloor-\lfloor M L_n(X)+1/2\rfloor
=M(L_n(Y)-L_n(X))+O(1).
\tag{8}
$$
因为 $g_n\ge0$，每个半格有 $M/(2d)$ 个中点，故 $|u_{n,a}|\ll dH/M$。一行至多出现两项，代入 (3) 即得 (6)。$\square$

<a id="increment"></a>

## 二　分界长度为平方根

**定理 12.230（公平交换的区间方差）。** 任取固定 $\eta>0$。对所有充分大的实数 $X$ 和全部 $1+\eta\le H\le X$，有
$$
\boxed{\quad
\operatorname{Var}_0\big(Z(X+H)-Z(X)\big)
\asymp_\eta \min(H,\sqrt X)\log X .
\quad}
\tag{9}
$$
常数还可依赖 $c_*,C,\nu$。对 $0<H\le X$，上界中把 $H$ 换成 $H+1$ 总是成立。

**证明第一步，逐行估计上界。** 由 (3)，总方差至多为各行独立选中点时总方差的两倍。每个 $g_n$ 非负，极差至多为二。减去最小值后用 $v^2\le2v$，可知一行的方差至多为其中点平均的两倍。用 (8) 时，每个顶层块产生至多一的平均误差，且有贡献的块只有 $O(\log X)$ 个。只需估计
$$
\sum_n\big(L_n(Y)-L_n(X)\big)\ll(H+1)\log X .
\tag{10}
$$
若 $\nu m_n\le X/2$，在两端点之间 $L_n'(x)\ll1/n$，总计 $O(H\log X)$。若 $X/2<\nu m_n\le X-1$，则
$$
L_n'(x)=\frac{2x}{m_n\sqrt{x^2-(\nu m_n)^2}}
\ll\frac1{\sqrt{X(X-\nu m_n)}} .
$$
由 (1)，$\nu m_n$ 落在任意单位区间内的行数有统一上界。按 $X-\nu m_n$ 的整数部分相加，这部分导数和为 $O(1)$。最后 $X-1<\nu m_n\le Y$ 仅有 $O(H+1)$ 行，每行 $L_n(Y)=O(1)$。这就证明了 (10)。另一方面，用[定理 12.217](3-12-anticorrelation-variance.md#scale)分别估计两个端点的方差，得 $O(\sqrt X\log X)$，上界成立。

**第二步，短于小常数倍的平方根。** 只看 (4) 中的块。先令 $1+\eta\le H\le c\sqrt X$，其中 $0<c<1$ 稍后确定。若一行的中点平均为 $p_n=M^{-1}\sum_{u}g_n(u)$，因 $g_n$ 是非负整数，该行独立方差至少为 $p_n(1-p_n)$。由 (8)，
$$
p_n\ll H/M=o(1),\qquad
M p_n\ge M\big(L_n(Y)-L_n(X)\big)-1
\ge\frac{2MH}{m_n}-1 .
$$
取 $0<\epsilon<\min(1/2,\eta/4)$。在 $M\le n\le(1+\epsilon)M$ 上，充分大时 $m_n\le2(1+2\epsilon)M$，所以 $p_n\gg_\eta H/M$。这些行占固定正比例，得到
$$
\sum_d D_{M,d}\gg_\eta H .
\tag{11}
$$
只要求 $H>1$ 并与一保持固定距离，正是为了让 (8) 的整格误差在这部分行上留出余量。

取小常数 $0<\delta<1/4$。由 (6) 沿二进层求和，$d<\delta M/H$ 的全部 $D_{M,d}$ 至多为 $O(\delta H)$。其余层上，由 (5) 的三个几何和，
$$
\sum_{d\ge\delta M/H}|C_{M,d}|
\ll\frac H\delta\left(\frac H{\delta M}+\frac X{M^2}
+\frac{H^2}{\delta^2 X}\right).
\tag{12}
$$
先固定足够小的 $\delta$，使舍去的粗层独立方差小于 (11) 下界的四分之一。再取 $c$ 足够小，使 (12) 最后一项的贡献小于同一下界的四分之一。前两项在 (4) 中一致为 $o(H)$。因为被舍去的层对配对方差的贡献非负，保留下来的层已经给出每块 $\gg_\eta H$ 的下界。

**第三步，长度达到小常数倍的平方根。** 若 $c\sqrt X\le H\le X$，固定充分大的 $A>6/c$。在每块取一个二的幂
$$
A M/\sqrt X\le d<2A M/\sqrt X .
$$
由[§12.74 式 (8)–(9)](3-12-anticorrelation-variance.md#scale)的中间三分之一估计，$\sum_{n,a} h_{n,a}(X)^2\gg M$，下界常数与固定的 $A$ 无关。这里位置块长度是 $2d$，相当于该节取 $A_0=2A$。在[命题 12.227](3-12-interval-decorrelation.md#separation)中取 $\epsilon=1/8$、$c_0=c$，得只有 $o(M)$ 行在两个端点的非零半差落到同一个父格。每项半差至多为 $1/2$，所以
$$
\sum_{n,a}\big(h_{n,a}(Y)-h_{n,a}(X)\big)^2
\ge\sum_{n,a}h_{n,a}(X)^2-o(M)\gg M .
$$
这给出 $D_{M,d}\gg M/d$。而由 (5)，$|C_{M,d}|\ll(M/d)(o(1)+A^{-2})$。先令 $A$ 足够大，再令 $X$ 足够大，这一层的方差就至少为常数倍的 $M/d\gg_A\sqrt X$。

最后，(4) 中有 $\asymp\log X$ 个独立的顶层块。两种长度范围内分别把逐块下界相加即得 (9)。$\square$

<a id="unit"></a>

## 三　为什么要在单位长度处留出余量

在一般速度条件 (1) 下，不能把 (9) 的下端直接写成 $H=1$。以下构造一列固定速度，使一列高度 $X_j\to\infty$ 上
$$
\operatorname{Var}_0\big(Z(X_j+1)-Z(X_j)\big)=o(\log X_j).
\tag{13}
$$
这个例子只检验 (1) 所允许的范围，未要求速度来自素数命中链。

取 $X_0=1$ 和 $X_j=2^{j!}$，固定充分小的 $a>0$，使 $25a<2$ 且 $5\nu a<1/2$。把每个块 $M\ge2$ 分给唯一满足 $aX_{j-1}<M\le aX_j$ 的 $j$。本块内的每行，先用 $m=2n$ 计算
$$
M L(X_j;m)=2M\sqrt{(X_j/m)^2-\nu^2},
$$
把所得结果向下取至最近的半整数 $k+1/2$，再调大 $m$ 至 $m_n$，使上式恰为这个半整数。若已经相等就取 $2n$。这个操作总可在 $[2n,2n+1)$ 内完成。事实上 $m\le 2n+1\le5M$ 时，$M L(X_j;m)$ 对 $m$ 的导数绝对值至少为 $2MX_j/m^2\ge2/(25a)>1$。所得 $m_n$ 严格递增，补上 $m_1=2$ 即满足 (1)。

现在固定 $X=X_j$，先看分给它的块。由 $m_n\ge2n$，在 $X\le x\le X+1$ 上有
$$
M L_n'(x)=\frac{2M}{m_n}\left(1-\frac{\nu^2m_n^2}{x^2}\right)^{-1/2}
\le\frac Mn\left(1+O_\nu(M^2/X^2)\right)<2 .
$$
最后的严格上界直接来自 $\nu m_n/X<1/2$。每行从一个已经计入的中点出发，下一个中点相距整整一步。若在该单位区间内又增加了计数，就必须有 $n\le M+O_\nu(M^3/X^2)$，且该行至多有一个候选角增加一次。故每块独立选角时的方差至多为
$$
O_\nu\left(\frac1M+\frac{M^2}{X^2}\right).
$$
在本批块上相加为 $O_\nu(1)$。更早的块 $M\le aX_{j-1}$ 由 (8) 和 $L_n'(x)\ll 1/n$，各自至多贡献常数，总计 $O_\nu(\log(2+X_{j-1}))$。更晚的块只有 $aX<M\ll_\nu X$ 的有贡献，块数有界。对它们沿用 (10) 的证明，因 $n\gg_a X$，第一部分的调和和也为 $O_a(1)$，总贡献为 $O_{a,\nu}(1)$。公平交换的方差至多为独立方差的两倍，而 $\log X_{j-1}=o(\log X_j)$，故得 (13)。

式 (9) 给出公平交换下的短距尺度。同一条角度列若还要主动减小指定区间内的误差，需在选取反馈位时同时约束两个端点之间的增量。

[§12.78　端点间的相关](3-12-interval-decorrelation.md#separation) · [§12.80　区间反馈](3-12-interval-feedback.md)
