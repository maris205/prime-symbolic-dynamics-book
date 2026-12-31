# 第十二章 §12.222　让剪切的空间频率随组序号变化

[固定周期的往返剪切](3-12-shear-floor.md#main)在 $R\asymp X^{3/2}$ 上激发了一条零阶波。如果让剪切逐渐加快，各处的驻点就会在不同的高度出现。一扇窗里的波动可以降低，降低的部分去了哪里？

<a id="rule"></a>

## 一　由同一份筛除记录决定幅度和频率

沿用[§12.213 的调和速度与端部选角](3-12-shear-return.md#rule)，固定 $0<\alpha<1/3,\ \nu>0$，令
$$
\begin{aligned}
c&=\nu/2,\qquad p=\alpha/(1-\alpha)<1/2,\quad e(s)=\exp(2\pi\mathrm i s),\\
B&=2^{b+1},\qquad h=2^{1+\lfloor\alpha b\rfloor}\asymp X^p,\quad X=B/h,\\
n&=X+i,\quad u_i=n/X,\quad 0\le i<X,\quad t=y/R,\\
v_i^{-1}&=\frac1h\sum_{l=0}^{h-1}(hn-1+l)^{-1},\qquad
z_i(t)=\nu h\sqrt{((Rt/v_i)^2-1)_+}.
\end{aligned}
\tag{1}
$$
本组保留零位置势，按[实际整数计数](3-12-wind-return.md#read)计算 $\mathscr V_R$。主窗为 $1\le t\le2$，只在研究能量随高度移动时把 $t$ 扩展到正半轴的紧区间。

仍取 $c_X=\mathbf1_{3\mid2X+7}+\mathbf1_{5\mid2X+7}$，令
$$
\begin{aligned}
\lambda_X&=(2+c_X)/4,\qquad
\beta_B(V)=\frac{2+c_X+1/4+\lambda_X(V^2-1/4)}{10},\\
\ell_X&=(1+c_X)/16,\qquad
\Phi_X(u)=u+\tfrac12\ell_X(u-1)^2,\qquad
s_i=\sqrt X\,\Phi_X(u_i).
\end{aligned}
\tag{2}
$$
$c_X$ 记录同一探针被两个筛孔命中的次数。$\lambda_X$ 沿用旧记号，$\ell_X$ 单独控制升速。三个升速值是预先选定的模型参数。由于
$$
s_{i+1}-s_i=\frac{1+\ell_X(i+1/2)/X}{\sqrt X},
$$
组间的相位增量从约 $1/\sqrt X$ 连续增加到约 $(1+\ell_X)/\sqrt X$。这是有限块内的变频，后文不假定由此产生混合性或正熵。

<a id="map"></a>

## 二　二维返回与均匀性

取独立均匀的 $U,V$ 及[独立端部表](3-12-shear-return.md#centering) $W$。$q_B$ 是正整数，$m_B,\eta_B$ 为实数，各标号及筛孔在观测前给定，可非单调。写
$$
x_B=\{q_BU-m_B V^2+\eta_B\},\qquad
x_i=\{x_B+\beta_B(V)\sin(2\pi s_i)/(2\pi)+\theta_i(W)\}.
\tag{3}
$$

**命题 12.491（变频返回）。** (3) 仍由保面积双射的非自治复合实现，每一物理行的角度单独均匀，自伴接合与紧预解式保持不变。

**证明。** 取 $d_i=\sin(2\pi s_i)/(20\pi)$。在[原来的踢动、分条和平移](3-12-wind-return.md#map)中使用
$$
C_i=T_{\eta_B+(2+c_X+(1-\lambda_X)/4)d_i+\theta_i}
 B_{q_B} K_{a_*+(m_B-\lambda_Xd_i)/q_B},\qquad
F_i=C_{i+1}C_i^{-1}.
\tag{4}
$$
固定表后各因子均可逆保面积。展开第一坐标得到 (3)。条件于 $V,W$，$U$ 的整数倍加平移仍为圆周均匀分布。再用[组内折叠与分配](3-12-merge-fold.md#fold)及[原算子定义](3-12-merge-return.md#operator)。$\square$

记 $w_i$ 为[端部保留概率](3-12-near-taper.md#rule)，
$$
C_{B,k}(s)=\cos(2\pi kx_B+k\beta_B(V)\sin(2\pi s))
=\sum_{r\in\mathbb Z} b_{B,k,r} e(rs).
$$
先对独立表平均，中心计数的块贡献为
$$
M_B=\frac2\pi\sum_{k\ge1}\frac1k
 \sum_{i<X}w_i C_{B,k}(s_i)\sin(\pi k z_i).
\tag{5}
$$
[端部余项](3-12-shear-return.md#centering)的粗估计只用到有界跳点数。故从 $\sum M_B$ 返回真实中心计数时，全部余项二范数之和仍是 $o(\sqrt R)$，在原临界块 $X\asymp\sqrt R$ 内为 $o(R^{1/4})$。结论适用于独立表平均，也适用于对每个固定日程预先选定的几乎任一张表。

<a id="classes"></a>

## 三　哪些结果需要二次相位

以下也考虑把 (2) 的 $\Phi_X$ 换成一般实函数 $\Phi_B$，它独立于 $U,V,W$，在 $[1,2]$ 上满足
$$
1\le\Phi_B'(u)\le19/16,\qquad
\|\Phi_B''\|_\infty+\|\Phi_B'''\|_\infty\le C .
\tag{6}
$$
这里允许局部频率反复升降，也允许 $u^2\Phi_B'(u)$ 折返。必要时把 $\Phi_B(1)$ 减去任意常数，在相位中另记相同的常平移。

- 对 (6) 证明旧频带的能量恒等式、新波的高度分布公式及无穷多个窗上的全谱下界。
- 对 (2) 进一步证明逐窗的全谱上下界。不同结论对相位曲线的要求将在证明中分别指出。

[§12.221　缩幅限制](3-12-shear-decay.md#main) · [§12.223　旧频带](3-12-chirp-critical.md#main) · [§12.224　高度分布](3-12-chirp-mass.md#main) · [§11.41　实算](3-11-chirp.md#figure)
