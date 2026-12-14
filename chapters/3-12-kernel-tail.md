# 第十二章 §12.26　间距系数的尾比与临界分布的连续性

[定理 12.52](3-12-pair-limit.md#law) 的跳跃分布 $Y_\tau$ 是无穷多个离散随机量的和。[引理 12.45](3-12-natural-henon-gaps.md#signed) 保证各跳幅 $K_d$ 指数衰减，但单靠上界，还允许从某个距离起全部为零。若要用多层读数的均方根作归一化，尤其需要知道 $\Pr(Y_\tau=0)$ 是否为零。

本节从全负背景的扩张乘子 $\lambda$ 求出精确尾比。每增加一个奇数格，远处的跳幅渐近乘 $\lambda^{-2}$。由此可证每个 $\tau>0$ 的极限都没有原子。最常用的 $\tau=1$ 还给出一个支撑为整条实线的奇异连续分布。

<a id="profile"></a>

## 一　单个正号在两侧留下的响应

取 $\sqrt{60/61}\le u\le1$。当两幸存点的格距 $d\ge2$，常数与邻对日程在这两个孤立点上都用 $c_j=6$。在[缩放坐标](3-10-henon-splitting.md#scaled)中，以 $-a$ 表示全负背景的 $y$ 坐标，记
$$
a=\frac{u+\sqrt{u^2+6}}6,\qquad
\beta=\frac6u,\qquad \Lambda=2\beta a,\qquad
\lambda+\lambda^{-1}=\Lambda,\quad \lambda>1,\quad r=\lambda^{-1}.
\tag{1}
$$
由 $\Lambda=2+2\sqrt{1+6/u^2}$ 得 $7+1/7<\Lambda<8+1/8$，故 $7<\lambda<8$。依 [§12.16 式 (2)](3-12-primorial-multipliers.md#rates)，$\lambda=\exp\chi_\emptyset$。

以下 $j$ 按原步计数。在全负背景中把原步零改为正，得到单点轨道。另把零与 $L$ 都改为正，得到双点轨道，取整数 $L\ge3$。两种符号序列均无相隔两步的正号，故盒界和收缩构造可用。上标 $P$ 表示双点。令
$$
\xi_j=y_j+a,\qquad m_j=g_j/u,\qquad \delta_j=\lambda-m_j .
$$
$m_j$ 保留第一坐标倍率的符号。由[扩张方向的斜率递推](3-12-henon-local.md#slope)，斜率为 $1/m_{j-1}$，从而
$$
\begin{aligned}
\Lambda\xi_j-\xi_{j-1}-\xi_{j+1}&=\beta\xi_j^2,\\
m_j&=\Lambda-2\beta\xi_j-1/m_{j-1},\qquad |m_j|\ge44/15,\\
\delta_j&=2\beta\xi_j+\psi(\delta_{j-1}),\qquad
\psi(t)=\frac{t}{\lambda(\lambda-t)} .
\end{aligned}
\tag{2}
$$
第一式由 $6y_j^2=1-u(y_{j-1}+y_{j+1})$ 减去背景方程得到。双点轨道也满足 (2)。

**引理 12.80（单点的两侧尾项）。** 单点轨道在 $j\to\pm\infty$ 时满足
$$
\begin{aligned}
\xi_j&=A_\pm r^{|j|}+O(r^{2|j|}),\\
\delta_j&=B_\pm r^{|j|}+O\big((1+|j|)r^{2|j|}\big),\\
A_\pm&=\frac{\beta}{\lambda-r}\sum_{k\in\mathbb Z}r^{\mp k}\xi_k^2>0,\qquad
B_+=\frac{2\beta A_+}{1-r},\qquad B_-=\frac{2\beta A_-}{1-r^3}.
\end{aligned}
\tag{3}
$$
双点轨道的 $\|\xi^P\|_1+\|\delta^P\|_1$ 对 $L$ 一致有界。

**证明。** 对任一轨道，若 $b=\sup_j|y_j|$，则 $6b^2\le1+2ub$，即 $b\le a$，所以 $\xi_j\ge0$。在负号位置，
$$
(\Lambda-\beta\xi_j)\xi_j=\xi_{j-1}+\xi_{j+1},\qquad
\Lambda-\beta\xi_j=\beta(a-y_j)>5
$$
因为 $a>1/2$，$y_j\le-1/3$。设正号位置集为 $E$，用 $D\sum_{k\in E}4^{-|j-k|}$ 作上界。常数 $D$ 取到足以盖住正号位置。在其余位置，该函数两邻点之和为自身的 $4+1/4$ 倍。若真实值减此上界的上确界为正，由上述方程它至多是自身的 $2/5$ 倍，矛盾。由此先得一致的 $\ell^1$ 界。

对单点的第一式作反演，
$$
\xi_j=\frac{\beta}{\lambda-r}\sum_k r^{|j-k|}\xi_k^2 .
\tag{4}
$$
直接代入可核对核函数在零点的单位源，齐次方程由于 $\Lambda>2$ 没有非零有界解。初步上界和 $\lambda<8$ 保证 (3) 的 $A_\pm$ 收敛，$\xi_0>0$ 保证正性。用 $r^{|j-k|}\le r^{|j|}\lambda^{|k|}$ 先得 $\xi_j=O(r^{|j|})$。对 $j\ge0$，式 (4) 与 $A_+r^j$ 仅在 $k>j$ 有差，代入刚得的上界，差的绝对值至多为常数乘 $\sum_{k>j} r^{j-k}r^{2k}=O(r^{2j})$。负半轴同理。单点坐标方程关于原点反射不变，盒内解唯一，故 $A_+=A_-$。倍率还要读前一步的斜率，所以 $B_+,B_-$ 一般不同。

再由 $|\psi(\delta_j)|\le (15r/44)|\delta_j|$，从负无穷迭代得两种轨道的 $\ell^1$ 界。单点还满足 $\delta_j=O(r^{|j|})$，因为 $15r/44<r$。在两侧代入 $\psi(t)=r^2t+O(t^2)$，正半轴的首项方程是 $B_+=2\beta A_++rB_+$，负半轴是 $B_-=2\beta A_-+r^3B_-$。正半轴的误差从有限位置向前迭代，每一步的 $O(r^{2j})$ 误差经传播后在第 $j$ 步合计为 $O((1+j)r^{2j})$。负半轴从负无穷向前迭代，误差为 $O(r^{2|j|})$。$\square$

<a id="interaction"></a>

## 二　两个远离的正号如何改变对数扩张

定义相对于全负背景的总响应
$$
\Phi_*=\sum_j\log\frac{|m_j|}{\lambda},\qquad
\Phi_L=\sum_j\log\frac{|m_j^P|}{\lambda}.
$$
由 (2) 的倍率下界和引理 12.80，两个级数都绝对收敛。以下无下标范围的和均遍历 $\mathbb Z$。

**引理 12.81（双点相互作用）。** 当 $L\to\infty$ 时，
$$
\begin{aligned}
\Phi_L-2\Phi_*&=-C Lr^L+O(r^L),\\
C&=\frac{4\beta^2 r A_+A_-}{(\Lambda-2)(1-r^2)}
+\left(r^2+\frac{2r^4}{1-r^2}\right)B_+B_->0 .
\end{aligned}
\tag{5}
$$

**证明。** 先处理坐标。写 $x_j=\xi_j$，$w_j=\xi_{j-L}$，$\eta_j=\xi_j^P-x_j-w_j$。由 (2)，
$$
[\Lambda-\beta(\xi_j^P+x_j+w_j)]\eta_j-\eta_{j-1}-\eta_{j+1}
=2\beta x_jw_j .
\tag{6}
$$
当 $|j|\le|j-L|$，方括号等于 $-\beta(y_j^P+y_j+w_j)$。此时双点轨道与零处单点轨道在第 $j$ 步同号，均有模至少 $1/3$，且 $w_j=O(r^{L/2})$。当 $|j|>|j-L|$，改用 $-\beta(y_j^P+y_{j-L}+x_j)$，此时双点轨道与移到 $L$ 处的单点轨道同号。故对充分大的 $L$，所有方括号的模至少为三。由于 $|x_jw_j|\ll r^L$，取 (6) 的上确界估计得 $\|\eta\|_\infty\ll r^L$。再对 (6) 求和，以引理 12.80 的 $\ell^1$ 界处理可变系数，得到
$$
(\Lambda-2)\sum_j\eta_j=2\beta\sum_j x_jw_j+O(r^L).
\tag{7}
$$

接着处理倍率。写 $t_j=\delta_j$，$v_j=\delta_{j-L}$，$S_j=t_j+v_j$，$\Delta_j=\delta_j^P-S_j$。与前面相同，$t_j,v_j$ 中距离较远的一项是 $O(r^{L/2})$，故 $|\lambda-S_j|\ge2$ 对充分大的 $L$ 一致成立。以下右侧省去 $j$ 下标。通过先加后减 $\psi(S)$，(2) 给出
$$
\Delta_{j+1}
=2\beta\eta_{j+1}
+\frac{\Delta}{(\lambda-\delta^P)(\lambda-S)}
+\frac{tv(2\lambda-S)}{\lambda(\lambda-S)(\lambda-t)(\lambda-v)} .
\tag{8}
$$
第二项中 $\Delta$ 的系数模至多为 $15/88$。末项为 $O(r^L)$，因 $|t_jv_j|\ll r^L$，所有分母均远离零。因此 $\|\Delta\|_\infty\ll r^L$。两个分式中 $\Delta$ 与 $tv$ 的系数分别与 $r^2$ 和 $2r^3$ 相差至多 $O(|\delta^P|+|t|+|v|)$。这个界可直接通分得到，适用于倍率为负的原步。由一致的 $\ell^1$ 界，求和后有
$$
(1-r^2)\sum_j\Delta_j=2\beta\sum_j\eta_j+2r^3\sum_j t_jv_j+O(r^L).
\tag{9}
$$

最后逐项取三个倍率之比。即使单个倍率带负号，比值仍可在一附近展开，
$$
\begin{aligned}
\Phi_L-2\Phi_*
&=\sum_j\log\left|1-\frac{\lambda\Delta_j+t_jv_j}
{(\lambda-t_j)(\lambda-v_j)}\right|\\
&=-r\sum_j\Delta_j-r^2\sum_j t_jv_j+O(r^L).
\end{aligned}
\tag{10}
$$
确实，分式的上确界为 $O(r^L)$，一范数为 $O(1)$，故平方误差之和为 $O(r^L)$。将两个系数换成背景值的总代价如 (9) 所示也是 $O(r^L)$。

由 (3) 得
$$
\sum_j x_jw_j=A_+A_- Lr^L+O(r^L),\qquad
\sum_j t_jv_j=B_+B_- Lr^L+O(r^L).
\tag{11}
$$
在 $0\le j\le L$ 上，两侧首项的乘积与 $j$ 无关。除以 $r^L$ 后，误差至多是常数乘 $(1+j)r^j+(1+L-j)r^{L-j}$，其和有界。区间外用两侧几何衰减，合计为 $O(r^L)$。这也说明式 (5) 中的因子 $L$ 来自两个正号之间的整段。将 (7)、(9)、(11) 代入 (10) 即得 (5)。$\square$

<a id="ratio"></a>

## 三　从原步距离回到奇数格距离

**定理 12.82（间距系数的尾比）。** 两种日程对任意 $d\ge2$ 给出相同的 $K_d$，并且
$$
\begin{aligned}
2K_d &=\Phi_{2d+1}-\Phi_{2d-1},\\
K_d&=C(1-r^2)d\,r^{2d-1}\big(1+O(1/d)\big),\\
\lim_{d\to\infty}\frac{K_{d+1}}{K_d}
&=r^2=\exp(-2\chi_\emptyset).
\end{aligned}
\tag{12}
$$
特别地，充分远的所有跳幅都严格为正。

**证明。** 两处幸存分别位于第零组和第 $d$ 组。正入口依次读 $A=(+,-)$、$B=(-,+)$，原步的正号位于 $0,2d+1$。负入口依次读 $B,A$，正号位于 $1,2d$。因为 $d\ge2$，两个构型处处使用 $c_j=6$，故总对数响应之差为 $\Phi_{2d+1}-\Phi_{2d-1}$。当 $d=1$ 时邻对日程会更改一步参数，本节的等式不用于这个距离。

为核实它与[引理 12.45](3-12-natural-henon-gaps.md#signed)的局部定义一致，先在全轴作偶数深度 $n$ 的同步迭代。对每个中心组，记双点词的两相位对数差为 $D_{0,d}$，单点分别在零、$d$ 处时的差为 $D_0,D_d$。三种词均在最左幸存点之前指定同一对入口。考察
$$
D_{0,d}-D_0+D_d .
$$
若长 $n+2$ 的依赖块没有右端点，第一项与第二项相消，第三项为零。若只含右端点，左端点已在块前翻号，第一项为 $-D_d$。若两个端点都在块中，恰得到 §12.17 式 (3) 的一个括号，按中心组移动遍历每一种放置。故全轴求和为 $2K_d[n]$。

每个单点的两相位只把正号平移一个原步，深度 $n$ 的背景差只有有限支撑，因此两个单点差各自的全轴和都是零。剩余项正是两个双点构型在深度 $n$ 的总响应之差。对每一构型，距任一正号不超过 $n$ 的位置共 $O(n+1)$ 个，依[引理 12.32](3-12-henon-local.md#slope)，此处相对背景的总近似误差为 $O((n+1)(30/59)^n)$。其余位置的有限深度响应为零，真值的尾由绝对收敛趋于零。固定 $d$ 令 $n\to\infty$ 得第一式。用 (5) 分别代入两个原步距离，公共的 $2\Phi_*$ 消去，便得到 (12) 其余结论。$\square$

当 $u=1$ 时，$\lambda\approx7.151675$，故尾比约为 $0.01955$。用相邻的有限距离系数直接估计这个比值，还要考虑式 (12) 中随 $d$ 增长的线性因子。见[数值对照](3-11-phase-joint.md#ratio)。

<a id="atom"></a>

## 四　跳幅离散，极限分布为什么仍能连续

记 $\mu_\tau$ 为 $Y_\tau$ 的分布。用 $\dim_H\mu_\tau$ 表示所有满 $\mu_\tau$ 测度的 Borel 集的 Hausdorff 维数下确界。

**推论 12.83（无原子与奇异连续性）。** 对每个 $\tau>0$，$\mu_\tau$ 没有原子，拓扑支撑为 $\mathbb R$，并有
$$
\dim_H\mu_\tau\le
\min\left\{1,\ \inf_{0<t<1}
\frac{\log((1+t)/(1-t))-\tau\log t}{2\log\lambda}\right\}.
\tag{13}
$$
特别在 $\tau=1$，取 $t=\sqrt2-1$ 得 $\dim_H\mu_1\le\log(1+\sqrt2)/\log\lambda<1$。因此 $\mu_1$ 是奇异连续分布。

**证明无原子。** 按[定理 12.52](3-12-pair-limit.md#law)，先对每个距离独立抽取 $N_d\sim\operatorname{Poisson}(\tau\sigma(d))$，再给各次跳跃独立赋公平符号。符号和记作 $Z_d$，则 $Y_\tau=\sum_d K_d Z_d$。因 $\sigma(d)\ge C_2>0$，独立性保证几乎处处有无穷多个 $N_d>0$。取 $r^2<b<1/2$，由 (12)，从某一项起 $K_d>0$ 且 $K_{d+1}/K_d<b$。故
$$
K_d>\sum_{\ell>d}|K_\ell|
$$
对充分大的 $d$ 成立。给定全部跳数，在每个充分大且非空的距离只留下第一枚符号不揭示，其余符号全部固定。两种不同的剩余符号序列在首个相异处形成的差，超过其后各项可能抵消的总量。因此任何指定实数至多由一条剩余符号序列给出，条件概率为零。

**证明支撑。** 给定 $x\in\mathbb R$ 和 $\epsilon>0$，取充分大的 $d$，使 $0<K_d<\epsilon$ 且 $\sum_{\ell>d}\mathbb E|K_\ell Z_\ell|<\epsilon/4$。前 $d-1$ 项全零且 $Z_d$ 取离 $x/K_d$ 最近的整数，这个联合事件的概率严格为正。独立尾和有正概率落在 $(-\epsilon/2,\epsilon/2)$，故 $x$ 的每个邻域都有正质量。

**证明维数上界。** 先计算固定距离算术权重的平均。记 $\mathcal S$ 为奇平方自由正整数集，对 $m\in\mathcal S$ 置 $a(m)=\prod_{p\mid m}(p-2)^{-1}$，其中 $a(1)=1$。展开 $\sigma(d)$ 中的素因子乘积后有
$$
\frac1n\sum_{d\le n}\sigma(d)
=C_2\sum_{m\in\mathcal S}a(m)\frac{\lfloor n/m\rfloor}{n}
\longrightarrow C_2\prod_{p>2}\left(1+\frac1{p(p-2)}\right)=1 .
\tag{14}
$$
乘积只取素数。通项由 $a(m)/m$ 控制，其和由右侧收敛的 Euler 乘积给出。最后一步用每个因子与 $C_2$ 的对应因子互逆。

令 $Q_n=\sum_{d\le n}N_d$。这是均值 $\tau n+o(n)$ 的 Poisson 变量，方差等于均值。沿 $n=k^2$ 用切比雪夫不等式，任何固定相对误差的概率之和有限。再用单调性夹在相邻平方数之间，得到 $Q_n/n\to\tau$ 几乎处处。于是给定 $\epsilon>0$，几乎处处从某个 $n$ 起，
$$
\sum_{d\le n}|Z_d|\le(\tau+\epsilon)n,\qquad
\left|\sum_{d>n} K_dZ_d\right|\le C_\epsilon n^2 r^{2n}.
\tag{15}
$$
第二式用了 $|Z_d|\le Q_d\le(\tau+\epsilon)d$ 和 (12)。

对任意 $0<t<1$，满足 (15) 第一式的整数向量数至多为
$$
t^{-(\tau+\epsilon)n}\left(\sum_{j\in\mathbb Z}t^{|j|}\right)^n
=t^{-(\tau+\epsilon)n}\left(\frac{1+t}{1-t}\right)^n .
$$
以相应的有限和为中心、$C_\epsilon n^2r^{2n}$ 为半径作区间。对每个固定的起始阈值 $n_0$，将 $n\ge n_0$ 的这些区间并集逐层取交。若 $s$ 大于 (13) 中固定 $t$ 且 $\tau$ 换成 $\tau+\epsilon$ 的商，则第 $n$ 层区间直径的 $s$ 次方之和趋于零，故该交集的 $s$ 维 Hausdorff 测度为零。再对 $n_0$ 取可数并，由 (15) 得到一个满概率 Borel 集。令 $\epsilon\downarrow0$，对 $t$ 取下确界即得 (13)。$\square$

这样，全质量可以集中在 Lebesgue 零测集上，同时每个开区间仍有正概率。式 (13) 是上界，未确定精确维数，也未判定右侧为一时是否存在密度。对下一节的均方根归一化，所需的只是对每个 $\tau>0$ 都有 $\Pr(Y_\tau=0)=0$。

[§12.25　多层入口相位](3-12-joint-entrances.md) · [§12.27　沿筛层的累积读数](3-12-sieve-walk.md) · [§12.19　临界分布](3-12-pair-limit.md#law)
