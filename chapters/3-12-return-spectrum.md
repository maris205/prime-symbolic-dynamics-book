# 第十二章 §12.33　离散谱的连续极限与乘子差能看见的谱点

[上一节](3-12-return-form.md#fock) 在原来的 $L^2(\mathbb P)$ 上得到一族具有紧预解式的算子。还有两个问题。加了微分项以后，热半群能否继续解释为可逆的概率演化？当新增的能量逐渐撤去时，一列离散谱怎样恢复原来的平坦密度？

<a id="markov"></a>

## 一　可逆性仍然成立

**定理 12.106（保常数的正半群）。** 对[式 (5)](3-12-return-form.md#boundary) 的交换返回，$e^{-tH_\varepsilon}$ 是 $\mathbb P$ 上的可逆 Markov 半群。若满足定理 12.104 的紧性条件，则对每个均值为零的 $G$，
$$
\|e^{-tH_\varepsilon}G\|_2
\le e^{-t\varepsilon(1-\sqrt p)\inf_d w_d}\|G\|_2 .
\tag{1}
$$

**证明。** 先在单点空间上考察 $T_t=e^{-tL}$。实函数截短到 $[0,1]$，导数能量不增，交换端值仍满足返回条件。令 $M=(C_p+C_p^*)/2$。由[式 (2)](3-12-return-form.md#increment)，$M$ 有非负核 $M(z,dz')$，行和至多为一，$\nu(dz)M(z,dz')$ 对称。于是
$$
\langle f,(I-M)f\rangle
=\tfrac12\iint |f(z)-f(z')|^2\nu(dz)M(z,dz')
+\int (1-M1)|f|^2\,d\nu .
$$
这里 $M1$ 直接读核的总质量。两项在截短后都不增，每个 $d$ 的系数 $w_d$ 也不影响这一点。给定 $0\le g\le1$、$g\in h$，最小化 $\|f-g\|^2+s q(f)$ 可知 $(I+sL)^{-1}g$ 在 $[0,1]$ 内。由谱定理取 $(I+tL/n)^{-n}$ 的强极限，得到 $T_t$ 同样保持这个区间。

接着解释为何单点上的质量损失与全空间上的保常数相容。在 $\nu$ 有限的递增区域上取越来越细的有限分割，区域外取零，令 $Q_n$ 为相应胞元平均。例如可取前 $n$ 种距离、两种标记与 $2^n$ 等分位置。则 $Q_n\to I$ 强收敛，$T^{(n)}=Q_nT_tQ_n$ 是对称次概率核。由强度
$$
\nu(dz)T^{(n)}(z,dz')
$$
的 Poisson 过程得到一对构型，分别只读每个点的第一和第二坐标。再给两边各补独立的 Poisson 过程，强度均为 $(1-T^{(n)}1)\nu$，两边便都具有原分布。对[指数向量](3-12-return-form.md#fock)计算混合矩，独立补点抵消一次项，得到
$$
\mathbb E\,\overline{\mathcal E_{\rm left}(f)}
            \mathcal E_{\rm right}(g)=\exp\langle f,T^{(n)}g\rangle .
$$
因此 $\bigoplus_{m\ge0}(T^{(n)})^{\otimes m}$ 在对称张量空间上正对应从右窗到左窗的条件期望，保持非负性和常数。各阶上先在单张量上取极限，再用缩并性得到全空间强极限 $\bigoplus_m T_t^{\otimes m}=e^{-t d\Gamma(L)}$，同样保持非负性和常数。

最后写 $\mathcal A=\lambda(I-K)$，其中 $\lambda=\tau/a_0$、$K=\tau^{-1}\int_0^\tau U_r\,dr$，见[定理 12.90](3-12-sieve-generator.md#operator)。以速率 $\lambda$ 的 Poisson 时刻交替运行 $e^{-s\varepsilon d\Gamma(L)}$ 和更新 $K$。条件于跳数与有序时刻，每个乘积保正且保常数。对跳数求和正是有界扰动 $\lambda K$ 的 Duhamel 展开，第 $n$ 项算子范数至多为 $e^{-\lambda t}(\lambda t)^n/n!$，求和得到 $e^{-tH_\varepsilon}$。自伴性给可逆性，(1) 来自谱隙。$\square$

这里构造的是符合上述二次型的概率演化。加入位置运动及独立补点以后，不能再把它逐步认作原整数筛的确定性更新。

<a id="limit"></a>

## 二　耦合趋零时的极限

**定理 12.107（离散原子回到连续密度）。** 设 $L$ 满足[定理 12.104](3-12-return-form.md#fock)。当 $\varepsilon\downarrow0$ 时，
$$
(H_\varepsilon+I)^{-1}\ \longrightarrow\ (\mathcal A+I)^{-1}
\quad\text{强收敛，且不按算子范数收敛。}
\tag{2}
$$
对每个固定 $G\in\mathscr H$，相应谱测度弱收敛。特别是对 $F=I_1(sK_d)$，
$$
\mu_{\varepsilon,F}\ \Longrightarrow\
\frac Vb\,\mathbf1_{[0,B]}(E)\,dE,\qquad
B=b\tau,\quad V=\sum_d\sigma(d)K_d^2 .
\tag{3}
$$
这里横坐标是 $H_\varepsilon$ 的能量 $E$。任取 $[0,B]$ 内的非空开区间，区间内 $F$ 所见不同原子的个数趋于无穷。

**证明。** 写 $D=d\Gamma(L)$。对 $v\in\mathcal D(D)$ 有
$$
\|(H_\varepsilon+I)^{-1}(\mathcal A+I)v-v\|
\le\varepsilon\|Dv\| .
$$
$\mathcal A+I$ 有有界逆，所以上式的输入构成稠密集。预解式范数一致不超过一，得强收敛。若按范数收敛，极限也是紧算子，它却在无穷维 $\ker\mathcal A$ 上为恒等。

对连续且在无穷远为零的测试函数，可用 $(1+E)^{-1}$ 的多项式一致逼近。因而先得到这种测试下的收敛。总质量始终为 $\|G\|^2$，极限测度也有此质量，故无质量逃逸，得到弱收敛。代入[定理 12.92](3-12-sieve-generator.md#measures) 得 (3)。将给定开区间分成任意多个不交的开子区间，每段极限质量都严格为正，而 $\varepsilon>0$ 时全部质量由离散原子给出。$\square$

这里在每个 $\varepsilon>0$ 上的算子均无界。单在原有界算子上换一组基，或限制到某个无穷维约化子空间，都不能达到 (2) 的效果。

<a id="odd"></a>

## 三　每个距离的本征函数都能被读出

以下用[式 (11)](3-12-return-form.md#choice)，$c>0$。把第一阶符号奇分量写成 $s\,g_d(y)$，并按 $\sqrt{\tau\sigma(d)}$ 把每块归一到 $L^2(0,1)$。由 $D_p=I$ 在奇分量上成立，且单点后缀衰减率为 $By$，第 $d$ 块恰为
$$
\begin{aligned}
H_{\varepsilon,d}&=4\varepsilon d^2(-\partial_y^2+c)+By,\\
\mathcal D(H_{\varepsilon,d})&=
\{\psi\in H^2(0,1):\psi(1)=-\psi(0),\
                         \psi'(1)=-\psi'(0)\}.
\end{aligned}
\tag{4}
$$
$F$ 在此块对应 $\sqrt{\tau\sigma(d)}K_d$ 倍的常数函数。该函数在 $L^2$ 内，但非零时不满足反周期端值条件，连型域都不属于。可以对它取谱测度，不能直接把微分算子作用在它上面。

**定理 12.108（严格单调势下的可见性）。** 设 $a>0$，$U$ 为实 $C^1[0,1]$ 函数，$U'$ 处处严格为正或处处严格为负。对算子 $-a\partial_y^2+U(y)$，取任意相位返回
$$
\psi(1)=e^{i\varphi}\psi(0),\qquad
\psi'(1)=e^{i\varphi}\psi'(0).
$$
每个本征值都单重，每个非零本征函数都满足
$$
\int_0^1\psi(y)\,dy\ne0 .
\tag{5}
$$
于是常数函数是循环向量，即其全部谱投影所生成的闭线性空间就是整个距离块。

**证明。** 反设积分为零。取 $u(y)=\int_0^y\psi(v)\,dv$，则 $u(0)=u(1)=0$。用 $\overline u$ 乘本征方程并积分，取实部，得到
$$
\begin{aligned}
0&=\operatorname{Re}\int_0^1(-a\psi''+(U-E)\psi)\overline u\,dy\\
&=\tfrac a2\big(|\psi(1)|^2-|\psi(0)|^2\big)
-\tfrac12\int_0^1 U'(y)|u(y)|^2\,dy .
\end{aligned}
$$
相位返回使第一项为零。第二项迫使 $u=0$，矛盾。因而积分泛函在每个本征空间上单射，维数至多为一。按相位 Fourier 基和有界势扰动，算子有紧预解式，所以这些一维投影张成整个空间。$\square$

对 (4) 还可用 $\overline{\psi'}$ 测试本征方程。取实部后导数的边界项相消，得到 $B|\psi(0)|^2=B\|\psi\|^2$。归一化本征函数在两个端点的模都恰为一。若去掉 $By$，自由反周期谱有二重性，常数观测就无法在每个二维空间中生成两个独立方向。

<a id="cyclic"></a>

## 四　不同距离会不会读到同一个数

把 (4) 的归一化本征函数和能量记作 $\psi_{dj}$ 与 $E_{dj}$。由前节结论和正交直和，
$$
\mu_{\varepsilon,F}
=\tau\sum_{d\ge1}\sigma(d)K_d^2
 \sum_{j\ge1}\left|\int_0^1\psi_{dj}(y)\,dy\right|^2\delta_{E_{dj}} .
\tag{6}
$$
不同距离若发生重合，质量相加。记 $\mathscr K$ 为所有 $K_d\ne0$ 的第一阶奇块的直和。由[定理 12.82](3-12-kernel-tail.md#ratio)，至多有限个距离会被略去。

**命题 12.109（跨距离重合）。** 固定 $\varepsilon,B>0$。除一个可数稠密的 $c>0$ 集合外，$F$ 在 $\mathscr K$ 中循环。对例外集合的每个 $c$，至少有两个保留距离共用一个能量，$F$ 仍看得见这个能量，但不能用谱投影分开它的全部方向。

**证明。** 每个距离的能量满足
$$
E_{dj}(c)=E_{dj}(0)+4\varepsilon d^2 c .
$$
这里只在单块内使用 $c=0$。不同距离的两条直线至多相交一次，故例外集可数。没有重合时用 (5) 逐点投影即可。重合时一个向量在这个本征空间中的投影至多生成一条直线。

为证稠密性，在距离 $d$ 取由自由反周期频率 $3\pi$ 的两条能级中按序较小的一条，在距离 $e>d$ 取频率 $\pi$ 对应的较小一条。由极小极大原理，$c=0$ 时各自与 $4\varepsilon d^2 9\pi^2$、$4\varepsilon e^2\pi^2$ 相差不超过 $B$。令 $d\to\infty$ 且 $e/d\to r\in(1,3)$，两条直线的交点趋于
$$
\pi^2\frac{9-r^2}{r^2-1}.
$$
这些极限遍历整个正半轴，所用距离充分大时均被保留。$\square$

下一节的局部聚集定理对每个 $c>0$ 成立，无需排除这些例外。

[§12.34　频率计数与局部聚集](3-12-return-counting.md#count) · [§12.35　相关缺口](3-12-return-heat.md#heat) · [§11.13　离散测度的复算](3-11-return-spectrum.md#heat)
