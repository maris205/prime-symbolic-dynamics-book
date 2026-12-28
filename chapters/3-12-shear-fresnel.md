# 第十二章 §12.214　驻相区间内的 Fresnel 相位

采用[§12.213 式 (5)](3-12-shear-return.md#centering)。先看 $X\asymp N=\sqrt R$，固定角谐波 $k$。将实余弦作空间 Fourier 展开
$$
C_{B,k}(s)=\sum_{r\in\mathbb Z}b_{B,k,r}e(rs),
\qquad
\mathcal T_\tau C(s)=\sum_r\widehat C(r)e(rs-\tau r^2).
\tag{1}
$$
$\mathcal T_\tau$ 是圆周上的酉算子。它把每个空间频率乘以模为一的二次相位。$C$ 实值时，结果一般为复值。

<a id="main"></a>

## 一　给原来的驻相公式加入空间边带

**引理 12.482（临界块的振幅）。** 写 $Y=N\sqrt{ct}$，$d=kj$，$y=kY/\sqrt d$，$\chi=\mathbf1_{X\le y<2X}$。对[§12.213 的两种剪切](3-12-shear-return.md#rule)，均有
$$
\begin{aligned}
&\frac1{k\sqrt N}\sum_{i<X}w_i C_{B,k}(n/\sqrt X)\sin(\pi k z_i)\\
&\quad=\frac{(ct)^{1/4}}{\sqrt2}
 \sum_{j\ge1}\frac{(-1)^j\chi}{d^{3/4}}
 \operatorname{Im}\left[
 e(2Y\sqrt d+1/8)
 \mathcal T_{y/(4jX)} C_{B,k}(y/\sqrt X)\right]+o_{L^2}(1).
\end{aligned}
\tag{2}
$$
误差对 $X/N$ 在固定正紧区间内一致。$r$ 是附加的空间频率，$j$ 是离散求和的对偶整数，两者需要分开。

**证明。** 先保留有限多个 $r$。对 $e(kz_i/2)$ 加上 $e(rn/\sqrt X)$，因 $C$ 为实函数可在最后统一取虚部。在[§12.207 式 (6)](3-12-joint-poisson.md#stationary)中把 $j$ 换成 $j+r/\sqrt X$，外部格点因子为 $e(-(j+r/\sqrt X)\kappa_h)$，其中 $\kappa_h=1/2-3/(2h)$。固定 $r$ 时，$j\le0$ 在本尺度仍无驻点。原有宽度修正为 $O(h^2/N)=o(1)$。对可能活跃的有限个 $j\ge1$，
$$
2Y\sqrt{k(j+r/\sqrt X)}
=2Y\sqrt d+\frac{ry}{\sqrt X}-\frac{r^2y}{4jX}
+O_{k,r}(N^{-1/2}).
\tag{3}
$$
归一化振幅的变化为 $o(1)$，驻点相对位移为 $O(X^{-1/2})$，在高度二范数下可保留原指示函数。格点因子趋于 $(-1)^j$。可先按[半格换元与光滑截断](3-12-joint-poisson.md#grid)留固定小的端段，最后再令其相对长度趋零。

固定 $k$ 时，(1) 的系数对 $U,V$ 一致快速衰减，因空间变量的各固定阶导数一致有界。对单个 $r$，用[差频模方矩阵](3-12-near-early.md#early)得归一化和的二范数一致有界，附加相位与高度无关。故展开前后都能用系数绝对和控制 $r$ 尾部。$\square$

<a id="defect"></a>

## 二　倍角关系究竟在哪里改变

同一地址从 $(k,j)$ 换到 $(2k,2j)$ 时，$y$ 不变，传播参数 $\tau=y/(4jX)$ 减半。令 $P(u)=2u^2-1$。旧公式中后一阶等于 $P(C)$。新公式需要比较
$$
\mathcal T_{\tau/2}P(C)
\quad\text{与}\quad P(\mathcal T_\tau C).
$$
取空间均值，再取实部，左减右为
$$
\boxed{\displaystyle
2\sum_r|\widehat C(r)|^2\big(1-\cos(4\pi\tau r^2)\big).}
\tag{4}
$$
这是因为 $\widehat C(-r)=\overline{\widehat C(r)}$，取平方时两个乘子相乘。若第一空间频率非零且 $2\tau\notin\mathbb Z$，(4) 严格为正。例如单向转动的第一阶仅有 $r=\pm1$，(4) 等于 $1-\cos(4\pi\tau)$。正弦剪切取 $k=1,x_B=1/4$ 也有非零第一频率，因为 $\sin(\beta\sin u)\sin u$ 几乎处处为正。

这样，直接对传播后的局部振幅逐点套用旧倍角证明已经不成立。还须考察不同空间频率在整个高度窗上的相对相位。

[§12.213　返回](3-12-shear-return.md#rule) · [§12.215　频带能量](3-12-shear-bands.md#main)
