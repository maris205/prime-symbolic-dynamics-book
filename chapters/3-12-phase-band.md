# 第十二章 §12.181　新进入的速度组能否盖住早期的频带

接下来允许所有块都相关。早期组的振荡频率容易分开，但即使一条晚期谱线，刚进入计数时也会扫过任意高的频率。本节单独证明一个估计，允许晚期各组的系数在同一个 Hilbert 空间里任意排列。

<a id="band"></a>

## 一　整批平方根入口的高频能量

仍取[§12.176 的速度](3-12-phase-tree.md#setup)，$0<\alpha<1/2$，令 $t=y/R$。取一个 $B\asymp R$ 的块，在其中任取一批 $R/2\le v_i\le2R$ 的组。置
$$
u_i=v_i/R,\qquad b_i=k\pi\nu h/u_i,\qquad
g_i(t)=\chi(t)\sin\!\left(b_i\sqrt{(t^2-u_i^2)_+}\right),
$$
其中 $\chi$ 实值、光滑、紧支于 $(1,2)$，$k$ 为固定正整数。用 $\widehat f(\xi)=\int f(t)e^{-\mathrm i\xi t}\,dt$。

**引理 12.431（入口频带估计）。** 取固定 $0<c<C$，令 $\Lambda=A\sqrt R$，$A\ge1$，$J=R/h$。若复 Hilbert 空间中的 $d_i$ 满足 $\|d_i\|\le1$，则
$$
\int_{c\Lambda\le|\xi|\le C\Lambda}
\left\|\sum_i d_i\widehat g_i(\xi)\right\|^2d\xi
\ll\frac{Jh^2}{\Lambda^2}(1+J/\Lambda)
=\frac h{A^2}+\frac{\sqrt R}{A^3}.
\tag{1}
$$
常数可依赖 $\chi,c,C,k,\nu,\alpha$，与 $A$ 和向量的相关性无关。

<a id="quadratic"></a>

## 二　将入口精确变成二次相位

**证明第一步。** 设 $\xi=\Lambda l$，$l$ 在略大于 $[c,C]$ 的正紧区间内。先省下标。正半轴换元 $t=\sqrt{u^2+s^2}$，再用正弦的奇性合成整轴积分
$$
\widehat g(\Lambda l)=\frac1{2\mathrm i}
 \int_{\mathbb R}\frac{s\,\chi(\sqrt{u^2+s^2})}{\sqrt{u^2+s^2}}
 e^{\mathrm i\Lambda(\beta s-l\sqrt{u^2+s^2})}ds,
\qquad \beta=b/\Lambda=o(1).
\tag{2}
$$
令 $s=u\sinh x$，$\eta=\operatorname{artanh}(\beta/l)$，再置 $r=2\sinh((x-\eta)/2)$。相位正好变为 $-F(l)(1+r^2/2)$，其中 $F(l)=u\sqrt{l^2-\beta^2}$。振幅连同微分变为
$$
a(r,l)\,dr=
\frac{u\sinh x\,\chi(u\cosh x)}{2\mathrm i\sqrt{1+r^2/4}}\,dr,\qquad
x=\eta+2\operatorname{arsinh}(r/2).
$$
振幅一致光滑且支撑在固定紧集。只需保留关于 $r$ 的偶部 $a_e$。在 $\beta=0$ 时原振幅为奇函数，故偶部连同任意固定阶的 $r,l$ 导数都是 $O(\beta)$。

对 $r$ 作 Fourier 反演并计算高斯积分，得到
$$
\widehat g(\Lambda l)=
\frac{e^{-\mathrm i\Lambda F(l)-\mathrm i\pi/4}}{\sqrt{2\pi\Lambda F(l)}}
 \int_{\mathbb R}\widehat a_e(\zeta,l)
 e^{\mathrm i\zeta^2/(2\Lambda F(l))}\,d\zeta .
\tag{3}
$$
可先将被积函数乘 $e^{-\epsilon r^2}$，用实高斯积分在右半平面的解析延拓，再让 $\epsilon\downarrow0$。分部积分给出 $\widehat a_e$ 及前两阶 $l$ 导数为 $O_j(\beta(1+|\zeta|)^{-j})$，故极限和微分都有可积控制。于是
$$
\widehat g_i(\Lambda l)=e^{-\mathrm i\Lambda F_i(l)}\,h\Lambda^{-3/2}a_i^*(l),
\qquad \|a_i^*\|_{C^2}\ll1 .
\tag{4}
$$
这里额外的 $h/\Lambda$ 正来自正弦在入口消失。

<a id="sum"></a>

## 三　不同入口的交叉项

**第二步。** 同一块的 $h$ 固定。写 $x=(k\pi\nu h/(\Lambda u l))^2$，则
$$
\partial_l F=\frac{u}{\sqrt{1-x}},\qquad
\partial_u\partial_l F=\frac{1-2x}{(1-x)^{3/2}}=1+o(1).
$$
因此 $|(F_i-F_j)'|\asymp |u_i-u_j|$，更高的固定阶导数差为 $O(|u_i-u_j|)$。用非负光滑截断从上盖住 $[c,C]$，将 (4) 代入平方积分，按 $l$ 分部积分两次，并与直接界取小。每对的贡献绝对值至多为
$$
C_1 h^2\Lambda^{-2}(1+\Lambda |u_i-u_j|)^{-2}.
$$
同块的 $|u_i-u_j|\gg |i-j|/J$，组数 $O(J)$，故每行的衰减因子之和为 $O(1+J/\Lambda)$。负频带同样估计，得 (1)。$\square$

当目标有 $N=\sqrt R/A$ 组时，右端是 $o(N)+N/A^2$，其中先固定 $A$ 再令 $R$ 增大。这个次序让我们能够用较早的一块测试所有块的共同输入。

[§12.180　成对抵消](3-12-phase-gain.md#main) · [§12.182　第一谐波](3-12-phase-residual.md#main)
