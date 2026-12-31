# 第十二章 §12.289　降幅随对数高度真正起伏

<a id="main"></a>

## 一　把深度谱改写成三个独立平移

在[相邻配对模型](3-12-growing-baseline.md#model)中取 $\alpha=1/(D+1)$，$D\ge3$ 为整数。令
$$
 h_D(y)=I_t^{-1}\int_1^2 \sqrt t\,
 \mathbf1_{\lfloor y+\frac12\log_2 t\rfloor\equiv0\bmod D}\,dt,
 \qquad
 b_j=\frac{2(1-1/p_{j+1})}{\sqrt{P_j}}\quad (j\ge1).
$$
$h_D$ 是连续的 $D$ 周期函数，它给出一个高度窗内落到重复层的加权比例。取相互独立的正整数随机变量 $J,K,H$，分布为
$$
 \Pr(J=j)=b_j/\mathcal B,\qquad
 \Pr(K=n)=\Pr(H=n)=n^{-3/2}/Z .
$$
这里引入随机变量只是压缩绝对收敛的求和，不给实际返回增加随机输入。

**定理 12.568（最小对数周期）。** 令 $z=\log_2 N$。则
$$
 \boxed{\displaystyle
 \frac{\mathcal F(z)}{F_0}
 =1+\mathbb E\,h_D\!\left(z+\tfrac12\log_2(cP_J K/H)\right).}
\tag{1}
$$
独立平移的归一化首项 $\mathcal F$、共享平移的归一化首项和完整方差相对降幅的首项，都有最小正周期 $D$。两套归一化方差的**差**却在极限中恒定。若以 $\log_2 R$ 代替 $\log_2 N$，最小正周期相应变为 $2D$。

<a id="combine"></a>

## 二　两个相邻深度合成一个权重

**证明。** 从[完整首项公式](3-12-growing-baseline.md#main)出发。固定深度 $d$，令 $p=p_{d+1},A=P_{d+1}$。把 $(p\mathbf1_{p\mid\ell}-1)^2$ 写成 $1+(p^2-2p)\mathbf1_{p\mid\ell}$。第一部分的空间权重为 $A^{-1/2}\ell^{-3/2}$，对数平移中出现 $A/\ell$。第二部分写 $\ell=p n$，权重为 $(1-2/p)P_d^{-1/2}n^{-3/2}$，平移中出现 $P_d/n$。因此 $P_j$ 从 $d=j-1,j$ 两处获得完全相同的平移，系数合计正是 $b_j$。$P_0$ 的单独系数因 $p_1=2$ 而为零。这同时给出 $\sum_j b_j=\mathcal B$。把块数拆成一和重复指示函数，即得 (1)。

<a id="period"></a>

## 三　第一 Fourier 系数不为零

考察频率 $1/D$。右边第一 Fourier 系数是 $h_D$ 的相应系数乘以三个平移因子及一个固定单位相位。写 $\omega=\pi/(D\log 2)$。

- 周期为 $D$、宽度为一的区间指示函数在该频率的系数非零。高度平均再乘一个与 $\int_1^2 t^{1/2+\mathrm i\omega}\,dt$ 成正比的因子，它也非零，因为原函数在两端的模不同。
- $K,H$ 的因子相乘给出 $|\sum_{n\ge1}n^{-3/2+\mathrm i\omega}/Z|^2$。按二的幂分组，原和是奇数部分乘以非零几何级数。奇数部分的首项为一，其余项的绝对值之和小于 $\int_0^\infty(2x+1)^{-3/2}dx=1$。
- 深度因子只须检验 $\sum_{j\ge1}b_j P_j^{\mathrm i\omega}$。前两项夹角为 $\pi\log_2(3)/D\le\pi\log_2(3)/3<2\pi/3$。它们之和的模至少为 $(b_1+b_2)/2$。由 $b_1+b_2>1.59$ 和[级数上界](3-12-growing-reuse.md#ratio) $\mathcal B<2.0872$，剩余项总质量小于 $.498$，不足以抵消。

于是 (1) 的第一 Fourier 系数非零。任何周期 $a$ 都必须满足 $e(a/D)=1$，所以最小正周期为 $D$。由[定理 12.566](3-12-growing-reuse.md#main)，共享平移的首项只少一个严格正常数，降幅首项为这个常数除以正函数 $\mathcal F$，两者都保留同一最小周期。$\square$

<a id="numerical"></a>

## 四　如何计算曲线

对 $\nu=1,\ D=6$，将 $K,H$ 的半对数分别投到同一周期网格，两者差的离散 Fourier 变换为单份变换的模方。乘入深度平移的变换后，与 $h_D$ 作圆周相关。由 $h_D$ 的定义，积分可用 $t^{3/2}$ 的端点值直接给出。具体数据与截断见[图 11.47.1](3-11-growing-classes.md#profile)。

这里还出现了两种不同的来源。相位复用的负交叉项由匹配深度的总比例 $S$ 决定。相对降幅的周期起伏由可重复的物理块和深度频率平移共同决定。即使负交叉项的首项恒定，降幅也会随高度变化。

[§12.287　共同相位](3-12-growing-reuse.md#main) · [§12.288　标签次序](3-12-growing-permutation.md#next) · [§11.47　计算](3-11-growing-classes.md#run) · [§12.290　增长记忆](3-12-long-memory-rule.md#main)
