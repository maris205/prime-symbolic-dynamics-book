# 第六章 §6.19　递增筛的相位重整化

[§6.18](2-6-henon-sieve.md) 让一个筛轮决定一条周期日程。[§12.14](3-12-henon-residue.md#asymptotic) 固定旧轮，只改变新加入的素数。本节把新轮作为下一步的旧轮。先回答一个最简单的问题。能否在每次加筛时，只变换同一个空间上的一个函数，同时保留隐藏相位和全部筛词？

<a id="clocks"></a>

## 一　两种非自治演化

令 $z\ge3$，记
$$
M_z=\prod_{3\le q\le z,\ q\ {\rm prime}} q,\qquad
\rho_z=\frac{\varphi(M_z)}{M_z},\qquad b_M(t)=\mathbf1_{(2t+1,M)=1}.
\tag{1}
$$
若下一素数是 $p$，就有 $M_p=pM_z$。我们同时关心两种观测。

- **沿筛层。** 在每个 $M_z$ 的完整轮上观察两条饱和乙轨道，并把观测按轮长归一化。一步更新会改变全部整数位置的筛状态。
- **沿位置。** 对 $t\ge1$，只读 $b_{M_{\sqrt{2t+1}}}(t)$，空积取一。每到一个奇素数的平方，才从该处起激活新筛。相位和几何轨道跨越所有接缝，始终不重置。

第二种观测给出奇素数。第一种观测在每层都有一整个周期可用，第二种在一个筛深上通常只走很短的一段。从第一种得到的整轮平均，不能直接当作第二种的时间平均。

<a id="step"></a>

## 二　新相位只需旧相位的两次取值

对任意奇平方自由 $M>1$，以 $e_M(0)=1$ 固定乙规则在零点读 $A$，在每格**读入前**记相位
$$
e_M(t+1)=e_M(t)(-1)^{b_M(t)},\qquad
b_M(t)=\frac{1-e_M(t)e_M(t+1)}2 .
\tag{2}
$$
每轮有偶数次翻转，所以 $e_M$ 以 $M$ 为周期，按此延拓到负时刻。换初始标签只使整列反号。以下始终固定零点的标签。

**定理 6.52（单层相位递推）。** 对 $p=2k+1$ 为不整除 $M$ 的奇素数，设
$$
r_p(t)=\left\lfloor\frac{t+k}{p}\right\rfloor .
$$
则每个整数位置都满足
$$
\boxed{\quad e_{Mp}(t)=e_M(t)\,e_M(r_p(t)).\quad}
\tag{3}
$$

**证明。** 可能删点的位置恰为 $pj+k$。因 $2(pj+k)+1=p(2j+1)$ 且 $(p,M)=1$，该处旧掩码为 $b_M(j)$。对 $t\ge0$，严格在 $t$ 之前的非负候选删点数是 $r_p(t)$。其中真正删去的旧幸存点数为 $\sum_{j<r_p(t),\,j\ge0} b_M(j)$，故相位之比为 $e_M(r_p(t))$。两边均以 $Mp$ 为周期。$\square$

这一式也给出 [§12.12 的相对相位](3-12-henon-history.md#blocks) $d_t$ 的完整来源。恰在候选删点本身，第二因子还没有翻转，下一格才翻转。[独立 Lean 证明](../lean/PrimorialPhase.lean)验证整除位置、整商与相位公式，旧掩码的继承性使用上面的互素关系。

例如 $3\to15$ 时 $e_3=(+,-,-)$。按式 (3)，把旧相位每个格子拉长五倍，零点取拉长格的中心，再与三周期的原列逐位相乘。这一步无需先构造十五格的新掩码。

<a id="circle"></a>

## 三　在同一个圆上重整化

在 $\mathbb T=\mathbb R/\mathbb Z$ 取右连续阶梯函数
$$
E_M(x)=e_M\big(\lfloor Mx+1/2\rfloor\big).
\tag{4}
$$
每个格子宽 $1/M$，格心在 $t/M$。换轮长后，定义域仍为同一个单位圆。

**定理 6.53（圆上的精确演化）。** 定义 $\mathcal R_p F(x)=F(x)F(px)$。则
$$
E_{Mp}=\mathcal R_p E_M,\qquad
\mathcal R_p\mathcal R_q F(x)=F(x)F(px)F(qx)F(pqx)=\mathcal R_q\mathcal R_p F(x).
\tag{5}
$$
从 $M=3$ 出发，按后续奇素数依次作用即可。若要描述许多层，只需取所有新增素数的子集乘积 $d$，包括空积，把 $E_M(dx)$ 全部相乘。

**证明。** 在 (3) 取 $t=\lfloor Mpx+1/2\rfloor$。因 $k$ 为整数，$\lfloor(t+k)/p\rfloor=\lfloor Mx+1/2\rfloor$，即得 (5) 第一式。第二式直接代入，归纳得多层公式。$\square$

$\mathcal R_p$ 的下标随筛层变化。这是一族可交换的非线性变换。一般 $\mathcal R_p\mathcal R_q$ 与一次施行 $\mathcal R_{pq}$ 不同。后者只含两个因子。以下称 (5) 为相位重整化，所指的是换轮长、缩回单位圆并精确保留全部读数。它没有预设某个普适的标量倍率。

**分圆多项式的读法。** 令 $h=\varphi(M)$，记 $\Phi_{2M}$ 为首一分圆多项式。除跳点外，
$$
E_M(x)=\operatorname{sgn}\!\left(e^{-\pi i h x}\Phi_{2M}(e^{2\pi i x})\right).
\tag{6}
$$
事实上，原始 $2M$ 次单位根恰在 $x=(2t+1)/(2M)$ 且 $b_M(t)=1$ 的位置。共轭根两两配对，去掉相位因子后每对给出 $2\cos(2\pi x)-2\cos(2\pi x_0)$。乘积实值，在零点为正，每个零点单重。其变号位置和初值与 (4) 相同。在跳点取右极限即可。由此，算术筛的删除规则也能在单位圆上读作实三角多项式的符号更新。

<a id="modes"></a>

## 四　各频率怎样更新

记 $c_M(j)=\int_0^1 E_M(x)e^{-2\pi i jx}\,dx$，$\operatorname{sinc}v=\sin(v)/v$，在零点取一。逐格积分及 (5) 给出
$$
c_M(j)=\operatorname{sinc}(\pi j/M)\frac1M\sum_{t=0}^{M-1} e_M(t)e^{-2\pi i jt/M},\qquad
c_{Mp}(j)=\sum_{\ell\in\mathbb Z}c_M(\ell)c_M(j-p\ell).
\tag{7}
$$
第二式可先把 $E_M(px)$ 用 Fourier 部分和在 $L^2$ 中逼近，再乘有界的 $E_M(x)$ 取系数。每个固定 $j$ 的级数由柯西不等式绝对收敛。特别在零频，
$$
\frac{B_{Mp}}{Mp}=\left(\frac{B_M}{M}\right)^2+
\sum_{\ell\ne0}c_M(\ell)c_M(-p\ell),\qquad B_M=\sum_{t=0}^{M-1}e_M(t).
\tag{8}
$$
因此只追踪平均相位会丢掉非零频率的贡献。相位函数则由 (2) 恢复掩码，继而确定两种初相位的字母和邻对日程。它足以确定[真实乘子](3-12-henon-local.md#slope)，但计算乘子还需几何方程。

[§10.12　平均间距下的极限谱](3-10-primorial-spectrum.md) · [§12.15　整轮相位抵消](3-12-primorial-cancellation.md) · [§12.16　乘子差与自然素数间距](3-12-primorial-multipliers.md)

[§6.20　相位重整化的固定点与线性化](2-6-phase-fixed-points.md) · [§12.24　整商公式怎样决定单步波动](3-12-next-prime-limit.md#decorrelate)
