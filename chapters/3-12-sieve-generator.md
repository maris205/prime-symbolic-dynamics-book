# 第十二章 §12.29　删除过程的自伴生成元与观测的谱测度

[§12.28](3-12-sieve-process.md#limit) 把窗口中每次删除变成一次后缀翻号。于是原先按素数逐步变化的系统，在对数筛层时间上给出了一个可以直接求谱的算子。本节分别计算算子的全谱、扩张差看见的谱，以及扩张差平方看见的谱。

<a id="operator"></a>

## 一　状态空间、定义域与半群

取 $\tau>0$，仍记 $a_0=2e^{-\gamma}$、$b=2/a_0=e^\gamma$。状态 $\omega$ 包含所有距离 $d\ge1$ 的点对位置与符号。每个距离内以位置排序，用 $(d,k)$ 标记第 $k$ 条边。无符号构型记为 $\mathcal C$，其分布由各距离独立、强度 $\sigma(d)\,dx$ 的 Poisson 过程给出，$0\le x<\tau$。给定 $\mathcal C$ 后，各标记 $s_i$ 独立公平。记总分布为 $\mathbb P$，取复 Hilbert 空间
$$
\mathscr H=L^2(\mathbb P),\qquad
\mathscr H_0=L^2(\mathcal C),\qquad
\mathscr H_1=\{F:\mathbb E(F\mid\mathcal C)=0\}.
$$
这里 $\mathscr H=\mathscr H_0\oplus\mathscr H_1$。全部距离合起来有无穷多个点，在任何固定非空开区间内几乎处处也有无穷多个点。只在各距离内部编号。

对 $r\in[0,\tau]$，令 $\Theta_r$ 保持 $\mathcal C$，将所有 $x_i>r$ 的符号反转。写 $U_r F=F\circ\Theta_r$。各 $U_r$ 是可交换的保测对合，因而是自伴酉算子。令
$$
\boxed{\quad
\mathcal A F=\frac1{a_0}\int_0^\tau (F-U_rF)\,dr,
\qquad \mathcal D(\mathcal A)=\mathscr H .
\quad}
\tag{1}
$$

**定理 12.90（连续时间半群）。** $\mathcal A$ 非负、有界且自伴，$\|\mathcal A\|\le b\tau$。锚定的带符号构型过程是平稳可逆 Markov 过程，条件期望半群为
$$
P_t=e^{-t\mathcal A},\qquad
\langle F,\mathcal A F\rangle
=\frac1{2a_0}\int_0^\tau\|F-U_rF\|_2^2\,dr.
\tag{2}
$$
按 Markov 半群的惯例，生成元是 $-\mathcal A$。本章用 $\mathcal A$ 表示其非负相反数。

**证明。** 若 $F$ 是仅观察前 $D$ 种距离的有界函数，只有当两个切点之间存在这些距离的边时，$U_rF$ 才可能随切点移动而改变。此事件的概率至多为 $|r-r'|\sum_{d\le D}\sigma(d)$。这样的函数稠密，各 $U_r$ 又等距，故对每个 $F\in\mathscr H$，$r\mapsto U_rF$ 在二范数下连续，(1) 的向量积分存在。自伴性、范数界及二次型公式随即成立。

由[删除点过程](3-12-sieve-process.md#deletions)，长度 $t$ 内有均值 $\tau t/a_0$ 的 Poisson 次更新。给定次数，各切点独立均匀，单次平均算子为 $K=\tau^{-1}\int_0^\tau U_r\,dr$。故
$$
P_t=e^{-\tau t/a_0}\sum_{n\ge0}\frac{(\tau t/a_0)^n}{n!}K^n
=\exp\!\left(-\frac{\tau t}{a_0}(I-K)\right).
$$
独立时间增量给出 Markov 性。保测与自伴性分别给出平稳性与可逆性。$\square$

这里的状态是全部点对构型。仅观察一个实数 $Z(t)$ 会丢失每个位置的单独贡献，以上证明没有要求这个实数过程自身具有 Markov 性。

<a id="spectrum"></a>

## 二　奇数方向也有有限的衰减率

给定 $\mathcal C$，对任一有限标签集 $J$ 写
$$
\chi_J=\prod_{i\in J}s_i,\qquad
l_J=\int_0^\tau
\mathbf1_{\#\{i\in J:x_i>r\}\ {\rm odd}}\,dr .
\tag{3}
$$
把所选位置排为 $x_1<\cdots<x_n$。$n$ 偶数时，$l_J$ 为 $(x_2-x_1)+(x_4-x_3)+\cdots$。$n$ 奇数时，$l_J=x_1+(x_3-x_2)+\cdots$。特别地 $l_{\{i\}}=x_i$，$l_{\{i,j\}}=|x_i-x_j|$。

**定理 12.91（全谱与谱型）。** 条件 Walsh 展开下，$\mathcal A$ 作用于第 $J$ 个系数的方式为乘以 $b l_J$。因此
$$
\ker\mathcal A=\mathscr H_0,\qquad
\sigma(\mathcal A)=[0,b\tau],\qquad
\sigma(P_t)=[e^{-b\tau t},1]\quad(t>0).
\tag{4}
$$
在 $\mathscr H_1$ 上，$\mathcal A$ 的谱仍为 $[0,b\tau]$，是纯绝对连续谱，重数几乎处处为可数无穷。零在这个子空间上是连续谱端点。

**证明。** 给定无符号构型，有限符号乘积组成正交归一基，因为有限坐标函数稠密。可用全体 $(d,k)$ 的有限子集枚举这些方向，标签不存在时对应系数取零。于是每个 $F$ 都可在二次均值下写成
$$
F=\sum_J f_J(\mathcal C)\chi_J,\qquad
\|F\|_2^2=\mathbb E\sum_J |f_J(\mathcal C)|^2 .
$$
由 (1) 和 (3)，每个分量的倍率恰为 $b l_J$。空集倍率为零。对非空 $J$，给定相关距离的点数，所选位置有联合密度。将位置按次序分区后，$l_J$ 是系数为正负一的非恒定线性函数，几乎处处严格为正。任意一维 Lebesgue 零测集的原像均为零概率事件。故在所有非空方向上，任意向量的谱测度都绝对连续。由可数求和得对 $\mathscr H_1$ 的结论。

反过来，固定任一 $d$，仅在该距离恰有一条边时取函数 $f(x_{d,1})s_{d,1}$，其余情况置零。给定这一事件，唯一位置在全窗均匀。此闭子空间上的 $\mathcal A$ 等价于 $L^2[0,\tau]$ 上乘以 $bx$，范数中的常数可吸收入等距映射。不同 $d$ 给出相互正交的约化子空间。故全区间都属于谱，每个这样的副本在全区间都有绝对连续谱。空间可分，重数至多可数。区间外用逐系数的有界逆即可。对指数半群使用同一对角表达，得 (4)。$\square$

[§12.23 的相对入口算子](3-12-mark-spectrum.md#walsh)在每个正时间还要独立翻一次全局符号。若 $J_0$ 表示全部符号同时反转的算子，令 $P_{\rm even}=(I+J_0)/2$，则该未对齐入口的更新为 $P_{\rm even} e^{-t\mathcal A}$。它在奇数方向从任意正时间起都为零。锚定以后，对应的方向连续衰减，单点位置 $x$ 的倍率恰为 $\exp(-bxt)$。两种更新在偶函数上完全一致。

<a id="measures"></a>

## 三　两个可以直接算出的谱测度

令 $F(\omega)=\sum_i K_{d_i}s_i$，沿构型轨道读出 $Z(t)$。令 $G=F^2-\tau V$，记 $\mu_F,\mu_G$ 为相对于非负算子 $\mathcal A$ 的谱测度，不除以总质量。即
$\langle F,P_t F\rangle=\int e^{-t\lambda}\,d\mu_F(\lambda)$，$G$ 同理。

**定理 12.92（平坦密度、三角密度与零点质量）。** 在 [§12.19](3-12-pair-limit.md#law) 与 [§12.20](3-12-fluctuation-spectrum.md#gaussian) 的记号下，
$$
\begin{aligned}
d\mu_F(\lambda)&=\frac{V}{b}\,\mathbf1_{[0,b\tau]}(\lambda)\,d\lambda,\\
d\mu_G(\lambda)&=\tau c_4\,\delta_0(d\lambda)
+\frac{4V^2}{b}\left(\tau-\frac{\lambda}{b}\right)
\mathbf1_{[0,b\tau]}(\lambda)\,d\lambda .
\end{aligned}
\tag{5}
$$

**证明。** $F$ 只有单点方向。对任意有界连续函数 $\phi$，其谱积分为
$$
\mathbb E\sum_i K_{d_i}^2\phi(bx_i)
=V\int_0^\tau\phi(bx)\,dx .
$$
对于平方，任选与位置无关的标签全序来列举无序对，得到
$$
G=\underbrace{\sum_i K_{d_i}^2-\tau V}_{\mathcal C\ {\rm 可测}}
+2\sum_{i<j} K_{d_i}K_{d_j}s_i s_j .
\tag{6}
$$
第一项的方差由各距离 Poisson 计数独立性给出，恰为 $\tau c_4$，全部在零特征空间。第二项各分量相互正交，谱参数为 $b|x_i-x_j|$。对不同距离用计数独立性，对同距不同点用 $\mathbb E[N_d(N_d-1)]=(\tau\sigma(d))^2$。于是第二项的谱积分为
$$
2V^2\int_0^\tau\int_0^\tau\phi(b|x-y|)\,dx\,dy
=4V^2\int_0^\tau(\tau-x)\phi(bx)\,dx .
$$
先在有限距离上展开即可，尾项由二次和四次累积量的收敛去掉。$\square$

由第一行直接得到
$$
\mathbb E[Z(0)Z(t)]=\frac Vb\,\frac{1-e^{-b\tau t}}t \qquad(t>0).
\tag{7}
$$
第二行恢复了 [§12.23 式 (6)](3-12-mark-spectrum.md#squares) 的平方协方差。令 $t\to\infty$，两种相关系数分别趋于零和 $c_4/(c_4+2\tau V^2)$。在 $\tau=u=1$ 的邻对日程中，后一个值约为 $0.40254$。

<a id="invariant"></a>

## 四　平方读数中实际守恒的部分

**推论 12.93（从一条时间路径恢复无符号能量）。** 令
$J(\mathcal C)=\sum_i K_{d_i}^2$。在极限过程中，
$$
\frac1R\int_0^R Z(t)^2\,dt\longrightarrow J(\mathcal C)
\quad\text{在二次均值下},\qquad
\operatorname{Var} J=\tau c_4>0.
\tag{8}
$$
均方误差在 $R\to\infty$ 时为
$$
\frac{8\tau V^2}{b}\frac{\log R}{R}+O(1/R).
\tag{9}
$$

**证明。** 由 (6)，减去 $J$ 后只剩三角密度。其 Laplace 变换在 $t\ge1$ 时为 $4\tau V^2/(bt)+O(t^{-2})$，在 $[0,1]$ 有界。平稳性给出均方误差等于这个变换乘 $2(R-t)/R^2$ 后在 $[0,R]$ 的积分。直接积分得 (9) 和 (8)。$\square$

给定无符号构型，每次更新只改变各边的符号。$J$ 因而逐次严格守恒，$Z(t)^2$ 在不同边的符号乘积改变时仍会跳动。这里的守恒属于先取临界窗极限得到的过程。有限筛深继续增大，原来的一条边迟早也可能丢失端点。

**与希尔伯特–波利亚问题的边界。** (1) 给出了从递增筛构造自伴算子的一条完整途径，定义域、谱型和两个可测量的谱权重都能写出。这个算子有界，去掉守恒部分以后只有绝对连续谱。在任何非零闭约化子空间上直接限制它，非零谱都不会变成一列离散特征值。因此这一步不能给出所需的零点谱。还要区分 (5) 的筛层时间谱与[§12.21 的位置频谱](3-12-low-frequency.md#low)，前者的变量是衰减率，后者的变量是整数移位的 Fourier 频率。

[§12.30　长时累积的两种方差尺度](3-12-sieve-long-time.md) · [§11.12　符号翻转与自相关图](3-11-phase-joint.md#figure)
