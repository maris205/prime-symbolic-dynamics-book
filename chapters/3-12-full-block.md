# 第十二章 §12.139　一条路径已知以后，整块计数仍能波动多大

[§12.138](3-12-full-path.md#entropy)考察了给定一行后，另一行还剩多少选择。这里允许一行的完整角秩决定同一顶层块的全部角秩。这样就无法再从两条路径之间寻找独用的输入。我们改为观察同一张角表在一段高度上的计数。各行的速度不同，因而它们随高度起伏的周期也不同。只要能把一个顶层块单独重抽，就可以利用这些周期证明四次根下界。

<a id="band"></a>

## 一　用高度分离同一块内的第一谐波

沿用[§12.66 的取整函数](3-12-deterministic-wheel.md#round) $G(L,\beta)=\#\{l\in\mathbb Z:|2l+\beta|\le L\}$。固定 $\nu>0$，先取确定的参考速度 $m_n=2n+O(1)$，要求充分大时 $m_{n+1}-m_n\ge\delta>0$。给定大参数 $T$，取固定的 $A\ge1$，选唯一二次幂 $M$ 满足
$$
\frac{\sqrt T}{2A}<M\le\frac{\sqrt T}{A},\qquad
J=\{j:5M/4\le j<7M/4\}.
\tag{1}
$$
在高度 $X=Tt$、$1\le t\le2$ 上写 $b_n=T/m_n$，$\alpha_n(t)=\sqrt{b_n^2t^2-\nu^2}$。对块 $[M,2M)$ 上任意两张固定角表 $\beta,\beta'$，记
$$
D(t)=\sum_{M\le n<2M}
\big[G(2\alpha_n(t),\beta_n)-G(2\alpha_n(t),\beta'_n)\big].
$$
固定 $\psi\in C_c^\infty((1,2))$，$\psi\ge0$，$\int\psi=1$，以 $\|\cdot\|_\psi$ 表示权为 $\psi(t)\,dt$ 的二范数。

**引理 12.357（中间半块的谐波分离）。** 存在 $c_0,C_0>0$，只依赖给定的速度界、$\delta,\nu,\psi$，使充分大的 $T$ 满足
$$
\|D\|_\psi^2\ge
c_0\sum_{j\in J}|\cos(\pi\beta_j)-\cos(\pi\beta'_j)|^2
-C_0 M\big(A^{-8}+(M/T)^2\big).
\tag{2}
$$

**证明。** 记 $e(x)=\exp(2\pi i x)$。对变量 $\alpha$ 作周期一的展开，由两项取整公式得到
$$
G(2\alpha,\beta)-2\alpha
=\sum_{h\ne0}\frac{\cos(\pi h\beta)}{\pi i h}\,e(h\alpha).
\tag{3}
$$
在跳点以外等式成立。可先用 Fejér 平均，左侧有界，代入单调的 $\alpha_n(t)$ 后仍可用支配收敛取极限。

对 $j\in J$，令 $d_j=\int\psi(t)D(t)e(-b_jt)\,dt$。在本块中有
$$
\|\alpha_n-b_nt\|_{C^3[1,2]}\ll M/T,\qquad
|b_n-b_j|\gg (T/M^2)|n-j|.
\tag{4}
$$
前式由平方根展开，后式用速度间距。于是 $n=j,h=1$ 的投影与该项系数相差 $O(M/T)$。在 $h=1,n\ne j$ 时，把 $e(\alpha_n-b_nt)$ 并入光滑权，分部积分两次，所有这些项合计为 $O(A^{-4}\sum_{l\ge1}l^{-2})$。

若 $h\ge2$，则 $b_j\le(2/5+o(1))T/M$，而 $hb_n\ge(1/4-o(1))hT/M$。故 $|h\alpha'_n-b_j|\gg |h|T/M$。负谐波也满足这一界。这正是取中间半块的用处。相位二、三阶导数均为 $O(|h|M/T)$，对每项分部积分两次，计入 (3) 中的 $1/|h|$，总贡献至多
$$
O\left(M(M/T)^2\sum_{h\ge1}h^{-3}\right)=O(A^{-4}).
$$
因此
$$
d_j=\frac{\cos(\pi\beta_j)-\cos(\pi\beta'_j)}{\pi i}
+O(A^{-4}+M/T).
\tag{5}
$$
由 (4)，测试函数 $e(b_jt)$ 在此加权空间内的 Gram 矩阵每行绝对值和至多 $1+O(A^{-4})$。展开任意线性组合的模平方并用 $2|xy|\le |x|^2+|y|^2$，再取对偶，得 $\sum_{j\in J}|d_j|^2\le(1+O(A^{-4}))\|D\|_\psi^2$。代入 (5) 即得 (2)。$\square$

<a id="actual"></a>

## 二　只重抽一个顶层块

取[§12.75 的二通道交换与速度图](3-12-anticorrelation-limit.md#actual)，固定势参数，只计第一阶符号奇分量的正频率，按重数计。定义
$$
E_H(X)=\mathcal N_H(\kappa X)-\mathcal M(X),\qquad
\mathcal M(X)=X(\log X+\gamma+\log(2/\nu)-1).
$$
取充分大的固定常数 $C_1$，令 $Q=\lceil C_1T\rceil$，$\mathcal F_Q$ 为所有 $p\le Q$ 的孔位信息。角表在一张筛图上固定，不随观测高度改变。对 (1) 选出的块，要求给定 $\mathcal F_Q$ 后满足以下两项。

1. 每行的角度参数 $\beta_n$ 在 $M$ 个中点 $(v+1/2)/M$ 上均匀。块内各行的联合分布任意。
2. 本块整张角表与其余所有参与计数的顶层块的角表合在一起条件独立，包括比本块小的块。这里计入 $[T/2,3T]$ 内可能有贡献的所有块。

例如，[§12.138 的分块日程](3-12-full-path.md#area)可按[§12.114 的公平取位](3-12-cross-fair.md#fair)逐块供位。由速度下界和 $\nu>0$，有关组号都是 $O(T)$，故可把[重数排序](3-12-anticorrelation-sieve.md#rule)所需的孔位全部纳入 $\mathcal F_Q$。所选块的首选和备用素数都超过 $M^4>Q$，与其他块的预留素数不交。小块中即使有部分预留素数已知，其余未给定的预留孔位仍与本块不交。这给出第二项。若不同顶层块还共用未揭示的输入，就须重新检验这一项。

**定理 12.358（任意块内耦合的高度均方下界）。** 取充分大的固定 $A$。若对所有充分大的 $T$ 都满足以上条件，则存在常数 $c_1>0$，使
$$
\Pr\left(\left.\frac1T\int_T^{2T}|E_H(X)|^2\,dX\ge c_1\sqrt T
                  \ \right|\mathcal F_Q\right)\ge\frac1{14}.
\tag{6}
$$
因此对每条预先指定的 $T_i\to\infty$，Haar 几乎每张筛图满足
$$
\limsup_i T_i^{-3/2}\int_{T_i}^{2T_i}|E_H(X)|^2\,dX\ge c_1,
\qquad
\limsup_{X\to\infty}\frac{|E_H(X)|}{X^{1/4}}>0 .
\tag{7}
$$

**证明第一步，冻结速度。** 用 $p\le Q$ 的边构成截层速度。由[§12.51 的范数界](3-12-graph-operator.md#weights)，$k_*=\pi^2/4-2<1/2$ 是所有截层的 $\|K_Q\|$ 的上界。由[同节式 (9)](3-12-graph-operator.md#operator)，有
$$
|s_j^{[Q]}-j|\le k_*+\frac{k_*^2}{1-k_*}
=r_*<1.
$$
相邻两速度相差有界，故调和平均与算术平均相差 $O(1/n)$。于是 $m_n^{[Q]}=2n-1/2+e_n+O(1/n)$，其中 $|e_n|\le r_*$。相邻调和平均的差至少为 $2-2r_*-O(1/n)$，对充分大的 $n$ 可统一取 $\delta=1-r_*>0$。引理 12.357 因此对全部截层适用。

**第二步，两份角表。** 给定 $\mathcal F_Q$，再给定其余有关块的角表。独立抽取所选块的两份角表，使用同一截层速度。两份截层参考总计数的差正是 $D(t)$。设 $S$ 为 (2) 中余弦差的平方和。中点上的余弦均值为零，平方均值为 $1/2$。两份角表独立，故
$$
\mathbb E S=|J|,\qquad 0\le S\le4|J|,\qquad
\Pr(S\ge |J|/2)\ge1/7 .
\tag{8}
$$
这些均为上述条件下的估计，未用同一份角表中不同行的独立性。先固定充分大的 $A$，再取充分大的 $T$，由 (2) 和 $|J|=M/2$，有至少 $1/7$ 的概率使 $\|D\|_\psi\ge c_2\sqrt M$。

以 $N_Q^0$ 记保留全部角表、使用截层速度的参考总计数。若两份 $N_Q^0(Tt)-\mathcal M(Tt)$ 的加权二范数都小于 $c_2\sqrt M/2$，则三角不等式排除了上述事件。两份表同分布，故单份达到该门槛的概率至少为 $1/14$。对其余块的角表平均回去，结论仍成立。

**第三步，恢复实际谱。** 由[§12.75 式 (9)–(10)](3-12-anticorrelation-limit.md#actual)和[全角度逐支比较](3-12-mixed-vanishing.md#uniform)，存在统一常数 $C$，使 $T\le X\le2T$ 时
$$
\mathcal N_H(\kappa(X-C))\le N_Q^0(X)\le\mathcal N_H(\kappa(X+C)).
\tag{9}
$$
这是逐图的夹逼，实际速度可以依赖刚抽出的孔位。主部平移的代价为 $O(\log T)$。因 $\psi$ 的支撑紧含于 $(1,2)$，在其支撑上 $Tt\pm C$ 仍在 $[T,2T]$ 内，故
$$
\|N_Q^0(Tt)-\mathcal M(Tt)\|_\psi
\le 2\|\psi\|_\infty^{1/2}
\left(\frac1T\int_T^{2T}|E_H(X)|^2\,dX\right)^{1/2}
+O(\log T).
\tag{10}
$$
结合 $M\asymp_A\sqrt T$ 及第二步得 (6)。

对 (6) 中沿 $T_i$ 无穷多次发生的事件记为 $F$。任取只涉及有限个孔位的事件 $C'$，充分大的 $i$ 时 $C'$ 已在 $\mathcal F_{Q_i}$ 中。先对尾部事件取并再取极限，得到 $\Pr(C'\cap F)\ge\Pr(C')/14$。用有限孔位事件依概率逼近 $F^c$，即得 $\Pr(F)=1$。若 $|E_H(X)|=o(X^{1/4})$，则 (7) 第一式的左端为零，矛盾。$\square$

这一证明用一个顶层块和一段高度。它没有给出每个固定高度的反集中，也没有得到 $\sqrt{\log X}$ 因子。固定自然原点不在几乎处处结论的保证之内。若要在本书的速度和计数方式下越过 (7)，需解释为何选定整块以后不能再独立重抽，或为何其单行条件分布发生了改变。

[§12.138　路径的剩余选择](3-12-full-path.md#entropy) · [§12.140　公共输入的投影](3-12-full-circle.md#projection) · [§11.30　图与复算](3-11-full.md#figure)
