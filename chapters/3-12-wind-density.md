# 第十二章 §12.190　只按筛除重数增长够不够

上一节让每个命中素数改变绕数的因子。更直接的做法是把命中次数当作增量。这里给出一个不需要参数间隔、也不需要稀疏阶段的结论。

<a id="main"></a>

## 一　任意非降基准乘以命中次数

恢复[§12.176](3-12-phase-tree.md#setup)的任意 $0<\alpha<1/2$。设一块有 $X$ 个组，$X\le n<2X$。$X$ 在本节只表示组数。固定任意奇素数孔位 $H_p$，令
$$
C_X(n)=\sum_{\substack{3\le p\le X^{1/8}\\p\ {\rm prime}}}
 \mathbf1_{\{2n+1\equiv H_p\bmod p\}},\qquad
q_i=Q(X)(1+C_X(n)).
\tag{1}
$$
$Q$ 是任意正整数值非降函数，可按任意速度趋于无穷。仍用[§12.184](3-12-wind-return.md#map)的返回，所有二次参数与平移均可依赖筛表及速度。

**定理 12.444（重数增长的四次根障碍）。** 对所有充分大的 $R$，
$$
\mathscr V_R\gg_{\nu,\alpha}\sqrt R .
\tag{2}
$$
常数不依赖 $Q$、孔位、二次参数及平移。若所有孔位为零，$C_X(n)$ 还可换成 $2n+1$ 的全部不同素因子数。

<a id="rare"></a>

## 二　哪些组能以高阶进入检验

**证明第一步，低重数尾部。** 记 $\mu_X$ 为 (1) 中各素数倒数之和。$\mu_X\to\infty$，且 $\mu_X\ll\log(2X)$。有一致估计
$$
\frac1X\sum_{X\le n<2X}(C_X(n)-\mu_X)^6\ll(1+\mu_X)^3.
\tag{3}
$$
确实，展开六次方。对每个有序六元组，把每个中心化因子展开成指示函数和常数。中国剩余定理保证任一批不同素数同时命中的比例与独立概率之差至多 $1/X$，重复因子按同一个指示函数处理。总误差 $O(2^6 X^{6/8}/X)$。独立模型中只出现一次的素数给零，其他项至多涉及三个素数，每个素数的中心矩绝对值至多 $2/p$，得到 (3)。零孔时大于 $X^{1/8}$ 的额外素因子个数有统一上界，加入后 (3) 仍成立。

按[§12.182 的选块](3-12-phase-residual.md#test)，取一个两侧宽度都没有跳跃的中块，组数 $N=\sqrt R/A$，$A_0\le A\le C_\alpha A_0$。令 $L=3\mu_N/2$。只选中段 $5N/4<v_i/h_i<7N/4$ 中 $q_i\le Q(N)L$ 的组，记为 $I$。由 (3) 得 $|I|\gg N$。记 $\mathcal D=\{q_i:i\in I\}$。

若后续或本块某组 $j$ 的第 $k\ge2$ 阶满足 $kq_j\in\mathcal D$，则 $k\le L$，且
$$
1+C_X(n_j)\le L/2\le 3\mu_X/4,\qquad X\ge N.
$$
由 (3)，每个这样的块中可能的组数至多 $\epsilon X$，其中 $\epsilon=C\mu_N^{-3}$。尤其 $L\sqrt\epsilon=o(1)$。这一估计把任意大的公共绕数因子从问题中消去了。

<a id="gram"></a>

## 三　少数高阶项能否集中在同一频带

**第二步，第一谐波。** 固定 $V$，只在 $U$ 上取正频率 $\mathcal D$ 的 Fourier 系数，乘以 $\pi$，看成 $\ell^2(\mathcal D)$ 中的向量。令 $x=y/R,\ \phi_j(x)=\pi z_j(Rx)$，$e_r$ 为单位坐标向量。取非零实光滑 $\chi$ 紧支于 $(1,2)$。乘窗后的第 $k$ 阶贡献为
$$
Z_k(x)=\frac{\chi(x)}k\sum_{j:\,kq_j\in\mathcal D}
 e(k(\theta_j-m_jV^2))\, e_{kq_j}\sin(k\phi_j(x)).
\tag{4}
$$
取 $Z_1$ 中 $j\in I$ 的部分为 $S$。由[§12.182 式 (6)–(8)](3-12-phase-residual.md#test)的同块导数差、块间分离与入口估计，
$$
\|S\|_2^2\ll N,\qquad
\operatorname{Re}\langle S,Z_1\rangle\gg N
\tag{5}
$$
对充分大的固定 $A_0$ 成立。这里该证明只用于第一阶向量和，系数范数至多一，在 $I$ 上恰为一，无需先假设其他谐波与它正交。

**第三步，远离入口的高阶。** 置 $\Lambda=R/N$。若 $X<N$，则 $v_j/h_j\le N+O(1)$，$v_j=o(R)$。对每个目标组和每个这样的 $j$，至多有一个 $k\ge2$ 满足角频率相等。即使这个 $k$ 很大，$k\phi'_j$ 与目标导数的间隔也 $\gg kR/X$。更高导数为 $O_s(kR/X)$。分部积分任意多次，总贡献 $o(N)$，因为组对数至多 $O(R^2)$。同理，当 $X\ge N,\ v_j<R/2$ 但 $X$ 不在 $[c kN,C kN]$ 内，取 $c$ 足够小、$C$ 足够大，导数间隔 $\gg\max(\Lambda,kR/X)$。

对一个剩下的比较块 $X\asymp kN$，只计其中 $v_j<R/2$ 的组。由[真实导数](3-12-phase-residual.md#test)，同块不同组的 $k\phi'_j$ 间隔至少为 $c_\nu k R|i-j|/X^2$，高阶导数差有相应上界。这里 $v/(Rx)\le1/2$，速度导数不会变号。故 $\chi\sin(k\phi_j)$ 的 Gram 矩阵每行绝对和为 $O(1+X^2/(kR))$，由两次分部积分后对差频和和频求和可得。应用到 (4) 的向量系数，该块贡献的二范数平方至多
$$
C\frac{\epsilon X}{k^2}\left(1+\frac{X^2}{kR}\right)\ll \epsilon N .
\tag{6}
$$
每个 $k$ 只有有界多个比较块。

**第四步，入口部分。** 对 $v_j\ge R/2$ 的活跃组，只需估计 $|\xi|\asymp\Lambda$ 的固定扩张频带，因为 $S$ 在带外的 Fourier 尾部任意阶衰减。对每个 $k\le L$ 重用[引理 12.431](3-12-phase-band.md#quadratic)的证明。这里明确检查两个变化。其一，$\beta=O(kh/\Lambda)=o(1)$ 对这些 $k$ 一致，因 $h\asymp R^\alpha$ 且 $L=O(\log R)$。偶振幅所带的 $k$ 恰被 (4) 的 $1/k$ 抵消，核上界仍为 $C h^2\Lambda^{-2}(1+\Lambda|u_i-u_j|)^{-2}$。其二，每行求和可用整个块，但行数只需计入 $\epsilon X$，$X\asymp R/h$。故每个入口块的带内能量为
$$
O\left(\epsilon\left(h/A^2+\sqrt R/A^3\right)\right)=O(\epsilon N).
\tag{7}
$$
入口块数有界。结合 (6)、(7)，对 $2\le k\le L$ 用三角不等式，与 $S$ 的总内积绝对值至多 $O(L\sqrt\epsilon N)+o(N)=o(N)$。由 (5) 与 Cauchy–Schwarz，全部正频率的能量至少为常数倍的 $N$。对 $U$ 用 Parseval，再对 $V$ 平均，得到 (2)。$\square$

这个证明说明，绕数增长再快也可能只有很少的组能参与跨阶相消。若想改变结论，需要在较晚的速度块保留足够多较小的相容绕数，并安排它们自身第一谐波的去向。[§12.189](3-12-wind-escape.md#total)说明，即使能让每个固定阶的检验都变小，也得检查这些伙伴是否在另一批位置上暴露了自己的第一谐波。

[§12.184　二维返回](3-12-wind-return.md#map) · [§12.188　乘积消去](3-12-wind-product.md#product) · [§11.36　复算](3-11-winding.md#figure) · [§12.191　严格共振链](3-12-chain-descent.md#path)
