# 第十二章 §12.171　主部偏差的极限波形与重整化关系

<a id="shape"></a>

## 一　把速度组的入口放大

沿用[§12.170](3-12-merge-bias.md#bound)的幂次范围。先在每个顶层块 $[B-1,2B-2]$ 内取等长组，长度为 $h$。把整数 $p$ 看作格子 $[p-1/2,p+1/2)$ 的中心。整块左端在 $B-3/2$。定义
$$
f(x)=\sqrt{x_+},\qquad
g(x)=f(x-1/2)-\frac23\big(x_+^{3/2}-(x-1)_+^{3/2}\big),
\qquad
\Psi(\theta)=\sum_{j\in\mathbb Z} g(\theta+j).
\tag{1}
$$
$g$ 是平方根在一个格子上的中点值减去积分。它在 $x\le0$ 为零，在 $x\ge2$ 为 $O(x^{-3/2})$，故级数在 $[0,1]$ 上一致收敛，$\Psi$ 连续且周期为一。

**定理 12.418（局部极限）。** 固定 $0<\eta<1/2$，在 $(1+\eta)B\le y\le(2-\eta)B$ 上一致有
$$
\boxed{\quad
\Delta(y)=\frac{\nu\sqrt2\,h^{3/2}}{\sqrt y}
 \left[\Psi\left(\frac{y-(B-3/2)}h\right)+o(1)\right].
\quad}
\tag{2}
$$
若块内各组宽度不等，但相邻组的长度比一致趋于一，同样成立。此时取包含 $y$ 的格子组的长度 $h$ 及左端 $\lambda$，把 $\Psi$ 的自变量换成 $(y-\lambda)/h$。

**证明。** 对距离 $y$ 只有 $O_K(h)$ 的标号 $p$，
$$
f_y(1/p)=\frac{\nu\sqrt2}{\sqrt y}\sqrt{(y-p)_+}\big(1+O_K(h/B)\big).
$$
组内调和平均与标号中点相差 $O(h^2/B)=o(h)$，由对 $1/p$ 的二阶展开可得。设某组的左端为 $a$，长度为 $h'$，置 $x=(y-a)/h'$。将该组的 $\Delta_I$ 除以 $\nu\sqrt2(h')^{3/2}/\sqrt y$，得到
$$
f(x-1/2)-\frac1{h'}\sum_{j=0}^{h'-1}f\left(x-\frac{j+1/2}{h'}\right)+o_K(1)
=g(x)+o_K(1).
$$
平方根在紧区间上一致连续，故误差允许 $y$ 经过入口。固定 $K$，从当前组向前取 $K$ 组，相邻长度比条件使各组的长度都为 $h(1+o_K(1))$，相对坐标为 $(y-\lambda)/h+j+o_K(1)$。其余近区由[§12.170 式 (5)](3-12-merge-bias.md#bound)控制，归一代价 $O(K^{-1/2})$。远区归一代价 $O(\sqrt{h/B})$。先令 $B$ 再令 $K$ 趋于无穷即得。$\square$

<a id="rg"></a>

## 二　每次对半细分留下的差

设
$$
D(\theta)=\sum_{j\in\mathbb Z}
\left[f(\theta+j-1/2)-\tfrac12 f(\theta+j-1/4)
                         -\tfrac12 f(\theta+j-3/4)\right].
$$
此和在 $[0,1]$ 上仍一致收敛。将一个单元分为两半，两个半格的积分相加就是整格的积分。利用 $f(2x)=\sqrt2 f(x)$，得到
$$
\Psi(\theta)=D(\theta)+2^{-3/2}\Psi(2\theta).
\tag{3}
$$
在连续周期函数的一致范数或周期平均二范数上，右端定义的仿射算子收缩比为 $2^{-3/2}$。所以 $\Psi$ 是唯一不动点，且
$$
\Psi(\theta)=\sum_{j\ge0}2^{-3j/2}D(2^j\theta).
\tag{4}
$$
[角度的倍频变换](3-12-merge-fold.md#harmonics)保持二范数。这里多出的 $2^{-3/2}$ 来自半格质量和平方根高度的乘积，它刻画的是速度合并的偏差。

<a id="constant"></a>

## 三　平均为零的波形仍有固定能量

**命题 12.419（极限的 Fourier 系数）。** 取 $\widehat\Psi(k)=\int_0^1\Psi(\theta)e^{-2\pi\mathrm i k\theta}d\theta$，则
$$
\widehat\Psi(0)=0,\qquad
\widehat\Psi(k)=\frac{\Gamma(3/2)(-1)^k}{(2\pi\mathrm i k)^{3/2}}\quad(k\ne0),
\qquad \int_0^1|\Psi|^2=\frac{\zeta(3)}{16\pi^2}.
\tag{5}
$$
幂取从右半平面延续的分支。这里 $\zeta(3)=\sum_{k\ge1}k^{-3}$。

**证明。** 对 $\operatorname{Re}p>0$，将 (1) 的第二项写成在 $[0,1]$ 上平移 $f$ 的积分，有
$$
\int_0^\infty g(x)e^{-px}dx
=\Gamma(3/2)p^{-3/2}
\left(e^{-p/2}-\frac{1-e^{-p}}p\right).
$$
因 $g$ 可积，可令 $p$ 从右趋于 $2\pi\mathrm i k$。原点处括号为 $O(p^2)$，其余整数频率上只余 $(-1)^k$。周期化及 Parseval 恒等式给出 (5)。$\square$

于是等长时，在整个 $y\in[B,2B]$ 上有
$$
\frac1B\int_B^{2B}\Delta(y)^2\,dy
\sim \frac{\nu^2\zeta(3)\log2}{8\pi^2}\frac{h^3}{B}.
\tag{6}
$$
由 (2) 在内区间逐组平均，缓变因子 $1/y$ 可用组首值代替。两端长 $\eta B$ 的部分由[定理 12.416](3-12-merge-bias.md#bound)统一控制，最后令 $\eta\downarrow0$。若 $h/\sqrt B$ 在块内一致逼近连续正函数 $a(y/B)$，则同样得到
$$
B^{-3/2}\int_B^{2B}\Delta(y)^2dy
\longrightarrow C_\nu\int_1^2\frac{a(x)^3}{x}\,dx,\qquad
 C_\nu=\frac{\nu^2\zeta(3)}{8\pi^2}.
\tag{7}
$$
(6)–(7) 也解释了为什么仅核对窗内的平均偏差容易误判。主振荡的均值为零，平方平均却严格为正。

[§12.170　偏差上界](3-12-merge-bias.md#bound) · [§12.172　两种误差的竞争](3-12-merge-balance.md#main) · [§12.175　优化宽度](3-12-merge-optimal.md#width)
