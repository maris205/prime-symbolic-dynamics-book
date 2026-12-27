# 第十二章 §12.201　中间共角，两端逐位平滑

[定理 12.459](3-12-near-constant.md#main)说明，全包逐位分散会使许多尺度各留下一份 $\sqrt R$ 的方差。现在取整块同一绕数，把逐位翻转集中在两端。中段使用一个共同角，利用各组随速度有序变化的高度相位直接相消。

<a id="rule"></a>

## 一　怎样让整数计数产生平滑权重

仍用[§12.198](3-12-near-return.md#map)，每个 $B$ 只有一包，公共角记为 $x_B$。选整数 $n\ge3$ 满足
$$
e_\alpha=1-\alpha-3n\alpha/4<1/4.
\tag{1}
$$
取满足条件的最小整数。定义
$$
S_n(u)=\frac{\int_0^{[u]_0^1} a^n(1-a)^n\,da}{\int_0^1 a^n(1-a)^n\,da},
\qquad [u]_0^1=\min(1,\max(0,u)).
$$
对 $X\ge2$，取两端各 $L$ 组，权重为
$$
L=2^{\min(\log_2 X-1,\ \lfloor(1-5\alpha/4)m\rfloor)},\qquad
w(s)=S_n\left(2\frac{\min(s+1/2,X-1/2-s)}L-\frac12\right).
\tag{2}
$$
于是 $L\asymp XB^{-\alpha/4}$。$w$ 在块外及两端附近为零，中间为一。其 $j\le n$ 阶导数为 $O_j(L^{-j})$，总变差至多二。有限的 $X=1$ 块直接用公共角。$\alpha=1/4$ 时 $n=3$，$L\asymp B^{11/16}$，中间多项式为 $35u^4-84u^5+70u^6-20u^7$。

记 $w_i=w(i)$。在左右端各用一份[逐位表](3-12-near-return.md#bits)，中间各组取平移零。两端的平移为
$$
\theta_i(V)=\Theta_{w_i}(u_i),\qquad
\Theta_w(u)=
\begin{cases}
0,&u\le w,\\
(u-w)/(1-w),&u>w .
\end{cases}
\tag{3}
$$
$w=1$ 时只用第一支。每组仍数全部满足门槛的格点，没有给谱线乘权。

**命题 12.460（同角项与端部余项）。** 块内中心计数分解为
$$
Y_B-\sum_i z_i=M_B+E_B,\qquad
M_B=\sum_i w_i F(z_i,x_B),\qquad
\mathbb E[E_B\mid x_B,t]=0 .
\tag{4}
$$
事实上 $x_B$ 与 $V$ 独立。单个 $u_i$ 有概率 $w_i$ 保持原角，其余情形给出一整圈均匀平移，而 $F$ 的圆周均值为零。这就证明了 (4)。同块两项正交，跨块不假设独立。

<a id="noise"></a>

## 二　两端的随机波动比四次根小

记 $\|\cdot\|_2$ 为面积与窗的联合二范数。

**引理 12.461（端部方差）。** 在每个可能活跃的块，
$$
\|E_B\|_2^2\ll \min(L,L\sqrt\rho+\sqrt L),\qquad
\left\|\sum_B E_B\right\|_2=o(R^{1/4}).
\tag{5}
$$

**证明。** 给定公共角 $x$，在[分层方差式](3-12-near-variance.md#energy)中取
$f_i(u)=F(z_i,x+\Theta_{w_i}(u))$，每个函数有界且跳点数有统一上界。对 $w\le w'$，$\Theta_w\ge\Theta_{w'}$，积分之差为 $(w'-w)/2$。平移一个圆弧的对称差长度至多为平移距离的两倍。再用[门槛差的二阶估计](3-12-near-variance.md#full)，得到
$$
\int_0^1\!\int_0^1 |f_i(u)-f_j(u)|^2\,du\,dx
 \ll |z_i-z_j|+|w_i-w_j|.
$$
由 $|w_i-w_j|\ll |i-j|/L$，第 $D$ 层的窗方差至多为
$$
C\frac LD\min(1,D^2(\rho+1/L)).
$$
按二次幂求和，另加有界尾项，得到第一式。

令 $B_*=R^{1/(2-2\alpha)}$。较小的块用 $L$，二范数的几何和至多为 $O(R^{1/4}B_*^{-\alpha/8})$。较大的块用 $L\sqrt\rho\ll\sqrt R B^{-\alpha/4}$ 和 $\sqrt L$，二范数的和为
$$
O\left(R^{1/4}B_*^{-\alpha/8}+R^{(1-5\alpha/4)/4}\right)
=o(R^{1/4}).
$$
全程只用了二范数三角不等式。$\square$

<a id="target"></a>

## 三　只剩有权的正弦和

由[圆周 Fourier 展开](3-12-phase-residual.md#test)，
$$
\|M_B\|_2^2=\frac2{\pi^2}
 \sum_{k\ge1}\frac1{k^2}\int_1^2
 \left|\sum_{i<X}w_i\sin(\pi k z_i)\right|^2\,dt .
\tag{6}
$$
接下来利用两个事实。速度随序号严格递增，权重在两个端点消失。前者分开高阶，后者使低阶的连续积分可以反复分部。入口会在块内移动，那里需要将正弦的两项放在一起处理。

[§12.200　全包对照](3-12-near-constant.md#main) · [§12.202　低阶与早期块](3-12-near-early.md#sum) · [§12.204　总体结论](3-12-near-floor.md#main)
