# 第十章 §10.12　按平均间距缩放以后，相位谱趋向什么

[§6.19](2-6-primorial-phase.md#circle) 给出一个确定性的重整化关系 $E_{Mp}(x)=E_M(x)E_M(px)$。随着筛层增长，幸存点越来越稀。同样长的一段整数，能看见的相位翻转越来越少。若把平均幸存间距缩成一个单位，会得到一个不依赖筛深的极限吗？

本节的概率是完整筛轮上的均匀平移。先证明计数的极限，再从计数推出相位的极限谱。真实素数的相邻间距并未假定服从同一分布。

<a id="thin"></a>

## 一　从逐个素数到一段筛层

沿用 $M=M_z$、$\rho=\rho_z=\varphi(M)/M$。取整轮均匀起点 $T$。在缩放坐标中，把相对格 $j$ 放在 $\rho j$，只留下 $b_M(T+j)=1$ 的点。每单位长度的平均点数趋于一。

**引理 10.29（深筛的独立稀疏化近似）。** 取连续 $H$ 格，先固定到 $y$ 的所有筛孔，设 $z>y>H$。继续筛到 $z$，与下述试验在整段掩码上的总变差距离为 $O(H^2/y)$，对旧孔位一致。试验独立保留每个旧候选，保留率为
$$
\theta_{y,z}=\prod_{y<q\le z}(1-1/q)=\rho_z/\rho_y .
\tag{1}
$$

**证明。** 对 $q>H$，一个均匀禁余类在这段中每个指定位置以概率 $1/q$ 命中，至多命中一次。若对 $H$ 格各自独立以 $1/q$ 删除，多次命中概率至多 $\binom H2/q^2$，各单次命中概率之差的总和也至多 $H(H-1)/q^2$。空命中概率的差由其余项控制。逐层耦合再用 $\sum_{q>y}q^{-2}\ll 1/y$ 即可。旧掩码与各层结果逐位取 AND 不会增加差异。$\square$

**定理 10.30（平均间距下的计数极限）。** 在任意固定有限组两两不交的有界半开区间内，缩放后的幸存点数联合趋于独立 Poisson 随机变量，各自的均值为区间长度。

**证明。** 包住这些区间所需的格数 $H\asymp1/\rho_z\asymp\log z$，取 $y=H^3$，最终 $H<y<z$。由 [Mertens 乘积定理](1-2-wheel-and-window.md)，$\theta=\rho_z/\rho_y\to0$。对长 $a$ 的区间，记其中的旧候选数为 $N$，由 [§12.11 式 (8)](3-12-henon-phase-recovery.md#decode)，
$$
\mathbb E(\theta N)=a+O(\rho_z),\qquad
\operatorname{Var}(\theta N)\le\theta^2\mathbb E N=o(1).
$$
故 $\theta N\to a$ 依概率成立，有限组区间同时成立。给定旧候选，独立保留模型的联合生成函数为 $\prod_j(1+\theta(s_j-1))^{N_j}$。在 $0\le s_j\le1$ 时有界且依概率趋于 $\exp(\sum_j a_j(s_j-1))$，取期望即得极限。引理 10.29 的误差为 $O(1/H)$。$\square$

**一段筛层的重整化。** 固定 $\alpha>1$，在同一个大轮起点上比较 $z$ 与 $z^\alpha$ 两层。在旧平均间距下的有界窗口里，引理 10.29 的误差为 $O((\log z)^2/z)$。保留率 $\theta_{z,z^\alpha}\to1/\alpha$。换到新平均间距后，每个保留点的坐标也乘以 $\theta_{z,z^\alpha}$。于是极限更新有两个步骤。

1. 每点独立以概率 $1/\alpha$ 保留。
2. 将保留点的坐标除以 $\alpha$。

记此随机更新为 $\mathcal T_\alpha$。先后施行 $\mathcal T_\alpha,\mathcal T_\beta$ 等于施行 $\mathcal T_{\alpha\beta}$，因为保留概率和坐标倍率分别相乘。强度一的 Poisson 点过程在这个更新下分布不变。这里给出的是在有界窗口上由筛法导出的极限更新。有限层的单步规则由 [§6.19 式 (5)](2-6-primorial-phase.md#circle) 精确给出。

<a id="correlation"></a>

## 二　相位相关的极限

记 $e=e_M$，$C_z(h)=M^{-1}\sum_t e(t)e(t+h)$，求和遍历一轮。对 $h\ge0$，
$$
C_z(h)=\mathbb E(-1)^{\sum_{0\le j<h} b_M(T+j)} .
\tag{2}
$$

**推论 10.31（翻转过程）。** 若整数滞后满足 $\rho_z h_z\to s$，则
$$
C_z(h_z)\longrightarrow e^{-2|s|}.
\tag{3}
$$
在任意有限组缩放时刻上，相位的联合分布趋于初相位等概率取正负、每遇到一个单位强度 Poisson 点就翻转一次的平稳过程。

**证明。** 相关为偶函数。先固定区间 $[0,|s|)$，由定理 10.30，奇偶平均趋于 $\sum_{j\ge0}(-1)^j e^{-|s|}|s|^j/j!=e^{-2|s|}$。替换成实际滞后只多读或少读期望为 $o(1)$ 的幸存点，故得 (3)。

还需说明最左时刻的相位与随后的局部配置在极限下独立。把最左时刻作为新的均匀起点，其余时刻均落入 $O(\log z)$ 格。任何配置事件的指示函数都是这一窗口上的有界词函数。由[定理 12.38 第一式](3-12-primorial-cancellation.md#bound)，其与入口相位的乘积均值一致趋于零。故该事件在正、负入口上的概率各为总概率的一半加 $o(1)$。再用不交区间计数的联合极限即可。仅由二点相关本身不能推出这一步。$\square$

<a id="spectrum"></a>

## 三　一个柯西型功率谱

取中心频率指标 $-(M-1)/2\le j\le(M-1)/2$，定义
$$
a_j=\frac1M\sum_{t=0}^{M-1} e(t)e^{-2\pi i jt/M},\qquad
\mu_z=\sum_j |a_j|^2\,\delta_{2\pi j/(M\rho_z)} .
\tag{4}
$$
Parseval 恒等式给出总质量一。这里用离散相位的功率，未乘阶梯函数连续积分带来的 $\operatorname{sinc}$ 因子。

**定理 10.32（相位功率谱的弱极限）。** 当 $z\to\infty$，
$$
\boxed{\qquad \mu_z\ \Longrightarrow\
\frac{2}{\pi(4+\omega^2)}\,d\omega .\qquad}
\tag{5}
$$

**证明。** 对整数 $h$，有限 Fourier 反演给出 $\int e^{i\rho_z h\omega}\,d\mu_z=C_z(h)$。要用 (3)，还须从格点频率过渡到每个固定实数。由 $C_z(1)=1-2\rho_z$ 和 $|2\pi j/M|\le\pi$，
$$
\int (\rho_z\omega)^2\,d\mu_z
\le\frac{\pi^2}2\int (1-\cos(\rho_z\omega))\,d\mu_z
=\pi^2\rho_z .
$$
取 $h$ 为 $s/\rho_z$ 的最近整数，两处特征函数之差至多 $\tfrac12\int|\rho_z\omega|\,d\mu_z\le\pi\sqrt{\rho_z}/2$。因此每个实数 $s$ 处均趋于 $e^{-2|s|}$。用 [Lévy 连续性定理及柯西分布的特征函数](https://psdey.web.illinois.edu/MATH562FA21/math561sp21.pdf#page=55) 得 (5)。$\square$

这解释了为何要以平均间距重标时间。若在 (4) 中保留原格频率 $2\pi j/M$，上面的二阶矩界表明谱质量全部趋向零频点。缩放后才出现有宽度的连续极限。弱收敛也不要求缩放后的二阶矩收敛。极限柯西分布没有有限二阶矩。

这里的谱测度是饱和乙相位沿有限循环移位的功率分布。返回导数的两个乘子及希尔伯特–波利亚问题中待构造的自伴算子各有不同的定义。不能由 (5) 推断零点分布。

[§11.10　谱曲线与递增筛的区间实验](3-11-primorial-checks.md) · [§12.15　局部读数的相位抵消](3-12-primorial-cancellation.md) · [§12.16　两条轨道的扩张差](3-12-primorial-multipliers.md)

[§10.13　稀疏化的固定点与扰动谱](3-10-thinning-fixed-points.md) · [§12.21　扩张差的低频谱](3-12-low-frequency.md#low)
