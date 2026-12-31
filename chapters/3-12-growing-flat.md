# 第十二章 §12.283　给每个余数一个不同绕数的代价

<a id="main"></a>

## 一　平坦的 Fourier 能量

**定理 12.562（块内绕数互异）。** 若[增长余数类模型](3-12-growing-rule.md#model)中每个充分大的物理块内 $M_r$ 个绕数两两不同，则
$$
 \boxed{\displaystyle
 \mathscr V_R\asymp N m^{L/2},\qquad
 \|Y-\mathcal M\|_2\asymp R^{1/4}m^{L/4}.}
\tag{1}
$$
不同物理块之间仍可任意复用绕数与储存的平移。

**证明。** 固定 $V,u,k,j$，余数 $s$ 各有自己的正角频率 $kq_{B,s}$。关于 $U$ 的正交性给出精确等式
$$
 \mathbb E_U |D_{B,k,j}(u)|^2=\frac1{2M_r}.
\tag{2}
$$
这条式子不依赖各列平移和慢相位。例如按 $q_{B,s}=2^s$ 编号时，固定角阶频率互异，奇数角阶彼此也不能跨不同编号相撞，见[二次幂绕数引理](../lean/GrowingClasses.lean)。证明只用前一种互异性。

<a id="lower"></a>

## 二　一个很低的空间阶已经足够

令 $X_*=N m^{L/2}$。在不超过 $X_*\sqrt{c/100}$ 的最大二次幂及其下方共 $L_0$ 层选一个单块层 $X$，$L_0$ 见[引理 12.560](3-12-growing-position.md#main)。此时 $A=cR m^L/X^2\in[100,100\cdot4^{L_0})$。取一个整数 $j\in[.7A,.9A]$。因 $M_r/m^L\to1$，
$$
 (w_1/X)^2=\frac{At}j\frac{M_r}{m^L}\in[1,4)
$$
对充分大窗内所有 $t$ 成立。$j$ 有固定上界，充分大时与 $M_r$ 互素。$\delta=j/M_r$ 保留全部 $L$ 个素因子，其他层的周期不可能包含这整组素数。本层的 $k'\ge2$ 地址至少翻倍，故该带只有这一项。由 (2)，其归一化贡献为
$$
 \frac{\sqrt c I_t}{\pi^2}\left(\frac{M_r}j\right)^{3/2}\frac1{2M_r}
 \asymp m^{L/2},\qquad I_t=\int_1^2\sqrt t\,dt .
$$

<a id="upper"></a>

## 三　同频项合起来不会改变这个量级

令 $W_X=(X/X_*)^{1/2}+(X_*/X)^{1/2}$。按块用加权 Cauchy 不等式，$\sum_B W_X^{-1}\ll1$。块内固定 $\delta$ 后，$d=\delta M_r=kj$ 必为正整数。至多有 $\tau(d)$ 项，故由 (2)，块内和的平方平均至多为 $\tau(d)^2/(2M_r)$。

给定 $d$ 后，若块活跃，则
$$
 X/X_*\asymp k/\sqrt d,\qquad 1\le k\le d .
$$
因此所有候选块的 $W_X$ 之和为 $O(d^{1/4})$，这是在 $d^{-1/2}$ 到 $d^{1/2}$ 的固定倍数范围内作二进求和。乘 $\delta^{-3/2}$ 后，
$$
 \mathscr V_R/N\ll m^{L/2}\sum_{d\ge1}d^{-5/4}\tau(d)^2+o(1)
 \ll m^{L/2}.
$$
最后一步用[约数函数的小幂上界](3-12-chain-collisions.md#count)。合并两端并换回原主部即得 (1)。$\square$

固定一阶的总能量是 $1/2$。把它均摊到所有余数频率以后，最低几个 $j$ 也得到 $1/(2M_r)$。而完整谱对这些频率的权重达到 $M_r^{3/2}$ 量级。要避免额外损失，必须让低频获得更少的能量。

[§12.282　完整下界](3-12-growing-floor.md#finish) · [§12.284　筛除深度](3-12-growing-depth.md#main)
