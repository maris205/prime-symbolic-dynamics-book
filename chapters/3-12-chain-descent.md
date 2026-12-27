# 第十二章 §12.191　沿着共振关系能走多远

[§12.189 的必要条件](3-12-wind-escape.md#necessary)要求没有伙伴的第一谐波足够少。假如给几乎每一组都找到了伙伴，伙伴自己的第一谐波又由谁抵消？本节先看整数绕数给出的限制，再把所有谐波一起放回真实的计数窗。

<a id="path"></a>

## 一　严格下降链的终点

用[§12.184 的二维返回](3-12-wind-return.md#map)。固定全部筛表和速度，公共面积坐标为独立均匀的 $U,V$。第 $i$ 组的角度读出为
$$
x_i=\{q_i U-m_iV^2+\theta_i\},\qquad
w_i=\operatorname{dist}(2x_i,2\mathbb Z).
$$
其中 $q_i$ 为正整数，$m_i=q_i(a_i-51/50)$。可以取以下两种频率标号 $\xi_i$。

- 取 $\xi_i=q_i$，先固定 $V$，把 $\beta_i=\theta_i-m_iV^2$ 看成任意平移。
- 若 $m_i$ 都是整数，可取 $\xi_i=(q_i,m_i)$，$\beta_i=\theta_i$。此时先在 $(U,T)$ 上用均匀面积，$T$ 代替 $V^2$。按[定理 12.436](3-12-wind-slope.md#ray)，真实能量至少为这个面积能量的一半。

令 $i\to j$ 表示 $\xi_i=k\xi_j$，$k\ge2$ 是整数。这个方向从要抵消的第一谐波指向可能提供第 $k$ 阶响应的组。等号只表示角频率相同。

**命题 12.445（严格链长）。** 若从 $i_0$ 开始连续走 $d$ 条边，则
$$
2^d q_{i_d}\le q_{i_0},\qquad d\le\lfloor\log_2 q_{i_0}\rfloor.
\tag{1}
$$
若各边还满足[线性高度频率相同](3-12-wind-wheel.md#alias)，则沿链 $q_i t_i$ 不变，其中 $t_i=2n_i+1$ 是奇标号，此时 (1) 中的底数可换为三。

**证明。** 逐步乘上各边的整数比，得到第一式。线性高度频率相等要求 $t_j=k t_i$，故 $k$ 只能是奇数，且 $q_j t_j=q_i t_i$。$\square$

因此一个固定首组不能启动无限严格下降链。允许无界绕数时，可以在不同位置启动越来越长的链。还可让若干组使用相同的第一谐波标号。后者是同阶叠加，(1) 不限制其重数。

<a id="count"></a>

## 二　以组为单位计算重复次数

固定 $0<\alpha<1/2$，取[§12.176 的幂次分组](3-12-phase-tree.md#setup)。记
$$
H=R^\alpha,\quad N=R^{1-\alpha},\quad
\mathcal A_R=\{i:v_i\le2R\},\quad n_R=|\mathcal A_R|\asymp N .
$$
本组各节的 $N$ 是窗内组数的量级。单个顶层块 $B=2^{m+1}$ 有 $X=B/h$ 个速度组，$h=2^{1+\lfloor\alpha m\rfloor}$，有效序号从 $X$ 到 $2X-1$。每组的速度 $v_i$ 仍为调和平均或原来的有界移动。记
$$
r_\xi=\#\{i\in\mathcal A_R:\xi_i=\xi\},\qquad
\boxed{\quad C_R=\frac{\sum_\xi r_\xi^2}{n_R}
=\frac1{n_R}\sum_{i\in\mathcal A_R}r_{\xi_i}.\quad}
\tag{2}
$$
从活跃组里均匀抽一组，$C_R$ 就是连它自己在内、与它同标号的平均组数。第二个等号数的是同标号的有序组对。[Lean 文件](../lean/ResonanceChain.lean)核对了 (1) 的整数形式、共振标号守恒以及 (2) 的有限计数恒等式。

即使除有限多个组外，每组都能在另一组的高阶中找到同频伙伴，$C_R$ 仍可等于一。例如单独取 $q_i=2^i,\ m_i=0$，除第一组外全有角频率伙伴，所有第一谐波标号却互异。[§12.194](3-12-chain-bound.md#main)将说明，$C_R$ 太小时，严格链再长也不能把总方差压低一个幂次。

<a id="energy"></a>

## 三　保持不变的量

令 $z_i(y)=\nu h_i\sqrt{((y/v_i)^2-1)_+}$，$E(y)=\sum_i(G(z_i(y),w_i)-z_i(y))$。要估计的量为
$$
\mathscr V_R=\frac1R\int_R^{2R}\mathbb E_{U,V}|E(y)|^2\,dy .
\tag{3}
$$
单行的角度比例仍均匀，算子按[§12.184](3-12-wind-return.md#read)接合。使用零位置势，计第一阶符号奇分量的实际正频率，含重数。条件均值相对两项主部的偏差仍为 $o(R^{1/4})$。因此四次根突破要求 $\mathscr V_R=o(\sqrt R)$。下面的结论针对高度与面积联合平均，不能直接指定某个面积坐标。

[§12.190　重数增长](3-12-wind-density.md#main) · [§12.192　门槛曲率](3-12-chain-curve.md#phase) · [§11.37　长链复算](3-11-chain.md#figure)
