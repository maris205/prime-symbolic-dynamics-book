# 第十二章 §12.174　固定整张筛图以后，主部波形还能读出来吗

[§12.173](3-12-merge-irregular.md#scope)的组数下界使用了条件方差。这里完全固定每个组的 $w_I$ 和速度符号。允许所有组共用一个相位，也允许相位依赖速度。不对筛图取平均。

<a id="main"></a>

## 一　用一个低于全部取整频率的检验

仍要求同一组使用[§12.168 的交替折叠](3-12-merge-fold.md#fold)，速度为调和平均或[§12.169 的有界移动](3-12-merge-return.md#couple)。设每个顶层块中组长相等，写作 $h_B$，$h_B\asymp B^\alpha$。组长数分支。

**定理 12.423（固定相位的下界）。** 以下两种情形，对任意一列预先指定的相位，都有
$$
\boxed{\qquad
\left(\frac1R\int_R^{2R}|Y(\nu y)-\mathcal M(\nu y)|^2dy\right)^{1/2}
 \gg R^{(3\alpha-1)/2}.
\qquad}
\tag{1}
$$

1. $1/2<\alpha<1$，任意固定 $\nu>0$。
2. $\alpha=1/2$，对所有充分大的 $B$ 有 $h_B\ge a\sqrt B$，其中 $\nu a^2>2\sqrt2$。

例如 $L=2^{\lfloor m/2\rfloor}$、$B=2^{m+1}$ 时，$h_B/\sqrt B$ 交替取 $\sqrt2,1$。采用[零点计数两项主部的参数](3-12-mixed-average.md#mean) $\nu=2e^\gamma$ 时第二条适用。数值对照中取的 $\nu=1$ 与该条件不同。

**证明第一步，读出入口波形。** 先写 $y=Bx$，固定非负、非零光滑函数 $\psi$，支撑紧含于 $(1,2)$。记 $e(t)=\exp(2\pi\mathrm i t)$，
$$
\Theta_B(x)=\frac{Bx-(B-3/2)}{h_B},\qquad
\mathcal L_B f=\int\psi(x)f(x)e(-\Theta_B(x))\,dx .
$$
由[定理 12.418 与命题 12.419](3-12-merge-profile.md#shape)，
$$
\mathcal L_B\big(\Delta(B\,\cdot)\big)
=\frac{\nu\sqrt2\,h_B^{3/2}}{\sqrt B}
\left(\widehat\Psi(1)\int\frac{\psi(x)}{\sqrt x}\,dx+o(1)\right).
\tag{2}
$$
只须把连续周期函数 $\Psi(\theta)e(-\theta)$ 逐周期平均。其均值 $\widehat\Psi(1)$ 不为零。[定理 12.416](3-12-merge-bias.md#bound)给出的反馈位移和未合并的主部误差均为小量。

<a id="osc"></a>

## 二　为什么取整项追不上这个频率

**第二步，频率比较。** 取任一可能贡献的组，所属顶层块记作 $Q$，速度为 $v$，组长为 $h_Q$。置 $u=v/B$。在 $x>u$ 的活跃区间内，取整函数的第一谐波相位为
$$
Z(x)=\frac{\nu h_Q}{2u}\sqrt{x^2-u^2},\qquad
Z'(x)=\frac{\nu h_Q}{2u\sqrt{1-u^2/x^2}}.
\tag{3}
$$
当 $x\le u$ 时该组中心取整项为零。$Z'$ 正且单调递减，始终 $\gg_\nu h_Q B/Q$。若 $\alpha>1/2$，则所有 $Q\ll B$ 的此下界至少为常数倍的 $B^\alpha$，而 $\Theta_B'=O(B^{1-\alpha})$。

若 $\alpha=1/2$，充分大的 $Q$ 满足 $v\le 2Q+O(1)$，所以 $h_Q\ge(a-o(1))\sqrt{v/2}$。由 $x\le2$，
$$
u(1-u^2/x^2)\le \frac{2x}{3\sqrt3}<1,
\qquad
Z'(x)\ge\frac{(a-o(1))\nu\sqrt B}{2\sqrt2}.
$$
这严格超过 $\Theta_B'\le\sqrt B/a$。上述 $o(1)$ 可先取足够大的固定 $Q$ 下限吸收，余下有限个 $Q$ 的导数为 $\gg B$。因此两种情形都存在固定 $\epsilon>0$，使 $\Theta_B'\le(1-\epsilon)Z'$。

**第三步，一致控制全部取整项。** 第 $l\ne0$ 阶的相位 $lZ-\Theta_B$ 的导数单调，模至少为 $\epsilon |l|Z'$。对 $\psi$ 分部积分一次，代价 $O(Q/(|l|h_QB))$。在起点先截去极小区间再取极限，因导数倒数趋零而没有额外边界项。第 $l$ 阶系数的模至多为 $1/(\pi|l|)$，故单组投影为 $O(Q/(h_QB))$，对相位一致。严格地，可先取周期取整函数的 Fejér 平均，它们一致有界，除有限个跳点外逐点收敛，积分后用上述可和界。

每个尺度有 $Q/h_Q$ 组，故全体取整项的读数至多为
$$
\frac CB\sum_{\substack{Q\le C'B\\Q\text{ 为二次幂}}}\frac{Q^2}{h_Q^2}
\ll B^{1-2\alpha}.
\tag{4}
$$
与 (2) 的 $B^{(3\alpha-1)/2}$ 相比可略。对实际计数与主部之差应用 Cauchy–Schwarz 得到整块下界。任意 $[R,2R]$ 与至多两个有正长度交集的二进块相遇，其中一段长度至少 $R/2$。该段归一后长度至少 $1/4$，可从预先选定的有限个内支撑小窗中取一个完全落在其中。重复上述证明即得 (1)。$\square$

<a id="vary"></a>

## 三　缓慢变宽时的版本

在临界尺度，还可取固定正的 $C^1$ 函数 $a(x)$，$1\le x\le2$，按[下一节的取整规则](3-12-merge-optimal.md#construct)分组。若 $\nu(\min a)^2>2\sqrt2$，则 (1) 仍成立。理由是每个实际组中，局部格坐标与
$$
\Theta_B(x)=2K_B\frac{\int_1^x a(t)^{-1}dt}{\int_1^2 a(t)^{-1}dt}
$$
模一相差 $O(B^{-1/2})$，其中 $K_B$ 为组对数。由[局部极限](3-12-merge-profile.md#shape)，(2) 中的振幅因子改为 $B^{1/4}a(x)^{3/2}$，逐周期平均仍给出非零常数。现在 $\Theta_B'\le(1+o(1))\sqrt B/\min a$，且 $\Theta_B''=O(\sqrt B)$。分部积分时，相位导数倒数的总变差至多为常数倍的
$$
\int\frac{|lZ''|+|\Theta_B''|}{|l|^2(Z')^2}\,dx
\ll \frac1{|l|\inf Z'} .
$$
第一项用 $Z'$ 单调，第二项用 $\inf Z'\gg\sqrt B$。所以 (4) 依旧成立。

这里排除的是指定增长规律下用跨组相位抵消入口偏差的可能。临界条件是充分条件。对更小的常数或更细的分组，(3) 的频率可能与检验频率相遇，本文没有据此推断能否抵消。

[§12.173　条件方差](3-12-merge-irregular.md#scope) · [§12.175　临界优化](3-12-merge-optimal.md#width) · [§11.34　数值窗](3-11-merge.md#figure)
