# 第十二章 §12.272　筛孔、绕数与相位一起变化

<a id="model"></a>

## 一　两项限制同时解除

[§12.267](3-12-shared-parity.md#floor)允许改变绕数，要求不同相邻层对各用独立的平移输入。[§12.271](3-12-shared-memory.md#main)允许任意平移相关，先固定了奇偶两列的绕数。现在让每个物理块的每一列自己选择筛孔、绕数和读入过去记录的方式。要分别检查两件事。

1. 能否让一条波及其倍角都在其他层找到抵消项？
2. 这两条波从首项消失后，完整计数是否还能留下四次根波动？

保留[调和速度、端部权重和双谐波](3-12-mobile-rule.md#model)。取 $\nu>0,\ c=\nu/2,\ 0<\alpha<1/2$。物理块 $B=2^{s+1}$ 属于组数层 $r=s-\lfloor\alpha s\rfloor$，组数 $X=2^r$，宽度 $h=B/X$。地址 $X\le n<2X$ 的奇偶性记为 $\rho=n\bmod2$。列 $a=(B,\rho)$ 的返回角为
$$
 x_n=\left\{q_aU-m_aV^2+\eta_a+
 \frac{\epsilon_a}{2\pi}F_{l_r,V}
 \big(2\pi(n/b_a+Q_a(n/X)+\tau_a)\big)+\theta_n^{\rm end}\right\}.
\tag{1}
$$
其中 $l_r=\mathbf1_{3\mid 2X+7}+\mathbf1_{5\mid 2X+7}$。约定如下。

- 每列预选一个奇素数 $b_a$，充分大的层满足 $C^{-1}p_r\le b_a\le Cp_r$，$C$ 固定。端部沿模 $2b_a$ 的各余数列用原独立翻转表。有限个初始块沿用旧表。
- $q_a$ 为任意正整数，无须有界或单调。$m_a,\eta_a,\tau_a$ 为实数，$0\le\epsilon_a\le1$，慢相位 $Q_a$ 的各固定阶正阶导数一致有界。
- 标号预定，或由同一份独立于 $U,V$ 和端部表的预留筛除记录产生。允许不同列间任意相关。证明时可先固定整份记录。规则不读取观测高度。

给定记录、端部表和 $V$，每列剩下整数倍的均匀角 $q_aU$。附加剪切仍是 $V^2$ 的仿射函数，因而[二次踢动、分条与平移](3-12-dual-rule.md#model)仍给出可逆保面积返回。分条所保存的原像编号使改变绕数不损失可逆性。[物理行的角度均匀性、自伴接合与紧预解式](3-12-wind-return.md#read)均保持。

<a id="main"></a>

## 二　完整计数的结论

写 $N=\sqrt R,\ m=p_{\lfloor\log_2 N\rfloor}$，$Y$ 为实际谱计数，$S_v$ 为条件均值。方差取高度窗与公共面积、端部表的平均，
$$
 \mathscr V_R=\int_1^2\mathbb E|Y(\nu Rt)-S_v(\nu Rt)|^2\,dt .
$$

**定理 12.551（非自治绕数与任意平移相关）。** 在 (1) 的条件下，每个充分大的实数窗都满足
$$
 \boxed{\mathscr V_R\gg N,\qquad \|Y-\mathcal M\|_2\gg R^{1/4}.}
\tag{2}
$$
若 $\epsilon_a=O(p_r^{-3})$ 一致成立，两个下界都可以换成双边同阶估计。常数可依赖 $\nu,\alpha,C$ 和统一的光滑界，上界还可依赖振幅界，不依赖绕数大小及平移之间的相关方式。对随机记录，(2) 先对记录条件化成立，再对记录平均仍成立。

下界允许两个指定频带同时丢掉首项。下面先看[四层之间的相消](3-12-joint-chain.md#main)和[两层内外的配合](3-12-joint-columns.md#main)。证明 (2) 的关键是另选两批素数标号，在同一个物理块上读出奇偶角波的和与差。证明分为[选频](3-12-joint-probes.md#main)、[角频投影](3-12-joint-projection.md#main)与[完整求和](3-12-joint-bound.md#main)。

<a id="formula"></a>

## 三　统一记号

按[§12.267 的半格展开](3-12-shared-parity.md#coeff)，角阶 $k\ge1$、格点指标 $j\ge1$ 的频带与地址为
$$
 \delta=\frac{kj}{2b_a},\qquad w_k=kN\sqrt{ct/\delta}.
$$
只在 $X\le w_k<2X$ 时计入。记 $e(u)=\exp(2\pi\mathrm i u)$，$C_{l,V,v}(y)$ 为 $\exp(\mathrm i yF_{l,V})$ 的第 $v$ 个 Fourier 系数。令 $Z_a=q_aU-m_aV^2+\eta_a$。公共角符号 $\sigma=\pm1$ 的贡献为
$$
 \frac{e(-j/(4b_a)+\Delta_{B,k,\delta}+\sigma k Z_a)}4
 \sum_{2v\equiv j\bmod b_a}
 (-1)^{\rho(2v-j)/b_a} C_{l_r,V,v}(\sigma k\epsilon_a)
 e\big(v(Q_a(w_k/X)+\tau_a)\big).
\tag{3}
$$
$\Delta$ 是[真实组宽的相位修正](3-12-joint-poisson.md#main)。同一 $\delta$ 上所有贡献的复数和为 $A_\delta$，保留[原截断](3-12-mobile-tail.md#main)。于是
$$
 \frac{\mathscr V_R}N=
 \frac{\sqrt c}{\pi^2}\sum_{\delta>0}\delta^{-3/2}
 \int_1^2\sqrt t\,\mathbb E|A_\delta|^2\,dt+o(1).
\tag{4}
$$
截断内 $b_a\asymp m$，所有活跃列的最大周期是 $H^{o(1)}$，其中 $H=\exp(\sqrt{\log N})$。对两列分别应用截尾估计，再用二范数三角不等式。列内各角阶对 $U$ 正交，列间的全部同频交叉项保留。[有理数间隔与驻相估计](3-12-mobile-rational.md#stationary)只用周期上界，允许逐列换素数。故 (4) 的误差对这里的全部选择一致。后面若只取部分频带，须在每个入选频带内先把可能相消的项处理完。

[§12.271　固定绕数](3-12-shared-memory.md#main) · [§12.273　四层配对](3-12-joint-chain.md#main) · [§11.46　实验](3-11-joint-winding.md#figure)
