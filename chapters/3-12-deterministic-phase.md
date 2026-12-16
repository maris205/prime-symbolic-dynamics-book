# 第十二章 §12.68　无理旋转把两层交汇的谱信号移到了哪里

均匀分布的角度可能与组号保持精确的相位关系。在[独立选角](3-12-mixed-vanishing.md#vanish)的模型中，每个固定的正平方根相位都测不到信号。这里取[上一节的旋转](3-12-deterministic-rotation.md#rotation)
$$
\xi=\frac{\sqrt5-1}{20},\qquad
\theta_n=2\pi\|n\xi\|_{\mathbb R/\mathbb Z}.
\tag{1}
$$
我们将看到，旧测试 $\alpha=2/\sqrt{15}$ 的极限为零。把 $\alpha^2$ 增加 $2\xi$，只用未标记的谱线，又能读出 $3,5$ 两层的交汇位置。另外还有一个与孔位无关的强共振，它足以排除对数计数余项。

沿用[§12.65 式 (1)–(3)](3-12-mixed-vanishing.md#uniform)，固定 $c,\varepsilon>0$、$B\ge0$，$x_{n,l}=\omega_{n,l}/\kappa$，$\kappa=2\pi\sqrt\varepsilon$。只计第一阶符号奇分量，含重数。设 $w$ 是紧支于 $(0,\infty)$ 内的非负非零光滑函数。写
$$
\begin{gathered}
\mathrm e(u)=\exp(2\pi i u),\quad J=\int_0^\infty \sqrt u\,w(u)\,du,\quad
b_0(\theta)=1,\qquad b_k(\theta)=2\cos(k\theta)\ \ (k\ge1),\\
Z_{k,R}(\alpha)=\sqrt\alpha\,\mathrm e(-1/8)R^{-3/2}
\sum_{n,l} b_k(\theta_n)w(\sqrt{x_{n,l}}/R)\,\mathrm e(-\alpha\sqrt{x_{n,l}}).
\end{gathered}
\tag{2}
$$
$k=0$ 时无需组号。令 $\alpha=2\sqrt t$，下文限定
$$
t>0,\qquad 10\sqrt5\,(2t)\notin\mathbb Z .
\tag{3}
$$
全部正有理 $t$ 均满足此条件。对剔除的离散集合，本节不作结论。

<a id="tail"></a>

## 一　先排除从大组号返回的额外主项

令 $m_n$ 为相邻两支速度的调和平均，$m_n=2n+O(1)$。由[引理 12.194](3-12-mixed-vanishing.md#uniform)，在 (2) 中把实际频率换成参考频率，归一化误差为 $O(R^{-1/2}\log R)$。因 $l$ 遍历 $\mathbb Z$，折回角度后仍可把第 $n$ 组的参考频率列写成
$$
m_n r(l+\xi n),\qquad r(y)=\sqrt{y^2+\nu^2},\quad \nu=\sqrt c/\pi.
$$
写
$$
Q_R(s,u)=\sum_{l\in\mathbb Z} w\!\left(\frac{\sqrt{s r(l+u)}}R\right)
\mathrm e\!\left(-\alpha\sqrt{s r(l+u)}\right).
$$
取光滑非增函数 $\chi$，在 $[0,1]$ 为一、在 $[2,\infty)$ 为零。

**引理 12.203（旋转下的尾部）。** 在 (3) 下，对任意固定整数 $j$ 及充分大的 $A$，
$$
\limsup_{R\to\infty}R^{-3/2}
\left|\sum_{n\ge1}(1-\chi(n/(AR)))\,\mathrm e(j\xi n)Q_R(m_n,\xi n)\right|
\ll A^{-1/2}.
\tag{4}
$$
常数可依赖 $j,t,w,c$ 和速度列，与 $A$ 无关。这一步只用 $m_n=2n+O(1)$。

**证明第一步，沿旋转抽样。** 记 $\xi'=(-\sqrt5-1)/20$。由 $100\xi^2+10\xi-1=0$，对整数 $q\ne0,p$ 有
$$
100(q\xi-p)(q\xi'-p)=100p^2+10pq-q^2\in\mathbb Z\setminus\{0\}.
\tag{5}
$$
取 $p$ 为最近整数可得 $\|q\xi\|_{\mathbb R/\mathbb Z}\gg1/|q|$。

设 $\psi(u)=\chi(u/2)-\chi(u)$。把 (4) 的权分成 $\psi(n/(RH))$，其中 $H=A,2A,4A,\ldots$。每带有 $RH\le n\le4RH$，记 $K=R/H$。有贡献时 $K\gg1$，因为 $r\ge\nu>0$。对 $s\asymp RH$，有下列关于 $u\bmod1$ 的均方界，
$$
\|\partial_s^a\partial_u^b Q_R(s,\cdot)\|_2
\ll\sqrt K\,H^{b-a},\qquad 0\le a\le2,\quad 0\le b\le1 .
\tag{6}
$$

证明 (6)。在 $y=Kv$ 的坐标下写 $r_K(v)=\sqrt{v^2+\nu^2/K^2}$。单项相位为 $R\phi(v)$，$\phi(v)=-\alpha\sqrt{(s/(RH))r_K(v)}$。在权的支撑上 $r_K(v)\asymp1$。取出 $H^{b-a}$ 后，单项的上述导数仍为光滑振幅乘 $\mathrm e(R\phi(v))$，振幅关于 $v$ 的各阶导数一致有界。因为对 $s,y$ 求导分别带来至多 $R/(RH)$、$R/K$ 的因子。若 $K$ 有界，直接计项即可。

若 $K$ 充分大，将 $y$ 正负两支分开。每支有 $|v|\asymp1$，在包含该支支撑的同号区间上，$|\phi''(v)|\asymp1$ 且符号不变。这由 $(v^2+\nu^2/K^2)^{1/4}$ 的二阶导数直接得到。令 $F(y)$ 为其中一支取出 $H^{b-a}$ 后的单项。展开周期和的均方，
$$
\int_0^1\left|\sum_l F(l+u)\right|^2du
=\sum_{d\in\mathbb Z}\int_\mathbb R F(y+d)\overline{F(y)}\,dy .
$$
$d=0$ 给出 $O(K)$。其余项在重叠支撑上，差相位 $R(\phi(v+d/K)-\phi(v))$ 的一阶导数模与 $H|d|$ 同阶，更高阶导数为 $O(H|d|)$。在 $v$ 上分部积分两次得 $O(K(H|d|)^{-2})$。求和，再用两支的三角不等式得 (6)。

现在将该带按每块 $\lfloor H\rfloor$ 个连续组号分块，末块可较短。由 (5)，在同一块 $I$ 中，各 $\xi n\bmod1$ 的间距至少为 $c_1/H$。于是对圆上的光滑函数 $G$，
$$
\sum_{n\in I}|G(\xi n)|^2\ll H\|G\|_2^2+H^{-1}\|G'\|_2^2 .
\tag{7}
$$
只需在各点周围取长 $c_1/(2H)$ 的不交区间，将点值与区间内任一点的值用导数积分比较，平方后取平均。对 $G=\partial_s^a Q_R$ 用 (6)、(7)，得抽样向量的 $\ell^2$ 范数为 $O(\sqrt{HK}\,H^{-a})$。

同块内所有 $m_n$ 和 $2n$ 都在一个长 $O(H)$ 的区间内。先在该区间左端对 $a=1$ 用上述界，再积分 $a=2$ 的界，得到
$$
\left(\sum_{n\in I}\sup_{s\ \text{在该区间}}
|\partial_s Q_R(s,\xi n)|^2\right)^{1/2}\ll \sqrt{HK}/H .
$$
由 $|m_n-2n|\ll1$ 和 Cauchy–Schwarz，每块换成 $2n$ 的绝对误差和为 $O(\sqrt K)$。一带有 $O(R)$ 块，归一化后代价为 $O(H^{-1/2})$。对所有带求和即为 (4) 的右端。

**第二步，把组号与谐波同时求和。** 换成 $2n$ 后，沿 $l$ 和 $n$ 依次对光滑紧支撑函数使用 [Poisson 求和公式](3-12-origin-resonance.md#stationary)。把正组号上的光滑截断延伸为负半轴上的零函数。令 $x=RH u,\ y=K v$，Jacobian 为 $R^2$。每带在归一化前成为
$$
R^2\sum_{h,p\in\mathbb Z}\iint
\psi(u)w\big(\sqrt{2u r_K(v)}\big)\,
\mathrm e\big(R\Phi(u,v)\big)\,du\,dv ,
\quad
\Phi=-\alpha\sqrt{2u r_K(v)}+H d u-\frac hH v,\quad
d=(h+j)\xi-p .
\tag{8}
$$
这里 $h$ 来自 $y=l+\xi n$ 的移位求和，$p$ 来自 $n$ 的求和。所需积分都在固定有界区域内，且在振幅的支撑上 $u,r_K(v)\asymp1$。

取适当的常数 $0<c_2<C_2$，只有
$$
c_2\le H d\le C_2,\qquad |h|\le C_2 H
\tag{9}
$$
需要保留。其余项有 $|\nabla\Phi|\gg 1+H|d|+|h|/H$，因为第一项的 $u$ 导数为负、模与一同阶，而 $v$ 导数有界。二阶及以上导数也一致有界。沿 $\nabla\Phi/|\nabla\Phi|^2$ 分部积分四次，每个积分为 $O(R^{-4}(1+H|d|+|h|/H)^{-4})$。括号的负四次幂先对 $p$ 再对 $h$ 求和为 $O(H)$。因 $H\ll R$，这些项合计在归一化后为 $O(R^{-5/2})$。由 (5)，在 (9) 中不同 $h$ 对应的 $d$ 间距至少为常数倍的 $1/H$，同一 $h$ 至多有一个 $p$，故只余 $O(1)$ 项。

置 $\lambda=H d$，换元 $z=\sqrt{2u r_K(v)}$，有
$$
\Phi=\frac{\lambda}{2r_K(v)}
\left(z-\frac{\alpha r_K(v)}{\lambda}\right)^2+\Psi(v),\qquad
\Psi(v)=-\frac{2t}{\lambda}r_K(v)-\frac hH v .
\tag{10}
$$
用[引理 12.152 的二次相位公式](3-12-origin-resonance.md#stationary)对 $z$ 积分，计入 $R^2$ 与 $R^{-3/2}$ 后，每项为
$$
\int a(v)\,\mathrm e(R\Psi(v))\,dv+O(R^{-1}).
$$
振幅 $a$ 是换元后的振幅在驻点的值乘 $\mathrm e(1/8)\sqrt{r_K(v)/\lambda}$。支撑与一阶导数一致有界，因为 $\lambda,r_K(v)\asymp1$，换元 Jacobian 为 $z/r_K(v)$。二次相位余项的一致性也由同一支撑上的高阶导数界得到。

**第三步，分离可能的远端共振。** 若 $K$ 在固定上下界内，$|\Psi''(v)|=(2t/\lambda)(\nu^2/K^2)r_K(v)^{-3}\gg1$，所以积分为 $O(R^{-1/2})$。事实上 $|\Psi'|\le R^{-1/2}$ 的区间长 $O(R^{-1/2})$，其余部分用一阶导数的单调性分部积分一次即可。

若 $K$ 足够大，支撑上 $|v|/r_K(v)=1+O(K^{-2})$。由 (5) 在 $q=h+j$ 处的恒等式，
$$
100d^2-10\sqrt5\,(h+j)d\in\mathbb Z .
$$
结合 (9)，$10\sqrt5\,h d$ 离某个整数至多为 $O_j(1/H)$。由 (3)，当 $H$ 充分大时，$|h d|$ 与 $2t$ 分离。于是 $|\lambda\Psi'(v)|=|2t v/r_K(v)+h d|$ 有正下界。再分部积分一次得到 $O(R^{-1})$。各带归一化后至多为 $O(R^{-1/2})$，只有 $O(\log R)$ 带。连同第一步即得 (4)。$\square$

<a id="resonance"></a>

## 二　哪些频率能够留下

从这里起用[§12.61 式 (1)](3-12-mixed-signal.md#labels)的逐层常权模型。$D_n=(\delta_{2n-1}+\delta_{2n})/2$ 是[双边位移](3-12-mixed-signal.md#labels)的相邻平均。由引理 12.184，
$$
m_n=2n-\tfrac12+D_n+o(1),\qquad
D_n\text{ 是奇周期列的一致极限}.
$$
记 $\mathbb M_n$ 为沿正整数取自然平均。定义
$$
\mathcal B(f,u)=\mathbb M_n\mathrm e(-f m_n+u n),\qquad
J_0=\{0\},\quad J_k=\{-k,k\}\ \ (k\ge1).
$$
这个平均对每个实数 $f,u$ 都存在。将 $D_n$ 换为周期近似后按余类求几何和，再取一致极限即可。特别地，若 $2f-u$ 不能写成分母为奇数的有理数，则 $\mathcal B(f,u)=0$。沿用[定理 12.182](3-12-mixed-trace.md#test)的记号，有 $\mathcal B(f,0)=B_m(f)$。

**定理 12.204（旋转下的共振条件）。** 在 (3) 下，(2) 对每个固定的非负整数 $k$ 满足
$$
\boxed{\qquad
\lim_{R\to\infty} Z_{k,R}(2\sqrt t)
=J\sum_{h\ge1}\ \sum_{j\in J_k}\ \sum_{\sigma=\pm1}
\mathcal B\big(t/h,(j+\sigma h)\xi\big).
\qquad}
\tag{11}
$$
右侧只有有限项可能非零。若 $t$ 为正有理数，未标记的极限为零，而 $k\ge1$ 时极限为 $2J B_m(t/k)$。

**证明。** 由 $b_k(\theta_n)=\sum_{j\in J_k}\mathrm e(j\xi n)$，引理 12.203 允许先算 $\chi(n/(AR))$ 所选的部分，再令 $A\to\infty$。记 $q(u)=\sqrt u\,w(u)$，$Y=2R/\alpha$。对 $n\le 2AR$，在 $Q_R(m_n,\xi n)$ 中先以 $|l+\xi n|$ 代替 $r(l+\xi n)$。有效的 $|l+\xi n|\asymp R^2/m_n$，故总误差为 $O(m_n/R)=O_A(1)$，对每组的移位一致。

对两条半轴作移位 Poisson 求和。把 $s=m_n$ 暂作参数，换元 $z=\sqrt{s|y|}/R$。两侧相因子相加为 $2\cos(h\theta_n)$，得到
$$
\frac{4R^2}{s}\sum_{h\in\mathbb Z}\cos(h\theta_n)
\int_0^\infty z w(z)\,
\mathrm e\!\left(\frac{hR^2}{s}z^2-\alpha Rz\right)\,dz .
$$
按[§12.60 式 (11)](3-12-mixed-trace.md#test)的驻相计算，只有 $h>0$ 的驻点可能落入支撑。驻点为 $s/(hY)$，相位为 $-ts/h$。$h=0$ 时分部积分三次，其余项的二次驻相余项合计为 $O(\sqrt s/R)$，故连同换元前的替换误差，求和归一化后误差为 $o_A(1)$。低段主项为
$$
4\sum_{h\ge1}\frac1{hY}\sum_n
\chi(n/(AR)) q\!\left(\frac{m_n}{hY}\right)
b_k(\theta_n)\cos(h\theta_n)\,\mathrm e(-t m_n/h).
\tag{12}
$$
固定 $A$ 时，$h$ 只有有界多个取值。将权中的 $m_n$ 换成 $2n$ 的误差趋零。展开返回角的两个因子，按普通平均分部求和，(12) 的极限为 (11) 的和式，其中每个 $h$ 前的 $J$ 暂换成 $\int q(u)\chi(hu/(A\alpha))\,du$。这里 $4$ 先乘余弦展开的 $1/2$，再乘 $2n/(hY)$ 的格点密度因子 $1/2$。

若某项非零，必须有
$$
2t-h(j+\sigma h)\xi\in\mathbb Q.
\tag{13}
$$
由于 $\xi$ 无理，对于同一个 $t$，整数 $h(j+\sigma h)$ 只能取一个值。每个 $j,\sigma$ 至多给出两个正整数根。因此可以在有限个可能贡献的项上令 $A\to\infty$，由 (4) 得 (11)。若 $t$ 为有理数，(13) 要求 $j+\sigma h=0$。当 $k=0$ 时无解，当 $k\ge1$ 时恰有 $h=k$ 及两个相反的符号选择。$\square$

<a id="decode"></a>

## 三　用未标记的谱恢复交汇余类

记 $f_0=1/15$，并选两个正数
$$
t_*=\xi/2,\qquad t_+=f_0+\xi/2 .
$$
两者都满足 (3)。事实上 $10\sqrt5\,(2t_*)=(5-\sqrt5)/2$，加上 $20\sqrt5/15$ 也不是整数。对这两个 $t$，未标记的条件 (13) 要求 $\sigma h^2=1$，故只剩 $h=1,\sigma=1$。

**定理 12.205（新相位的强共振和孔位读数）。** 取 (1) 的角度，沿用定理 12.204 的假设。则
$$
\left|\lim_{R\to\infty} Z_{0,R}(2\sqrt{t_*})\right|>0.99J .
\tag{14}
$$
设 $a_3=1/9,\ a_5=1/25$，$l_0\bmod15$ 是这两层的交汇位置，$0<|g|\le1$ 为[总耦合强度](3-12-mixed-signal.md#labels)。即使其余层全部加入，仍有
$$
\boxed{\quad
z_+=\frac{\mathrm e(-\xi/4)}J\lim_{R\to\infty} Z_{0,R}(2\sqrt{t_+})
=r_+\,\mathrm e(-l_0/15),\qquad r_+>9\cdot10^{-9}|g|^4 .
\quad}
\tag{15}
$$
若改取 $a_3=0$ 或 $a_5=0$，则 $z_+=0$。两种情形只使用按重数计的谱线和已知旋转参数。

**证明。** 由 (11)，(14) 中的极限为 $J\mathrm e(t_*/2)\mathbb M_n\mathrm e(-t_*D_n)$。因 $|D_n|\le0.44$、$t_*<0.031$，去掉前面的相因子后，实部至少为 $J\cos(2\pi\cdot0.031\cdot0.44)>0.99J$。

对第二个相位，定义
$$
F(u)=\mathrm e(f_0/2)\mathbb M_n
\left[\mathrm e(-2f_0n)\mathrm e(-uD_n)\right].
\tag{16}
$$
由 (11) 得 $z_+=F(t_+)$。留意这里的旋转补偿，$\mathrm e(-\xi/4)\mathrm e(t_+/2)=\mathrm e(f_0/2)$。显然 $F(0)=0$、$F(f_0)=B_m(f_0)$。若缺失一个指定层，有限层近似中 $D_n$ 的周期不含 $15$ 的全部因子，故按整轮求和时 $F(u)$ 恒为零。取一致极限即得缺层结论。

若两层都在，$\mathrm e(l_0/15)F(u)$ 对每个实数 $u$ 都是实数。为看清这一点，在有限层中记 $l=2n-1$，将 (16) 写成对
$$
\mathrm e\!\left(-f_0(l+1/2)-u(\delta_l+\delta_{l+1})/2\right)
$$
的奇数平均。由于周期为奇数，可换成全周期平均。取所有孔位的公共交汇点 $L_*$。按[定理 12.187 式 (4)](3-12-mixed-decode.md#decode)，将 $l$ 换为 $2L_*-l-1$，位移之和变号。乘上 $\mathrm e(l_0/15)$ 后，求和各项与其共轭一一配对。取极限即得断言。

最后证明轴上的符号。对固定 $D$，将 $(\mathrm e(-uD)-1)/u$ 写成 $\int_0^1(-2\pi i D)\mathrm e(-v uD)\,dv$，故其在 $u$ 与 $f_0$ 两点的差的模至多为 $2\pi^2 D^2|u-f_0|$。由 $F(0)=0$ 和[引理 12.185](3-12-mixed-signal.md#shift)，
$$
\left|F(t_+)-\frac{t_+}{f_0} B_m(f_0)\right|
\le 2\pi^2 t_+|t_+-f_0|\,\mathbb M_n D_n^2
<2.2\cdot10^{-9}|g|^8 .
\tag{17}
$$
这里 $\mathbb M_n D_n^2\le\mathbb M_l\delta_l^2<3.5\cdot10^{-8}|g|^8$，且 $t_+<0.098$、$|t_+-f_0|<0.031$。又 $t_+/f_0>1.45$，[§12.61 式 (10)](3-12-mixed-signal.md#signal)给出 $\mathrm e(l_0/15)B_m(f_0)>8\cdot10^{-9}|g|^4$。由 $1.45\cdot8-2.2>9$ 得 (15)。$\square$

<a id="omega"></a>

## 四　为什么正负两种计数偏差都存在

先令 $M(X)=X(\log X+C)$，其中 $C$ 为任意固定实数。对任意 $\lambda>1$，取上述 $w$ 支撑在 $(1,\sqrt\lambda)$ 中，令 $R=\sqrt X$。由 (14) 有
$$
\frac1X\int_X^{\lambda X}|N(\kappa x)-M(x)|\,dx\gg X^{1/4}.
\tag{18}
$$
事实上将未归一化测试写成关于 $N(\kappa x)$ 的 Stieltjes 积分。主部在 $y=\sqrt x$ 坐标下反复分部积分，贡献为 $o(1)$。对差只分部积分一次，权 $w(\sqrt x/R)\mathrm e(-2\sqrt{t_*}\sqrt x)$ 关于 $x$ 的导数模为 $O(1/R)$，而测试至少为常数倍的 $R^{3/2}$，即得 (18)。这已足以排除单个旋转算子的对数计数余项。

若取[角度平均的主部](3-12-mixed-average.md#mean)，即 $C=\gamma+\log(2\pi/\sqrt c)-1$，则还可以把符号分开。记 $E(x)=N(\kappa x)-M(x)$，有
$$
\boxed{\qquad
\frac1X\int_X^{\lambda X}(E(x))_\pm\,dx\gg X^{1/4},
\qquad (u)_\pm=\max(\pm u,0).
\qquad}
\tag{19}
$$

为证明它，先去掉振荡因子。令 $G(v)=\int_{\sqrt v}^\infty w(z)\,dz$。把 $\int w(y/R)N(\kappa y^2)\,dy$ 除以 $R$，得到各条频率的 $G(x_{n,l}/R^2)$ 之和。由[引理 12.194](3-12-mixed-vanishing.md#uniform)，对任意返回角列，用参考谱代替实际谱使这个和至多改变 $O(\log R)$，因为可能有变化的编号只有 $O(R^2\log R)$ 个。

在参考谱上，考察 $u\mapsto\sum_l G(s r(l+u)/R^2)$ 的 Fourier 系数
$$
g_h(s)=\int_\mathbb R G(s r(y)/R^2)\,\mathrm e(-hy)\,dy,\qquad h\in\mathbb Z.
$$
其中 $g_0(m_n)$ 正是第 $n$ 组均匀抽角的期望，因为均匀的 $u\bmod1$ 折回后给出均匀的 $\theta$。对 $h\ne0$ 有
$$
\int_{m_1}^\infty |g_h'(s)|\,ds\ll |h|^{-3}.
\tag{20}
$$
确实，令 $L=R^2/s$，求导后的振幅为 $s^{-1}(r(y)/L)G'(r(y)/L)$，仅在 $r(y)\asymp L$ 上非零。这里 $L$ 有固定正下界。改用 $y/L$ 作变量，除去因子 $s^{-1}$ 后，振幅有一致紧支撑和一致有界的前三阶导数。在这个变量上分部积分三次，得 $|g_h'(s)|\ll |h|^{-3}s^{-1}L^{-2}$。积分只需到 $s\ll R^2$，即得 (20)。

由 (5)，$\big|\sum_{n\le N}\mathrm e(h\xi n)\big|\ll |h|$。由于 $m_n$ 非降而 $g_h$ 在大 $s$ 处消失，分部求和与 (20) 给出 $\big|\sum_n g_h(m_n)\mathrm e(h\xi n)\big|\ll |h|^{-2}$。对非零 $h$ 求和可知，参考谱的旋转和与均角和相差 $O(1)$。换回实际谱并应用[定理 12.191](3-12-mixed-average.md#mean)，得到
$$
\int w(y/R)E(y^2)\,dy=O(R\log R).
\tag{21}
$$
取非负光滑函数 $w_1$，紧支于 $(1,\sqrt\lambda)$，在 $w$ 的支撑上大于 $|w|+|w'|$。这样，(18) 的分部积分中，权 $w(y/R)\mathrm e(-2\sqrt{t_*}y)$ 关于 $y$ 的导数模至多为常数倍的 $w_1(y/R)$。由 (14) 和同一分部积分直接得到
$$
\int w_1(y/R)|E(y^2)|\,dy\gg R^{3/2}.
$$
而 (21) 也适用于 $w_1$，所以正负部分各有此下界。换元 $x=y^2$ 便得 (19)。

由此得到三个可以区分的结果。正有理 $t$ 处的未标记测试极限全部为零。知道组号时，余弦加权仍能取出原来的谐波。仅有谱线时，利用已知的无理旋转频率平移检测相位，也能恢复 $3,5$ 的共同孔位。该结论利用了角度与组号的精确线性关系，一般低偏差估计本身没有给出这条关系。

[§11.19　共振系数复算](3-11-deterministic.md#rotation) · [§12.62　固定角度下的反演](3-12-mixed-decode.md#decode) · [§12.65　独立角度下的标记测试](3-12-mixed-vanishing.md#mark) · [§12.67　确定性旋转](3-12-deterministic-rotation.md#rotation) · [§12.69　按筛轮分层选角](3-12-deterministic-balance.md#split)
