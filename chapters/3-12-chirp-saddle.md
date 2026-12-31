# 第十二章 §12.225　变频驻点的振幅和门槛修正

<a id="main"></a>

## 一　从能量分布回到相位

在[§12.224](3-12-chirp-mass.md#main)的尺度上，先取[具体的二次相位](3-12-chirp-return.md#rule)。令 $a=cR/X^{3/2}$，固定 $k,r\ge1$。写
$$
F_\epsilon(u,t)=k\sqrt{(at/u)^2-c^2\epsilon}+r\Phi_X(u),
\qquad \epsilon=h^2/X .
$$
令 $u$ 为 $r u^2\Phi_X'(u)=kat$ 的解，$u_*$ 为 $F_\epsilon$ 的相邻驻点，记 $\Psi_{B,k,r}(t)=\sqrt X F_\epsilon(u_*,t)$。只在 $1\le u<2$ 时使用它们。必要时按同一多项式延拓到端点附近。

**引理 12.495（变频零阶波）。** 对每个固定的正整数 $k$，在高度与面积二范数下，
$$
\begin{aligned}
&\frac1{kX^{3/4}}\sum_{i<X} w_i C_{B,k}(s_i)\sin(\pi k z_i)\\
&\quad=\sum_{r\ge1}\frac{\mathbf1_{1\le u<2}}{k\sqrt{F_0''(u,t)}}
 \operatorname{Im}\left[b_{B,k,r}\,e(\Psi_{B,k,r}+1/8)\right]+o_{L^2}(1).
\end{aligned}
\tag{1}
$$
这里双撇表示位置二阶导数，
$$
F_0''(u,t)=r\left(2\Phi_X'(u)/u+\Phi_X''(u)\right)
=\frac{ka}{u^2}T_{k,r}'(u)>0.
\tag{2}
$$
对每个 $k$，只有有界多个 $r$ 活跃。

**证明。** 用[正弦剪切的空间系数界](3-12-shear-early.md#coeff)和[高度模方矩阵](3-12-shear-zero.md#main)，先截断 $r$ 并用固定光滑端部截断代替 $w_i$。原端段长 $o(X)$，若固定截断的相对长度为 $\delta$，归一化二范数代价为 $O_k(\sqrt\delta)+o(1)$。空间尾部由系数绝对和控制，因为每个附加相位都与 $t$ 无关。

以 $n/X$ 为坐标，由[精确相位式](3-12-chirp-mass.md#main)，用 $1/u$ 替代 $d_X(u)$ 的逐项相位误差为 $O(X^{-1/2})$，乘长度 $X$ 后仍为 $o(X^{3/4})$。格点相位一阶导数及其总变差均为 $O(X^{-1/2})$，故[小导数求和](3-12-near-early.md#sum)只需保留积分。取正指数支后，$r\le0$ 时无驻点，积分乘 $X$ 后为 $O(\sqrt X)$。$r>0$ 时由 (2) 与 $\epsilon=o(1)$，驻点唯一且非退化。对参数 $\sqrt X$ 作[驻相展开](3-12-joint-poisson.md#stationary)得到 (1) 中的振幅和相移。令 $\delta\downarrow0$，用 $T_{k,r}'$ 的一致上下界处理端部即可。$\square$

<a id="phase"></a>

## 二　瞬时频率和组宽指数

驻点处位置导数为零，故
$$
\frac{d}{dt}F_0(u(t),t)=ka/u(t).
\tag{3}
$$
$u_*=u+O(\epsilon)$，在固定的活跃紧区间上
$$
\Psi_{B,k,r}
=\sqrt X F_0(u,t)-\frac{k c^2h^2}{2\sqrt X}\frac{u}{at}
 +O_{k,r}(h^4/X^{3/2}).
\tag{4}
$$
这由驻点方程的隐函数展开给出，对前两阶高度导数也成立。由 $at=ru^2\Phi_X'(u)/k$，
$$
\frac{u}{at}=\frac{k}{ru\Phi_X'(u)}
$$
随 $t$ 严格递减，导数模有正下界。于是宽度修正仍在 $\alpha=1/5$ 达到常数量级。更大的 $\alpha$ 需要保留实际相位，(4) 的余项虽相对较小，却未必单独趋零。

<a id="pair"></a>

## 三　真实第一谐波的窄窗占比

取 $a=k=1$，在固定 $V$ 上记
$$
S=X^{-3/4}\sum_{i<X}w_i
 \exp(\mathrm i\beta_B(V)\sin(2\pi s_i))\sin(\pi z_i).
$$
在 $[1,2]$ 内 $r\ge2$ 的正指数支最多只在端点处活跃，负指数支同理。保留正负第一空间频率，得
$$
S=\frac{J_1(\beta_B)}{2\mathrm i}\big(Z_{1,1}+\overline{Z_{1,1}}\big)+o_{L^2}(1).
$$
$J_1$ 的定义见[§12.219 式 (6)](3-12-shear-floor.md#repeat)。由 (3) 及 (4)，积分 $\int_1^2 Z_{1,1}^2dt=o(1)$，可先从两端截去小区间，再由[高度分布公式](3-12-chirp-mass.md#window)恢复端部。故
$$
\int_1^2 |S|^2dt=\frac{J_1(\beta_B)^2}{6}(u_{\ell_X}^3-1)+o(1).
\tag{5}
$$
与保持同一 $\beta_B$ 的等频方案相比，能量比的主项为 $(u_{\ell_X}^3-1)/(2^{3/2}-1)$。超过该窗后更高空间频率会陆续出现。因此[单波的总质量](3-12-chirp-mass.md#main)不能直接当成整条第一角谐波的总质量。

[§12.224　推前公式](3-12-chirp-mass.md#main) · [§12.226　截断](3-12-chirp-early.md#main) · [§11.41　对照实验](3-11-chirp.md#figure)
