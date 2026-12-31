# 第十二章 §12.248　两支振幅能否识别双谐波轮廓

<a id="main"></a>

## 一　局部相消方程

本节研究[第一空间频率](3-12-dual-rule.md#both)。把两个重复块的空间平移记为单位复数 $s_1,s_2$，剥去公共 $U$ 频率后的角相位记为 $z_1,z_2$。每个块可以独立选择
$$
0.30\le a\le0.45,\qquad 0.20\le b\le0.325,\qquad 0\le\phi\le\pi .
\tag{1}
$$
这些界是下面有理数计算的适用范围。为简洁记 $C(t)=C_1(t)$，下标 $i$ 或 $-$ 表示使用相应物理块的轮廓。

**引理 12.524（双谐波的两支判别）。** 设 $\sigma=\pm1$ 两支都满足
$$
\begin{aligned}
&\sum_{i=1}^2 s_i z_i^\sigma C_i(\sigma)=0,\\
&\sum_{i=1}^2 s_i z_i^{2\sigma}C_i(2\sigma)
 +\epsilon s_- z_-^\sigma C_-(\sigma)=0,\qquad
 \epsilon\in\{0,1\}.
\end{aligned}
\tag{2}
$$
若前层项存在，它也满足 (1)。则 $\epsilon=0$，两个重复块的参数 $(a,b,\phi)$ 完全相同，且 $z_2=z_1,\ s_2=-s_1$。

本引理允许前层用一份振幅去抵消两个重复块的第二阶。与[单正弦的判别](3-12-repeat-bessel.md#algebra)相比，这里只检验两个角阶，但要同时使用两个符号。

<a id="bounds"></a>

## 二　参数盒上的有理数界

令 $x=a^2,\ y=b\cos\phi,\ v=b\sin\phi,\ z=v^2$，本节不带下标的 $z$ 是实数。定义
$$
D(t)=\frac{2C(t)}{ta},\quad
S_j=\frac{|D(j)|^2+|D(-j)|^2}{2},\quad
E=\frac{|D(-1)|^2-|D(1)|^2}{2}.
$$
在 $x\in[.09,.2025],\ |y|\le.325,\ 0\le z\le.325^2$ 的整盒内，$.89<S_1<1.01$，并有下表的逐项界。记 $\pm c$ 表示绝对值小于 $c$。

| 表达式 | $x$ 偏导 | $y$ 偏导 | $z$ 偏导 |
|---|---:|---:|---:|
| $\nabla(x S_1)$ | $(.85,1)$ | $\pm.033$ | $\pm.051$ |
| $S_1^2\nabla(E/S_1)$ | $\pm.015$ | $(.75,1.06)$ | $\pm.041$ |
| $S_1^2\nabla(S_2/S_1)$ | $\pm.80$ | $\pm.49$ | $(-.78,-.42)$ |

再令
$$
M=|D(2)|^2,\qquad H=D(2)^2\,\overline{D(1)}^{\,3}D(-1).
$$
在 $y\le0$ 的半盒内
$$
.63<M<1.48,\qquad
(|M_x|,|M_y|,|M_z|)<(1.39,2.26,1.80).
\tag{3}
$$
再加 $y^2+z\le.325^2,\ v\ge0$，则
$$
\Re H>0,\qquad -.02<\Im H/\Re H<.14.
\tag{4}
$$
把 $D(t)$ 换成 $D(-t)$ 相当于把 $y,v$ 同时变号。故对 $y\ge0$，负支有反射后的 (3)，而 (4) 的辐角区间也随之反射。

**数值界的严格核对。** [有理数程序](../examples/henon_dual_certificate.py)逐项验证上表和 (3)–(4)，不以采样点判断符号。以下给出计算方法，以便独立复核。

1. 用[式 (4) 的 Bessel 级数](3-12-dual-rule.md#both)展开 $D(t)$，保留 $x^i y^j v^l$ 中 $n=2i+j+l\le18$ 的项。偶数 $l$ 对应实系数，奇数 $l$ 对应纯虚系数。也可将 $\theta,\theta+\pi$ 配对得到
   $$
   D(t)=\left\langle(1-e^{-\mathrm i w})
    \operatorname{sinc}(ta\sin(w/2))
    \exp\big(\mathrm i t(y\sin w+v\cos w)\big)\right\rangle_w,
   $$
   其中 $\operatorname{sinc}x=\sin x/x$，$w=2\theta$。因此第 $n$ 次齐次项按盒半径取绝对系数和至多为 $2(|t|(.45+2\cdot.325))^n/n!$。
2. 用权重 $(1+n)(.45)^{2i}(.325)^{j+l}$ 控制尾部。第 19 次起以上界的首项及相邻项比的几何和估计。权重中的 $1+n$ 使乘积误差可按次乘性传播，又足以对 $x,y,z$ 分别求一次导数，求导时去掉 $1+n$，再除以对应变量的最大模。乘积中截掉的高次项另行加入误差。
3. 将余下的实多项式平移到各区间中心，用非恒定项的绝对值和控制偏差。计算 (4) 时把 $[-.325,0]$ 四等分，每小段用 $0\le z\le.325^2-\min y^2$，先界 $\Im H/v$，再用 $v\ge0$ 恢复虚部。程序中的比较使用整数和有理数，十进制输出只供阅读。

<a id="proof"></a>

## 三　证明两块必须使用同一轮廓

**证明。** 第二块参数添撇。由 (2) 第一行的模得到 $xS_1$ 和 $E/S_1$ 分别相等。沿两点间的线段积分上表的前两行，记 $\Delta$ 为两点之差的绝对值，则
$$
.85\Delta x\le.033\Delta y+.051\Delta z,\qquad
.75\Delta y\le.015\Delta x+.041\Delta z .
$$
第二行中共同的正权 $S_1^{-2}$ 积分可以约去。解得
$$
\Delta x\le.065\Delta z,\qquad \Delta y\le.060\Delta z.
\tag{5}
$$
因 $E/S_1$ 对 $y$ 为奇函数且严格递增，两块的 $y$ 同号或同时为零。选 $\sigma$ 使 $\sigma y\le0$。

记 $d_\sigma=D(\sigma),h_\sigma=D(2\sigma)$，$s=s_2/s_1,\ \zeta=z_2/z_1$。第一行给 $s\zeta^\sigma=-a d_\sigma/(a'd'_\sigma)$，系数非零见[§12.246 式 (2)](3-12-dual-escape.md#coefficient)。第二行前两项的比值记为 $\rho_\sigma$，则
$$
\rho_\sigma=\frac{a'h'_\sigma}{a h_\sigma}s\zeta^{2\sigma},\qquad
\arg(\rho_\sigma^2)=\arg(H'_\sigma/H_\sigma)\pmod{2\pi},
\quad H_\sigma=h_\sigma^2\overline{d_\sigma}^{\,3}d_{-\sigma}.
$$
这里用了 $(s\zeta^{2\sigma})^2=(s\zeta^\sigma)^3/(s\zeta^{-\sigma})$。由 (4)，两项的夹角距零或 $\pi$ 小于 $.08$ 弧度。由 (3) 与 (5)，两项模长之差至多为
$$
\left[\frac{1.22\cdot.065}{.6}
 +\frac{.45(1.39\cdot.065+2.26\cdot.060+1.80)}{2\cdot.79}
\right]\cdot.106<.076.
$$
近同向时合计模大于 $2\cdot.3\cdot.79\cos(.04)>.47$。近反向时合计模小于 $\sqrt{.076^2+(.45\cdot1.22\cdot.08)^2}<.088$。前层单项由[单支下界](3-12-dual-escape.md#coefficient)及奇频部分的二范数界满足
$$
.091<|C_-(\sigma)|\le a_-/\sqrt2<.319 .
$$
故 $\epsilon=1$ 不可能。

现在第二行同样给出两项等模，因而 $S_2/S_1$ 相等。第三行导数界给 $.42\Delta z\le.80\Delta x+.49\Delta y$，结合 (5) 只有三差全零。$v\ge0$ 且 $b>0$，故两套参数相同。第一行迫使 $s\zeta=s/\zeta=-1$，第二行给 $s\zeta^{2\sigma}=-1$，解得 $s=-1,\ \zeta=1$。$\square$

[§12.247　截尾](3-12-dual-tail.md#main) · [§12.249　全谱下界](3-12-dual-floor.md#main)
