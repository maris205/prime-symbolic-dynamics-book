# 第十二章 §12.67　用无理旋转给单个算子选角

[定理 12.199](3-12-deterministic-wheel.md#count)控制一段组号中落入给定角区间的次数。谱计数还有一层结构，区间端点随组号沿一条已知曲线移动。把曲线和选角规则一起估计，可以在单个确定算子上越过平方根尺度。

固定 $\nu=\sqrt c/\pi>0$，$\kappa=2\pi\sqrt\varepsilon$，$X=T/\kappa$。用 $\|x\|_{\mathbb R/\mathbb Z}$ 表示 $x$ 到最近整数的距离。取
$$
\xi=\frac{\sqrt5-1}{20},\qquad
b_n=n\xi+\gamma_n,\qquad
\beta_n=2\|b_n\|_{\mathbb R/\mathbb Z},\qquad
\theta_n=\pi\beta_n .
\tag{1}
$$
默认 $\gamma_n=0$。也允许 $\gamma_n$ 为任意预先固定的周期有理数列，周期记作 $P_0$。例如，可把有限层的命中余数用中国剩余定理合成一个模 $P_0$ 的位置，按该位置除以 $P_0$ 作平移。每个 $b_n$ 都是无理数，故 $0<\theta_n<\pi$。式 (1) 中没有计数阈值，同一个算子供全部 $X$ 使用。

<a id="smooth"></a>

## 一　一起估计旋转和移动的端点

写 $Y=X/(2\nu)$，定义半窗长
$$
U(t)=\nu\sqrt{\max(Y^2/t^2-1,0)},\qquad
C(u,b)=\lfloor u+b\rfloor+\lfloor u-b\rfloor+1,\qquad u\ge0.
\tag{2}
$$
$C(u,b)$ 恰是 $[-u,u]$ 内形如整数加 $b$ 的点数。它关于 $b$ 周期为一且为偶函数。由[命题 12.198](3-12-deterministic-wheel.md#round)，第 $n$ 组参考计数是 $C(U(m_n/2),b_n)$，其中 $m_n$ 为两支速度的调和平均。对 $b$ 取均匀平均得到 $2u$。本节先控制把 $m_n/2$ 写成 $n$ 加一个周期位移时的取整误差。

**引理 12.200（周期位移下的移动端点）。** 设 $P_0\mid P$，$1\le P\le X^{1/3}$。令 $r_n$ 为周期 $P$ 的实数列。对任意连续组号区间 $I$，只要其中 $n+r_n>0$，就有
$$
\left|\sum_{n\in I}
\big(C(U(n+r_n),b_n)-2U(n+r_n)\big)\right|
\ll_c P^2 X^{1/3}\log(2+X).
\tag{3}
$$
界与 $r_n$ 在周期内怎样变化无关。所有超过截止点的项都恰为零。

**证明第一步，处理取整点。** 置 $\psi(x)=1/2-\{x\}$，$\mathrm e(x)=\exp(2\pi i x)$。取整误差为 $\psi(u+b)+\psi(u-b)$，即使端点恰为整数也成立。对任意实数列 $z_1,\ldots,z_M$ 和正整数 $H$，有
$$
\left|\sum_{j=1}^M\psi(z_j)\right|
\ll \frac MH+\sum_{1\le h\le H}\frac1h
\left|\sum_{j=1}^M \mathrm e(hz_j)\right| .
\tag{4}
$$
给出一个包含跳点的证明。$H<4$ 时直接估计。否则取二的幂 $K\asymp H$ 使 $2K\le H$。写
$$
P_k(x)=\left|k^{-1}\sum_{j=0}^{k-1}\mathrm e(jx)\right|^2,\qquad
J_K=P_K^2/\int_0^1 P_K^2 .
$$
几何和给出 $P_k(x)\ll (1+k\|x\|_{\mathbb R/\mathbb Z})^{-2}$，又在 $\|x\|_{\mathbb R/\mathbb Z}\le1/(2k)$ 时有 $P_k(x)\ge4/\pi^2$。故 $\int P_K^2\asymp1/K$。与偶核 $J_K$ 卷积时，在 $[-1/2,1/2]$ 上不穿过跳点的线性增量由对称性消去，只需计入穿越跳点的尾质量。因此
$$
|\psi(x)-(\psi*J_K)(x)|
\ll (1+K\|x\|_{\mathbb R/\mathbb Z})^{-3}
\ll\sum_{j=0}^{\log_2 K}2^{-3j}P_{K/2^j}(x).
$$
后一个界取使 $\|x\|_{\mathbb R/\mathbb Z}\le 2^j/(2K)$ 的最小 $j$ 即可。右侧三角多项式的每个 Fourier 系数都是 $O(1/K)$，因为 $P_k$ 的系数至多为 $1/k$。而 $\psi*J_K$ 的常数项为零，非零系数为 $O(1/|h|)$，可由 $\psi$ 在 $(0,1)$ 上的积分分部得到。两多项式次数均不超过 $H$，相加即得 (4)。

**第二步，分出接近整数的频率。** $\xi$ 满足 $100\xi^2+10\xi-1=0$，故存在绝对常数 $c_0>0$，对每个整数 $k\ge1$ 都有
$$
\|k\xi\|_{\mathbb R/\mathbb Z}\ge c_0/k .
\tag{5}
$$
事实上，取最近整数 $a$，$100a^2+10ak-k^2$ 为非零整数，在 $a/k$ 和 $\xi$ 之间用中值定理即可。

固定一个模 $P$ 余类，令 $n=n_0+Pj$，则 $t=n+r_n$ 随 $j$ 以步长 $P$ 移动。设当前 $t$ 区间长至多常数倍的 $D$，其中 $D\ge X^{1/3}$，且
$$
|U'(t)|\le A,\qquad |U''(t)|\asymp\lambda>0 .
$$
取 $H=\lfloor D/X^{1/3}\rfloor$。对 (4) 中一块 $L\le h<2L$、$h\le H$ 的频率，相位为 $h(U(t)\pm b_n)$。若 $\|hP\xi\|_{\mathbb R/\mathbb Z}>4LPA$，相位导数与整数的距离至少为 $\|hP\xi\|_{\mathbb R/\mathbb Z}/2$，且单调。由[§12.42 式 (8) 的一阶差分论证](3-12-shared-full.md#survivors)，指数和为 $O(1/\|hP\xi\|_{\mathbb R/\mathbb Z})$。由 (5)，这一频块中的点 $hP\xi\bmod1$ 相互之间以及与零的间距都至少是常数倍的 $1/(PL)$。逐个按离零远近相加，并除以 $h$，得到这部分合计为 $O(P\log(2L))$。

其余频率至多有 $O(\min(L,P^2 L^2 A))$ 个。这里无需另加一，因为若 $4LPA$ 小于离零的最小间距，区间内一个点也没有。相位关于 $j$ 的二阶导数绝对值与 $L P^2\lambda$ 同阶。由[同一处的二阶导数估计](3-12-shared-full.md#survivors)，每个指数和至多为常数倍的
$$
D\sqrt{L\lambda}+\frac1{P\sqrt{L\lambda}} .
$$
其中项数为 $O(D/P)$，若 $LP^2\lambda\ge1$ 就直接计项。除以 $h$ 后，第一项按至多 $L$ 个频率计，第二项按至多常数倍的 $P^2L^2A$ 个频率计。这一块总贡献为
$$
O\!\left(P\log(2L)+D\sqrt{L\lambda}+PA\sqrt{L/\lambda}\right).
\tag{6}
$$

**第三步，拐点与截止点。** 在 $0<t<Y$ 内，
$$
U'(t)=-\frac{\nu Y^2}{t^2\sqrt{Y^2-t^2}},\qquad
U''(t)=\frac{\nu Y^2(2Y^2-3t^2)}{t^3(Y^2-t^2)^{3/2}} .
$$
设 $t_*=\sqrt{2/3}\,Y$。按下表在各段分别将距离 $D$ 作二倍分割。中段再以 $t_*$ 分开。表中 $A$ 可取为所列量的充分大常数倍。

| 范围 | 用于分割的距离 | $A$ 的量级 | $\lambda$ 的量级 |
|---|---|---|---|
| $0<t\le Y/2$ | $t\asymp D$ | $X/D^2$ | $X/D^3$ |
| $Y/2<t\le 9Y/10$ | $\lvert t-t_*\rvert\asymp D$ | $1/X$ | $D/X^3$ |
| $9Y/10<t<Y$ | $Y-t\asymp D$ | $1/\sqrt{XD}$ | $1/(\sqrt X D^{3/2})$ |

各段中距离小于 $X^{1/3}$ 的部分用每项误差至多一。其余各块把 $L\le H\le D/X^{1/3}$ 代入，三行都满足
$$
D\sqrt{H\lambda}+A\sqrt{H/\lambda}\ll_c X^{1/3}.
$$
在 (6) 中按二倍频块相加，含 $\sqrt L$ 的项按几何和计，其余为 $O(P\log^2(2+X))$。再加 (4) 的 $M/H\ll X^{1/3}/P$，每个距离块的总界为 $O_c(PX^{1/3})$。每个余类只用 $O_c(\log(2+X))$ 个距离块，与任意 $I$ 取交集后仍是各块的子区间。对 $P$ 个余类求和即得 (3)。$\square$

<a id="speed"></a>

## 二　把无穷多层速度逼近为周期位移

现在恢复[§12.61 式 (1)](3-12-mixed-signal.md#labels)的奇素数链。每层孔位任意固定，实边权为 $g a_q$，其中 $|g|\le1,\ |a_q|\le q^{-2}$。保留 $q\le Q$ 的有限层，记其周期 $P_Q=\prod_{3\le q\le Q,\ q\ {\rm prime}}q$。以下两种逼近都在速度的本征值层次进行。直接对矩阵取范数会丢失大步长造成的额外衰减。

**引理 12.201（标号误差与大步长尾部）。** 记双边算子 $T=D_0-L$ 的第 $j$ 支本征值为 $j+\delta_j$，保留 $q\le Q$ 后记为 $j+\delta_j^{(Q)}$。正半轴的速度 $s_j$ 和上述位移满足
$$
s_j=j+\delta_j+O(1/j),\qquad
\sup_{j\in\mathbb Z}|\delta_j-\delta_j^{(Q)}|
\ll \frac1{Q^4\log Q}\qquad(Q\ge3).
\tag{7}
$$
因此对某个有界 $P_Q$ 周期列 $r_n^{(Q)}$，
$$
\frac{m_n}{2}=n+r_n^{(Q)}+O\!\left(\frac1n+\frac1{Q^4\log Q}\right),
\qquad
r_n^{(Q)}=-\frac14+\frac{\delta_{2n-1}^{(Q)}+\delta_{2n}^{(Q)}}4 .
\tag{8}
$$

**证明第一步，双边本征向量的远尾。** 由[引理 12.184](3-12-mixed-signal.md#labels)，$\|L\|<0.44$，每个整数 $j$ 的半径 $1/2$ 邻域只有一个简单谱点，且 $|\delta_j|<0.44$。截层时也有同样的界。令 $u$ 为归一化的第 $j$ 支本征向量，$E_R$ 为到 $|i-j|\ge R$ 的坐标投影。由
$$
\|(D_0-j)u\|_2\le|\delta_j|+\|L\|<0.88
$$
得 $\|E_R u\|_2\ll 1/R$。又由 Cauchy–Schwarz 在 $i\ne j$ 处配上 $1/|i-j|$，得 $\|u\|_1\ll1$。

记 $L_{>R}$ 为只取步长 $q>R$ 的部分。一个坐标列在每层至多两项，层与层的支撑不交。因此
$$
\|L_{>R}\|_{\ell^1\to\ell^2}
\le \sup_i\|L_{>R}e_i\|_2
\le\left(2\sum_{q>R} q^{-4}\right)^{1/2}
\ll R^{-3/2}(\log R)^{-1/2}\qquad(R\ge3).
\tag{9}
$$
最后一步的素数估计可直接验证。每个 $k<q\le2k$ 的素数都整除 $\binom{2k}{k}\le4^k$，故该区间至多有 $k\log4/\log k$ 个素数。按二倍区间求和即得 (9)。同一估计也给出 $\log P_Q\ll Q$。

在 $|i-j|\ge R$ 上，步长至多 $R/2$ 的边只能从 $|i-j|\ge R/2$ 的区域进入。用 $(D_0-j-\delta_j)u=Lu$ 和 (9)，
$$
\|E_R u\|_2
\ll R^{-1}\left(\|E_{R/2}u\|_2+R^{-3/2}(\log R)^{-1/2}\right).
$$
先代入 $O(1/R)$ 得 $O(1/R^2)$，再代一次，得到
$$
\|E_R u\|_2\ll R^{-5/2}(\log R)^{-1/2}.
\tag{10}
$$
这一估计对任意截层一致。

**第二步，长边至少有一端在远尾。** 令 $v$ 为截层算子 $T_Q=D_0-L+L_{>Q}$ 的第 $j$ 支归一化本征向量。其余所有本征值与 $j+\delta_j$ 的距离至少为 $1-2\cdot0.44$。由 $(T_Q-j-\delta_j)u=L_{>Q}u$、(9) 及 $\|u\|_1\ll1$，知 $u$ 在 $v$ 的正交补上的投影范数趋零，对 $j$ 一致。因此 $Q$ 充分大时 $|\langle u,v\rangle|\ge1/2$。将两条本征方程相减，得
$$
|\delta_j-\delta_j^{(Q)}|\,|\langle u,v\rangle|
=|\langle L_{>Q}u,v\rangle| .
$$
设 $E=E_{Q/2}$。长边的两端不可能都在 $|i-j|<Q/2$，所以 $(I-E)L_{>Q}(I-E)=0$。由 (9)–(10)，右端至多为
$$
\|Eu\|_2\|L_{>Q}v\|_2+
\|L_{>Q}(I-E)u\|_2\|Ev\|_2
\ll Q^{-4}(\log Q)^{-1}.
$$
小 $Q$ 增大常数即可，得到 (7) 的第二式。

**第三步，回到正半轴。** 设 $j>0$，将 $u$ 压到正半轴，记为 $u_+$。丢弃部分的范数为 $O(1/j)$。对 $D-K$ 使用该向量，在 $j+\delta_j$ 处的残差因而是 $O(1/j)$。要恢复[真正的速度算子](3-12-graph-operator.md#operator)，还要加 $C=K(D+K)^{-1}K$。注意
$$
(D+K)^{-1}=(I+D^{-1}K)^{-1}D^{-1},\qquad
\|D^{-1}K\|<0.44 .
$$
在 $i>j/4$ 上，$D^{-1}$ 的范数至多为 $4/j$。在 $1\le i\le j/4$ 上，$(Ku_+)_i$ 只来自 $i'\le j/2$ 的输入或步长大于 $j/4$ 的边。前者输入范数为 $O(1/j)$，后者的算子范数至多为 $2\sum_{q>j/4}q^{-2}=O(1/j)$。所以 $\|Cu_+\|=O(1/j)$。

由于 $\|u_+\|\to1$，$j+\delta_j$ 到正半轴速度谱的距离至多为 $O(1/j)$。由[引理 12.184 的标号结论](3-12-mixed-signal.md#labels)，$s_i=i+\delta_i+o(1)$，而不同双边标号间隔至少为 $0.12$。故充分大的 $j$ 只能匹配 $s_j$。这证明 (7) 的第一式。最后，相邻两支的调和平均与算术平均相差 $O(1/n)$，有限层位移有周期 $P_Q$，代入即得 (8)。$\square$

<a id="rotation"></a>

## 三　单个算子的计数上界

**定理 12.202（确定性旋转的计数误差）。** 固定 (1) 及上述素数链的全部参数，采用[交换返回](3-12-mixed-boundary.md#pair)，$c,\varepsilon>0$、$B\ge0$。第一阶符号奇分量的实际频率按重数计数，有
$$
\boxed{\quad
N_{\boldsymbol\theta}(\kappa X)
=X\left(\log X+\gamma+\log\frac{2\pi}{\sqrt c}-1\right)
+O\!\left(\frac{\sqrt X}{(\log X)^2\sqrt{\log\log X}}\right).
\quad}
\tag{11}
$$
若从一开始就只接固定有限多层，则误差为 $O(X^{1/3}\log X)$，隐常数可依赖这些层的周期。两个结论均对 $X\to\infty$ 成立。

**证明。** 令 $t_n=m_n/2$。先看参考计数与其角度均值之差
$$
\sum_{n\ge1}\big(C(U(t_n),b_n)-2U(t_n)\big).
$$
由 (2)，每项绝对值至多为一，故先略去 $n<N_0$，成本 $O(N_0)$。以下 $X^{1/3}\le N_0\le\sqrt X$。设 $P=P_0 P_Q\le X^{1/3}$，令
$$
\eta=C_1\left(N_0^{-1}+(Q^4\log Q)^{-1}\right).
$$
由 (8) 取 $C_1$ 足够大，$n\ge N_0$ 时有
$$
t_n^-:=n+r_n^{(Q)}-\eta\le t_n\le n+r_n^{(Q)}+\eta=:t_n^+ .
$$
因 $U$ 单调非增，$C$ 关于第一变量非减，用 $t_n^\pm$ 可夹住原计数。对两列分别应用引理 12.200，余下的均值差由
$$
\sum_{n\ge N_0}\big(U(t_n^-)-U(t_n^+)\big)
\ll_c 1+\eta X/N_0
$$
控制。事实上，离 $Y$ 不超过一个固定常数的有限多项直接计入 $O(1)$，更远的右侧没有贡献。左侧 $n\le Y/2$ 用 $|U'|\ll_c X/n^2$，而 $Y/2<n<Y$ 且离 $Y$ 足够远时用 $|U'|\ll_c 1/\sqrt{X(Y-n)}$，相加即得。

由[定理 12.191 式 (6)–(7)](3-12-mixed-average.md#mean)，参考计数的角度均值与 (11) 主部只差 $O(1)$。因此参考谱余项为
$$
O\!\left(N_0+P^2 X^{1/3}\log(2+X)+
\frac X{N_0}\left(\frac1{N_0}+\frac1{Q^4\log Q}\right)\right).
\tag{12}
$$
取 $Q=\lfloor c_1\log X\rfloor$，因 $\log P_Q\ll Q$，可令固定的 $c_1>0$ 足够小，保证 $P\le X^{1/24}$ 对所有充分大的 $X$ 成立。取 $N_0=\lceil\sqrt X/(Q^2\sqrt{\log Q})\rceil$，则 (12) 中第二项为 $O(X^{5/12}\log X)$，其余项合计为 $O(N_0)$。若只有固定有限多层，(8) 中可直接用其真实周期，$Q$ 尾项为零，此时取 $N_0=\lceil X^{1/3}\rceil$ 即得另一结论。

最后，由[引理 12.194](3-12-mixed-vanishing.md#uniform)，实际谱的计数夹在 $X-C_2$ 和 $X+C_2$ 的参考计数之间，常数与角度列无关。两处主部只相差 $O(\log X)$，所以刚才的上界都适用于实际算子。$\square$

**这里的选择有什么作用？** 在独立均匀选角下，[定理 12.192](3-12-mixed-random.md#variance)给出平方根量级的标准差。式 (11) 对预先指定的一列角度给出严格小于该尺度的渐近上界。取 $\varepsilon=1,\ c=4\pi^2 e^{2\gamma}$ 时仍未达到对数余项。这里的 $Q$ 和 $N_0$ 都只在证明中改变，实际算子始终使用同一列角度和同一张图。固定周期平移的结论也不能直接替换成随筛深无限变化的平移。

[§12.66　整轮与局部偏差](3-12-deterministic-wheel.md#count) · [§12.68　确定性角度的相位检验](3-12-deterministic-phase.md)
