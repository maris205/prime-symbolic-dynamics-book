# 第十二章 §12.247　双谐波退化驻点与截尾

<a id="main"></a>

## 一　不能直接照搬单正弦的系数界

采用[§12.246 的幅度与斜率界](3-12-dual-escape.md#main)，$0<\alpha<1/5$。各块幅度与相位差允许依赖 $V$，不随块内组号或观测高度改变。写 $X=X_B$，
$$
\rho=R/X^2,\qquad D=k\rho,\qquad T=X^{3/2}/R.
$$

**引理 12.523（允许退化的双谐波截尾）。** 对 $B\le R/4$ 的早期块，仅保留 $R^{2/3}/H\le X\le H R^{2/3},\ k\le K$，删除项的二范数除以 $\sqrt R$ 后至多为
$$
O(H^{-3/8})+O_H(1/K)+o_{H,K}(1).
\tag{1}
$$
对 $B>R/4$ 的晚期块，乘任意固定光滑窗 $\chi$ 紧支于 $(1,2)$，再把高度 Fourier 频率限于 $|\xi|\le A_0 R^{1/3}$，带内二范数为 $o(\sqrt R)$，$A_0$ 为任意固定常数。

**证明。** 从[§12.242 式 (1)](3-12-dual-rule.md#model)直接算得 $4F'+F'''=3a\cos\theta$，$4F''+F^{(4)}=-3a\sin\theta$。故 $F$ 的前四阶导数至少有一个绝对值有统一正下界。对充分小的 $c_0$，$F-r\theta/k$ 在 $|r|\le c_0 k$ 时仍有同一性质。按导数与固定界的交点分段，段数一致有界。每段的一阶情形再分成导数单调段，二至四阶用振荡积分导数估计。因此
$$
\sum_r |C_r(k)|^2=1,\quad
|C_r(k)|\ll k^{-1/4}\ (|r|\le c_0 k),\quad
|C_r(k)|\ll_j |r|^{-j}\ (|r|>C_0 k).
\tag{2}
$$
最后一式用周期分部积分。导数估计也可由一阶情形归纳得到。若 $|G^{(l)}|\ge c$，先将 $|G^{(l-1)}|\le k^{-1/l}$ 的长度按单调性估为 $O(k^{-1/l})$，两侧应用低一阶估计，得到同阶上界。

<a id="early"></a>

## 二　早期块

[§12.226 的高度模方界](3-12-chirp-early.md#main)不依赖空间轮廓，故小块、截断内高角阶及大块中 $k>\delta\sqrt X$ 的估计不变。对 $X>HR^{2/3}$ 且 $k\le\delta\sqrt X$，空间零频单独用[平滑正弦和](3-12-near-floor.md#main)。高于 $C_1 k/T$ 的非零空间频率只用系数平方和与空间导数估计，按[§12.236 的斜率调整](3-12-repeat-escape.md#tail)仍给 $O(X)$ 方差。

余下 $0<|r|\le C_1 k/T$ 要求 $k\gg T$，取 $H$ 大后，由 (2) 得系数绝对和 $O(k^{3/4}/T)$。对整段使用高度模方矩阵，得到方差
$$
\ll\sum_{k\gg T}^{\delta\sqrt X}\frac{X}{k^2 k\rho}
       \frac{k^{3/2}}{T^2}
\ll \frac{X}{\rho T^{5/2}}=\frac{R}{\sqrt T}.
\tag{3}
$$
在 $T>H^{3/2}$ 的二进层上求二范数的几何和得到 (1)。同一角阶内部没有假定不同空间频率彼此独立。

<a id="late"></a>

## 三　入口投影

晚期只有有界多个活跃块，$B\asymp R,\ T\asymp\sqrt X/h$。在 $k<\eta T$ 取足够小的 $\eta$，非零空间频率均属于非驻相范围。只需重新计算[入口窄带](3-12-shear-entry.md#low)，其中 $b_r=\min(1,C(k/(T|r|))^2)$。由 (2)，
$$
\begin{aligned}
\sum_{r\ne0}|C_r(k)|b_r^{1/2}
 &\ll k^{3/4}\log(2T)/T,\\
\sum_{r\ne0}|C_r(k)|b_r^{3/4}
 &\ll k^{3/4}\sqrt{k/T}/T .
\end{aligned}
$$
在 $|r|\le c_0 k$ 对倒幂求和，以上部分用 Cauchy–Schwarz。代入[原窄带方差](3-12-near-late.md#entrance)，先按 $k$ 求和，可得
$$
\ll \frac{X\log^2(2T)}{T^{3/2}}+
      \frac{R\log(2X)}{\sqrt T}=o(R).
\tag{4}
$$
例如第二项来自 $X\log(2X)/(\rho T^3)$ 乘以 $\sum_{k<\eta T}k^{-1/2}$。对 $k\ge\eta T$，[§12.227 的高阶带内证明](3-12-chirp-entry.md#project)仅用高度导数、同一块不同角阶的正交及空间因子的模等于一，故保持不变。$\square$

于是[共同位置的局部检验](3-12-repeat-test.md#main)对双谐波同样成立。只需把 $\sigma^r J_r(k\beta)$ 改为 $C_r(\sigma k)$，不可把两支擅自改成同一个实数。

[§12.246　单频检验](3-12-dual-escape.md#main) · [§12.248　由两支恢复轮廓](3-12-dual-inverse.md#main)
