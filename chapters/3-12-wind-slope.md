# 第十二章 §12.185　角频率相遇以后，二次踢动还要对齐

<a id="kernel"></a>

## 一　两组的精确协方差

采用[§12.184 的返回](3-12-wind-return.md#map)，记 $e(t)=\exp(2\pi\mathrm i t)$，
$$
E_i=G(z_i,w_i)-z_i,\qquad J(x)=\int_0^1 e(-xv^2)\,dv .
$$
对 $g=\gcd(q_i,q_j)$，取 $a=q_j/g,\ b=q_i/g$。两组第一次出现相同角频率时，分别使用第 $a,b$ 阶。

**命题 12.435（共振核）。** 令 $\Delta=am_i-bm_j$、$\delta=a\theta_i-b\theta_j$，则
$$
\mathbb E E_iE_j=\frac2{\pi^2ab}
 \sum_{\ell\ge1}\frac{\sin(\pi\ell a z_i)\sin(\pi\ell b z_j)}{\ell^2}
 \operatorname{Re}\big(e(\ell\delta)J(\ell\Delta)\big).
\tag{1}
$$
保留到第 $K$ 项的误差至多 $2/(\pi^2 ab K)$。整个协方差为 $O((ab)^{-1}(1+|\Delta|)^{-1/2})$。

**证明。** 按[角度的余弦展开](3-12-phase-residual.md#test)，第 $k$ 阶的正角频率为 $kq_i$，系数为 $\sin(\pi k z_i)e(k\theta_i-km_i V^2)/(\pi k)$。先对 $U$ 积分，只保留 $kq_i=k'q_j$，即 $(k,k')=\ell(a,b)$。正负频率合并，对 $V$ 积分即得 (1)。当 $|x|\ge1$，在 $|x|^{-1/2}$ 处分开，右半段按相位导数分部积分一次，得到 $J(x)\ll |x|^{-1/2}$。其余由绝对求和得到。$\square$

要有强交叉项，除了角频率相遇，还要 $am_i-bm_j$ 小，以及两条正弦曲线在高度窗中相近。若 $a z_i=b z_j$ 且 $\Delta=0$，再令 $\delta=1/2$，最先相遇的项为负，但偶数倍项全部为正。

<a id="ray"></a>

## 二　把全部高度的误差分到整数频率上

以下令 $m_i$ 也是整数。对固定高度，在[返回读出](3-12-wind-return.md#map)中暂用 $T$ 代替 $V^2$，记结果为 $\widetilde E(U,T)$。以二维均匀测度取 Fourier 系数。对 $r>0$ 和整数 $s$ 记
$$
A_{r,s}(y)=\pi\int_0^1\int_0^1
\widetilde E(U,T)e(-rU+sT)\,dU\,dT .
$$

**定理 12.436（分方向下界）。** 有
$$
\begin{aligned}
A_{r,s}
 &=\sum_{\substack{i,\ k\ge1\\k(q_i,m_i)=(r,s)}}
     \frac{\sin(\pi k z_i)}k e(k\theta_i),\\
\mathbb E_{U,V}|E(y)|^2
 &\ge \frac1{\pi^2}\sum_{r>0,\ s\in\mathbb Z}|A_{r,s}(y)|^2 .
\end{aligned}
\tag{2}
$$
若所有斜率 $m_i/q_i$ 互异，则
$$
\mathbb E_{U,V}|E(y)|^2\ge
 \tfrac12 \sum_i \{z_i\}(1-\{z_i\}).
\tag{3}
$$

**证明。** 变量 $T=V^2$ 在 $(0,1)$ 上的密度为 $1/(2\sqrt T)\ge1/2$。故真实能量至少是二维均匀能量的一半。后者由 Parseval 等式得到，两个符号的频率贡献相同，没有 $r=0$ 分量。若斜率互异，不同组没有共同的二维频率，均匀能量就是各组方差之和。$\square$

这个下界不要求不同组随机独立。$A_{r,s}$ 是用权 $2V$ 测得的频率分量。原 Haar 分布下相应的无权读数为
$$
A^{\rm H}_{r,s}=\pi\mathbb E_{U,V} E(y)e(-rU+sV^2)
=\sum_{i,k:\, kq_i=r}\frac{\sin(\pi k z_i)}k e(k\theta_i)J(km_i-s).
\tag{4}
$$
二者一般不同。[§12.188](3-12-wind-product.md#leak)将核对后面的构造中这种差异有多大。

<a id="example"></a>

## 三　一个容易失败的增长规则

例如令 $q_i=2^i(2c_i+1)$，$c_i$ 是本组首标号在当前筛表中的命中重数，取 $m_i=1$。每个绕数都不同，$a_i=a_*+1/q_i$ 逼近旧参数。即使某次命中使两组角频率有多个交点，(3) 仍给出独立方差一半的下界。固定幂次宽度下，按[§12.172](3-12-merge-balance.md#variance)取窗平均，得到 $\mathscr V_R\gg R^{1-\alpha}$。

于是要寻找真正的抵消，就要让大量组在同一条从原点出发的整数射线上取值。下一节先在六组中把这件事算清楚。

[§12.184　可逆读出](3-12-wind-return.md#map) · [§12.186　六组共振](3-12-wind-six.md#six) · [§12.187　筛轮日程](3-12-wind-wheel.md#schedule)
