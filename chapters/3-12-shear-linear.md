# 第十二章 §12.220　哪些周期剪切能避开新驻点

<a id="main"></a>

## 一　先看单向转动

取 $f_B(s,V)=s$，即每相隔 $\sqrt X$ 个组多转一圈。沿用[§12.213 的条件](3-12-shear-return.md#rule)。

**推论 12.488（单向转动）。** 对 $0<\alpha<1/3$，仍有 $\mathscr V_R\asymp R$。

**证明。** [截断](3-12-shear-early.md#main)和[入口估计](3-12-shear-entry.md#main)对该模型也成立。[零阶展开](3-12-shear-zero.md#main)中只有 $r=k$ 的正支，$b_{B,k,k}=e(kx_B)/2$。此时 $u_0=\sqrt{at}$ 与 $k$ 无关，实际驻相值 $\Psi_{B,k,k}=k\Psi_{B,1,1}$。

相遇要求 $X'/X=(k'/k)^4$，两块同时活跃又要求 $u'_0/u_0=(X/X')^{3/4}\in(1/2,2)$。因 $X'/X$ 是二次幂，而 $k'/k$ 有理，只能有 $X'=X,\ k'=k$。例如频率条件本身允许 $X'=16X,\ k'=2k$，但这两块的驻点不能同时在各自块内。[有限尺度核对](../lean/StationaryShear.lean)另列出了整数斜率的情形。

取[§12.219 式 (4)](3-12-shear-floor.md#frequency)的子窗。单块已给正能量。若有两块，令 $\xi_i=x_i^*+\Psi_{i,1,1}$，其中 $x_i^*$ 表示两块各自的共同角。去掉两阶共有的正权重，第一、二阶的能量和为
$$
|e(\xi_1)+e(\xi_2)|^2+\tfrac18|e(2\xi_1)+e(2\xi_2)|^2
=2+2z+\tfrac12z^2\ge\tfrac12 ,
$$
这里 $z=\cos(2\pi(\xi_1-\xi_2))$。权重 $1/8$ 来自[§12.216 式 (2)](3-12-shear-zero.md#main) 中的 $k^{-1}r^{-1/2}$ 取 $r=k$ 后平方。由同一截断论证得结论。$\square$

<a id="necessary"></a>

## 二　一般周期剪切的必要条件

允许 $f_B(s,V)$ 随块改变，只要求 $e(f_B)$ 关于 $s$ 为光滑的一周期函数，且 $A_k=e(kf_B)$ 的 Fourier 系数满足[§12.217 式 (3)](3-12-shear-early.md#coeff)的一致估计。定义
$$
a_{B,k,r}(V)=\int_0^1 e(k f_B(s,V)-rs)\,ds .
\tag{1}
$$
称只对应一个块的 $X$ 为单层。因连续三步中 $b-\lfloor\alpha b\rfloor$ 至少走两步，重复层的两个邻层都是单层，所以单层无穷多。

**命题 12.489（第一空间频率检验）。** 若 $\mathscr V_R=o(R)$，则沿所有单层 $X\to\infty$ 必有
$$
\boxed{\displaystyle
\sum_{k=1}^2\int_0^1
 \left(|a_{B,k,1}(V)|^2+|a_{B,k,-1}(V)|^2\right)dV
\longrightarrow0.}
\tag{2}
$$
这个必要条件允许各块任意耦合绕数和二次踢动。

**证明。** 以上系数假设恰好给出[早期块截断](3-12-shear-early.md#main)和[入口估计](3-12-shear-entry.md#main)中所用的全部空间估计。令 $R=X^{3/2}/c$，取 $5/4\le t\le7/4$。$k=1,2$ 与 $r=1$ 同时活跃。[频率分离](3-12-shear-floor.md#frequency)只涉及整数与驻点位置，对 (1) 也适用。现在每个频率都来自唯一一项，且
$$
b_{B,k,1}=\tfrac12\left(e(kx_B)a_{B,k,1}
 +e(-kx_B)\overline{a_{B,k,-1}}\right).
$$
正负角频率在 $U$ 上正交，所以 $\mathbb E_U |b_{B,k,1}|^2$ 恰为相应两个系数模方和的四分之一。若 (2) 沿某子列有正下界，先截断再用[零阶驻相](3-12-shear-zero.md#main)，如[定理 12.487](3-12-shear-floor.md#main)即得该子列 $\mathscr V_R\gg R$，矛盾。$\square$

<a id="stable"></a>

## 三　小的非线性变形也有下界

进一步，若对几乎所有 $V$ 及所有大块，$|a_{B,1,1}|,|a_{B,2,1}|$ 都有统一正下界，且某固定 $\delta>0$ 满足
$$
\operatorname{Re}\left(
 \frac{a_{B,2,1}\,\overline{a_{B,1,1}}^{\,2}}
 {|a_{B,2,1}|\,|a_{B,1,1}|^2}\right)\ge\delta ,
\tag{3}
$$
则 $\mathscr V_R\asymp R$ 逐窗成立。

事实上只须重看[重复层证明](3-12-shear-floor.md#repeat)。将第一阶系数的辐角并入各自共同角后，第二阶多出的单位因子就是 (3) 中的复数。小组宽时，第一阶若相消，两个调整后的角必相差半圈。第二阶提取共同角后，两项的实部都严格为正。由紧致性得到统一下界。临界及更大组宽时，第一阶的相位积分估计不变。

正弦剪切的两个系数 $J_1(\beta),J_1(2\beta)$ 都为正，所以 (3) 对它有余量。对正弦相位作一致足够小的 $C^2$ 扰动，同时保持各高阶导数一致有界，低频系数由积分连续性保留此余量。[小频率系数证明](3-12-shear-early.md#coeff)所用的非退化驻点和高频分部积分也仍然成立。

因而调节波形时可先检验 (2)。通过这四个系数的检验只排除了当前的直接证据，其他空间频率仍可能在不同块上形成新的零阶波。

[§12.219　正弦剪切](3-12-shear-floor.md#main) · [§12.221　缩小幅度](3-12-shear-decay.md#main) · [§11.40　数值实验](3-11-stationary-shear.md#figure)
