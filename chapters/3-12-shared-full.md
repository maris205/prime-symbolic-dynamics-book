# 第十二章 §12.42　保留全部素数层后，还有多少波动

现在让每行从 $3$ 起读取[同一张筛表](3-12-shared-hole.md#coding)。小素数反复命中多个距离。[上一节](3-12-shared-late.md#tail)里一行到 $T^2$ 还未命中的概率趋于 $1/16$，这里却趋于零。关键是把寻找活跃行的位置也随之移动。

<a id="full"></a>

## 一　先看结论

固定 $\varepsilon,c,B>0$，仍只统计第一阶符号奇分量的正频率，按重数计。令
$$
X=\frac{T}{2\pi\sqrt\varepsilon},\qquad
Y=T^2,\qquad
p=\prod_{3\le q\le Y}\left(1-\frac2q\right),\qquad
L=\frac{\sqrt{Xp}}{64}.
\tag{1}
$$
$q$ 始终表示奇素数。由 $1-2/q=(1-1/q)^2(1-1/(q-1)^2)$ 和[第二章的 Mertens 乘积](1-2-wheel-and-window.md)，$p\asymp(\log T)^{-2}$。记 $\mathcal F_Y$ 为至 $Y$ 为止全部孔位生成的信息。

**定理 12.135（全层共享的反集中界）。** 在均匀兼容平移下，无论自由计数 $A=N^0$ 还是加势计数 $A=N$，对充分大的 $T$ 和一切 $h\ge0$，
$$
\boxed{\quad
\sup_{x\in\mathbb R}\Pr\{A(T)\in[x,x+h]\}
\ll (1+h)\,\frac{(\log T)^{3/2}}{T^{1/4}},\qquad
\operatorname{Var}A(T)\gg\frac{\sqrt T}{(\log T)^3}.
\quad}
\tag{2}
$$
隐常数只依赖固定参数。即使把区间中心选在最有利的位置，对数宽的区间能接住的概率仍趋于零。

这个下界只用了前段一次都没命中的行。它们各自留下长度 $p$ 的参数区间。单行扫过的相位长度与 $Xp/d^2$ 同阶，因此把距离从 $\sqrt X$ 移到 $\sqrt{Xp}$ 附近，能重新扫过整圈。这段里有约 $\sqrt{Xp}$ 行，保留比例约 $p$，方差中便出现 $\sqrt X\,p^{3/2}$。下面验证两处可能出错的地方。首先，共享孔位能否让这些行集中消失。其次，留下的行能否改变两支相加后的整数计数。

<a id="survivors"></a>

## 二　筛后还能跨过门槛的行

取 $\mathcal D=[L,2L]\cap(2\mathbb Z+1)$，$M=\#\mathcal D$。每个 $d$ 对应一行 $n=(d+1)/2$，第二个位置为 $e=d+1$。令
$$
I_d=\prod_{3\le q\le Y}\mathbf1_{\{H_q\notin\{d,e\}\bmod q\}},
\qquad S_d=1+\frac X2\left(\frac1d+\frac1e\right).
\tag{3}
$$
称 $I_d=1$ 且 $\{S_d\}\in[1/6,5/6]$ 的行为好行。花括号取小数部分。

**引理 12.136（存留数与相位）。** 若 $G$ 为好行数，则
$$
\Pr\{G<Mp/12\}\ll \frac1{Lp^2}
\ll \frac{(\log T)^5}{\sqrt T}.
\tag{4}
$$

**证明。** 先估计 $H=\sum_{d\in\mathcal D}I_d$。其均值为 $Mp$。两行的位置差 $h=d'-d$ 给出
$$
\mathbb E I_d I_{d'}=K(h)
=\prod_{3\le q\le Y}
\left(1-\frac4q+
\frac{2\mathbf1_{q\mid h}+\mathbf1_{q\mid h-1}+\mathbf1_{q\mid h+1}}q\right).
\tag{5}
$$
每个因子数两个二元集合之并所遗漏的余类。$q=3$ 时先把整个因子合为 $\mathbf1_{3\mid h}/3$。其余因子展开时系数非负，系数之和为一。由中国剩余定理，$K$ 是若干 $\mathbf1_{h\equiv a\bmod m}$ 的非负线性组合，模数 $m$ 都是奇数，系数总和至多为一。整轮平均值为 $p^2$，因为每个局部因子的平均为 $(1-2/q)^2$。

固定 $d$，让 $d'$ 走过 $M$ 个连续奇数。任一余类出现次数与 $M/m$ 相差至多一，故 $\sum_{d'}K(d'-d)=Mp^2+O(1)$，误差绝对值至多一。再对 $d$ 求和，
$$
\operatorname{Var}H\le M .
\tag{6}
$$

再写 $\mathrm e(x)=\exp(2\pi i x)$，$Z=\sum_{d\in\mathcal D}I_d\,\mathrm e(S_d)$。设 $W=\prod_{3\le q\le Y}q$，$g(a)$ 是两个奇数 $2a+1,2a+3$ 都与 $W$ 互素的指标。于是 $I_d=g(t+d)$，是**同一个函数的平移**。在模 $W$ 上用平均归一化的 Fourier 系数，由正交性
$$
\mathbb E|Z|^2
=\sum_{r\bmod W}|\widehat g(r)|^2
\left|\sum_{d\in\mathcal D}\mathrm e(S_d+rd/W)\right|^2,\qquad
\sum_r|\widehat g(r)|^2=p .
\tag{7}
$$

这里给出所需的二阶导数估计。对任意实数 $\theta$，沿连续奇数 $d=d_0+2j$，相位 $F(j)=S_d+\theta d$ 满足 $F''\asymp X/L^3=:\lambda\to0$。故
$$
\left|\sum_{d\in\mathcal D}\mathrm e(S_d+\theta d)\right|
\ll L\sqrt\lambda+1/\sqrt\lambda\ll\sqrt{L/p}.
\tag{8}
$$
事实上，一阶差 $\Delta_j=F(j+1)-F(j)$ 单调，每步增加量与 $\lambda$ 同阶，经过 $O(1+L\lambda)$ 个单位带。每带中距整数小于 $\sqrt\lambda$ 的指标有 $O(1/\sqrt\lambda)$ 个。在余下连续段上写
$$
\mathrm e(F(j))=
\frac{\mathrm e(F(j+1))-\mathrm e(F(j))}{\mathrm e(\Delta_j)-1}.
$$
分母的倒数为 $-1/2-(i/2)\cot(\pi\Delta_j)$，其上确界范数与总变差都是 $O(1/\sqrt\lambda)$，求和分部即得每带同样的界。端点单独计入。这也证明了 (8) 对添加任意线性相位一致成立。

由 (7)–(8) 得 $\mathbb E|Z|^2\ll L$。坏相位处的余弦至少为 $1/2$，其余处至少为 $-1$，故 $3G\ge H-2\operatorname{Re}Z$。当 $H\ge Mp/2$ 且 $|Z|\le Mp/8$ 时便有 $G\ge Mp/12$。对两项分别用 (6) 与二阶矩界即得 (4)。$\square$

<a id="anti"></a>

## 三　给定前段之后的局部高斯律

令 $J=N^0(T)/2$，$m_Y=\mathbb E[J\mid\mathcal F_Y]$，$\sigma_Y^2=\operatorname{Var}(J\mid\mathcal F_Y)$，$\varphi(x)=\exp(-x^2/2)/\sqrt{2\pi}$。

**定理 12.137（后段的条件分布）。** 在 $G\ge Mp/12$ 的每个前段配置上，
$$
\sigma_Y^2\gg Lp,\qquad
\sup_{j\in\mathbb Z}
\left|\sigma_Y\Pr\{J=j\mid\mathcal F_Y\}
-\varphi\left(\frac{j-m_Y}{\sigma_Y}\right)\right|=o(1).
\tag{9}
$$
误差对这些配置一致。中心和尺度均依赖已知孔位。

**证明。** 先看好行。给定前段后，单行 $U_n$ 均匀于 $[0,p]$，所以 $v(1+v)=\beta_n U_n$ 定义的 $v$ 在 $[0,v_{\max}]$ 上有密度 $(1+2v)/(\beta_n p)\ge4/p$，且 $v_{\max}\ge p/20$。令 $\eta=X/(de)$，由 (1) 有 $64^2/5\le\eta p\le64^2$。忽略大小 $O_c(L/X)$ 的修正，单行贡献为
$$
\lfloor a(v)\rfloor+\lfloor b(v)\rfloor,\quad
a(v)=\tfrac12(1+X/d+\eta v),\quad
b(v)=\tfrac12(1+X/e-\eta v),\quad a+b=S_d .
\tag{10}
$$
这里修正作用在取整**之前**，来自把 $X/s$ 换成 $\sqrt{(X/s)^2-c/\pi^2}$，见[§12.38](3-12-crt-fluctuations.md#variance)。$a$ 在 $[0,p/20]$ 扫过的长度至少是 $\eta p/40>1$。故 $\{a\}$ 落在 $[0.05,0.10]$ 与 $[0.90,0.95]$ 各有至少 $\delta=8\cdot0.05/64^2$ 的条件概率。由好相位条件，在两个事件上 $a,b$ 距整数均至少 $0.05$。修正不影响取整，单行便分别给出 $\lfloor S_d\rfloor$ 和 $\lfloor S_d\rfloor-1$。

**换成独立后段。** [定理 12.131 的证明](3-12-shared-hole.md#comparison)给出至多 $K\ll\sqrt T$ 个活跃行，每行振幅一致有界，所有相关端点均为 $O(T)$。当 $q>Y$ 时这些端点模 $q$ 各不相同。按[§12.41 式 (7)](3-12-shared-late.md#tail)，把**全部活跃行**的后段替换为逐行独立的后段，总变差为 $O(K^2/Y)=O(T^{-1})$。任取两行单独比较时，总变差只有 $O(1/Y)$。

替换后记总和为 $J_*$，均值仍为 $m_Y$，方差记为 $s_*^2$。对每行减去其固定基值后，读数一致有界，故原来任意两行的条件协方差为 $O(1/Y)$。利用好行上的两个相邻值，
$$
\delta^2G\le s_*^2\ll K,\qquad
|\sigma_Y^2-s_*^2|\ll K^2/Y .
\tag{11}
$$

**格点反演。** 每个独立行贡献 $V$ 的中心化值有界。对固定 $u$，展开 $\mathbb E\exp(iu(V-\mathbb EV)/s_*)$ 到二阶，三阶绝对矩至多为方差乘固定常数。各行余项之和为 $O_u(1/s_*)$，乘积一致趋于 $\exp(-u^2/2)$。为控制增大的积分区间，取 $V'$ 为独立副本，使用
$$
1-|\mathbb E\exp(itV)|^2=\mathbb E[1-\cos(t(V-V'))].
$$
当 $|t|\le t_0$ 且 $t_0>0$ 足够小时，右端至少是常数倍的 $t^2\operatorname{Var}V$。在 $t_0\le |t|\le\pi$ 时，单个好行给出下界 $4\delta^2\sin^2(t/2)$。故乘积在前一区间受 $\exp(-c_1s_*^2t^2)$ 控制，后一区间受 $\exp(-c_2G)$ 控制，其中 $c_1,c_2>0$。取 $u=s_*t$ 作[格点 Fourier 反演](3-12-shared-late.md#lattice)，因 $s_*\exp(-c_2G)\to0$，得到 (9) 的独立版本。总变差乘 $s_*$ 趋零，(11) 又给出 $\sigma_Y/s_*\to1$，用高斯密度的连续性和尾部衰减即可换回原尺度。$\square$

**证明定理 12.135。** 在好配置上，(9) 给出单个格点的概率上界 $O((Lp)^{-1/2})$。区间内至多 $1+h$ 个整数。由 (4)，例外概率为 $o((Lp)^{-1/2})$。对前段平均，再由[§12.40 式 (12)](3-12-shared-hole.md#comparison)以 $O((\log T)/T)$ 的概率代价恢复 $By$，即得 (2) 的第一式。以均值为中心取半径 $a\sqrt{Lp}$，先选固定 $a>0$ 充分小，则充分大的 $T$ 下至少一半概率落在区间外。由二阶矩定义得第二式。$\square$

<a id="exclude"></a>

## 四　返回相位改变以后

**推论 12.138（几何阈值上的排除）。** 对每个预先给定的确定函数 $F$ 和固定 $b>1$，令 $T_j=b^j$。在全层共享的均匀兼容平移下，几乎处处
$$
\frac{|N(T_j)-F(T_j)|}{\log T_j}\longrightarrow\infty .
\tag{12}
$$
对[四分之一圈返回](3-12-crt-doublets.md#remaining)也成立。

**证明。** 对每个固定正整数 $k$，由 (2) 得 $|N(T_j)-F(T_j)|\le k\log T_j$ 的概率至多为 $O_k(j^{5/2}b^{-j/4})$，可和。对所有 $k$ 取可数交即得。四分之一圈返回有自由计数恒等式 $N_{\rm q}^0(T;c)=N^0(2T;4c)/2$，加势的窄窗误差仍由边缘律控制。$\square$

例如让 $F$ 取[黎曼零点计数的两项主部](3-12-return-counting.md)。即便两项系数都调好，这个模型的典型环境也过不了对数余项检验。此处用到的是按重数计的谱。不同块的精确重合以及观测投影是否丢失频率，不能直接套用独立行的结论。

(9) 给出的高斯律以随机的 $m_Y$ 为中心。总方差还含 $\operatorname{Var}m_Y$，所以 (2) 没有给出总方差的精确阶。另一个区别是，固定整数平移都在环境律的零测集中，需要单独分析。

[§12.43　固定整数平移](3-12-shared-integers.md#integer) · [§12.44　后段方差的量级](3-12-shared-asymptotic.md#asymptotic) · [§11.15　有限筛轮](3-11-shared-holes.md#prefix)
