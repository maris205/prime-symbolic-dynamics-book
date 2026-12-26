# 第十二章 §12.180　跨块负相关能否持续累积

对同一列速度，记 $V_\lambda(R)$ 为使用[§12.179 开关](3-12-phase-cross.md#rule)时的条件方差窗平均。$V_0$ 是只在块内互补的对照。开关的概率固定一次，对所有高度使用同一套规则。

<a id="main"></a>

## 一　可以消去剩余方差的固定比例

**定理 12.430（跨块抵消的量级）。** 设 $0<\alpha<1/3$。存在仅依赖于 $\alpha,\nu$ 的 $\lambda_*>0$，使得 $0<\lambda\le\lambda_*$ 时，对所有充分大的 $R$，
$$
\boxed{\quad V_0(R)-V_\lambda(R)\asymp_{\alpha,\nu}\lambda\sqrt R\log R .\quad}
\tag{1}
$$
另一方面，对所有 $0\le\lambda\le1$，都有
$$
V_\lambda(R)\asymp_{\alpha,\nu}\sqrt R\log R,\qquad
\mathcal E_R^{1/2}\asymp_{\alpha,\nu}R^{1/4}\sqrt{\log R}.
\tag{2}
$$
主部偏差与 $\lambda=0$ 时完全相同。以上比较针对高度窗与条件相位的平均，不要求每一对或每个高度都改善。

**证明第一步，只保留两块门槛可对齐的区间。** 以下 $B$ 只数每对的前块，写 $T=N/\sqrt R$。设
$$
\mathcal J_R=\{B:N\ge\sqrt R,\ B\le R^{3/4}\}.
$$
在每个合格深度，给定以前各层，打开开关的增量协方差绝对值至多为两个条件标准差的乘积。开关不改变两侧各自的条件方差。故由两次 Cauchy–Schwarz 和[层上界](3-12-phase-scale.md#scale)，
$$
\langle |C_{B,D}|\rangle_R
\ll \lambda\frac ND\min(1,D^2/T^2).
\tag{3}
$$
对 $N<\sqrt R$ 的块合计 $O(\lambda\sqrt R)$。在 $B>R^{3/4}$，只取 $D\le N/B^{2/3}$，每块用第二项求和至多 $O(\lambda R/B^{2/3})$，沿二进块相加仍为 $O(\lambda\sqrt R)$。

<a id="gain"></a>

## 二　主项是非负的平方和

**第二步，估计历史和速度错位。** 对 $\mathcal J_R$ 中的块，两个入口都远低于窗起点。记
$$
s_D=\min(1,D^2/T^2),\qquad
e_B=\sqrt R/B+B^2/R^{3/2}.
$$
由[向量的连续性](3-12-phase-energy.md#test)、远区速度导数及[两块错位估计](3-12-phase-cross.md#rule)，在整个窗上
$$
\omega_I+\omega'_I\ll s_D,\quad
\|b_I\|\ll s_D,\quad
\|b_I-b'_I\|\ll\min(1,(D/T)e_B).
\tag{4}
$$
把[§12.179 式 (6)](3-12-phase-cross.md#history)的一阶项换成 $-\lambda\sum_I\|b_I\|^2$，每块全部合格层的总误差至多为
$$
\begin{aligned}
& C\sum_D \frac ND\left(\lambda^2 s_D^2+
   \lambda s_D\min(1,(D/T)e_B)\right)\\
&\hspace{15mm}\ll\sqrt R\,(\lambda^2+\lambda\sqrt{e_B}).
\end{aligned}
\tag{5}
$$
这里对第二项用 $\min(1,x)\le\sqrt x$。令 $u=D/T$，剩下的两个二进和分别由 $\sum_u\min(1,u^4)/u$ 和 $\sum_u\min(1,u^2)/\sqrt u$ 控制。又因 $B\gg\sqrt R$ 且 $B\le R^{3/4}$，有
$$
\sum_{B\in\mathcal J_R}\sqrt{e_B}
\le\sum_{B\in\mathcal J_R}\left(R^{1/4}/\sqrt B+B/R^{3/4}\right)\ll1 .
$$

将所有协方差乘二计入方差，得到
$$
\begin{aligned}
V_0-V_\lambda
&=2\lambda Q_R+O_{\alpha,\nu}(\lambda\sqrt R+\lambda^2\sqrt R\log R),\\
Q_R&=\sum_{B\in\mathcal J_R}\ \sum_{D\le N/B^{2/3},\ D=2^d}
 \left\langle\sum_I\|b_I(z)\|^2\right\rangle_R .
\end{aligned}
\tag{6}
$$

**第三步，正项有多大。** 由 (4)，$Q_R\ll\sqrt R\log R$。反向取
$$
C R^{1/(2\eta)}\le B\le R^{3/4},\qquad \eta=1-\alpha .
\tag{7}
$$
左端常数取足够大。由于 $\eta>2/3$，区间中有正比例的 $\log R$ 个二进块。每连续 $k$ 个块中，$\lfloor\alpha m\rfloor$ 恰有 $\alpha k+O(1)$ 次跳跃，所以其中有 $\gg_\alpha\log R$ 个前块。对每个前块，[§12.178 的整段斜边估计](3-12-phase-scale.md#linear)给出 $D\le cT$ 上 $\gg\sqrt R$ 的平均差平方和。取 $c<1$，因 $B\le R^{3/4}$，有 $T\le N/B^{2/3}$，该层合格。故 $Q_R\asymp\sqrt R\log R$。先把 $\lambda_*$ 选小到二阶项可吸收，再令 $R$ 充分大，得到 (1)。

<a id="limit"></a>

## 三　同一规则的下界

**第四步，未配对的块。** 任一对的和方差至多为两块方差之和的两倍，且不同对和单块之间无交叉项，故 (2) 的上界成立。另一方面，在满足[定理 12.427](3-12-phase-scale.md#scale)下界条件的一段连续 $k\asymp_\alpha\log R$ 个块中，有 $(1-2\alpha)k+O(1)$ 个块既没有与前块配对，也没有与后块配对。它们的方差直接相加，给出 (2) 的下界。条件均值只依赖速度，合用[主部偏差估计](3-12-phase-scale.md#linear)即得总误差结论。$\square$

这条下界指出了一个具体限制。相邻倍宽块的共址只覆盖一部分速度块。即使每一对都完全相消，剩下的单块也足以保留对数因子。条件 $\alpha<1/3$ 用在 (7) 的正长度上，端点处本证明不给出 (1)。下一步放弃配对限制，考察所有块都从同一个连续角出发时会怎样。

[§12.179　前缀递推](3-12-phase-cross.md#kernel) · [§12.181　入口频带](3-12-phase-band.md#band) · [§11.35　有限窗的反例](3-11-phase-memory.md#cross)
