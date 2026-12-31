# 第十二章 §12.255　让新增筛孔决定采样周期

<a id="model"></a>

## 一　每次进入新的组数层，读入下一个素数

[固定周期定理](3-12-dual-period.md#main)的下界常数依赖采样周期。让周期增长以后，原来的第二条频带会移动。新问题有两个。波动会向哪个尺度移动？如果同时削弱剪切，需要削弱多少才能控制完整计数？

沿用[真实调和速度与门槛](3-12-chirp-return.md#rule)，$\nu>0,\ 0<\alpha<1/2$，零位置势。对物理块 $B=2^{b+1}$，令
$$
r=b-\lfloor\alpha b\rfloor,\qquad X=2^r,\quad h=B/X,\quad n=X+i,\quad u=n/X.
$$
每个组数层 $r$ 有一个或两个物理块。按素数递增的次序加入筛孔，令
$$
M_r=p_r\quad(r\ge1),\qquad p_1=2,\ p_2=3,\ p_3=5,\ldots
\tag{1}
$$
同层两块都读最新加入的模 $p_r$ 坐标，进入下一层才改周期。第零层沿用旧角。这里读取的是新坐标 $n\bmod p_r$，不把前 $r$ 个素数的乘积当作本层周期。保留[原有的双孔探针](3-12-dual-rule.md#model)，写
$$
\begin{aligned}
l_r&=\mathbf1_{3\mid 2X+7}+\mathbf1_{5\mid 2X+7},\\
a&=(6+l_r+2V^2)/20,\qquad b_F=(4+l_r+V^2)/20,\qquad \phi=(1+l_r)\pi/3,\\
F_{l_r,V}(\theta)&=a\sin\theta+b_F\sin(2\theta+\phi),\\
P_r(u)&=u+(1+l_r)(u-1)^2/32 .
\end{aligned}
\tag{2}
$$
探针命中数在 $r\bmod4=0,1,2,3$ 时，依次为 $1,0,2,0$。新孔决定快相位，旧孔的多重命中决定波形和慢相位。另给每层一个事先选定的数 $0\le\epsilon_r\le1$，两个振幅同时乘它。以整圈计，返回角为
$$
\begin{aligned}
x_B&=q_BU-m_BV^2+\eta_B,\qquad q_B\in\mathbb Z_{>0},\quad m_B,\eta_B\in\mathbb R,\\
x_n&=\left\{x_B+\frac{\epsilon_r}{2\pi}
 F_{l_r,V}\big(2\pi(n/M_r+P_r(u))\big)+\theta_n^{\rm end}\right\}.
\end{aligned}
\tag{3}
$$
绕数、踢动标号、平移均可逐块预定，不能按高度窗或公共面积坐标选择。端部使用[分余数翻转表](3-12-dual-period.md#formula)，每层按自己的 $M_r$ 分列。有限个小块可沿用旧表。$U,V$ 与翻转表取自不相交的[预留筛除交汇](3-12-wind-return.md#map)。

每组的额外剪切在给定筛表后仍是 $V^2$ 的仿射函数。因此按[命题 12.516](3-12-dual-rule.md#model)用二次踢动、分条重排及平移实现，保面积且可逆。给定 $V$ 和端部表后，整数倍 $q_BU$ 在圆上均匀。[组内分配](3-12-merge-fold.md#fold)保持每条物理行的角度均匀。自伴接合、紧预解式和实际谱计数都沿用[§12.184](3-12-wind-return.md#read)。

<a id="main"></a>

## 二　完整计数的临界振幅

用 $Y(\nu Rt)$ 表示实际计数，$S_v(\nu Rt)$ 表示条件均值，$\mathcal M$ 表示原来的两项主部。以下记
$$
N=\sqrt R,\qquad c=\nu/2,\qquad m=p_{\lfloor\log_2 N\rfloor},\qquad
\mathscr V_R=\int_1^2\mathbb E|Y(\nu Rt)-S_v(\nu Rt)|^2\,dt .
$$
$m$ 是观察者在比较尺度时使用的参考素数，返回规则 (3) 不读取它。期望先对公共面积和端部表取，固定表以后只对公共面积取。

**定理 12.532（新素数周期的临界律）。** 在 (1)–(3) 下，对每个固定 $s\ge0$，若 $\epsilon_r=M_r^{-s}$，则所有充分大的实数 $R$ 都满足
$$
\boxed{\displaystyle
 \mathscr V_R\asymp N\big(1+m^{(3-s)/2}\big),\qquad
 \|Y-\mathcal M\|_2\asymp R^{1/4}\big(1+m^{(3-s)/4}\big).}
\tag{4}
$$
更一般地，对任意预定的振幅序列 $0\le\epsilon_r\le1$，
$$
\boxed{\displaystyle
 \mathscr V_R=O(\sqrt R)\ \text{对所有大窗成立}
 \quad\Longleftrightarrow\quad
 \sup_{r\ge1} M_r^3\epsilon_r<\infty .}
\tag{5}
$$
满足右侧条件时必有 $\mathscr V_R\asymp\sqrt R$。上述结论对任意预定块标号成立，也适用于每套日程下几乎每张预选表。若 (5) 右侧失败，存在一列窗使 $\mathscr V_R/\sqrt R$ 趋于无穷。[定理 12.539](3-12-mobile-threshold.md#all)进一步证明，任意振幅序列在每个充分大的窗上都有四次根均方根下界。

这里 $m\sim(\log_2 N)\log(\log_2 N)$，使用了[第一篇已经用过的素数定理](1-2-wheel-and-window.md)，即由 $\pi(p_r)=r\sim p_r/\log p_r$ 先得 $\log p_r\sim\log r$，再代回。$s=0$ 增加的是对数因子，不能把它误读为 $R$ 的固定正幂。

<a id="scales"></a>

## 三　为什么要看随层增大的角阶

对第 $k$ 角阶和第 $j$ 个格点频率，主相位的驻点地址为
$$
 w=N\sqrt{ct\,kM_r/j},\qquad \delta=kj/M_r .
\tag{6}
$$
这里 $\delta$ 是高度相位中的有理数标号。$k=j=1$ 首先读到 $X\asymp N\sqrt m$。若 $\epsilon_r$ 变小，指数函数里的实际振幅是 $k\epsilon_r$，达到常数量级的角阶移到 $k\asymp m^s$，于是 $j=1$ 读到 $X\asymp N m^{(1+s)/2}$。

| $s$ | 移动波群的角阶 | $j=1$ 所在组数尺度 | 完整均方根的量级 |
|---:|---:|---:|---:|
| 0 | $1$ | $N\sqrt m$ | $R^{1/4}m^{3/4}$ |
| 1 | $m$ | $Nm$ | $R^{1/4}m^{1/2}$ |
| 2 | $m^2$ | $Nm^{3/2}$ | $R^{1/4}m^{1/4}$ |
| 3 | $m^3$ | $Nm^2$ | $R^{1/4}$ |

[下一节](3-12-mobile-tail.md#main)先证明这些波都在统一截断内。[有理频带展开](3-12-mobile-rational.md#main)保留同频项的相位，再分别计算[总量上界](3-12-mobile-split.md#main)、[两条移动频带的下界](3-12-mobile-pair.md#main)和[任意振幅序列的判据](3-12-mobile-threshold.md#main)。最后给出[重整化极限](3-12-mobile-limit.md#main)。

[§12.254　固定周期](3-12-dual-period.md#main) · [§11.44　实算](3-11-mobile.md#figure)
