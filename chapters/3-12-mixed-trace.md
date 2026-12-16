# 第十二章 §12.60　交换返回的计数和平方根相位

[定理 12.180](3-12-mixed-transfer.md#compare)给出的误差对每组内全部振荡次数一致。这使我们可以回答两个不同的问题。实际计数的前两项由什么决定？在更小的振荡尺度上，返回角度又怎样影响每个谐波？

<a id="count"></a>

## 一　每组的倒速度恰好相加

采用[§12.51 式 (7)–(9)](3-12-graph-operator.md#operator)的速度算子和[§12.58 式 (4)](3-12-mixed-boundary.md#pair)的返回。固定 $0<\theta<\pi$，$\beta=\theta/\pi$，$c,\varepsilon>0$，$B\ge0$。计第一阶符号奇分量的正频率，含重数。令
$$
\begin{gathered}
\kappa=2\pi\sqrt\varepsilon,\quad X=T/\kappa,\quad
m_n=\frac2{1/s_{2n-1}+1/s_{2n}},\quad v_{2n-1}=v_{2n}=m_n,\\
r_l=\sqrt{(2l+\beta)^2+4c/\pi^2},\quad l\in\mathbb Z,\qquad
\Delta_\beta(4c)=\sum_{l\in\mathbb Z}\left(\frac1{r_l}-\frac1{|2l+1|}\right).
\end{gathered}
\tag{1}
$$
差级数绝对收敛。用 $v$ 重复记录一次组速度，只是为沿用整数格上的求和。下文用星号标出参考计数
$$
N^*(Y)=\#\{(j,l):v_j r_l\le Y\},\qquad
N^0(X)=\tfrac12 N^*(2X).
\tag{2}
$$
$N^0$ 恰好计数[参考频率](3-12-mixed-transfer.md#compare) $x^0_{n,l}=m_n r_l/2$，每个标签计一次。

**定理 12.181（两项计数及平滑余项）。** 有
$$
\begin{aligned}
M_\theta(X)&=X\big(\log X+2\gamma+\log4+\Delta_\beta(4c)-1\big),\\
E_\theta(X)&=N_\theta(\kappa X)-M_\theta(X)=O(\sqrt X).
\end{aligned}
\tag{3}
$$
对任意紧支于 $(0,\infty)$ 内的光滑实函数 $w$，
$$
\int_0^\infty w(y/R)E_\theta(y^2)\,dy=O(R\log R).
\tag{4}
$$

**证明第一步，计数。** 由 $s_j=j+O(1)$ 及[定理 12.161](3-12-graph-operator.md#count)，
$$
v_j=j+O(1),\qquad
\sum_{j\le 2n}\frac1{v_j}=\sum_{j\le 2n}\frac1{s_j},\qquad
\sum_{v_j\le Y}\frac1{v_j}=\log Y+\gamma+O(1/Y).
$$
对 $r_l$，其计数为 $Y+O(1)$，倒数和为 $\log Y+\gamma+\log2+\Delta_\beta(4c)+O(1/Y)$。这是因为 $|2l+1|$ 遍历所有正奇数各两次，位移有界，差级数的尾部为 $O(1/Y)$。把 $v_j r_l\le Y$ 在 $\sqrt Y$ 处分割，[双曲线求和](3-12-return-counting.md#count)给出
$$
N^*(Y)=M^*(Y)+O(\sqrt Y),\qquad
M^*(Y)=Y(\log Y+2\gamma+\log2+\Delta_\beta(4c)-1).
$$
代入 (2) 得 $M_\theta(X)=M^*(2X)/2$。由逐支比较，实际计数夹在 $N^0(X-C)$ 和 $N^0(X+C)$ 之间，因而有 (3)。

**第二步，先在整数速度上平滑。** 置 $G(u)=\int_{\sqrt u}^\infty w(z)\,dz$，$I_G=\int_0^\infty G(u)\,du$。星号计数在 (4) 的对应积分中贡献 $R\sum_{j,l}G(v_j r_l/R^2)$。先把 $v_j$ 取为 $j$。由[引理 12.151](3-12-origin-resonance.md#smooth)的整数格计算，若用 $|2l+1|$ 替代 $r_l$，平滑余项为 $O(R)$。该计算在 $c=0$ 时同样成立。现在证明
$$
\sum_{j,l}\left(G(jr_l/R^2)-G(j|2l+1|/R^2)\right)
=R^2 I_G\Delta_\beta(4c)+O(1).
\tag{5}
$$
将 $l$ 和 $-l-1$ 配对，写 $k=2l+1>0$。每对 $r$ 相对 $k$ 的两次位移分别为 $\pm(1-\beta)+O(1/k)$。当 $k\le R$，对每个 $r$ 用梯形公式，
$$
\sum_{j\ge1}G(jr/R^2)=R^2I_G/r-G(0)/2+O(r/R^2).
$$
常数项相消，误差合计 $O(1)$。当 $k>R$，对函数 $\sum_j G(jr/R^2)$ 在 $k$ 处展开。其一阶、二阶导数在所需区间分别为 $O(R^2/k^2)$、$O(R^2/k^3)$，来自至多 $O(R^2/k)$ 个有效项。一对位移之和为 $O(1/k)$，故每对相差 $O(R^2/k^3)$，倒数主项也满足此界。求和得 (5)。由换序积分得 $I_G=\int z^2 w(z)\,dz$，故这正好补上 $M^*$ 中的线性项。

**第三步，从整数换到重复组速度。** 下列比较在振荡测试中也要使用。对 $a=s_{2n-1}, b=s_{2n}$，有
$$
2m_n-a-b=-\frac{(a-b)^2}{a+b}=O(1/n).
$$
所以对任一二次连续可微的函数 $F$，
$$
|2F(m_n)-F(a)-F(b)|
\ll n^{-1}\sup_{[a,b]}|F'|+\sup_{[a,b]}|F''|.
\tag{6}
$$
在 $m_n$ 处展开即可。先从整数格换到 $s_j$，使用[引理 12.162 式 (2)、(4)](3-12-graph-trace.md#trace)的投影比较。再由 (6) 换到 $v_j$。具体地，减去倒速度项，令
$$
g_R(s)=\sum_{l\in\mathbb Z}G(s r_l/R^2)-R^2 I_G/s .
$$
由于 $\sum_j(1/v_j-1/j)=0$，只须比较 $g_R$ 的和。这里按同一编号先相减再求和，以免分开两个各自发散的倒速度和。$s\le 3R$ 时，$g_R(s)=O(s/R^2)$。事实上换回 $|2l+1|$ 时，只有 $k\asymp R^2/s$ 的各对受影响，每对误差为 $O((s/R^2)^2)$，再用奇数格的中点公式即可。

取光滑非增截断 $\chi$，在 $[0,1]$ 上为一，$[2,\infty)$ 上为零。低段 $\chi(s/R)g_R(s)$ 在三列上的绝对和都是 $O(1)$。高段 $F=(1-\chi(s/R))g_R(s)$ 满足 $|F^{(j)}(s)|\ll R^2/\max(s,R)^{j+1}$，$0\le j\le2$。二阶界求和为 $O(1)$，一阶界与引理 12.162 中的 $b_i$ 相乘后求和为 $O(\log R)$，在 (6) 中乘 $1/n$ 后求和为 $O(1)$。总误差乘回 $R$ 即得星号版本的 (4)。

由 (2) 换元，参考谱仍满足 (4)。由[逐支比较](3-12-mixed-transfer.md#compare)，当 $x\asymp R^2$ 时，每条实际频率在 $\sqrt x$ 坐标上移动至多 $O(1/R)$。涉及 $O(R^2\log R)$ 条谱线，故对 (4) 的影响至多为 $O(R\log R)$。$\square$

在 $\varepsilon=1$ 时，使 (3) 与[零点计数](3-12-return-counting.md#count)前两项一致的条件是 $2\gamma+\log4+\Delta_\beta(4c)=0$。对每个固定 $\beta$ 有唯一正解。$c=0$ 时把 $k-(1-\beta)$ 与 $k+(1-\beta)$ 的倒数配对，由凸性知 $\Delta_\beta(0)\ge0$。此后差级数连续严格递减，减去 $c=0$ 时的值，逐项取极限可见其趋于负无穷。这个校准只使用两项主部。

<a id="test"></a>

## 二　返回角怎样进入平方根相位

固定 $\lambda>1$，取非负非零光滑 $w$，支撑紧含于 $(1,\sqrt\lambda)$。记 $\mathrm e(u)=\exp(2\pi i u)$，$q(u)=\sqrt u\,w(u)$，$J=\int q(u)\,du$。设 $t>0$，取 $\alpha=2\sqrt t$。定义
$$
\begin{aligned}
Z_{\theta,R}(\alpha)&=
\sqrt\alpha\,\mathrm e(-1/8)R^{-3/2}
\sum_\omega w\!\left(\frac{\sqrt{\omega/\kappa}}R\right)
\mathrm e(-\alpha\sqrt{\omega/\kappa}),\\
B_m(f)&=\lim_{N\to\infty}\frac1N\sum_{j\le N}\mathrm e(-f v_j),\\
A_\theta(t)&=\sum_{h\ge1}\cos(h\theta)\,B_m(t/h).
\end{aligned}
\tag{7}
$$
首行只使用实际频率，不需要预先知道每条谱线来自哪一组。

**定理 12.182（交换返回的谐波展开）。** 若每个正 $f$ 的 $B_m(f)$ 存在，则 (7) 的级数绝对收敛，且
$$
\boxed{\qquad \lim_{R\to\infty}Z_{\theta,R}(2\sqrt t)=2J A_\theta(t).\qquad}
\tag{8}
$$

**证明第一步，缩放与小频率。** 把实际谱换成参考谱，在测试权支撑附近，每项未归一化的改变量为 $O(1/R)$。总和归一化后为 $O(R^{-1/2}\log R)$。对星号谱 $v_jr_l$，应取
$$
R'=\sqrt2 R,\qquad \alpha'=\alpha/\sqrt2,\qquad
(\alpha')^2/2=t .
$$
星号谱有两份，归一化因子 $\sqrt{\alpha'}(R')^{-3/2}$ 恰为原来的一半。因此两个参考测试完全相等。

由[定理 12.163 式 (9) 及其后的截断论证](3-12-graph-trace.md#test)，即使速度 $s_j$ 的普通平均未必存在，其前 $N$ 个指数平均与 $\mathbf1_{f\in\mathbb Z}$ 的差的模的上极限仍为 $O(f^2)$。在 (6) 中取 $F(s)=\mathrm e(-fs)$，第一项平均后趋零，第二项为 $O(f^2)$。故
$$
|B_m(f)-\mathbf1_{f\in\mathbb Z}|\ll f^2 .
\tag{9}
$$
这就给出绝对收敛。对任意固定光滑紧支撑权 $q_1$，分部求和与 $v_j=j+O(1)$ 还给出
$$
Y^{-1}\sum_j q_1(v_j/Y)\,\mathrm e(-f v_j)
\longrightarrow B_m(f)\int q_1(u)\,du .
\tag{10}
$$

**第二步，移位格的驻相。** 以下用 $P=R'$、$\xi=\alpha'$，令
$$
Q_P(s)=\sum_{l\in\mathbb Z} w(\sqrt{s r_l}/P)\,\mathrm e(-\xi\sqrt{s r_l}).
$$
对固定充分大的 $A$，在 $v_1\le s\le 2AP$ 上令 $\rho=s/P$。先将 $r_l$ 换成 $|2l+\beta|$，与[引理 12.152](3-12-origin-resonance.md#stationary)一样，振荡和的误差为 $O_A(1)$。正半轴上的两列格点是 $2k+\beta$ 和 $2k+2-\beta$，$k\ge0$。将被加函数在负半轴置零，分别作步长二的 Poisson 求和。两格的第 $h$ 个相因子相加为 $2\cos(h\pi\beta)$。其余积分相同，换元后相位为 $P(hu^2/(2\rho)-\xi u)$，驻点在 $u=\xi\rho/h$。用同一引理中的二次相位公式，得到
$$
Q_P(s)=2\mathrm e(1/8)\sqrt P
\sum_{h\ge1}\cos(h\theta)
\frac{\xi\sqrt\rho}{h^{3/2}}w(\xi\rho/h)\,
\mathrm e(-t s/h)+O_A(1).
\tag{11}
$$
$h=0$ 的项分部积分三次，负 $h$ 的驻点离开支撑。各非零项的驻相余项总和为 $O(\sqrt{\rho/P}\sum_{h\ne0}|h|^{-3/2})$，故误差对所取 $s$ 一致。

**第三步，大速度的尾部。** 记 $F(s)=(1-\chi(s/(AP)))Q_P(s)$。在两列移位格上分别作[§12.52 式 (10)–(11)](3-12-graph-trace.md#test)的二阶导数估计，得到
$$
|F^{(j)}(s)|\ll\sqrt P\left(\frac P{\max(AP,s)}\right)^j,\quad
j=0,1,2,\qquad
\left|\sum_i F(i)\right|\ll P\log P .
$$
具体地，$K_0=P^2/s\le\sqrt P$ 时直接计项，否则每列的二阶相位导数绝对值与 $P/K_0^2$ 同阶。起点平移不改变导数阶数。最后一式固定 $r_l\ll P/A$ 后对整数 $i$ 用一阶差分，导数与 $r_l/P$ 同阶且小于 $1/2$，故每列贡献 $O(P/r_l)$。常数可独立于足够大的 $A$。

再从整数格用引理 12.162 的投影比较换至 $s_j$，由 (6) 换至 $v_j$。二阶界求和为 $O(P^{3/2}/A)$。因 $F$ 在 $s\gg P^2$ 时为零，一阶界分别乘 $b_i$ 及 $1/n$ 后求和均为 $O(\sqrt P\log P)$。所以
$$
\left|\sum_j F(v_j)\right|\ll P^{3/2}/A+P\log P .
\tag{12}
$$

对低段在 (11) 中乘 $\chi(s/(AP))$ 后求和。固定 $A$ 的余项在归一化后趋零。令 $Y=P/\xi$，每个 $h$ 的归一化和含因子 $1/(hY)$，在尺度 $hY$ 上用 (10)，权为 $q_1(u)=q(u)\chi(hu/(\xi A))$。归一化主项的极限恰为
$$
2\sum_{h\ge1}\cos(h\theta)\, B_m(t/h)
\int q(u)\chi(hu/(\xi A))\,du .
$$
固定 $A$ 时只有有限项。由 (9) 可令 $A\to\infty$，由 (12) 剩余部分趋零，得 (8)。$\square$

<a id="omega"></a>

## 三　单个非零测试足以排除对数余项

**推论 12.183（正负两向的计数偏差）。** 在定理 12.182 的假设下，若某个 $t>0$ 使 $A_\theta(t)\ne0$，则对每个固定 $\lambda>1$ 和所有充分大的 $X$，
$$
\frac1X\int_X^{\lambda X}(E_\theta(x))_\pm\,dx\gg X^{1/4},\qquad
\frac1X\int_X^{\lambda X}|E_\theta(x)|^2\,dx\gg X^{1/2}.
\tag{13}
$$
这里 $(u)_\pm=\max(\pm u,0)$，两种符号分别成立。

**证明。** 在未归一化的和上作 Stieltjes 分部积分。[推论 12.164](3-12-graph-trace.md#small)的论证只需要 (3)、(4) 与非零归一化极限。具体地，主部对光滑振荡权反复分部积分后可忽略。权函数导数项由 (3) 至多为 $O(R)$，故 $\int w(y/R)|E_\theta(y^2)|\,dy\gg R^{3/2}$。由 (4)，其中正负两部分各有同阶下界。取 $R=\sqrt X$ 并令 $x=y^2$ 即得第一式，第二式由 Cauchy–Schwarz 得到。$\square$

[§12.61　交换后能否读出两层筛](3-12-mixed-signal.md#signal) · [§12.62　交汇位置与任意固定扭角](3-12-mixed-decode.md#angle) · [§11.18　复算](3-11-mixed.md#figure)
