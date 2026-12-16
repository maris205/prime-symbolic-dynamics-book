# 第十二章 §12.76　直接读筛孔会留下一个四次根信号

[上一节](3-12-anticorrelation-limit.md)的概率结论适用于几乎每组孔位，原点是否满足它还需另证。这里固定原点，换用[§12.66 式 (1)](3-12-deterministic-wheel.md#digits)的规则，直接按素数层的顺序读取组号的余类。即使每一轮都均匀覆盖全部角格，能否把误差压到四次根以下？

<a id="result"></a>

## 一　原点的直接余类编码

令 $q_1=3,q_2=5,\ldots$ 为顺序排列的奇素数，$P_j=\prod_{i\le j}q_i$，$P_0=1$。取原点孔位，令
$$
d_i(n)=(n-(q_i-1)/2)\bmod q_i,\qquad
\beta_n=\sum_{i\ge1}\frac{d_i(n)}{P_i},\qquad
\theta_n=\pi\beta_n .
\tag{1}
$$
同时考察把 (1) 截至任意固定的 $b\ge1$ 层、再加 $1/(2P_b)$ 的中点规则。下文用 $b=\infty$ 表示 (1) 本身。每个算子使用同一深度。速度采用[§12.61 式 (1)](3-12-mixed-signal.md#labels)的逐层常权链，$|g|\le1,\ |a_q|\le q^{-2}$，允许取零。两段交换、$c,\varepsilon>0$、$B\ge0$ 和计数约定同[§12.66](3-12-deterministic-wheel.md#round)。记 $\nu=\sqrt c/\pi$，$\kappa=2\pi\sqrt\varepsilon$。

取 $\lambda>1$，令 $w$ 为紧支于 $(1,\sqrt\lambda)$ 中的非负非零光滑函数，$J=\int\sqrt y\,w(y)\,dy$，$\mathrm e(v)=\exp(2\pi i v)$。固定
$$
t=1/6,\qquad \alpha=2\sqrt t,\qquad
Z_R=\sqrt\alpha\,\mathrm e(-1/8)R^{-3/2}
\sum_{\omega} w\!\left(\frac{\sqrt{\omega/\kappa}}R\right)
\mathrm e\!\left(-\alpha\sqrt{\omega/\kappa}\right).
\tag{2}
$$
只计第一阶符号奇分量的正频率，含重数，不用组号标记。

**定理 12.220（直接余类的计数障碍）。** 对上述每个 $b$，
$$
\limsup_{R\to\infty}|Z_R|\ge 0.1J .
\tag{3}
$$
对任意固定实数 $C$，令 $E_C(x)=N(\kappa x)-x(\log x+C)$。沿一列趋于无穷的 $X$ 有
$$
\frac1X\int_X^{\lambda X}|E_C(x)|\,dx\gg X^{1/4}.
\tag{4}
$$
对于 $b<\infty$，(4) 对全部充分大的 $X$ 成立。对于 $b=\infty$，取 $C=\gamma+\log(2/\nu)-1$ 时，(4) 中的绝对值可以在同一子列上分别换成正部与负部。

这里的困难在于，固定 $h$ 的驻相极限不控制 $h$ 随 $R$ 增大时的误差。下文保留 $h$ 在 $\sqrt R$ 附近时的曲率修正。最后只对测试作一次平均，不要求整个 $Z_R$ 收敛。

<a id="coefficients"></a>

## 二　反射给出可求和的实部

由[引理 12.184](3-12-mixed-signal.md#labels)，相邻速度的调和平均为
$$
m_n=2n-\tfrac12+D_n+o(1),\qquad
D_n=(\delta_{2n-1}+\delta_{2n})/2 .
$$
$D_n$ 是周期 $P_j$ 的列的一致极限。以 $\mathbb M_n$ 记正整数上的自然平均，定义
$$
\begin{aligned}
c_h&=\mathbb M_n\cos(\pi h\beta_n)\,\mathrm e(-n/(3h)),\\
B_h&=\mathbb M_n\cos(\pi h\beta_n)\,\mathrm e(-t m_n/h)
=\mathrm e(1/(12h))c_h+E_h,\qquad h\ge1 .
\end{aligned}
\tag{5}
$$
这里 $E_h$ 仅表示速度位移带来的修正。按周期逼近再求几何和，两平均均存在，而且除非 $3h$ 整除某个 $P_j$，两者均为零。以下称满足条件的 $h$ 为有效指标，即 $h$ 无平方因子且与 $6$ 互素。

**引理 12.221（主谐波的实部）。** 存在实数 $b_h$ 和复数 $r_h$ 使得
$$
B_h=i b_h+r_h,\qquad
\sum_h |b_h|h^{-s}<\infty\ \ (s>0),\qquad
\sum_h |r_h|<\infty,\qquad
\sum_h\operatorname{Re}r_h<-0.05 .
\tag{6}
$$

**证明第一步，去掉位移。** 先取 $b=\infty$。在每一位上，$n\mapsto-2-n$ 把 $d_i$ 变成 $q_i-1-d_i$。因此 $\beta$ 变成 $1-\beta$，这对中点截断也成立。通过有限周期平均使用此反射。因有效 $h$ 为奇数，
$$
c_h=-\mathrm e(2/(3h))\overline{c_h}
=i b_h\,\mathrm e(1/(3h)),\qquad b_h\in\mathbb R .
\tag{7}
$$
无效指标取 $b_h=0$。于是 $\mathrm e(1/(12h))c_h=i b_h\,\mathrm e(5/(12h))$，其实部绝对值至多为 $5\pi |c_h|/(6h)$。

若 $h>1$ 有效且最大素因子为 $q_j$，将 $\beta$ 换为前 $j-1$ 位所定角格的中点，(5) 第一行的平均变成零。因为这个中点的周期缺少 $q_j$。由中国剩余定理，各位在整轮上独立均匀，给定前 $j-1$ 位后余下部分在该格中均匀分布。严格地说，对连续函数的平均，后续有限位给出等距 Riemann 和，取极限即得。因此中点替换的均方根误差为 $1/(\sqrt{12}P_{j-1})$，从而
$$
|c_h|\le\frac{\pi h}{\sqrt{12}P_{j-1}} .
\tag{8}
$$
最大素因子为 $q_j$ 的有效指标有 $2^{j-2}$ 个，且 $h\le P_j/3$。因 $q_j\ll\log(2+P_{j-1})$ 且 $P_j\ge(j+1)!$，(8) 给出 $\sum |c_h|h^{-s}<\infty$，只需先证 $0<s<1$。这也保证 (7) 中移去相因子 $\mathrm e(5/(12h))$ 的误差绝对可和。

按第一位的三个角格积分，得到
$$
c_1=\frac{\sqrt3}{2\pi}\big(\mathrm e(-1/3)-1\big),\qquad
\operatorname{Re}\big(\mathrm e(1/12)c_1\big)=-\frac3{4\pi}.
\tag{9}
$$
最大素因子至少为 $11$ 的实部绝对值之和由 (8) 控制，至多为
$$
\frac{5\pi^2}{6\sqrt{12}}\sum_{j\ge4}\frac{2^{j-2}}{P_{j-1}}
\le\frac{5\pi^2}{6\sqrt{12}}\frac4{105}(1-2/11)^{-1}<0.111 .
\tag{10}
$$

还剩 $5,7,35$。给出有限核算的细节。令 $P$ 分别为 $15,105,105$，$k_n=P d_1(n)/3+P d_2(n)/15+\lfloor P/105\rfloor d_3(n)$。对每个角格积分，得到 $\operatorname{Re}(\mathrm e(1/(12h))c_h)$ 等于下表的 $T_h$ 乘以 $\sin v/v$，$v=\pi h/(2P)$，其中
$$
T_h=\frac1P\sum_{n=0}^{P-1}
\cos\!\left(\pi\frac{h(2k_n+1)}{2P}\right)
\cos\!\left(\pi\frac{1-4n}{6h}\right).
$$

| $h$ | $5$ | $7$ | $35$ |
|---|---:|---:|---:|
| $T_h$ 所在区间 | $(0.0163,0.0165)$ | $(-0.0009,-0.0008)$ | $(0.0226,0.0227)$ |

这些区间可用[有理数程序](../examples/henon_anticorrelation_bounds.py)复算。把每个 $\cos(\pi x)$ 的 $x$ 模二移到 $[-1,1]$，用 $\sum_{a=0}^{9}(-1)^a(3.1416 x)^{2a}/(2a)!$ 代替。按上式求得的三个有理平均分别与 $0.016389,-0.000843,0.022660$ 相差不到 $10^{-6}$。由 $3.14159<\pi<3.14160$ 和 Taylor 余项，每个余弦误差小于 $0.000011$，乘积误差小于 $0.000023$。故这三项的实部绝对值之和小于 $0.041$。

对有限深度 $b$，若 $3h\nmid P_b$，中点列的 $c_h$ 为零。其余 $c_h$ 等于无穷列的对应系数除以 $\sin v/v$，$v=\pi h/(2P_b)\le\pi/6$。这是再对每格积分的同一公式。故 (9) 的实部只会更负，其余实部上界至多乘 $\pi/3$。

**第二步，位移误差。** 由 $2\pi t=\pi/3$ 及[引理 12.185](3-12-mixed-signal.md#shift)，
$$
|E_h|\le \frac{\pi}{3h}(\mathbb M_n D_n^2)^{1/2}
\le \frac{\pi}{3h}(\mathbb M_l\delta_l^2)^{1/2}
<\frac{\pi}{3h}\,0.00019 .
$$
权重全零时直接取 $E_h=0$。令 $Q=10001$。最大素因子不超过 $Q$ 的有效指标连同 $1$，其倒数和至多为
$$
\prod_{5\le p\le Q,\ p\ {\rm prime}}(1+1/p)\le\sqrt{Q/3}.
$$
因为 $(1+1/p)^2\le p/(p-2)$，可补全所有奇数约分。

若 $p=q_j>Q$ 是 $h$ 的最大素因子，把 $D_n$ 换成只用 $q<p$ 的位移，把角度换成前 $\min(b,j-1)$ 位的中点。这样替换后，$E_h$ 中的平均因缺少周期因子 $p$ 而消失。位移的变化至多为 $2\sum_{q\ge p} q^{-2}\le 1/(p-2)$，其中只对奇素数求和，最后补全奇数作积分比较。这里用到[引理 12.184](3-12-mixed-signal.md#labels)的同标号谱比较，尾范数小于 $0.12$。角度变量 $\beta$ 的变化至多为 $1/(2P_{j-1})$。由于截断位移的模至多为 $0.44$，由 (5) 中 $\mathrm e(-tD_n/h)-1$ 这个因子得
$$
|E_h|\le\frac\pi3\left(\frac1{h(p-2)}+\frac{0.44\pi}{2P_{j-1}}\right).
$$
对固定最大素因子 $p$，倒数和至多为 $\sqrt{p/3}/p$。又 $\sum_{p>Q,\ p\ {\rm odd}}p^{-3/2}\le1/\sqrt Q$。故
$$
\sum_h|E_h|\le\frac\pi3
\left(0.00019\sqrt{Q/3}+\frac2{\sqrt{3Q}}
+\frac{0.44\pi}2\sum_{j\ge7}\frac{2^{j-2}}{P_{j-1}}\right)<0.024 .
\tag{11}
$$
最后一和从 $32/255255$ 起，相邻项之比至多为 $2/19$。于是 $r_h=B_h-i b_h$ 绝对可和，且其实部之和至多为 $-3/(4\pi)+(\pi/3)(0.111+0.041)+0.024<-0.05$。$\square$

<a id="fourier"></a>

## 三　固定一段有理频率时，余类系数有多大

先处理无穷层。取 $P_m$ 为首个不小于 $R^6$ 的轮长。于是 $P_m\le R^7$ 对充分大的 $R$ 成立，$q_m\ll\log R$。对 $\cos(\pi h\beta_n)$ 在给定前 $m$ 位后取条件均值，记为 $C_{h,m}(n)$。该列周期为 $P_m$，与原列的差至多为 $\pi h/P_m$。写
$$
C_{h,m}(n)=\sum_{d\bmod1}\widehat C_h(d)\,\mathrm e(d n),
\quad
\widehat C_h(d)=\mathbb M_n\cos(\pi h\beta_n)\,\mathrm e(-d n),
\qquad d\in P_m^{-1}\mathbb Z .
\tag{12}
$$
后一个等式成立是因为这些频率的相因子由前 $m$ 位决定。以下 $R^{o(1)}$ 作为上界表示对每个 $\epsilon>0$ 均为 $O_\epsilon(R^\epsilon)$。

**引理 12.222（短频带上的系数）。** 设 $1\ll H\ll R$，$c_{\rm lo},C_{\rm hi}>0$ 固定，$H$ 足够大使 $C_{\rm hi}/H<1$。则
$$
\begin{aligned}
&\sum_{d\bmod1}|\widehat C_h(d)|\le R^{o(1)}
\quad (1\le h\le C_{\rm hi} H),\\
&\sum_{\substack{c_{\rm lo}/H\le d\le C_{\rm hi}/H\\d\in P_m^{-1}\mathbb Z}}
\ \sum_{1\le h\le C_{\rm hi} H}|\widehat C_h(d)|\le R^{o(1)} .
\end{aligned}
\tag{13}
$$
若 $j$ 是使 $dP_j$ 为整数的最小正层号且 $d\notin\mathbb Z$，还满足
$$
|\widehat C_h(d)|\ll\min(1,h/P_{j-1}).
\tag{14}
$$

**证明。** 将余弦展开为两个指数。中国剩余定理把 $\mathrm e(-d n)$ 写成常数相因子乘 $\prod_{i\le m}\mathrm e(-a_i d_i(n)/q_i)$，其中 $d\bmod1$ 与全部 $a_i\bmod q_i$ 一一对应。由逐位独立，指数的系数绝对值至多为
$$
\prod_{i\le m}
\left|A_{q_i}\!\left(\frac{\pm h}{2P_{i-1}}-a_i\right)\right|,
\qquad
A_q(x)=\frac1q\sum_{r=0}^{q-1}\mathrm e(rx/q).
\tag{15}
$$
后续各位积分因子模至多为一。几何和给出 $|A_q(x)|\le\min(1,1/(2\,\operatorname{dist}(x,q\mathbb Z)))$，在零距离处取一。故 $\sum_{a\bmod q}|A_q(x-a)|\ll\log(2q)$，一致于 $x$。逐位求和证明 (13) 第一式，因为对任意固定 $C$，
$$
\prod_{i\le m} C\log(2q_i)\le R^{o(1)}.
$$
事实上对任意 $\epsilon>0$，充分大的 $q$ 都有 $C\log(2q)\le q^\epsilon$，再用 $P_m\le R^7$ 即可。最末非零位 $a_j\ne0$ 处的因子在 $h=0$ 时为零，$|A_q'|\le2\pi$，得到 (14)。

为证第二式，固定 $d$ 及其最末位 $j$，现在改对 $h$ 求和。写 $h=2k+\epsilon$，$\epsilon=0,1$。只看 (15) 的前 $j-1$ 位，乘积关于 $k$ 有周期 $P_{j-1}$，$j=1$ 时为空积。若 $j\ge2$，在一个整周期内，固定 $k\bmod P_{j-2}$ 后，最后一个数字让第 $j-1$ 个因子的自变量依次平移 $0,\pm1,\ldots,\pm(q_{j-1}-1)$，此前的因子不动。逐位倒推，一个周期的和至多为 $\prod_{i<j} C\log(2q_i)$。需要至多 $O(1+H/P_{j-1})$ 个周期。带内 $P_j\ge H/C_{\rm hi}$，故这个数为 $O(1+q_j)$。乘回第 $j$ 位的界，得每个 $d$ 的和至多为 $R^{o(1)}\min(1,H/P_{j-1})$。这一层有 $O(P_j/H)$ 个可能的 $d$，所以贡献至多为 $q_j R^{o(1)}$。对 $j$ 相加即得结论。$\square$

<a id="tail"></a>

## 四　保留随尺度移动的谐波

写
$$
F(z)=\int_0^\infty\sqrt y\,w(y)\,
\mathrm e\!\left(-\frac{\nu^2 z}{\alpha y}\right)dy .
\tag{16}
$$
有 $F(0)=J$，在正无穷处反复分部积分得任意幂次衰减。

**引理 12.223（含曲率修正的展开）。** 对有限或无穷深度均有
$$
Z_R=2\sum_{h\ge1} B_h F(h^2/R)+o(1).
\tag{17}
$$
这里每个固定 $R$ 的级数绝对收敛。证明不要求 $\sum_h|B_h|<\infty$。

**证明第一步，低组号与大组号分开。** 由[引理 12.194](3-12-mixed-vanishing.md#uniform)，改用参考谱只产生 $O(R^{-1/2}\log R)$ 的归一化误差。记
$$
r(y)=\sqrt{y^2+\nu^2},\qquad
Q_R(s,u)=\sum_l w\!\left(\frac{\sqrt{s r(l+u)}}R\right)
\mathrm e\!\left(-\alpha\sqrt{s r(l+u)}\right).
$$
第 $n$ 组用 $s=m_n,\ u=\beta_n/2$。取光滑非增截断 $\chi$ 在 $[0,1]$ 为一、在 $[2,\infty)$ 为零，$\psi(u)=\chi(u/2)-\chi(u)$。固定充分大的 $A$，先乘 $\chi(n/(AR))$。按[§12.68 式 (12)](3-12-deterministic-phase.md#resonance)的单组驻相公式和 (5) 的普通平均，这一部分为
$$
2\sum_{h\ge1} B_h\int\sqrt y\,w(y)\,
\chi\!\left(\frac{hy}{A\alpha}\right)dy+o_A(1).
\tag{18}
$$
该式只含有界多个 $h$。单组公式中的两半轴给出 $2\cos(\pi h\beta_n)$，在取自然平均前没有使用角度的旋转性质。因 $A$ 固定，在 (18) 的被积式中加入 (16) 在 $z=h^2/R$ 处的指数因子仍然成立。

大组号部分乘 $\psi(n/(RH))$，$H=A,2A,4A,\ldots$。置 $K=R/H$。有贡献时 $K\gg1$，因为 $r\ge\nu$。在每一带，将 $m_n$ 换成 $2n$，归一化误差至多为
$$
O\big(H^{-1/2}\log(2H)\big).
\tag{19}
$$
先证无穷层。沿用[§12.68 式 (6)–(7)](3-12-deterministic-phase.md#tail)，在 $s\asymp RH$ 上有
$$
\|\partial_s^a\partial_u^d Q_R(s,\cdot)\|_2
\ll\sqrt K\,H^{d-a},\quad 0\le a\le2,\quad 0\le d\le1 .
$$
每块取 $\lfloor H\rfloor$ 个连续组号。由[定理 12.197](3-12-deterministic-wheel.md#digits)，在圆上任一长 $1/H$ 的区间中，$\beta_n/2$ 落入的次数为 $O(\log^2(2H))$。因此 §12.68 式 (7) 的点值估计右端只需乘这个重叠次数。对 $\partial_s Q_R$ 在同块内所有 $2n,m_n$ 所在的长 $O(H)$ 区间取上确界，先估左端点，再积分 $\partial_s^2 Q_R$ 的界，所得抽样向量的 $\ell^2$ 范数为 $O(\sqrt{HK}\log(2H)/H)$。由 $|m_n-2n|\ll1$ 及 Cauchy–Schwarz，每块变化至多为 $O(\sqrt K\log(2H))$。一带有 $O(R)$ 块，得到 (19)。

有限深度只需对每个固定 $u$ 估计。对 $a=1,2$，在包含该带的固定倍数区间 $s\asymp RH$ 上有
$$
\int|\partial_s^a Q_R(s,u)|^2\,ds\ll RH K H^{-2a}.
$$
确实，先用稍大的光滑截断控制积分。$K$ 有界时直接计项。$K$ 充分大时将 $l+u$ 正负分开，各支有效的 $|l+u|\asymp K$。在 $s/(RH)$ 坐标中，取出 $H^{-a}$ 后振幅各阶导数有界。展开平方，同支两项的差相位导数模与 $H|l-l'|$ 同阶，因为 $\sqrt{r(y)}$ 在该支上的导数模与 $K^{-1/2}$ 同阶。对非对角项分部积分两次得到可和的 $O((H|l-l'|)^{-2})$。计入对角即得上式。在各 $2n$ 周围取包含 $m_n$ 的固定长度区间，重叠次数有界，用函数及其导数的平方积分控制点值，再用 Cauchy–Schwarz，得一带总变化 $O(R\sqrt K)$。对固定的有限个 $u$ 相加即得 (19)。

**第二步，取出可能有驻点的频率。** 现在每组的参数为 $2n$。先沿 $l$ 作 Poisson 求和。因 $r$ 为偶函数，正负谐波配成 $2\cos(\pi h\beta_n)$，以下取 $h>0$。在坐标 $n=RH u,\ y=K v$ 中，写 $r_K(v)=\sqrt{v^2+\nu^2/K^2}$。若 $h>C_{\rm hi} H$，取 $C_{\rm hi}$ 足够大，沿 $v$ 的相位导数模至少为常数倍的 $Rh/H$。分部积分四次后，这些项归一化总计为 $O(R^{1/2}H R^{-4})$。其余 $h$ 用 (12) 的条件平均替换余弦，归一化代价至多为 $O(R^{1/2}H^2/P_m)$，因为一带有 $O(RH)$ 行，每行的积分长度为 $O(K)$。有限深度则直接用周期 $P_b$ 的 Fourier 展开，无需替换。

再沿 $n$ 作 Poisson 求和。由[§12.68 式 (8)–(10)](3-12-deterministic-phase.md#tail)的同一换元，每对频率 $h,d$ 给出如下归一化积分，这里 $d$ 跑过 (12) 中的频率及其全部整数平移，
$$
\begin{aligned}
&2\sqrt\alpha\,\mathrm e(-1/8)\widehat C_h(d)R^{1/2}
\iint \psi(u)w\big(\sqrt{2u r_K(v)}\big)\,
\mathrm e(R\Phi)\,du\,dv,\\
&\Phi=-\alpha\sqrt{2u r_K(v)}+H d u-\frac hH v .
\end{aligned}
\tag{20}
$$
零谐波 $h=0$ 另计，系数为一，$d$ 只取整数。所有振幅都在 $u,r_K(v)\asymp1$ 的有界区域内。选 $c_{\rm lo}>0$ 充分小、$C_{\rm hi}$ 充分大。除 $c_{\rm lo}\le H d\le C_{\rm hi}$ 外，$|\partial_u\Phi|\gg 1+H|d|$。分部积分四次，按整数平移求和，再用 (13) 第一式和 $h\ll H$，得到 $O(R^{1/2}H R^{-4+o(1)})$。这包括整个零谐波。有限深度只要取 $A>C_{\rm hi}P_b$，就已没有其余频率。此时 $c_h$ 在 $3h\nmid P_b$ 时为零，以下大组号的计算只需对无穷深度进行。

置 $\mu=Hd$，在 (20) 中令 $z=\sqrt{2u r_K(v)}$，则
$$
\Phi=\frac{\mu}{2r_K(v)}
  \left(z-\frac{\alpha r_K(v)}{\mu}\right)^2+\Psi(v),
\qquad
\Psi(v)=-\frac{2t}{\mu}r_K(v)-\frac hH v .
$$
按[引理 12.152 的二次相位公式](3-12-origin-resonance.md#stationary)，(20) 等于
$$
2\sqrt\alpha\,\widehat C_h(d)
\left[\int
\psi\!\left(\frac{\alpha^2 r_K(v)}{2\mu^2}\right)
w\!\left(\frac{\alpha r_K(v)}{\mu}\right)
\frac{\alpha}{\mu}\sqrt{\frac{r_K(v)}{\mu}}\,
\mathrm e(R\Psi(v))\,dv+O(R^{-1})\right].
\tag{21}
$$
各阶振幅导数一致有界。由 (13) 第二式，每带的余项总计为 $O(R^{-1+o(1)})$。

**第三步，先分离近似相等与精确相等。** 若 $H>R^{11/20}$，在 (21) 中 $|\Psi''|\gg K^{-2}$ 且不变号。按 $|\Psi'|\le 1/(K\sqrt R)$ 与其补集分开，前者长度 $O(K/\sqrt R)$，后者用单调导数分部积分。故 (21) 中的积分为 $O(K/\sqrt R)=O(R^{-1/20})$，(13) 第二式足以求和。

若 $H\le R^{11/20}$，有 $K^{-2}\le R^{-9/10}$，振幅支撑上 $|v|\asymp1$。正半轴相位导数有固定下界。负半轴有
$$
\mu\Psi'(v)=1/3-hd+O(K^{-2}).
$$
当 $|1/3-hd|>R^{-17/20}$，同样用单调性分部积分得到 $O(R^{-3/20})$。余下频率按 $d=a/P_j$ 的最小层号 $j$ 分开。不满足精确等式的必须有
$$
0<|3ha-P_j|\le 3P_j R^{-17/20}.
\tag{22}
$$
左边是非零整数。因此可能的乘积 $ha$ 只有 $O(P_j R^{-17/20})$ 个，不需要另加一。每个乘积至多对应 $R^{o(1)}$ 对正整数，因为乘积至多为 $O(R^7)$，且对任意 $\epsilon>0$，约数个数 $\prod_{p^a\parallel n}(a+1)\ll_\epsilon n^\epsilon$。后一界直接来自大素数处 $a+1\le2^a\le p^{a\epsilon}$，有限个小素数各自增加常数。乘上 (14) 中的 $O(H/P_{j-1})$，这些对的系数绝对值之和至多为
$$
H R^{-17/20+o(1)}\sum_{j\le m}q_j
\le R^{-3/10+o(1)} .
$$
这一步避免了把每个固定 $h$ 的极限直接移到无穷和号内。

**第四步，精确项的相位。** 只剩 $d=1/(3h)$，故 $\widehat C_h(d)=c_h$，$h\asymp H$。即使 $h$ 有效且 $h\ll R^{11/20}$，也可能有 $3h\nmid P_m$。这时 (12) 中没有这一项，条件均值列与该频率相乘后的平均为零，故 $|c_h|\le\pi h/P_m$。一带补回这些项的总误差为 $O(H^2/P_m)$。

令 $v=-V<0$，在振幅中将 $r_K$ 换成 $V$，误差为 $O(K^{-2})$。在相位中则必须保留下一项，
$$
R\Psi(-V)=-\frac{2tR}{\mu}(r_K(-V)-V)
=-\frac{tR\nu^2}{\mu V K^2}+O(R/K^4).
$$
令 $y=\alpha V/\mu$，用 $\mu=H/(3h)=H\alpha^2/(2h)$，主项即 $-\nu^2 h^2/(\alpha y R)$。因 $R/K^4\le R^{-4/5}$，由 (13) 可将余项求和。于是本带留下
$$
2\sum_{h\ge1} c_h\int\sqrt y\,w(y)\,
\psi\!\left(\frac{hy}{H\alpha}\right)
\mathrm e\!\left(-\frac{\nu^2 h^2}{\alpha y R}\right)dy .
\tag{23}
$$
这里 $c_{\rm lo},C_{\rm hi}$ 可预先选得使 $\psi$ 和 $w$ 的支撑所允许的全部精确项都包含在原频带中。对 $H>R^{11/20}$ 也可补入 (23)，因为积分为 $O_N((1+H^2/R)^{-N})$，每带只有 $O(H)$ 项，取 $N=10$ 后这些带总计为 $o(1)$。

由 (5)、(8)、(11)，$\sum_h |B_h-c_h|<\infty$。因此在 (23) 中改用 $B_h$，所有带合起来的误差至多为常数倍的 $\sum_{h\gg A}|B_h-c_h|$。有限深度时同样成立，只要取 $A$ 充分大使 (23) 的所有 $c_h$ 为零。加上 (18)，光滑截断之和恰为一。对固定 $A$，上述各个负幂误差在 $O(\log R)$ 个有效带上求和仍趋零，(19) 则合计为 $O(A^{-1/2}\log(2A))$。先令 $R\to\infty$ 再令 $A\to\infty$，证明 (17)。$\square$

<a id="omega"></a>

## 五　从实部到双向偏差

**证明定理 12.220。** 若 $Z_R$ 在无穷远处无界，则 (3) 已经成立。否则，对 $s>0$ 考察加权平均
$$
A(s)=s\int_0^\infty Z_R R^{-s-1}\,dR .
$$
充分小的 $R$ 时测试为零。将 (17) 代入，利用 (6) 和 $F$ 在无穷远处的快速衰减，对每个固定 $s>0$ 可绝对换序。具体地，右侧级数对 $R\downarrow0$ 也比任意正幂更快趋零，所以 (17) 的余项在此平均中贡献 $o(1)$，这里 $s\downarrow0$。令 $z=h^2/R$，得
$$
A(s)=2\left(s\int_0^\infty F(z)z^{s-1}\,dz\right)
\left(i\sum_h b_h h^{-2s}+\sum_h r_h h^{-2s}\right)+o(1).
\tag{24}
$$
第一括号为 $J+O(s)$，因为 $F(z)=J+O(z)$ 在原点成立。$A(s)$ 有界，故第二括号有界。这样，第一括号中的虚部即使乘上第二括号仍趋零。取实部，由 (6) 得
$$
\lim_{s\downarrow0}\operatorname{Re} A(s)
=2J\sum_h\operatorname{Re}r_h<-0.1J .
$$
对任意固定 $R_0>0$，权在 $R\ge R_0$ 上的积分为 $R_0^{-s}\to1$，而 $R<R_0$ 的贡献趋零。这就给出 (3)。

有限深度时，$c_h$ 只在 $3h\mid P_b$ 时可能非零。由 (11)，$\sum_h|B_h|<\infty$，在 (17) 中逐项取极限即得 $\operatorname{Re} Z_R\to 2J\sum_h\operatorname{Re}r_h<-0.1J$。

沿 $|Z_R|\ge0.05J$ 的无穷子列取 $X=R^2$，有限深度时可取全部充分大的 $R$。如[§12.68 式 (18)](3-12-deterministic-phase.md#omega)，对 (2) 作 Stieltjes 分部积分。光滑主部对未归一化测试的贡献为 $o(1)$，权对 $x$ 的导数为 $O(1/R)$，得 (4)。

最后设 $b=\infty$ 并取题设的均角主部常数。对任意光滑实函数 $w_1$，其支撑紧含于 $(1,\sqrt\lambda)$，有
$$
\int w_1(y/R) E_C(y^2)\,dy\ll R\log^3(2+R).
\tag{25}
$$
为此，令 $G(v)=\int_{\sqrt v}^\infty w_1(z)\,dz$，$g_s(u)=\sum_l G(s r(l+u/2)/R^2)$。在 $0\le u\le1$ 上以 $V$ 记总变差。因各段 $l+u/2$ 不相交且 $r$ 在两个半轴分别单调，
$$
V(g_s)\le 2\int_0^\infty|G'(v)|\,dv,\qquad
V(\partial_s g_s)\le\frac2s\int_0^\infty |(vG'(v))'|\,dv.
$$
由[§12.66 式 (3)](3-12-deterministic-wheel.md#digits)，对任意光滑函数 $g$，$\sum_{n\le N}(g(\beta_n)-\int_0^1 g)$ 的绝对值至多为 $O(\log^2(2+N)V(g))$，把 $g$ 写成常数和导数积分即可。只需计 $N\ll R^2$ 的行。对随 $n$ 变化的 $g_{m_n}$，用末项及相邻差作分部求和。因 $m_n$ 非降，各相邻差的总变差之和至多为 $\int_{m_1}^{m_N}V(\partial_s g_s)\,ds\ll\log(2+R)$。故参考谱光滑和与均角和之差为 $O(\log^3(2+R))$。乘回 $R$，再由[§12.68 式 (20) 前的逐支比较](3-12-deterministic-phase.md#omega)及[定理 12.191](3-12-mixed-average.md#mean)，得到 (25)。

取非负 $w_1$ 在 $w$ 的支撑上大于 $|w|+|w'|$。在 $y=\sqrt x$ 坐标中作刚才的分部积分，得到 $\int w_1(y/R)|E_C(y^2)|\,dy\gg R^{3/2}$。由 (25)，正负部分分别满足同样的下界。换回 $x$ 得双向结论。$\square$

**结论的范围。** 第一位的模三分组给出了 (9) 的方向，后续位以及速度位移在这个实部上不足以抵消它。无穷层的结论只要求有一条无穷子列。它没有给出每个大尺度上的下界，也没有把 (1) 的障碍推广到改变各位排列的其他规则。

[§12.66　直接读取筛孔](3-12-deterministic-wheel.md#digits) · [§12.68　旋转的相位](3-12-deterministic-phase.md#tail) · [§12.75　典型孔位](3-12-anticorrelation-limit.md#actual) · [§12.77　加入反馈](3-12-anticorrelation-feedback.md#target)
