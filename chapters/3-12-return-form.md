# 第十二章 §12.32　从两层筛的均方差到紧预解式

[§12.29](3-12-sieve-generator.md#spectrum) 的后缀翻号算子 $\mathcal A$ 在守恒量以外有整段连续谱。能否在同一个概率空间中加入跨层耦合，让有限能量以下只剩有限多个独立方向？

有两处困难。固定一种距离，观测仍可在窗口内部任意快地振荡。固定位置轮廓，点对距离又可以任意大。只在端点规定怎样返回，无法控制这两种自由度。下面给出一族模型，分别找出两种限制所需的条件，再处理同时观测任意多个点对的问题。

<a id="increment"></a>

## 一　真正的两层更新给出什么

固定 $\tau>0$，令 $y=x/\tau\in[0,1)$。在[定理 12.67](3-12-coupled-sieves.md#power) 中由 $z$ 筛到 $z^\alpha$，取 $\alpha>1$、$p=\alpha^{-2}$。两层各取自己坐标中长度 $\tau$ 的窗。单点空间指一条带标记的点对所处的空间，写成
$$
h=L^2(\nu),\qquad
\nu(dy,\{d\},\{s\})=\tfrac12\tau\sigma(d)\,dy,
\qquad d=1,2,\ldots,\quad s=\pm1 .
\tag{1}
$$
$d$ 是奇数格上两端的距离，原整数距离为 $2d$。始终用 $p$ 表示跨层保留率。记 $h_d$ 为固定距离的分量，其范数平方已含 $\tau\sigma(d)$。在一层的 Poisson 构型 $\eta$ 上，令
$$
I_1(f)=\int f\,(d\eta-d\nu),\qquad
\mathbb E\,\overline{I_1(f)}I_1(g)=\langle f,g\rangle_h .
$$
先对有限支撑简单函数由独立计数证明等距，再延拓到 $h$。像空间称为第一阶 Poisson 混沌。与[条件 Walsh 分解](3-12-sieve-generator.md#spectrum)中的符号次数不同，这里的一阶也含不看符号的计数波动。

**命题 12.102（跨层差的精确二次型）。** 记 $P_+f(y,d,s)=(f(y,d,+1)+f(y,d,-1))/2$。在上述两层联合极限中，
$$
\begin{aligned}
\mathbb E[I_1^{\rm new}(f)\mid\eta_{\rm old}]&=I_1^{\rm old}(C_p f),&
(C_p f)(y,d,s)&=p(P_+f)(py,d,s),\\
(C_p^* f)(y,d,s)&=\mathbf1_{y<p}(P_+ f)(y/p,d,s),&
D_p&=I-\tfrac12(C_p+C_p^*).
\end{aligned}
\tag{2}
$$
相应地，
$$
\boxed{\quad
\tfrac12\mathbb E|I_1^{\rm new}(f)-I_1^{\rm old}(f)|^2
=\langle f,D_p f\rangle,\qquad
(1-\sqrt p)I\le D_p\le(1+\sqrt p)I .
\quad}
\tag{3}
$$

**证明。** 在旧坐标上先看 $[0,1/p)$。其中 $[0,1)$ 内每条边以概率 $p$ 保留，位置缩成 $py$，标记独立重抽。剩余区间的边独立于旧小窗，补偿后条件均值为零。这样既补足了新窗，也给出 (2) 第一行。对换元 $v=py$ 计算内积即得伴随。特别是
$$
\|C_p f\|^2=p\|\mathbf1_{y<p}P_+f\|^2\le p\|f\|^2 .
$$
等号可在支撑于 $[0,p)$ 的非零偶分量上取得。两窗边缘分布相同，展开差的平方并取实部便得 (3)。有限距离上的计算由等距延拓至全部距离。$\square$

注意 $D_p$ 在符号奇分量 $f(y,d,s)=s\,g_d(y)$ 上恰为 $I$。在符号偶分量上，$D_p$ 把不同位置联系起来。例如常数轮廓的跨层差能量是其平方范数的 $1-p$ 倍。后文将看到这一区别可以从观测中测出。

<a id="boundary"></a>

## 二　给位置和距离分别规定代价

取交换矩阵 $S(v_+,v_-)=(v_-,v_+)$。把右端与左端接合时交换标记，走过两窗后标记复原。对每种距离先要求
$$
f_d\in H^1([0,1];\mathbb C^2),\qquad f_d(1)=S f_d(0).
\tag{4}
$$
这是对临界窗的**返回假设**。[完整奇数轮](2-6-primorial-phase.md)走完一轮有偶数次翻转，临界窗也没有固定的翻转奇偶。取 (4) 是为了研究一次换号返回会产生怎样的谱。将 $S$ 换成恒等矩阵仍能得到下面的紧性结论。

给定有限实数 $a_d>0,\ w_d\ge0$，定义
$$
q(f)=\sum_{d\ge1}\big(a_d\|f'_d\|_{h_d}^2+
 w_d\langle f_d,D_p f_d\rangle_{h_d}\big).
\tag{5}
$$
型域为 $h$ 中满足 (4) 且上式有限的全部向量。导数对 $y$ 取。第二项是在两层用相同的加权观测 $\sqrt{w_d} f_d$ 所得的半均方差，由 (3) 及各距离的正交性可知。第一项可由移动窗口内的观测得到。按 (4) 延拓，记 $R_h$ 为平移 $h$，则对每个固定 $d$，
$$
\lim_{h\to0}h^{-2}\mathbb E|I_1(R_h f_d)-I_1(f_d)|^2=\|f'_d\|_{h_d}^2 .
$$
等距后这是 $H^1$ 函数的差商极限，可在周期与反周期 Fourier 基中用支配收敛验证。由此得到两个可测的均方差。把它们相加作为能量以及怎样加权，仍需另作选择。

**定理 12.103（单点紧性判据）。** (5) 是稠定、闭、非负二次型。其自伴算子 $L$ 逐距离作用为
$$
L_d=-a_d\partial_y^2+w_dD_p,\qquad
\mathcal D(L_d)=\{f_d\in H^2:f_d(1)=Sf_d(0),\
                     f'_d(1)=Sf'_d(0)\}.
\tag{6}
$$
直和域要求每个分量在相应算子域且 $\sum_d\|L_d f_d\|^2<\infty$。有
$$
(L+I)^{-1}\ \text{紧}\quad\Longleftrightarrow\quad w_d\longrightarrow\infty .
\tag{7}
$$
在紧性成立时，$L$ 具有严格正下界当且仅当每个 $w_d>0$。

**证明。** 各分量上拆成 $S$ 的两个特征方向。偶方向用 $e^{2\pi i n y}$，奇方向用 $e^{(2n+1)\pi i y}$，$n\in\mathbb Z$。自由二阶算子在这两组基上分别乘 $a_d(2\pi n)^2$ 与 $a_d((2n+1)\pi)^2$，故自伴且预解式紧。积分分部时端值按 (4) 配对，端导也须同样配对才消去边界项。每个固定 $d$ 上的 $w_dD_p$ 是有界自伴扰动，预解式恒等式保持紧性。有限距离、有限 Fourier 和稠密。各块的闭型按平方和作直和仍闭，逐块测试其关联算子即得 (6)。

由 (3)，第 $d$ 块在 $-1$ 处的预解式范数至多为 $(1+(1-\sqrt p)w_d)^{-1}$。当 $w_d\to\infty$ 时，可在算子范数下截为有限个紧块。若沿无穷多个 $d$ 有 $w_d\le M$，每个这样的块都可取归一化的偶常数向量，其 Rayleigh 商为 $(1-p)w_d\le M$。各块最低特征值便给出无穷多个有界能量方向。最后，任一个 $w_d=0$ 都留下偶常数零模。反之正权趋于无穷时下确界严格为正，代入 (3) 即可。$\square$

这里的 $a_d$ 不必趋于无穷。若允许某个 $a_d=0$，该块的自然闭包只有有界的跨层项。即使预先要求两个端点附近为零，仍可在窗内取无穷个正交的低能方向。故只给旧算子加有界跨层差与端点条件，无法获得紧预解式。

<a id="fock"></a>

## 三　把单点构造放回全部构型

原空间为 $\mathscr H=L^2(\mathbb P)$，$\mathbb P$ 是 (1) 的 Poisson 律。在下述等距中，$h^{\odot m}$ 表示对称张量幂，零次幂为常数直线，
$$
\mathscr H\simeq\bigoplus_{m\ge0}h^{\odot m},\qquad
\mathcal E(f)=e^{-\int f\,d\nu}\prod_{z\in\eta}(1+f(z))
\ \longleftrightarrow\
\bigoplus_{m\ge0}\frac{f^{\otimes m}}{\sqrt{m!}} .
\tag{8}
$$
这里先取支撑集测度有限、模小于一的简单函数。参见 [Last 与 Penrose，第 18 章](https://stoch.math.kit.edu/img/Last/lastpenrose2017.pdf#page=199)。本节给出所用归一化的直接验证。

两侧内积均为 $\exp\langle f,g\rangle_h$，左侧由不交集上的 Poisson 生成函数得到。若左侧某个向量与这些函数都正交，对任意两两不交、测度有限的 $A_j$，其共轭乘 $\prod_j z_j^{\eta(A_j)}$ 的期望在全体 $z_j$ 靠近一时为零。由 Cauchy–Schwarz 与 Poisson 指数矩，这是整函数，所有系数都为零。按有限组计数取值的柱函数稠密，原向量为零。右侧用 $tf$ 展开并逐次极化即得全性。一次项正是 $I_1(f)$。

令 $u_r$ 在单点位置 $\tau y>r$ 时交换标记。旧更新在 (8) 下是 $\bigoplus_m u_r^{\otimes m}$，这一点在 $\mathcal E(f)$ 上直接成立。故 $\mathcal A$ 保持各阶。特别是两个奇标记的衰减率为 $b\tau|y_1-y_2|$，不能当成两个独立衰减率之和。

对非负自伴 $L$ 定义 $d\Gamma(L)$，让它在每个 $m$ 阶上把 $L$ 作用于各坐标后相加，零阶取零。若 $L$ 有紧预解式，列其含重数的本征值为 $\ell_j$。在归一化的对称本征张量基中，基向量由有限支撑的占据数 $\mathbf n=(n_j)$ 标记，算子作用与域为
$$
E_{\mathbf n}=\sum_j n_j\ell_j,\qquad
(d\Gamma(L)v)_{\mathbf n}=E_{\mathbf n}v_{\mathbf n},\qquad
\sum_{\mathbf n}E_{\mathbf n}^2|v_{\mathbf n}|^2<\infty .
\tag{9}
$$
一般情形用各阶的联合谱积分给同一坐标和以自伴域，再取直和。

**定理 12.104（全空间的紧预解式）。** 对 $\varepsilon>0$ 令
$$
\boxed{\quad H_\varepsilon=\mathcal A+\varepsilon d\Gamma(L),
\qquad \mathcal D(H_\varepsilon)=\mathcal D(d\Gamma(L)).\quad}
\tag{10}
$$
它在原 $\mathscr H$ 上非负自伴。对 (5) 的交换返回，以下三项等价。

1. $H_\varepsilon$ 有紧预解式。
2. 单点算子 $L$ 有紧预解式且有严格正下界。
3. 每个 $w_d>0$ 且 $w_d\to\infty$。

成立时，常数是唯一的零方向，其余能量至少为 $\varepsilon(1-\sqrt p)\inf_d w_d$。

**证明。** $\mathcal A$ 是范数不超过 $b\tau$ 的有界非负自伴算子，故加上它不改自伴域。用第二预解式恒等式，紧性也可沿有界扰动双向传递。所用基本事实可参阅 [Teschl《量子力学的数学方法》第二、六章](https://www.mat.univie.ac.at/~gerald/ftp/book-schroe/)。

若第二项成立，(9) 中每个给定能量以下只有有限多个 $j$ 能被占据，每个占据数也有统一上界。故对角预解式能以有限秩逼近。反过来，$d\Gamma(L)$ 的紧性传给第一阶 $L$。若有单位零模 $v$，各阶 $v^{\otimes m}$ 构成无穷个正交零模，违反紧性。非负且有紧预解式的 $L$ 没有零模时有正下界。再用定理 12.103 得到等价性。常数被两项同时消去，正阶上直接用 (3)。$\square$

<a id="choice"></a>

## 四　一个可作定量检验的选择

下文取
$$
a_d=(2d)^2,\qquad w_d=c(2d)^2,\qquad c>0,\qquad B=b\tau .
\tag{11}
$$
默认 $c=1$。这相当于按原整数距离 $2d$ 放大一次观测，再比较它的位置差与跨层差。若取其他权重，紧性由定理 12.104 判断，特征值的计数律却会改变。旧筛并未指定 $c$、$\varepsilon$ 或 (11)。

**推论 12.105（两种观测对筛深的响应）。** 令 $F=\sum_i K_{d_i}s_i$、$J=\sum_i K_{d_i}^2$，沿用[定理 12.92](3-12-sieve-generator.md#measures) 的 $V=\sum_d\sigma(d)K_d^2$。$F$ 的谱测度与 $p$ 无关。旧守恒量 $J$ 的中心化部分则满足
$$
\langle J-\tau V,H_\varepsilon(J-\tau V)\rangle
=\varepsilon c(1-p)\tau\sum_d (2d)^2\sigma(d)K_d^4>0 .
\tag{12}
$$

**证明。** $F=I_1(sK_d)$ 位于第一阶的符号奇分量。$D_p=I$ 在该分量成立，且 $\mathcal A$、返回和位置导数平方都保持该分量。另一方面 $J-\tau V=I_1(K_d^2)$，为偶常数轮廓，导数与 $\mathcal A$ 的贡献均为零。用 (2) 对常数计算即得 (12)。[定理 12.82](3-12-kernel-tail.md#ratio) 给出指数尾和最终非零性，保证后一个向量在算子域中且右端严格为正。$\square$

这也给出区分两种模型的实验。在只翻后缀符号的极限过程中，$J$ 沿路径守恒。在 (10) 的新模型中，它的中心化相关在零时刻就有负斜率。两层筛给出 (3)，将这项用在每个张量坐标上是构造 (10) 时作出的额外假设。这里没有把两个不同筛深尺度的极限当作同一个过程。

[§12.33　离散谱怎样恢复连续谱](3-12-return-spectrum.md#limit) · [§12.34　计数与聚集](3-12-return-counting.md#count) · [§11.13　有限复算](3-11-return-spectrum.md)
