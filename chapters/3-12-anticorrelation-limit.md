# 第十二章 §12.75　同一张筛图决定速度和返回角

本节固定一次所有孔位 $H=(H_p)_p$，以后只改变计数阈值。速度由[§12.61 的常权链](3-12-mixed-signal.md#labels)给出，$|g|\le1$，各 $|a_p|\le p^{-2}$ 预先给定。角度由[§12.73 式 (4)–(5)](3-12-anticorrelation-sieve.md#rule)给出。两处使用同一个 $H$。令 $c,\varepsilon>0$，$B\ge0$，$\kappa=2\pi\sqrt\varepsilon$，$\nu=\sqrt c/\pi$。对第一阶符号奇分量的正频率按重数计数，写
$$
E_H(X)=\mathcal N_H(\kappa X)-M(X),\qquad
M(X)=X\big(\log X+\gamma+\log(2/\nu)-1\big).
\tag{1}
$$
所有 $H$ 对应的算子均按[定理 12.177](3-12-mixed-boundary.md#operator)自伴并具有紧预解式。计数是孔位的可测函数。每个角只读有限多个孔，速度由下文式 (9) 逐个逼近，组内有序谱线由变分原理连续依赖这两支速度，每个有界高度只涉及有限个编号。“几乎处处”以下均相对于孔位直积上的 Haar 概率，不能直接指定为原点筛。

<a id="tails"></a>

## 一　从方差到可求和的尾概率

**引理 12.218（公平交换的尾界）。** 对[定理 12.217](3-12-anticorrelation-variance.md#scale)中的公平交换模型，允许只保留任意一部分完整顶层块。把相应各块相对中点平均的差相加，记为 $Z$。则对 $X\ge2$ 和 $v>0$，
$$
\Pr_0(|Z|\ge v)\le 2\exp\left(-c_1\min\left(
\frac{v^2}{\sqrt X\log(2+X)},v\right)\right).
\tag{2}
$$
常数对该定理中同一组速度界一致。

**证明。** 这里把所有参与的块按层号一起处理。只需取 $M\ll X$，故有 $O(\log(2+X))$ 个顶层块，层数也只有这么多。令 $Y=\lceil\sqrt X\rceil$。在第 $\ell$ 层，$D=2^\ell$。$n\ge DY$ 的部分称为粗格部分，$n<DY$ 的部分称为细格部分。定义 $A_\ell$ 和 $T_\ell$ 分别为细格中本层选择前、后仍可变的行数，即当前角格内 $G(L_n,u)$ 在最终候选中点上至少取两个值。$\Delta_\ell$ 表示所有参与块本层的增量。

沿用[§12.74 式 (4) 以前的冻结估计](3-12-anticorrelation-variance.md#moments)，粗格部分的条件方差至多为常数倍的
$$
D\sum_I\delta_I+\#\{\text{顶层块}\}
\ll D X/(DY)+\log(2+X)\ll Y.
$$
这是因为参与的长 $D$ 位置块互不相交，$L_n$ 非增。细格的每族由 §12.74 式 (1) 的半差给出至多为一的增量，故其条件方差总和至多为 $A_\ell$。用 $\mathbb E_{\ell-1}$ 表示给定以前各层的条件期望。由公平符号的 $\cosh u\le e^{u^2/2}$ 得
$$
\mathbb E_{\ell-1}\exp(2\lambda\Delta_\ell)
\le\exp\big(2\lambda^2(CY+A_\ell)\big).
\tag{3}
$$

上一层格宽为 $1/d$，$d=D/2$。在新进入细格部分的区间 $[dY,DY)$ 内，每个长 $d$ 的位置块在每个父格中恰有一行。跳点 $\operatorname{dist}(L_n,2\mathbb Z)$ 在块内扫过的长度至多为该块 $L_n$ 的极差 $\delta_I$。因此最多 $d\delta_I+2$ 行可变。对这些块求和为 $O(dX/(dY)+Y)=O(Y)$。第一层再计入 $n<Y$ 的行。于是
$$
A_1\le C'Y,\qquad A_{\ell+1}\le T_\ell+C'Y .
\tag{4}
$$
结束的块不再参与。每个仍可变的行在二等分后至多有一个子格仍可变，条件存留概率至多为 $1/2$。每族最多两行留下，对存留数使用指数函数在 $0,2$ 间的弦并逐族相乘，得到
$$
\mathbb E_{\ell-1}\exp(zT_\ell)
\le\exp\big((e^{2z}-1)A_\ell/4\big)
\le\exp(3z A_\ell/4)\quad(0\le z\le1/4).
\tag{5}
$$
取 $16\lambda^2\le1/4$。由 (3)、(5) 和 Cauchy–Schwarz，
$$
\mathbb E_{\ell-1}\exp(\lambda\Delta_\ell+8\lambda^2 T_\ell)
\le\exp\big(\lambda^2(CY+7A_\ell)\big).
$$
利用 (4) 把左端的 $T_\ell$ 换成 $A_{\ell+1}$，只需在右端增加 $8C'\lambda^2Y$ 的指数代价。把 $7A_\ell$ 放宽到 $8A_\ell$，末层之后令 $A_{\ell+1}=0$，逐层消去中间项即得
$$
\mathbb E_0\exp(\lambda Z)\le
\exp\big(C''\lambda^2Y\log(2+X)\big)\qquad (|\lambda|\le1/8).
$$
分别对两个方向取 $|\lambda|=\min(1/8,v/(2C''Y\log(2+X)))$ 即得 (2)。$\square$

<a id="actual"></a>

## 二　先读入小素数，再恢复全部速度

**定理 12.219（交汇选角的上界与剩余波动）。** 使用 (1) 的同一张筛图。在 Haar 几乎每个 $H$ 上，单个实际算子对全部充分大的实数 $X$ 满足
$$
\boxed{\quad E_H(X)=O\big(X^{1/4}\log(2+X)\big).\quad}
\tag{6}
$$
另一方面，对任意一条预先给定的序列 $X_i\to\infty$，几乎处处同时有
$$
\boxed{\quad
\limsup_i \frac{E_H(X_i)}{X_i^{1/4}\sqrt{\log X_i}}=+\infty,\qquad
\liminf_i \frac{E_H(X_i)}{X_i^{1/4}\sqrt{\log X_i}}=-\infty .
\quad}
\tag{7}
$$
这里概率一的集合可以依赖给定的序列。全体孔位上的二阶矩满足
$$
\mathbb E_H E_H(X)^2\asymp\sqrt X\log X .
\tag{8}
$$

**证明第一步，暂时冻结速度。** 取 $Q=\lceil X\rceil$，$\mathcal F_Q$ 为所有 $p\le Q$ 的孔位给出的信息。速度图中只保留这些素数的边，得到 $K_Q,S_Q$ 及 $m_n^{[Q]}$。由[§12.51 的算子界](3-12-graph-operator.md#weights)，
$$
\|K-K_Q\|\le2\sum_{p>Q}p^{-2}\ll Q^{-1},\qquad
\max(\|K\|,\|K_Q\|)<1/2 .
$$
用 $S=D-K+K(D+K)^{-1}K$ 及逆算子的差公式，$\|S-S_Q\|\ll Q^{-1}$，其中差指在共同定义域上相减后的有界延拓。极小极大原理给出逐支同样的界。调和平均在正象限内两个偏导各不超过二，因此
$$
\sup_n |m_n-m_n^{[Q]}|\ll Q^{-1}.
\tag{9}
$$
所有速度都满足 $m_n=2n+O(1)$、$m_n\gg n$，常数与孔位及 $Q$ 无关。

保留原来的全部角度。若一条参考频率在原速度或截层速度下不超过 $2X$，(9) 导致的位移为 $O(X/(Qn))=O(1)$。由[全角度逐支比较](3-12-mixed-vanishing.md#uniform)，再把实际谱换成原参考谱的代价也是 $O(1)$，常数可由统一的速度上下界与相邻差界选取。故存在固定 $C_2$ 使
$$
N_Q^0(X-C_2)\le \mathcal N_H(\kappa X)\le N_Q^0(X+C_2),
\tag{10}
$$
其中 $N_Q^0$ 是以截层速度和原角度计算的参考计数。此处只在证明中改变 $Q$，并未重选角度或改动实际算子。

**第二步，哪些行可以按公平交换估计。** 令 $M_0$ 为不小于 $Q^{1/4}$ 的最小二次幂。对 $x=X,X\pm C_2$，记 $Z_Q(x)$ 为 $M\ge M_0$ 的参考计数减去各自中点平均后的总和，使用的都是 $m_n^{[Q]}$。小块每行相对连续平均至多差一，大块的中点平均每块相对连续平均至多差一。由[§12.66 式 (7)](3-12-deterministic-wheel.md#round)，
$$
N_Q^0(x)=M(X)+ Z_Q(x)+O(M_0+\log X).
\tag{11}
$$
这里的主部估计对截层一致。具体地，$W_Q-D^{-1}=D^{-1}K_Q D^{-1}$ 的迹为零，$s_j^{[Q]}=j+O(1)$ 一致，故[倒速度差](3-12-graph-operator.md#count)收敛后的尾和一致为 $O(1/j)$。[角度平均的求和计算](3-12-mixed-average.md#mean)于是给出同一主部。也可直接对连续平均用 (9) 作 $X\pm O(1)$ 的夹逼，再用 $M(X\pm O(1))=M(X)+O(\log X)$。

给定 $\mathcal F_Q$ 后，上述大块的表都是固定的。由[引理 12.214](3-12-anticorrelation-sieve.md#law)，这些行的任一事件概率与公平交换的概率相差至多相对因子 $1+o(1)$，且对已给出的全部孔位一致。特别地，(2) 可用于 (10)–(11) 两端的 $Z_Q$。取 $v=C_3 X^{1/4}\log X$，$C_3$ 充分大，则整数 $X$ 上的失败概率为 $O(X^{-3})$。尾和趋零，故几乎处处只有有限多次失败。再由计数的单调性及主部在相邻整数之间的改变量为 $O(\log X)$，得 (6)。

<a id="fluctuations"></a>

## 三　同一列孔位上的正负偏差

**第三步，条件正态极限。** 令
$$
D_X=X^{1/4}\sqrt{\log X},\qquad
s_Q^2(X)=\operatorname{Var}_0 Z_Q(X),
$$
这里在右端按给定的截层速度使用辅助公平交换。定理 12.217 的下界使用 $X^{5/8}\le M\le X^{7/8}$，这些块全部保留。因此 $s_Q(X)\asymp D_X$，其证明也给出 $Z_Q(X)/s_Q(X)$ 在公平交换下的标准正态极限。由[引理 12.214 中的概率比较](3-12-anticorrelation-sieve.md#law)，该极限对给定 $\mathcal F_Q$ 的真实孔位分布也成立。

为了将 (10) 的两个端点换回 $X$，记 $J_X$ 为大块参考计数从 $X-C_2$ 到 $X+C_2$ 的非负增量。公平交换下每行的边缘分布均匀，故 $\mathbb E_0 J_X\ll\log X$。确实，先把中点平均换成连续平均，每块代价至多二，再用所有行的连续平均之差控制大块部分，并用 (11) 的主部计算。由概率比较，对真实孔位的条件期望同样有 $\mathbb E(J_X\mid\mathcal F_Q)\ll\log X$。所以
$$
|E_H(X)-Z_Q(X)|\le J_X+O(M_0+\log X)=o_{\Pr(\cdot\mid\mathcal F_Q)}(D_X).
\tag{12}
$$
最后一步用 Markov 不等式及 $M_0=O(X^{1/4})$。这证明了对任意固定实数 $v$，
$$
\Pr(E_H(X)\le v s_Q(X)\mid\mathcal F_Q)=\Phi(v)+o(1),
\tag{13}
$$
其中 $\Phi$ 为标准正态分布函数，误差对已知孔位一致。由 (13) 可取固定的正尾概率给出 (8) 的下界。上界直接由 (10)–(11)、引理 12.214 与公平交换的二阶矩得出。

**第四步，从单次概率到无穷多次。** 固定 $a>0$，令 $A_i$ 表示 $E_H(X_i)>aD_{X_i}$。由 (13) 与 $s_Q(X)\gg D_X$，存在 $p_a>0$，对充分大的 $i$ 一致有
$$
\Pr(A_i\mid\mathcal F_{\lceil X_i\rceil})\ge p_a .
$$
若 $C$ 是只依赖有限多个孔位的事件，则对充分大的 $i$，$\Pr(A_i\cap C)\ge p_a\Pr(C)$。先对 $i\ge k$ 取并，再令 $k\to\infty$，得到 $\Pr(C\cap\limsup A_i)\ge p_a\Pr(C)$。有限坐标事件能以对称差概率逼近任意可测事件，因为可被这样逼近的集合类对补集与可数并封闭。用它们逼近 $(\limsup A_i)^c$，可知这个补集的概率为零。负方向同理。最后取所有正整数 $a$ 的可数交，即得 (7)。全程没有假设不同高度上的计数相互独立。$\square$

**两种上界的适用范围。** [定理 12.209](3-12-deterministic-quarter.md#quarter)在每张允许的速度图上通过有限表选择角度，得到 $O(X^{1/4}\log^{5/4}X)$。这里的规则完全由孔位生成，(6) 少了一个对数的四分之一次幂，适用于几乎每组孔位。(7) 同时说明，这种交换还不能越过四次根。不同细分层的条件均值为零，使层间交叉项在公平模型中恰好消失。若目标是[§12.72 所需的跨段反向补偿](3-12-anticorrelation-local.md#cancel)，下一步应当让不同位置块共用交汇信息，再检验它们的计数误差是否真的反向。

[§11.20　原点算例](3-11-anticorrelation.md#origin) · [§12.73　孔位生成角度](3-12-anticorrelation-sieve.md#rule) · [§12.74　方差双边界](3-12-anticorrelation-variance.md#scale) · [§12.76　直接读取原点余类](3-12-anticorrelation-crt.md#result) · [§12.77　两族共用反馈位](3-12-anticorrelation-feedback.md#target)
