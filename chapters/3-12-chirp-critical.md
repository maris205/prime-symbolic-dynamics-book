# 第十二章 §12.223　空间频率相交时，原四条频带还剩多少

用[§12.222 的一般相位](3-12-chirp-return.md#classes)。本节只看 $X\asymp N=\sqrt R$，令 $Y=N\sqrt{ct}$。旧证明用到了分离的离散空间频率。变频后，两条局部频率可以相交，甚至在一段上相等。

<a id="main"></a>

## 一　局部频率决定二次修正

**引理 12.492（变频驻相）。** 固定 $k$，对 $j\ge1$ 置
$$
d=kj,\quad y=kY/\sqrt d,\quad u=y/X,\quad
\chi=\mathbf1_{1\le u<2},\qquad
\tau=\frac{y}{4jX}\Phi_B'(u)^2.
$$
在活跃区间外将相应项置零。用[圆周 Fresnel 算子](3-12-shear-fresnel.md#main) $\mathcal T_\tau e(rs)=e(rs-\tau r^2)$，则
$$
\begin{aligned}
&\frac1{k\sqrt N}\sum_{i<X}w_i C_{B,k}(s_i)\sin(\pi k z_i)\\
&=\frac{(ct)^{1/4}}{\sqrt2}
 \sum_{j\ge1}\frac{(-1)^j\chi}{d^{3/4}}
 \operatorname{Im}\left[e(2Y\sqrt d+1/8)
 (\mathcal T_\tau C_{B,k})(\sqrt X\,\Phi_B(u))\right]+o_{L^2}(1).
\end{aligned}
\tag{1}
$$

**证明。** 先取有限个 $r$，并按[半格替换与光滑截断](3-12-joint-poisson.md#grid)保留固定长度比例的过渡区。令 $v=(n+\kappa_h)/N$，$\kappa_h=1/2-3/(2h)$。在[Poisson 展开](3-12-joint-poisson.md#stationary)的积分中，相位为
$$
N F(v)+\sqrt N\,G(v),\quad
F(v)=ck\sqrt{t^2/v^2-h^2/N^2}+jv,\quad
G(v)=r\sqrt{X/N}\,\Phi_B((Nv-\kappa_h)/X).
$$
对大 $|j|$ 两次分部积分可和，固定 $j\le0$ 时无驻点。其余只有有限个 $j$。用 $v_0=y/N$，$F_0(v)=ckt/v+jv$。在支撑邻域 $F-F_0$ 及前三阶导数为 $O(h^2/N^2)$，$h^2/N=o(1)$。在驻点附近 $F_0''(v_0)=2j/v_0$。对扰动后的驻点展开，位移为 $-G'(v_0)/(\sqrt N F_0''(v_0))+O(N^{-1}+h^2/N^2)$。相位值为
$$
2Y\sqrt d+\sqrt N\,G(v_0)
 -\frac{G'(v_0)^2}{2F_0''(v_0)}+o(1)
=2Y\sqrt d+r\sqrt X\,\Phi_B(u)-\tau r^2+o(1).
$$
驻相振幅仍由 $F_0''(v_0)$ 给出。所用误差在[§12.222 式 (6)](3-12-chirp-return.md#classes) 的导数界下是一致的。具体可在实际驻点两侧取半径 $N^{-2/5}$，外侧用单调一阶导数，内侧保留二次式，归一化后的三次余项至多为 $O(N^{3/2}N^{-8/5})$。端部及空间尾和用[模方矩阵界](3-12-shear-zero.md#main)移去。$\square$

<a id="identity"></a>

## 二　无需假设交点有限

对固定有限集 $\mathcal D$，从 (1) 中收集所有 $d\in\mathcal D$ 的主项，遍历相应的 $B,k$，乘 $2/\pi$ 后记为 $P_{\mathcal D}$。将其中的传播算子换成恒等算子，记未传播振幅为
$$
D_d(t)=\sum_{k\mid d}(-1)^{d/k}
 \sum_{B:\ X_B\le kY/\sqrt d<2X_B}
 C_{B,k}\left(\sqrt{X_B}\Phi_B\left(\frac{kY}{\sqrt d X_B}\right)\right).
$$

**命题 12.493（同频带能量）。** 有
$$
\|P_{\mathcal D}\|_2^2
=\frac{\sqrt c}{\pi^2}
 \sum_{d\in\mathcal D}d^{-3/2}
 \int_1^2\sqrt t\,\mathbb E|D_d(t)|^2dt+o(1).
\tag{2}
$$

**证明。** 先截断 $r$。在一个 $d$ 内，各项的附加空间相位写成 $\sqrt N f(t)$，其中
$$
f(t)=r\sqrt{X/N}\,\Phi_B(y/X),\qquad
-\tau r^2=-L_d(t)f'(t)^2,\quad L_d(t)=\frac{t^{3/2}}{\sqrt{cd}}.
\tag{3}
$$
最后一式由 $y'=y/(2t)$、$jy=Y\sqrt d$ 得到。不同 $d$ 的差频以及全部和频都以 $N$ 阶导数为主，分部积分得 $o(1)$。对同一 $d$ 中两项 $f,g$，比较传播前后的交叉项。其差含有因子
$$
e\big(-L_d(f'^2-g'^2)\big)-1
=(f'-g')\,H(t),
$$
其中
$$
H(t)=-2\pi\mathrm i L_d(f'+g')\int_0^1
 e\big(-s L_d(f'^2-g'^2)\big)\,ds .
$$
$H,H'$ 一致有界。在活跃区间的交集内，乘上 $e(\sqrt N(f-g))$ 后，因子 $f'-g'$ 正好可以用来分部积分，代价 $O(N^{-1/2})$。这个步骤从未除以 $f'-g'$，所以在任意交点集合上都有效。恢复空间尾和即得 (2)。$\square$

在 $d=1,4,16,64$ 中，同一地址 $2^sY$ 依旧读到同一个未传播角。由[§12.212 的四带递推](3-12-joint-finite.md#four)，(2) 的右端有统一正下界。逐点倍角关系虽然在传播后失效，四带平均能量仍保留。这个结论仅针对选出的频带，实际全谱还须处理下文的低高度波。

[§12.222　构造](3-12-chirp-return.md#rule) · [§12.224　高度上的能量分布](3-12-chirp-mass.md#main)
