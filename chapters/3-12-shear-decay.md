# 第十二章 §12.221　若让剪切随块缩小

<a id="main"></a>

## 一　一个能单独测出第一谐波的对照

固定幅度的结果提示我们把正弦剪切的幅度随块缩小。本节只求一个必要的衰减速度。为隔离不同块，假设有无穷多个块 $B$ 满足
$$
 q_{B'}\nmid q_B\quad(B'\ne B).
\tag{1}
$$
例如不同块取不同的标签素数。这个条件会排除[前一轮的二倍配对](3-12-joint-pair.md#rule)中读回别块高阶谐波的目标块。下述比较采用对独立端部表 $W$ 也取平均的方差。

写 $Z_R$ 为实际中心计数。先在 $W$ 上取条件均值，再在 $U$ 上投影到 $\pm q_B$，记所得量为 $P_B Z_R$。由 (1) 恰好只留下该块的第一角谐波。取
$$
R=X^{3/2}/c,\quad I=[5/4,7/4],\qquad
f_B(s,V)=\frac{\beta_B(V)}{2\pi}\sin(2\pi s),\qquad
\beta_B(V)=X^{-\gamma}b_B(V),
$$
其中 $0<b_-\le b_B(V)\le b_+<\infty$，$\gamma>0$ 固定。其余块的平移任意，只需与 $U$ 无关并保留各块指定的整数绕数。

**命题 12.490（投影的临界衰减率）。** 若 $0<\gamma\le3/8$，则沿 (1) 所指的块，
$$
\boxed{\displaystyle
\int_I\mathbb E|P_BZ_R|^2\,dt
 =X^{3/2-2\gamma}
 \left[\frac{\mathbb E_V b_B^2}{8\pi^2}\int_I\sqrt t\,dt+o(1)\right].}
\tag{2}
$$
特别地，联合均方根在相应子列上至少为常数乘 $R^{1/2-2\gamma/3}$。若想使它成为 $o(R^{1/4})$，在这个对照族中必须有 $\gamma>3/8$。

<a id="proof"></a>

## 二　把小幅度从驻相误差里提出来

**证明。** 在[§12.217 式 (1)](3-12-shear-early.md#coeff)中取 $k=1$，记
$$
L_r(t)=\sum_i w_i e(rn/\sqrt X)\sin(\pi z_i).
$$
由[模方矩阵界](3-12-shear-zero.md#main)，对所有 $r$ 一致有 $\|L_r\|_{L^2(I)}\ll X^{3/4}$。零阶还可用[早期低阶估计](3-12-near-early.md#early)得
$$
|L_0|\ll 1+X(\rho L)^{-n_*}=O(1).
$$
这里 $n_*\ge3$ 是端部多项式的阶数，$\rho L\asymp X^{1/2-p/4}$，$p<1/2$。对 $e^{\mathrm i\beta_B\sin(2\pi s)}$ 在空间 Fourier 绝对和范数中展开，扣掉 $1+\mathrm i\beta_B\sin(2\pi s)$ 后的余量为 $O(\beta_B^2)$，因为正弦的 Fourier 绝对和为一。因此
$$
S_1=L_0+\tfrac12\beta_B(L_1-\overline{L_1})
  +O_{L^2(I)}(\beta_B^2 X^{3/4}).
\tag{3}
$$
以上两个误差都为 $o(X^{3/4-\gamma})$，对 $V$ 一致。

由[零阶驻相证明](3-12-shear-zero.md#main)，在整个 $I$ 上只有正指数支有驻点，
$$
X^{-3/4}L_1=\frac{t^{1/4}}{2\sqrt2}
 e\big(\Psi_{B,1,1}-1/8\big)+o_{L^2(I)}(1).
$$
平方后快相位的积分趋零，因为实际相位的一阶导数模 $\asymp\sqrt X$，二阶导数为 $O(\sqrt X)$。故
$$
X^{-3/2}\int_I|L_1-\overline{L_1}|^2dt
=\frac14\int_I\sqrt t\,dt+o(1).
$$
由 (3) 及[角度平方和系数](3-12-shear-early.md#coeff) $2/\pi^2$ 得 (2)。条件均值和正交投影都不增大二范数，故它确为所述联合方差的下界。$\square$

## 三　缩小幅度能解决什么

超过 $3/8$ 只使这个特定投影低于四次根尺度，尚未给出全谱上界。另一方面，对于原来的 $X\asymp\sqrt R$ 和固定 $k$，只要 $\gamma>0$，改变的余弦系数就是 $O_k(X^{-\gamma})$。由[差频估计](3-12-shear-zero.md#main)在 $\rho\asymp1$ 时的形式，归一化后的单阶和也只改变 $O_k(X^{-\gamma})$。因此直接缩小幅度会使原临界块上期待的振幅变化一起消失。

下一种可检验的选择是让局部空间频率随组序号变化，考察其局部 Fourier 能量怎样与门槛斜率相遇。检验时要同时覆盖原临界窗以及更低的高度窗。对非周期剪切，本文尚未给出相应的全谱上界或下界。

[§12.220　周期剪切的必要条件](3-12-shear-linear.md#necessary) · [§12.213　筛孔返回](3-12-shear-return.md#rule) · [§11.40　实算](3-11-stationary-shear.md#figure) · [§12.222　变频剪切](3-12-chirp-return.md#rule)
