# 第十二章 §12.193　同时计算不同阶相遇的次数

令 $\xi_i$ 为[§12.191](3-12-chain-descent.md#path)的正整数绕数，或第一坐标为正的整数向量。只计 $i,j\in\mathcal A_R$。写
$$
M_{\ell,k}=\#\{(i,j):\ell\xi_i=k\xi_j\},\qquad
D=\sum_\xi r_\xi^2=n_R C_R.
\tag{1}
$$
每个给定的 $\ell,k$ 均有 $M_{\ell,k}\le D$。确实，等式在两侧的不同标号之间给出部分一一对应，对两个重数用 Cauchy–Schwarz 即可。但若对所有阶数逐项使用这个简单估计，会损失一个随截断长度增长的因子。

<a id="count"></a>

## 一　带权总数只损失任意小的幂

**引理 12.447（带权同频计数）。** 固定 $a>0,\ \epsilon>0$。对 $1\le L\le R^a$，
$$
\boxed{\qquad
\sum_{\ell,k\le L}\frac{M_{\ell,k}}{\sqrt{\ell k}}
 \ll_{a,\epsilon} R^\epsilon D .
\qquad}
\tag{2}
$$
常数与绕数大小、质因子个数及严格链长无关。

**证明。** 先按从原点出发的射线分开。在一条射线上把标号写成某个本原向量的正整数倍，记第 $d$ 倍的重数为 $x_d$。若只用正整数标号，则只有一条射线。

给所涉及的每个素数 $p$ 配一个独立均匀的单位复数 $Z_p$，令 $Z(n)=\prod_{p^b\parallel n} Z_p^b$，$Z(1)=1$。这只是用来计数的辅助变量。由唯一分解和圆周积分，$\mathbb E Z(u)\overline{Z(v)}=\mathbf1_{u=v}$。故本射线对左端的贡献恰为
$$
\mathbb E |P|^2 |Q|^2,\qquad
P=\sum_d x_d Z(d),\qquad Q=\sum_{\ell\le L}\frac{Z(\ell)}{\sqrt\ell}.
\tag{3}
$$

取整数 $s>1$。令 $\tau_s(u)$ 为 $u$ 的有序 $s$ 因子分解数，允许因子一。展开 $Q^s$，再用正交性，有
$$
\mathbb E |Q|^{2s}\le
 \sum_{u\le L^s}\frac{\tau_s(u)^2}{u}
 \ll_{s,\delta} L^{2s\delta}
\tag{4}
$$
对任意固定 $\delta>0$ 成立。最后一步只需 $\tau_s(u)\ll_{s,\delta}u^\delta$。对素数幂，$\tau_s(p^b)=\binom{b+s-1}{s-1}\le s^b$，所以大素数可直接用 $p^{b\delta}$ 控制。对剩下的有限多个素数，分子随 $b$ 至多是固定次数的多项式，分别吸收固定常数即可。

另一方面，$\|P\|_\infty\le n_R$ 且 $\|P\|_2^2=\sum x_d^2$，故
$$
\|P\|_{2s/(s-1)}^2\le n_R^{2/s}(\sum x_d^2)^{1-1/s}
\le n_R^{2/s}\sum x_d^2 .
$$
由 Hölder 不等式，(3) 至多为 $O_{s,\delta}(n_R^{2/s}L^{2\delta}\sum x_d^2)$。先取 $s$ 充分大，再取 $\delta$ 充分小，使用 $n_R\ll R$，最后对全部射线相加即得。$\square$

<a id="use"></a>

## 二　怎样和门槛曲率合用

对 $1\le\ell\le L,\ 1\le k\le C_0\ell,\ k\ne\ell$，有
$$
\frac{\ell}{k\sqrt{|k-\ell|}}\ll\frac{L}{\sqrt{\ell k}} .
\tag{5}
$$
若 $k\ge\ell/2$，用 $|k-\ell|\ge1$。若 $k<\ell/2$，用 $|k-\ell|\ge\ell/2$ 和 $k\ge1$。因此在 $L\ll R$ 时，由[异阶相位分离](3-12-chain-curve.md#estimate)和 (2)，
$$
\sum_{\ell\le L}\sum_{\substack{k\le C_0\ell\\ k\ne\ell}}
 \frac{\ell}{k}\frac{M_{\ell,k}}{\sqrt{H|k-\ell|}}
 \ll_\epsilon \frac{L R^\epsilon D}{\sqrt H}.
\tag{6}
$$
左边 $\ell/k$ 的分母来自第 $k$ 阶取整系数，分子来自下一节的检验权重。即便某个绕数可以被非常多的小整数整除，也无需单独估计它的约数个数。

[§12.192　曲率](3-12-chain-curve.md#estimate) · [§12.194　全谱能量下界](3-12-chain-bound.md#main)
