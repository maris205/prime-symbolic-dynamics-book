# 第十二章 §12.251　八点 Fourier 系数与完整计数的首项

<a id="main"></a>

## 一　每个角阶分成八类

使用[八个余数类的返回](3-12-dual-cycle.md#main)。本节以 $N=\sqrt R,\ c=\nu/2,\ y=N\sqrt{ct}$。令
$$
\begin{aligned}
\theta_s(u)&=2\pi(s/8+P(u)),\qquad x_B=q_BU-m_BV^2+\eta_B,\\
D_{B,k,j}(u)&=\frac18\sum_{s=0}^7
 \exp(\mathrm i kF(\theta_s(u)))e(-js/8),\\
B_{B,k,j}(u)&=\frac18\sum_{s=0}^7
 \cos(2\pi k x_B+kF(\theta_s(u)))e(-js/8).
\end{aligned}
\tag{1}
$$
这里 $j$ 可取任意整数，系数按模八读取。因余弦为实数，两个相反的 $j$ 给出共轭的 $B_{B,k,j}$。固定 $V$ 后，
$$
B_{B,k,j}=\tfrac12\left(e(kx_B)D_{B,k,j}
 +e(-kx_B)\overline{D_{B,k,-j}}\right),\qquad
\|B_{B,k,j}\|_{L^2_U}^2=\frac{s_{k,j}^2}{2},
\tag{2}
$$
其中 $s_{k,j}^2=(|D_{B,k,j}|^2+|D_{B,k,-j}|^2)/2$，省去块与位置下标。

<a id="formula"></a>

## 二　乘积频率的分母为八

令 $\mathcal B(w)$ 表示组数区间 $[X_B,2X_B)$ 含 $w$ 的全部物理块。对正整数 $d=kj$ 写
$$
\delta=d/8,\qquad w_k=ky/\sqrt\delta,\qquad
A_d(t)=\sum_{kj=d}\ \sum_{B\in\mathcal B(w_k)}
 e(-j/16+\Delta_{B,k,\delta}(t))\, B_{B,k,j}(w_k/X_B).
\tag{3}
$$
宽度修正 $\Delta$ 用[§12.207 式 (1)–(2)](3-12-joint-poisson.md#main)，其中乘积频率换为正实数 $\delta$，保留原式对大修正参数的截断约定。

**命题 12.528（八类全谱首项）。** 在[定理 12.526](3-12-dual-cycle.md#main)的条件下，
$$
\boxed{\displaystyle
\frac{\mathscr V_R}{\sqrt R}=
\frac{8^{3/2}\sqrt c}{\pi^2}
\sum_{d\ge1} d^{-3/2}\int_1^2\sqrt t\,\mathbb E |A_d(t)|^2dt+o(1).}
\tag{4}
$$

**证明。** 先按[引理 12.527](3-12-dual-cycle.md#ends)固定块和角阶截断。在临界块上，以 $n+\kappa_h,\ \kappa_h=1/2-3/(2h)$ 代替 $v_n/h$，按[调和中点估计](3-12-joint-poisson.md#grid)整和误差为 $O_{H,K}(1)$。振幅读数的 $n/X_B$ 同样可改用 $(n+\kappa_h)/X_B$，因为对固定 $k$ 位置一阶导数有界。按高度模方界，先用光滑内截断代替端部权重，最后令端段比例趋零。

对 $n=8l+s$ 作 Poisson 求和。写 $v=(n+\kappa_h)/N$，正高度支的相位除以 $N$ 后为
$$
ck\sqrt{t^2/v^2-h^2/N^2}+\frac j8v .
$$
格点因子为 $e(-j(s+\kappa_h)/8)/8$。只需保留正 $j$，大 $|j|$ 的尾项两次分部可和，非正的有限项无驻点。固定 $j$ 时格点因子的极限为 $e(-js/8-j/16)/8$。把八列的余弦合并后，正是 (3) 的相位和 (1) 的复系数。

在[原驻相计算](3-12-joint-poisson.md#stationary)中处处以 $j/8$ 代替 $j$。极限驻点在 $w_k/N$，计入 $1/k$ 后的首振幅为 $(ct)^{1/4}/(\sqrt2\,\delta^{3/4})$，高度相位为 $2y\sqrt\delta+1/8+\Delta_{B,k,\delta}$。慢变振幅在实际与极限驻点之差为 $o(1)$。截断后归一化信号因此为
$$
\frac{\sqrt2}{\pi}(ct)^{1/4}
\sum_d \delta^{-3/4}\operatorname{Im}\left(e(2y\sqrt\delta+1/8)A_d(t)\right)
+o_{L^2}(1),
$$
此处 $A_d$ 仅保留截断内的项。固定截断下，慢变系数在每个活跃区间的高度导数有界，宽度修正的前两阶导数是 $o(N)$。不同 $d$ 的差频和所有和频均可分部积分移去。保留同一个 $d$ 的模方，产生系数 $1/2$。

记 $\tau(d)$ 为 $d$ 的正因数个数。最后用 $|A_d|\le2\tau(d)$ 和[约数平方的可和界](3-12-joint-energy.md#main)先控制级数尾部，再使固定低频全部进入截断。恢复端部表即得 (4)。$\square$

由 (4) 已有所有大窗 $\mathscr V_R\ll\sqrt R$。要判定能否低于四次根，只剩检验同一 $d$ 内能否完全相消。

[§12.250　模型](3-12-dual-cycle.md#main) · [§12.252　下界](3-12-dual-quarter.md#main)
