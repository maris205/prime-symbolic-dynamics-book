# 第十二章 §12.470　任意活动掩码的零角阶

<a id="main"></a>

## 一　为什么要单独估计空间轴

若活动列完全均匀，空间边缘 $\sigma_x$ 低频起伏很小。[矩形检验](3-12-root-strata-kernel.md#main)中的 $k=0$ 轴便可以直接扣除。若让筛除记录自由选择活动列，原权重又没有直接测量 $k=0$，该怎样做？

在[粗事件](3-12-root-strata-cover.md#main) $\mathcal G$ 上，取细带数 $G^{.75}\le W\le G^{.80}$，$S^{-2}\le z\le G^{.01}$，$J=\lceil KzM'/W\rceil$。于是 $J/M'\ll G^{-.74}$。记 $m=\lfloor S^{-2}/A\rfloor$，$Q_{\rm aux}=P_{\rm aux}/C$，沿用[原相位表](3-12-column-scales-grid.md#main)中的辅助素数积。对第 $l$ 层，在它自己的角坐标中取
$$
 E_l=\{\eta:m\|Q_{\rm aux}P_l\eta\|\le S^2\}.
\tag{1}
$$
这是旧表主要角区间取 $P_l$ 次根后的集合。其长度 $\ll S^2/m\ll AS^4$，区间数 $O(Q_{\rm aux}P_l)=G^{o(1)}$。这里下标 $l$ 指物理后层。

取所有和 $E_l$ 的 $4/H$ 邻域相交、并满足粗密度 $D_t(H)\le 10^8$ 的粗格，其并记为 $F$。常数 $10^8$ 只给相邻格的密度比较留余地。

**引理 12.748（空间轴的局部估计）。** 对由角坐标在 $F$ 内的任意一些原子组成的 $\beta\le\sigma$，有
$$
 \int r_J(x)(L_J*\beta_x)(x)\,dx
 \ \le\ O(A^{7/5}+G^{-.1}).
\tag{2}
$$
这允许用远小于一的门槛 $z$，而不要求掩码有区间偏差界。

## 二　用一个稀疏角带估计空间边缘

**证明。** 对次数至多 $G^{.1}$ 的三角多项式 $g$，写 $\sigma_g(dx)=\int g(\eta)\sigma(dx,d\eta)$，$\sigma(g)=\int g\,d\sigma$。展开非零空间频率，再对非零角阶用 Cauchy，由[§12.468 式 (1) 的双侧原权重](3-12-root-strata-kernel.md#main)得到
$$
 \begin{aligned}
 L_J*\sigma_g&=\sigma(g)+r_J\int g+e_g,\\
 \|e_g\|_2&\le\|g\|_2\,\sqrt{\mathcal B}\,
                  (JG^{.1}/M')^{3/4}.
 \end{aligned}
\tag{3}
$$
事实上，固定 $0<|j|\le J$，先把非零角阶和的模方界为 $\|g\|_2^2\sum_{0<|k|\le G^{.1}}|\widehat\sigma(k,j)|^2$，再对 $j$ 用 Parseval 即可。所有下述 $g$ 都有 $\|g\|_2\ll\sqrt H$，因此误差为 $O(G^{-.4})$。

由[覆盖估计](3-12-root-strata-cover.md#main)的全圆式，某个粗格有 $D_t(H)\ll Q$。确实，$D(1+D)^{-3/4}$ 单调，且 $Q=o(1)$。取 $g$ 为在该格中心平移的 $L_H$，积分为一，$\sigma(g)\ll D_t(H)$。因 (3) 左侧非负，$r_J$ 的负部积分 $\ll Q+G^{-.4}$。又 $\int r_J=0$，所以
$$
 \int (r_J)_+\ll Q+G^{-.4},\qquad |r_J|\le1 .
\tag{4}
$$

## 三　只对旧角可能看到的列扣轴

对 $F$ 中每个粗格中心 $y_t$ 取 $K_0 H^{-1}L_H(\eta-y_t)$，相加记为 $\chi$。取充分大固定 $K_0$。由核的下界与衰减，
$$
 \chi\ge\mathbf1_F,\quad \|\chi\|_\infty\ll1,\quad
 \int\chi\ll AS^4,\quad \sigma(\chi)\ll Q .
\tag{5}
$$
第三项用 (1) 的长度及 $G^{o(1)}/H$ 的加厚误差。最后一项由每格贡献 $\ll D_t(H)/H$，在 $D_t(H)\le10^8$ 上套用[覆盖估计](3-12-root-strata-cover.md#main)第二行即可。

因 $L_J*\beta_x\le L_J*\sigma_\chi$，用 (3)–(5) 得左端积分至多
$$
 O\big((Q+AS^4)(Q+G^{-.4})+G^{-.4}\big)
 \ll A^{7/5}+G^{-.1}.
$$
这里 $Q\le A^{7/10}$，$AS^4=o(A^{7/10})$。$\square$

只要求上界至关重要。若某处活动列很少，$r_J$ 可能为负，反而有利于扣除空间轴。上面的证明没有假设不活动列的相位恒定。

[§12.469　粗角带](3-12-root-strata-cover.md#main) · [§12.471　细角带](3-12-root-strata-split.md#main)
