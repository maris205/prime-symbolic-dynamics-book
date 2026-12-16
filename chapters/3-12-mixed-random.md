# 第十二章 §12.64　独立抽取返回角以后，单个算子离平均有多远

[定理 12.191](3-12-mixed-average.md#mean)把角度平均后的计数余项压到了对数尺度。现在做一次抽样，把所有返回角固定下来，以后改变频率阈值时一直用这同一个算子。它的计数能保持那样小的余项吗？

固定 $c,\varepsilon>0$、$B\ge0$，速度取自[§12.51 式 (7)–(9)](3-12-graph-operator.md#operator)。第 $n$ 组的两支速度为 $a=s_{2n-1}, b=s_{2n}$。各组按[§12.58 的交换返回](3-12-mixed-boundary.md#pair)接合，角度 $\theta_n$ 相互独立，各自均匀分布在 $(0,\pi)$。只计第一阶符号奇分量的正频率，含重数。记
$$
\kappa=2\pi\sqrt\varepsilon,\qquad
N_X=N(\kappa X)=\sum_{n\ge1}Y_n(X),\qquad
\mu_X=\mathbb E N_X,\qquad V_X=\operatorname{Var}N_X ,
\tag{1}
$$
其中 $Y_n(X)$ 是第 $n$ 组的实际计数。速度列和势均确定，随机性只来自返回角。

<a id="variance"></a>

## 一　每一组至多变动一条谱线

**定理 12.192（实际计数的方差主项）。** 固定 $X>0$，每个 $Y_n(X)$ 都是一个整数常数加一个 Bernoulli 随机变量，允许其成功概率为零。令 $\{y\}=y-\lfloor y\rfloor$，$\psi(y)=\{y\}(1-\{y\})$。则
$$
\boxed{\begin{aligned}
V_X&=\mathcal V(c)X+O(\sqrt X),\\
\mathcal V(c)&=\int_0^{\pi/(2\sqrt c)}
\psi\!\left(\sqrt{u^{-2}-4c/\pi^2}\right)\,du,
\qquad 0<\mathcal V(c)\le\frac{\pi}{8\sqrt c}.
\end{aligned}}
\tag{2}
$$
在尺度 $X=T/\kappa$ 下，方差首项只依赖 $c$。速度矩阵和线性势可以影响误差项。

**证明第一步，固定阈值再转动角度。** 写 $x=\omega/\kappa$。在[两段方程](3-12-mixed-boundary.md#pair)中加回有界势，令 $r(t)$ 在前后两段分别为 $a,b$，$y(t)$ 分别为 $t,t-1$。用 $w$ 表示接起来的加权分量，则
$$
-w''+\left(c+\frac{B\,y(t)}{4\varepsilon r(t)^2}\right)w
=\frac{\pi^2 x^2}{r(t)^2}w,\qquad
\binom{w(2)}{w'(2)}=e^{i\theta_n}\binom{w(0)}{w'(0)}.
\tag{3}
$$
在 $t=1$ 处 $w,w'$ 连续。变分商给出 $x\ge a\sqrt c/\pi$，故只有 $O(1+X)$ 个组可能贡献。

取 $x=X$。方程 (3) 从 $0$ 到 $2$ 的传递矩阵 $M_n(X)$ 为实矩阵，由两个解的 Wronskian 守恒知行列式为一。于是阈值恰为组内谱点的条件是
$$
\cos\theta_n=\tfrac12\operatorname{Tr}M_n(X).
\tag{4}
$$
在 $(0,\pi)$ 内至多有一个这样的角。此时 $e^{i\theta_n}$ 与 $e^{-i\theta_n}$ 不同，满足返回条件的初值空间为一维，故阈值处的谱点简单。这个推理对 $B>0$ 仍成立，$B=0$ 时 (4) 就是[命题 12.179](3-12-mixed-transfer.md#equation)的显式方程。

组内有序本征值随角度连续。事实上令 $w(t)=e^{i\theta_n t/2}v(t)$，则型域变成固定的周期 $H^1$ 空间，导数项变成 $\|v'+i\theta_n v/2\|^2$。由 Cauchy–Schwarz 和 $c>0$，角度变化 $\eta$ 时型值的改变量至多为原型值的 $O(|\eta|)$ 倍，分母不变，应用极小极大原理即可。因此 $Y_n(X)$ 在 (4) 的解两侧各自为常数，两个常数相差至多一。单独一个角的概率为零。记 $\mu_n(X)=\mathbb E Y_n(X)$，则几乎处处
$$
Y_n(X)=\lfloor\mu_n(X)\rfloor+\xi_n,\qquad
\Pr(\xi_n=1)=\{\mu_n(X)\},\quad \xi_n\in\{0,1\}.
$$
各组独立，故 $V_X=\sum_n\psi(\mu_n(X))$。

**第二步，用两个常速组夹住每组的期望。** 两段都用速度 $s$，取 $B=0$，则由[§12.59 式 (5)](3-12-mixed-transfer.md#compare)，组内计数为
$$
Y^*(X;s,\theta)=\#\left\{l\in\mathbb Z:
(l+\theta/(2\pi))^2+c/\pi^2\le(X/s)^2\right\}.
$$
上式关于 $\theta/(2\pi)$ 是偶的、周期为一。均匀平均半个周期 $(0,1/2)$ 等于平均整个周期。逐个平移单位区间，得到
$$
\mathbb E_\theta Y^*(X;s,\theta)=2\sqrt{\big((X/s)^2-c/\pi^2\big)_+},
\quad z_+=\max(z,0).
\tag{5}
$$

令 $X_-=\sqrt{(X^2-B/\kappa^2)_+}$。保持同一个角，用势的上下界和 $a\le r(t)\le b$ 先后比较变分商，可得
$$
Y^*(X_-;b,\theta_n)\le Y_n(X)\le Y^*(X;a,\theta_n).
\tag{6}
$$
这一步对靠近 $0,\pi$ 的角同样成立。定义单调非增函数
$$
F(u)=\sqrt{(u^{-2}-4c/\pi^2)_+},\qquad u>0 .
$$
由 $s_j=j+O(1)$，可选固定整数 $H\ge1$，使 $2(n-H)\le a\le b\le2(n+H)-1$。当 $X$ 充分大时，对所有 $n>H$ 有
$$
F((n+H)/X)\le\mu_n(X)\le F((n-H)/X).
\tag{7}
$$
右侧直接来自 (5)–(6)。对左侧，只需考虑它为正的 $n$，此时 $n=O(X)$。由 $X_-/X=1-O(X^{-2})$，有 $b\le2(n+H)X_-/X$，再用 (5)–(6) 即得。

**第三步，求和。** 虽然 $\psi$ 在整数处有折角，但它连续且 Lipschitz 常数为一。取 $R=\lceil\sqrt X\rceil>H$。对 $n<R$ 直接用 $0\le\psi\le1/4$，其余各组由 (7) 满足
$$
\begin{aligned}
\sum_{n\ge R}|\psi(\mu_n(X))-\psi(F(n/X))|
&\le\sum_{n\ge R}\big(F((n-H)/X)-F((n+H)/X)\big)\\
&=\sum_{j=R-H}^{R+H-1}F(j/X)=O(\sqrt X).
\end{aligned}
$$
在每段 $[n/X,(n+1)/X]$ 上，$\psi\circ F$ 的振幅至多为 $F(n/X)-F((n+1)/X)$。因此把从 $R$ 起的和换为 $X$ 乘相应积分，误差至多为 $F(R/X)=O(\sqrt X)$。被略去的前段积分乘 $X$ 后也至多为 $R/4$。这证明了 (2)。最后，$F$ 在其正值区间内连续地从无穷降到零，满足 $1/4\le F(u)\le3/4$ 的区间长度为正，其上 $\psi(F(u))\ge3/16$，故 $\mathcal V(c)>0$。$\square$

这段区间对应 $n$ 与 $X$ 同阶的组。每组只随机改变一条谱线，参与的组数却与 $X$ 同阶。独立抽角产生的标准差因而是 $\sqrt X$ 量级。

<a id="small"></a>

## 二　一个整数点能接住多少概率

**定理 12.193（局部中心极限定理与反集中）。** 对所有整数 $k$ 一致地有
$$
\Pr(N_X=k)=
\frac1{\sqrt{2\pi V_X}}\exp\!\left(-\frac{(k-\mu_X)^2}{2V_X}\right)
+O(X^{-1}).
\tag{8}
$$
因此 $(N_X-\mu_X)/\sqrt{V_X}$ 依分布趋于标准正态，且对任意 $h\ge0$，
$$
\sup_{z\in\mathbb R}\Pr\{N_X\in[z,z+h]\}
\ll (1+h)X^{-1/2}.
\tag{9}
$$
对任意预先指定的确定函数 $G$、固定 $q>1$，令 $X_j=q^j$。几乎处处有
$$
\lim_{j\to\infty}\frac{|N(\kappa X_j)-G(\kappa X_j)|}{\log X_j}
=+\infty .
\tag{10}
$$
特别地，可以取 $q=2$。

**证明。** 令 $p_n=\{\mu_n(X)\}$，$v_n=p_n(1-p_n)$，记中心化总计数的特征函数为 $\Phi_X(t)$。由独立性及 $|1-p+p e^{it}|^2=1-4p(1-p)\sin^2(t/2)$ 得
$$
|\Phi_X(t)|\le\exp(-2V_X\sin^2(t/2))
\le\exp(-2V_Xt^2/\pi^2),\qquad |t|\le\pi .
\tag{11}
$$
对 $|t|$ 充分小，因 $|\xi_n-p_n|\le1$，各项的三阶绝对中心矩至多为 $v_n$。展开指数再取零点附近的对数，
$$
\log\mathbb E e^{it(\xi_n-p_n)}=-v_n t^2/2+O(v_n|t|^3).
$$
余项常数与 $n,X$ 无关。求和后取充分小的固定 $\eta>0$，当 $|t|\le\eta$ 时，总余项的模至多为 $V_X t^2/4$。用 $|e^z-1|\le |z|e^{|z|}$ 得
$$
|\Phi_X(t)-e^{-V_X t^2/2}|\ll V_X |t|^3 e^{-V_X t^2/4}.
$$
右端的积分为 $O(1/V_X)$。在 $\eta<|t|\le\pi$ 上由 (11) 得指数小的积分，正态特征函数在 $|t|>\eta$ 上亦然。于是整数格的反演公式
$$
\Pr(N_X=k)=\frac1{2\pi}\int_{-\pi}^{\pi}e^{-it(k-\mu_X)}\Phi_X(t)\,dt
$$
可以换成全实轴上的高斯积分，代价为 $O(1/V_X)$，由 (2) 得 (8)。在任意有界的标准化区间内，求和只涉及 $O(\sqrt X)$ 个整数点，主项为正态密度的 Riemann 和，总误差趋零。再由切比雪夫不等式控制区间外的尾部，得到分布收敛。每个长度 $h$ 的区间至多含 $1+\lfloor h\rfloor$ 个整数点，故 (8) 也给出 (9)。

最后固定任意 $\delta>0$。由 (9)，
$$
\sum_{j\ge1}\Pr\!\left\{\left|N(\kappa X_j)-G(\kappa X_j)\right|
\le\frac{\sqrt{X_j}}{(\log X_j)^{1+\delta}}\right\}
\ll_{q,\delta}\sum_{j\ge1}\left(q^{-j/2}+j^{-1-\delta}\right)<\infty .
$$
从任意下标开始对事件取并，概率至多为相应级数的尾和。因此几乎处处最终离指定函数超过上式的半窗宽，它与 $\log X_j$ 的比值趋于无穷。这里始终使用同一组角度，未要求不同阈值之间相互独立。$\square$

**与平均公式合看。** 取 $\varepsilon=1$、$c=4\pi^2 e^{2\gamma}$ 时，[上一节的角度平均](3-12-mixed-average.md#mean)与 $G(T)=T(\log(T/(2\pi))-1)/(2\pi)$ 只差对数量级。由 (10)，对几乎每一组独立抽出的角度，单个算子的计数沿几何阈值超出这一误差范围。结合[零点计数公式](3-12-crt-fluctuations.md#exclude)，这排除了该随机模型几乎处处给出正零点纵坐标的可能。概率一的事件允许依赖预先选定的 $G,q$ 和模型参数。结论没有排除经过选择的确定性角度，也没有覆盖组间相关的返回规则。

[§12.65　平方根相位会怎样](3-12-mixed-vanishing.md#vanish) · [§12.58　交换返回](3-12-mixed-boundary.md#pair) · [§12.59　两段的特征方程](3-12-mixed-transfer.md#equation) · [§12.63　角度平均](3-12-mixed-average.md#mean)
