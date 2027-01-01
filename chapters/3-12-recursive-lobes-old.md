# 第十二章 §12.435　保留旧中心相位时，大分母端能抵消多少旁瓣

<a id="main"></a>

## 一　让所有可用的列参加接收

[§12.421](3-12-difference-network-floor.md#apply) 允许重做整数端的相位，但要求大分母端的总列质量趋零。这里换一个实验。保留[原整数端](3-12-difference-network-table.md#main)，允许大分母端用满其余的列。一个绕数可能在许多筛层的旁瓣上都有读数。下文估计这些读数与原旁瓣的内积，保留所有可能的跨层负相关。

沿用[§12.414 的日程](3-12-difference-network-schedule.md#main)，取 $0<\alpha<1/3$，
$$
\begin{gathered}
 r=4^\ell,\quad b=\log_2 r,\quad R=5\cdot4^r/(4c),\quad
 I=b^{40},\quad J=b^{42},\quad T=\sum_{i=I}^J\frac1i,\quad \xi=T/b,\\
 G_i=\prod_{v=1}^i p_{r-v+1},\qquad f=2^rG_J,\qquad S=b^{46}.
\end{gathered}
$$
本节的 $S$ 只表示旧表的偏移截止，与前面新表的振幅归一化参数无关。令 $V_*=\mathscr V_R/\sqrt R$，$C_c=\sqrt c\int_1^2\sqrt t\,dt/(2\pi^2)$。下文的分母均指绕数比 $a=f/q=T_q/C_q$ 的既约分母。本节的 $S$ 只表示保留的旁瓣偏移上限，与[§12.425](3-12-recursive-lobes-grid.md#sizes) 的归一化因子分开使用。

**定理 12.714（旧中心旁瓣的首项下界）。** 取[定理 12.693](3-12-difference-network-rule.md#main) 的 $\lambda=1$。保留目标块，在每个原整数端保留绕数 $f/G_i$ 的全部列及其相位，包括非零标签的分配与抽样。其余列可以用绕数一，或任意安排 $C_q>2S$ 的接收绕数与相位。允许在层截断内的其他物理块增加同类接收端。假设改表后仍满足[增长记忆模型](3-12-long-memory-rule.md#model)及[逐块原权重界](3-12-sync-rule.md#model)，则
$$
 \boxed{\displaystyle \liminf_{\ell\to\infty}\xi^2 V_*\ \ge\ C_c .}
\tag{1}
$$
不要求接收端总列质量小，也不要求接收端各块独立。原表达到等号。这里保留所有整数端原有活动列的联合分布，允许新接收端使用同一份随机输入。下文在新、旧两张表上分别估计各块内的**完整绕数类**，不会对任意截取的一部分列假定原权重界。

## 二　只取一批已知的非零频率

**证明。** 在[完整谱范数](3-12-mixed-network-noise.md#main)中选取两侧频率
$$
 y=y_{i,s}=1+s/G_i,\qquad I\le i\le J,\quad 0<|s|\le S,\qquad
 (\delta,\omega)=(y,\varepsilon fy),\quad \varepsilon=\pm1 .
\tag{2}
$$
每个筛孔都大于 $S$，所以 $y_{i,s}$ 的既约分母恰为 $G_i$，各频率互异。记 $\Pi$ 为保留 (2) 的正交投影。令 $K$ 在其余频率为零，在 (2) 上取[整数端标签零的理想读数](3-12-difference-network-coupling.md#main)，恢复余弦因子，
$$
 K_{\delta,\omega}(t)=\tfrac12 t_i D_\varepsilon(y,t)\beta_{F_i}(\varepsilon y),
 \qquad t_i=\frac1{iT},\quad
 F_i=G_{i-1}\left\lfloor\frac{T G_i}{i b^2 G_{i-1}}\right\rfloor .
$$
这里 $\beta_F(y)=F^{-1}\sum_{l=0}^{F-1}e(ly)$。在 $1\le t\le2$ 上，$|D_\varepsilon(y,t)|^2=1+O(S/G_i)$，且 $|K_{\delta,\omega}(t)|\ll 1/(iT)$。较早网格不能命中该点，较晚网格的几何和因 $G_i\mid F_{i'}$（$i'>i$）而为零。

写 $U_i=G_i/F_i=(1+o(1))i b^2/T$，一致有 $U_i\le b^{44}$。由[§12.420 式 (2)](3-12-difference-network-total.md#main)，截到这里的 $S$ 已有
$$
 \sum_{0<|s|\le S}|\beta_{F_i}(s/G_i)|^2
 = U_i-1+O(U_i^2/S)=(1+o(1))U_i .
$$
在完整的 $t\in[1,2]$ 上积分，两侧各付 $1/4$ 的模方因子，得到
$$
 \|K\|_{\rm sp}^2=(1+o(1))C_c\sum_i t_i^2 U_i
 \sim C_c b^2/T^2 .
\tag{3}
$$
去宽度后的原表系数记为 $A^{\rm old}$。原表的非零标签与接收端理想波逐项抵消，目标块只读整数 $y$，绕数一达不到 (2) 中的角频率。由[整窗余项估计](3-12-difference-network-total.md#errors)，
$$
 \Pi A^{\rm old}=K+E,\qquad \|E\|_{\rm sp}=O(1).
\tag{4}
$$
只在 (2) 上估计余项，故缩短 $s$ 的范围不会引入其余理想频率的截尾误差。

<a id="hits"></a>

## 三　同一个接收绕数能命中哪些点

在层距 $h$ 的一个物理块中，记物理周期为 $M$。由[完整展开](3-12-long-memory-rule.md#formula)，绕数 $q$ 要命中 (2)，角阶 $k$ 与空间指标 $l$ 必须满足
$$
 k=ay,\qquad l=M/a,\qquad
 v=\frac{a}{2^h}\sqrt{5ty/4}\in[1,2).
\tag{5}
$$
由于 $l$ 为整数，有 $T_q\mid M$。由 $a=f/q$ 又有 $T_q\mid f$。截断内的 $M$ 为奇数，故 $T_q\mid G_J$。于是 $a\le G_J$。又因 $k\ge1$ 且 $y=1+o(1)$，有 $a\ge1/2$。由地址条件 $a\asymp2^h$，所有可能的层距都在
$$
 -O(1)\le h\le H,\qquad H=\lceil\log_2 G_J\rceil+3\asymp Jb .
\tag{6}
$$
角阶的整数条件与 $(G_i+s,G_i)=1$ 给出
$$
 G_i\mid T_q,\qquad C_q\mid G_i+s.
\tag{7}
$$
第二式还用了 $(T_q,C_q)=1$。因此 $C_q>2S$ 的绕数在每个 $i$ 至多接到一个 $s$。若在 $i<i'$ 处各有一次命中，两次偏差的比满足
$$
 \frac{|k_i-a|}{|k_{i'}-a|}
 =\frac{|s_i|G_{i'}}{|s_{i'}|G_i}
 \ge \frac{p_{r-J+1}}{S}\ge 2^{b/2}.
\tag{8}
$$
同一绕数命中的角阶是互异整数。即使 $a$ 非整数，$|k-a|<1/2$ 也至多出现一次。

## 四　分离的角阶可以共用一份原权重

对一块固定的表，取[双侧系数](3-12-critical-labels.md#notation)
$$
 C_{q,k,l}(v)=\frac1M\sum_{d<M}\mathbf1_{q_d=q}
 e(k\phi_d(v,V)-ld/M).
$$
先固定正负号 $\varepsilon$。在 (2) 上，单个接收绕数的系数除去半格相位和余弦因子后就是 $C_{q,\varepsilon k,l}(v)$。为估计绝对值和，对每个固定的 $q,y$ 在原积分 $1\le t\le2$ 内作 (5) 的换元。此时
$$
 t=\frac{4\cdot 2^{2h}v^2}{5a^2y},\qquad
 y^{-3/2}\sqrt t\,dt\ll dv .
$$
只要有活跃地址，隐常数就是绝对常数。把非负积分扩到 $1\le v<2$ 后，所有命中都能在同一块、同一 $v$ 的相位表上求和。可先保留所有在某个 $t$ 能命中的整数对 $(k,l)$，后面不再按 $t$ 选择。以下 $\langle\cdot\rangle$ 含整块位置、记录与 $V$ 的平均。

设每个候选 $q$ 取至多 $m$ 个命中角阶，集合记为 $\mathcal K_q$。同一集合中两阶相距至少 $2P$，$P\ge2$ 为二次幂，且 $P\le a/4$。若 $\log P\ge m$，则
$$
 \left\langle\sum_q\sum_{k\in\mathcal K_q}
 |C_{q,\varepsilon k,l_q}|\right\rangle
 \ll \left(\frac{m}{\log P}\right)^{2/3},
 \qquad l_q=M/a .
\tag{9}
$$
为证此式，用 $P$ 个相位箱，取[平滑密箱权重](3-12-critical-band.md#split) $W_q$，门槛为 $L\ge1$，记 $d_q=\int W_q$。由[分箱量的跨尺度界](3-12-critical-scale.md#main)，
$$
 \left\langle\sum_q d_q\right\rangle\ll \frac1{\sqrt L\log P},
 \qquad
 \left\langle\sum_q\overline{\mathbf1_{q_d=q}(1-W_q(\phi_d))}\right\rangle
 \ll \frac{\sqrt L}{\log P},
$$
横线表示对列 $d$ 平均。疏箱部分逐项用列质量，故总计 $\ll m\sqrt L/\log P$。密箱部分展开次数小于 $P$ 的 $W_q$，由 Fourier 系数平方和不超过 $d_q$ 得
$$
 |C^{\rm d}_{q,\varepsilon k,l_q}|^2
 \le d_q\sum_{|u-\varepsilon k|<P}|C_{q,u,l_q}|^2 .
$$
在每个 $q$ 内，右边的角阶区间不交。又 $a\ge4P$，$x_{l_q}=\|l_q/M\|=1/a$，所以 $|u|x_{l_q}\asymp1$，没有角阶零。把上式中的内和对 $q,k$ 相加，至多为原能量 $\mathcal E$ 的常数倍。于是密箱绝对值和的平均至多为
$$
 C\left(m\left\langle\sum_q d_q\right\rangle
             \langle\mathcal E\rangle\right)^{1/2}
 \ll \left(\frac{m}{\sqrt L\log P}\right)^{1/2}.
$$
取 $\sqrt L=(\log P/m)^{1/3}$，两项同阶，得到 (9)。这里每个 $C_{q,u,l_q}$ 都按该绕数在原块中的完整列集计算。

<a id="sum"></a>

## 五　沿筛层和物理块分别求和

把 $I\le i\le J$ 分成 $j\le i<2j$ 的段，$j=I,2I,4I,\ldots$，末段截到 $J$。记 $D(h,j)$ 为一块中该段全部接收读数的绝对值和，先逐绕数取绝对值，再按上节换元后的整块平均计算。对两侧分别有
$$
 D(h,j)\ll1,\qquad
 D(h,j)\ll(j/h)^{2/3}\quad(h\ge8jb).
\tag{10}
$$
第一界先处理 $|k-a|<2^b$。由 (8) 和小于 $1/2$ 的例外，每个 $q$ 仅有常数项，按列质量合计为 $O(1)$。其余按
$$
 2^{mb}\le |k-a|<2^{2mb},\qquad m=1,2,4,\ldots
$$
分组。由 (8)，每组每个绕数至多 $2m+1$ 项，彼此相距至少 $2^{mb-1}$。取 $P=2^{\lfloor mb/3\rfloor}$，由 $|k-a|=a|s|/G_i$ 知 $P\le a/4$。在 (9) 中以 $2m+1$ 作项数上界，每组得到 $O(b^{-2/3})$。由 (6) 至多有 $O(\log b)$ 组，故第一界成立。

若 $h\ge8jb$，则 $\log_2G_i\le(2+o(1))jb$，每项均有 $|k-a|\ge a/G_i\ge2^{h/2}$。由 (8) 可直接取 $P=2^{\lfloor h/4\rfloor}$，用整段至多 $j$ 项代入 (9)，得到第二界。

令 $B$ 为一张表中所有 $C_q>2S$ 的接收端在 (2) 的合并系数。每个层距至多两块。由 $|K_{\delta,\omega}|\ll1/(jT)$、全窗换元及 (10)，
$$
\begin{aligned}
 |\langle B,K\rangle_{\rm sp}|
 &\ll \frac1T\sum_j\frac1j
 \left(jb+\sum_{8jb\le h\le H}(j/h)^{2/3}\right)\\
 &\ll \frac{b\log(2J/I)+(H/I)^{1/3}}{T}
 \ll b=o(\|K\|_{\rm sp}^2).
\end{aligned}
\tag{11}
$$
最后用了 $T\sim2\log b$ 及 $H/I\asymp b^3$。这个界已允许每个接收读数都选择对原波最不利的相位。

## 六　回到完整方差

把新旧表放在同一概率空间上，共用保留的整数端与目标块。原大分母均超过 $2S$。在 (2) 上，绕数一始终没有贡献，因为 $\omega=\pm fy$ 的绝对值超过[角阶截断](3-12-long-memory-rule.md#formula)。因此去宽度后的新表系数满足
$$
 \Pi A^{\rm new}=K+E+B^{\rm new}-B^{\rm old}.
$$
对新旧接收端各用一次 (11)，对 (4) 的 $E$ 用 Cauchy 不等式。再由[宽度及截断的全谱估计](3-12-sync-test.md#setup)，
$$
 V_*=\|A^{\rm new}\|_{\rm sp}^2+o(1)
 \ge \frac{|\langle \Pi A^{\rm new},K\rangle_{\rm sp}|^2}{\|K\|_{\rm sp}^2}+o(1)
 \ge (1-o(1))\|K\|_{\rm sp}^2 .
$$
代入 (3) 即得 (1)。[原表的完整方差](3-12-difference-network-total.md#main)给出等号。$\square$

本节固定了产生 $K$ 的整数端角度分布。[§12.426 的递归构造](3-12-recursive-lobes-product.md#main)重新设计了小分母端的中心相位密度，逐层消去的是新密度产生的两支波，因而与 (1) 相容。若允许 $C_q\le2S$ 的新接收端，(7) 也可能在同一层给出一整列等差偏移。这两种改变都超出了 (1) 的假设。

[§12.434　上一节](3-12-recursive-lobes-trade.md#main) · [§12.436　结论与后续](3-12-recursive-lobes-limits.md#main)
