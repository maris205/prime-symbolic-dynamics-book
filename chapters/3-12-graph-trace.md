# 第十二章 §12.52　从成对抵消到跨距离的谱平均

[§12.47](3-12-origin-resonance.md#stationary) 的求和把两个相邻速度放在一起，利用一阶位移相消，才控制住了大距离的尾部。一个距离若同时连向许多位置，就没有指定的伙伴了。这时可以固定一个距离，观察它在全部速度本征向量上的投影。对这些投影取平均，一阶位移仍然很小。

<a id="trace"></a>

## 一　投影权重和不带相位的平均

采用[§12.51](3-12-graph-operator.md#operator)的假设。$D e_i=i e_i$，$K$ 有界自伴且对角为零，$D+K\ge\delta D$，其中 $\delta>0$。令
$$
S=D+V,\qquad V=-K+C,\qquad C=K(D+K)^{-1}K,\qquad L=\|V\|.
$$
$S$ 的正本征值按非降序计重数记为 $s_j$，取相应的标准正交基 $u_j$。于是 $|s_j-j|\le L$，$C$ 正且紧。下文取 $\varepsilon,c>0$，取有界线性势 $By$，$B\ge0$（含零势），先计反周期第一阶符号奇空间的正频率，含重数。写
$$
\begin{aligned}
\kappa&=2\pi\sqrt\varepsilon,\qquad r_k=\sqrt{k^2+c/\pi^2},\quad k=1,3,5,\ldots,\\
M(x)&=x\big(\log x+2\gamma+\log2+\Delta(c)-1\big),\\
E(x)&=N(\kappa x)-M(x),\qquad E_\pm(x)=\max(\pm E(x),0).
\end{aligned}
\tag{1}
$$
自由频率为 $\kappa s_j r_k$，每个标签计两次。$\Delta(c)$ 见[§12.37](3-12-crt-counting.md#global)。

**引理 12.162（谱权重的二阶矩和平滑平均）。** 令 $P_{ij}=|\langle e_i,u_j\rangle|^2$，$b_i=\langle C e_i,e_i\rangle$。则
$$
\begin{aligned}
\sum_j P_{ij}(s_j-i)&=b_i\ge0,\qquad
\sum_{i\le n} b_i\ll_{K,\delta}\log(2+n),\\
\sum_j P_{ij}(s_j-i)^2&=\|V e_i\|^2,\qquad
\sum_i P_{ij}(s_j-i)^2=\|V u_j\|^2 .
\end{aligned}
\tag{2}
$$
对任意紧支于 $(0,\infty)$ 的光滑实函数 $w$，有
$$
\int_0^\infty w(y/R)E(y^2)\,dy=O(R\log R).
\tag{3}
$$

**证明。** 每行每列的 $P$ 之和都为一。对 $(S-i)e_i$ 和 $(D-s_j)u_j$ 分别作正交展开，得到 (2) 中的矩公式。又由正算子逆序关系，
$$
\sum_{i\le n}b_i\le\delta^{-1}\sum_{l\ge1}\frac1l
\sum_{i\le n}|\langle K e_i,e_l\rangle|^2
\le\delta^{-1}\|K\|^2\left(\sum_{l\le n}l^{-1}+1\right).
$$
最后一步对 $l\le n$ 逐行作界，对 $l>n$ 用 $1/l\le1/n$ 再逐列作界。

记 $f$ 为 $(0,\infty)$ 上的二次连续可微函数，要求它有紧支撑，或在无穷远满足 $f(s)=O(1/s)$、$f'(s)=O(1/s^2)$，常数可依赖固定的测试尺度。设 $|f''(s)|\le A(s)$，其中 $A$ 非负、非增且 $\sum_i(A(i)+A(s_i))$ 有限。对每个 $i$ 从 $i$ 到 $s_j$ 作 Taylor 展开，以 $P_{ij}$ 加权，余项系数不超过 $(A(i)+A(s_j))/2$。用 (2) 得
$$
\left|\sum_j\big(f(s_j)-f(j)\big)-\sum_i b_i f'(i)\right|
\le \tfrac12 L^2\sum_i\big(A(i)+A(s_i)\big).
\tag{4}
$$
这里对紧支撑函数直接成立。下文也用于固定 $R$ 下无穷远处满足 $f(s)=O_R(1/s)$、$f'(s)=O_R(1/s^2)$ 的函数。为核对换序，令 $m_n=\sum_{i\le n<j}P_{ij}=\sum_{j\le n<i}P_{ij}$。若 $i\le n-2L$，第一块中 $s_j-i\ge(n+1-i)/2$，故该行的贡献至多为 $4L^2/(n+1-i)^2$。其余行各至多为一，故 $m_n=O_L(1)$。前 $n$ 行的加权和与前 $n$ 个本征值的和之差，在 $j>n$ 或 $n/2<j\le n$ 的交叉项上是 $O_{R,L}(1/n)$。在 $j\le n/2$ 且 $i>n$ 时，每列交叉质量由 (2) 至多为 $O_L(n^{-2})$，合计亦趋零。这证明了 (4) 中所需的截断极限。

令 $G(x)=\int_{\sqrt x}^{\infty}w(u)\,du$，$A_G=\int_0^\infty G(x)\,dx$。按[引理 12.151](3-12-origin-resonance.md#smooth)，整数速度的 (3) 左边为 $O(R)$。谱计数的积分等于 $R\sum_\omega G(\omega/(\kappa R^2))$。有界势只改变有序能量一个有界量，在权重变化处对应频率位移 $O(R^{-2})$，涉及 $O(R^2\log R)$ 个标签，故除去势引起的积分误差为 $O(R^{-1}\log R)$。

对自由谱令
$$
g(s)=2\sum_k G(s r_k/R^2)-R^2 A_G/s .
$$
由上一节的 $\sum_j(1/s_j-1/j)=0$，比较两个谱只需求 $R\sum_j(g(s_j)-g(j))$。$s\le 3R$ 时，[中点求和式](3-12-origin-resonance.md#smooth)给出 $g(s)=O(s/R^2)$。取固定光滑非增函数 $\chi$，在 $[0,1]$ 上为一，在 $[2,\infty)$ 上为零。低段 $\chi(s/R)g(s)$ 在两谱上各自的绝对和均为 $O(1)$。对高段 $f(s)=(1-\chi(s/R))g(s)$，直接求导得
$$
|f^{(j)}(s)|\ll \frac{R^2}{\max(R,s)^{j+1}},\qquad j=0,1,2.
$$
这是因为和中有效项数至多为 $O(R^2/s)$，每次求导带来 $O(1/s)$。将二阶界代入 (4)，右侧为 $O(1)$。一阶项在 $i\le R$ 为零，在 $i>R$ 按二倍区间用 (2)，合计 $O(\log R)$。乘回 $R$ 即得 (3)。$\square$

<a id="test"></a>

## 二　用速度的 Fourier 平均检测谱计数

写 $\mathrm e(x)=\exp(2\pi i x)$。给定 $\lambda>1$，取非负非零的光滑函数 $w$，支撑紧含于 $(1,\sqrt\lambda)$。取 $t>0$，令 $\alpha=\sqrt{2t}$，$R=\alpha Y$。定义
$$
\begin{aligned}
q(u)&=\sqrt u\,w(u),\qquad J=\int_0^\infty q(u)\,du,\\
F(f,Y)&=\frac1Y\sum_j q(s_j/Y)\,\mathrm e(-f s_j),\\
Z_R(\alpha)&=\sum_\omega w\!\left(\frac{\sqrt{\omega/\kappa}}R\right)
                    \mathrm e(-\alpha\sqrt{\omega/\kappa}),\\
Z(t,Y)&=\sqrt\alpha\,\mathrm e(-1/8)R^{-3/2} Z_R(\alpha).
\end{aligned}
\tag{5}
$$
这里 $q(u)$ 是测试权，$f$ 是速度变量的 Fourier 频率。$\omega$ 遍历全部计重数的频率。记
$$
\eta_2=\limsup_{n\to\infty}\frac1n\sum_{i\le n}\|K e_i\|^2,\qquad
\kappa_\infty=\limsup_{i\to\infty}\|K e_i\|^2 .
$$

**定理 12.163（带权谐波展开）。** 对任意固定 $f>0$，
$$
\limsup_{Y\to\infty}
\left|F(f,Y)-J\mathbf1_{f\in\mathbb Z}\right|
\le 2\pi^2 f^2 J\,\kappa_\infty .
\tag{6}
$$
对固定 $t>0$ 和所有充分大的整数 $H$，
$$
\limsup_{Y\to\infty}
\left|Z(t,Y)-2\sum_{h=1}^H(-1)^h F(t/h,hY)\right|
\ll_{t,w,K,\delta,c,\varepsilon} H^{-1}.
\tag{7}
$$
若对每个 $f>0$ 存在
$$
B(f)=\lim_{n\to\infty}\frac1n\sum_{j\le n}\mathrm e(-f s_j),
$$
则
$$
\boxed{\quad
|B(f)-\mathbf1_{f\in\mathbb Z}|\le2\pi^2 f^2\eta_2,\qquad
\lim_{Y\to\infty}Z(t,Y)=2J\sum_{h\ge1}(-1)^h B(t/h).
\quad}
\tag{8}
$$
右端绝对收敛。

**证明第一步，速度的低频界。** 将 $F$ 的每个求和项按 $P_{ij}$ 展开。把 $q(s_j/Y)$ 换成 $q(i/Y)$ 的代价为 $O(1/Y)$。事实上只有 $i$ 或 $s_j$ 落入放大后的支撑时才有差异，这两组分别只有 $O(Y)$ 行或列。每行每列的位移绝对值平均由 (2) 至多为 $L$，再乘 $q$ 的 Lipschitz 常数及 $Y^{-2}$ 即得。指数项由 (2) 满足
$$
\left|\sum_jP_{ij}\mathrm e(-f s_j)
-\mathrm e(-f i)(1-2\pi\mathrm{i} f b_i)\right|
\le 2\pi^2 f^2\|V e_i\|^2 .
\tag{9}
$$
因为 $C$ 紧，$b_i\to0$ 且 $\|V e_i\|^2=\|K e_i\|^2+o(1)$。对整数格上的指数求几何和并作分部求和，整数频率留下 $J$，其余趋零。加权平均 (9) 就得到 (6)。若使用前 $n$ 项的普通平均，由 (4) 证明中的交叉质量界，两种截断相差至多 $2m_n/n=O_L(1/n)$。对 (9) 直接平均，得到 (8) 的第一式，即使平均没有极限也有对应的上极限误差界。

**第二步，大速度尾部。** 对单个速度写
$$
Q_R(s)=\sum_k w(\sqrt{s r_k}/R)\mathrm e(-\alpha\sqrt{s r_k}).
$$
取 $A$ 为充分大的固定常数，对 $f_R(s)=(1-\chi(s/(AR)))Q_R(s)$，有
$$
|f_R^{(j)}(s)|\ll_{\alpha,w,c}\sqrt R
\left(\frac R{\max(AR,s)}\right)^j,\qquad j=0,1,2 .
\tag{10}
$$
对 $s\ge AR$，沿用[引理 12.152 式 (8)](3-12-origin-resonance.md#stationary)的二阶导数估计。具体地，令 $K_0=R^2/s$。$K_0\le\sqrt R$ 时直接计项，反之相位二阶导数绝对值与 $R/K_0^2$ 同阶，沿奇数的和为 $O(\sqrt R+K_0/\sqrt R)$。对 $s$ 求导后的振幅和它沿 $k$ 的总变差都是 $O((R/s)^j)$。光滑截断的导数还小一个 $R$ 的因子。常数可取为与 $A$ 无关。

在 (4) 中使用 (10) 的二阶界，余项为 $O(R^{3/2}/A)$。一阶项由 (2)、$f_R$ 的支撑上限 $O(R^2)$ 和 (10) 至多为 $O(\sqrt R\log R)$。最后在整数格上，固定 $k$ 后 $\alpha\sqrt{i r_k}$ 的一阶导数单调，在有效段上与 $r_k/R$ 同阶且小于 $1/2$。同[整数速度的尾部估计](3-12-origin-resonance.md#stationary)，权的总变差有界，故每个 $k\ll R/A$ 贡献 $O(R/r_k)$。综上，
$$
\left|\sum_j f_R(s_j)\right|\ll R^{3/2}/A+R\log R .
\tag{11}
$$

**第三步，保留有限个谐波。** 势在相位坐标上造成 $O(R^{-3})$ 位移，故 $Z_R(\alpha)$ 与 $2\sum_jQ_R(s_j)$ 之差为 $O(R^{-1}\log R)$。在 $s\le2AR$ 处，令 $\rho=s/R$。按[§12.49 的驻相计算](3-12-origin-universal.md#tests)，
$$
Q_R(s)=\mathrm e(1/8)\sqrt R\sum_{h\ge1}
(-1)^h\frac{\alpha\sqrt\rho}{h^{3/2}}w(\alpha\rho/h)
\,\mathrm e(-t s/h)+O_{A,\alpha,w,c,K}(1).
$$
这里速度下界取 $s_1>0$ 即可。乘上 $\chi(s/(AR))$ 求和并归一化，误差趋零。以 $R=\alpha Y$ 代入，主项为
$$
2\sum_{h\ge1}(-1)^h\frac1{hY}
\sum_j\chi(s_j/(AR))\,q(s_j/(hY))\,\mathrm e(-t s_j/h).
$$
现在取 $A=H/(2\alpha)$。$h>H$ 时支撑为空，$h\le H/(2\sqrt\lambda)$ 时 $\chi$ 恒为一。对其余 $h\le H$，欲去掉截断，只需对权 $q(u)(1-\chi(hu/(\alpha A)))$ 用 (6)。它非负、积分不超过 $J$，且 $H$ 充分大时这些 $h$ 都满足 $0<t/h<1$。因此取 $Y\to\infty$ 后的总误差为 $O(\sum_{h>H/(2\sqrt\lambda)} h^{-2})=O(1/H)$。连同 (11) 得 (7)。

若 $B(f)$ 存在，因 $s_j=j+O(1)$，$q(s_j/Y)$ 换成 $q(j/Y)$ 的代价为 $O(1/Y)$。由分部求和得 $F(f,Y)\to J B(f)$。对固定 $H$ 先取 $Y\to\infty$，再由 (8) 的第一式对 $h>t$ 作绝对求和并令 $H\to\infty$，即得第二式。$\square$

<a id="small"></a>

## 三　哪一种耦合一定留下共振

**推论 12.164（非零判据及小强度范围）。** 若对某个 $t>0$ 有 $\liminf_{Y\to\infty}|Z(t,Y)|>0$，则对该测试所用的 $\lambda$，当 $X$ 充分大时，
$$
\frac1X\int_X^{\lambda X}E_\pm(x)\,dx\gg X^{1/4},
\qquad
\frac1X\int_X^{\lambda X}|E(x)|^2\,dx\gg X^{1/2}.
\tag{12}
$$
下列任一条件都保证对**每个**固定 $\lambda>1$ 成立。

1. 所有 $B(f)$ 存在，且某个 $t>0$ 使 $\sum_{h\ge1}(-1)^h B(t/h)\ne0$。
2. $\kappa_\infty<3/\pi^4$，无须假设 $B(f)$ 存在。特别地，$\|K\|<\sqrt3/\pi^2$ 就足够。
3. $\eta_2<3/\pi^4$，并且以下两项至少有一项成立。所有 $B(f)$ 都存在，或者定义 $\eta_2$ 的列均方平均本身收敛。

**证明。** 第一种条件由 (8) 给出非零极限。对第二种取 $t=1$，整数速度的基准值只有 $h=1$ 留下 $-2J$。由 (6)–(7) 及 $\sum_{h\ge1}h^{-2}=\pi^2/6$，
$$
\limsup_{Y\to\infty}|Z(1,Y)+2J|
\le 4\pi^2 J\,\kappa_\infty\sum_{h\ge1}h^{-2}
=\frac{2\pi^4}{3}J\,\kappa_\infty<2J .
$$
第三种中，若所有 $B(f)$ 存在，用 (8) 的第一式替代 (6) 即可。若列均方平均本身收敛，由分部求和有
$$
\frac1Y\sum_i q(i/Y)\|K e_i\|^2\longrightarrow J\eta_2 .
$$
因此在 (9) 后的加权平均中可把 $\kappa_\infty$ 换成 $\eta_2$，再次得到非零下界。

非零下界给出 $|Z_R(\alpha)|\gg R^{3/2}$。按[推论 12.154](3-12-origin-resonance.md#omega)作 Stieltjes 分部积分，利用 $E(y^2)=O(R)$，得
$$
Z_R(\alpha)=2\pi i\alpha\int_0^\infty
w(y/R)\mathrm e(-\alpha y)E(y^2)\,dy+O(R).
$$
所以以 $w$ 为权的绝对值积分至少为常数倍的 $R^{3/2}$。由 (3)，带符号积分为 $O(R\log R)=o(R^{3/2})$。因此正负部分各自的加权积分都有同阶下界。令 $x=y^2$、$R=\sqrt X$ 即得 (12) 的第一式，第二式由 Cauchy–Schwarz 得出。这个论证对单个足够大的 $Y$ 也适用，只要该点满足 $|Z(t,Y)|\ge c_0>0$，所得频段起点就是 $X=2tY^2$。$\square$

**基准图的直接检验。** 在[§12.51 的 $q^{-2}$ 权重](3-12-graph-operator.md#weights)下，一个顶点在每一层至多有两个邻点，各层边长不同。因此
$$
\|K e_i\|^2\le 2\sum_{m\ge3,\ m\ \mathrm{奇}}\frac1{m^4}
\le\frac2{3^4}+\frac2{5^4}+\int_5^\infty x^{-4}\,dx
<3(7/22)^4<3/\pi^4 .
$$
故仅用第二种条件就可检验该图。在每层保持原边长、把每条边的权重模分别减小时，这个上界仍然有效。

由[自由计数的缩放](3-12-crt-doublets.md#remaining)，对四分之一圈返回也可使用上述结论，需要取相应的两项主部。加回有界势时，区间内计数改变量的绝对值积分为 $O(\log X)$，不会改变 (12) 的下界。

[§12.53　周期逼近](3-12-graph-periods.md#periods) · [§12.55　不要求 Fourier 平均存在的情形](3-12-graph-sparse.md#sparse) · [§11.17　图与复算](3-11-graph.md#checks)
