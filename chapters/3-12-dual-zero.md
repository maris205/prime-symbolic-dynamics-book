# 第十二章 §12.243　为什么两个精确零点还不够

<a id="main"></a>

## 一　一个单支双零点

用[§12.242 的记号](3-12-dual-rule.md#both)，固定角阶一，简写 $C_r=C_r(1)$。先把振幅放大到[筛孔实例](3-12-dual-rule.md#model)之外，以便看清单支检验会遗漏什么。

**命题 12.518（正支的双零点）。** 取 $\phi=\pi$。在以 $(1.99,3.07125)$ 为中心、半边长 $10^{-5}$ 的闭方框中，恰有一点满足 $C_1=C_2=0$。其两个坐标分别与
$$
(1.989999230658135,\ 3.071251385185503)
$$
相差不超过 $10^{-15}$。在整个大方框上，
$$
C_{-1}>0.444,\qquad C_{-2}>0.143,\qquad C_3<-0.454 .
\tag{1}
$$

**证明。** 此时 $F$ 为奇函数，所有系数为实数。令 $z=\exp(\mathrm i\theta)$，
$$
P=(a/2)(z-z^{-1})-(b/2)(z^2-z^{-2}).
$$
在大方框中心及上面给出的精细中心，按 Laurent 多项式逐次乘法计算 $\sum_{j=0}^{48}P^j/j!$。单位圆上 $P$ 为纯虚数，故任一系数误差至多 $6^{49}/49!<3\cdot10^{-25}$。一阶导数用
$$
\partial_a C_n=(C_{n-1}-C_{n+1})/2,\qquad
\partial_b C_n=(C_{n+2}-C_{n-2})/2 .
$$
一、二阶偏导数的模均至多一，直接在积分下求导即可。[有理数复核程序](../examples/henon_dual_zero.py)将中心系数的误差与偏导数在框内的最大变化相加。两个方框分别取半边长 $\delta=10^{-5},10^{-15}$，所得严格界为

| 量 | 中心值的界 | 全框的导数界 |
|---|---|---|
| $C_1$ | $\lvert C_1\rvert<0.432\delta$ | $-\partial_b C_1>0.449,\ \lvert\partial_a C_1\rvert<0.017$ |
| $C_2$ | $\lvert C_2\rvert<0.185\delta$ | $\partial_a C_2>0.227,\ \lvert\partial_b C_2\rvert<0.042$ |

于是 $C_1$ 在下、上两边严格异号，每个 $a$ 对应唯一连续的根 $b(a)$。$C_2$ 在左、右两边严格异号，沿该曲线用介值定理得到公共根。若有两根，沿连线平均 Jacobian，再把变量排成 $b,a$ 的顺序，所得矩阵逐行严格对角占优，不可能消去非零差向量。小框包含在大框中，两个根相同。(1) 用中心值及一阶偏导数界即得。$\square$

<a id="moment"></a>

## 二　四个系数同时为零的必要条件

**定理 12.519（双支低频质量）。** 写 $M_2=\langle F^2\rangle=(a^2+b^2)/2>0$，
$M_4=\langle F^4\rangle=3(a^4+4a^2b^2+b^4)/8$。则
$$
W_1(1)+W_2(1)
\ \ge\ \frac{\langle F\sin F\rangle^2}{M_2}.
\tag{2}
$$
若 $a+b<\pi$ 且 $a,b\ge0$，右边至少为 $M_2(\sin(a+b)/(a+b))^2$。更一般地，四个系数同时为零必须满足
$$
3(a^4+4a^2b^2+b^4)>4\pi^2(a^2+b^2).
\tag{3}
$$

**证明。** $F$ 完全支于 $\{\pm1,\pm2\}$。把 $\exp(\mathrm i F)$ 正交投影到这四个频率上，与 $F$ 作内积取虚部，Cauchy–Schwarz 给出 (2)。二、四次矩由三角正交直接展开，奇配比没有常数项。第一条下界用 $\sin x/x$ 在 $[0,\pi]$ 的单调性。

对任意实数 $x$，
$$
\frac{\sin x}{x}\ge\frac{\pi^2-x^2}{2\pi^2}.
$$
在 $[0,\pi]$ 上设 $g=\sin x-x/2+x^3/(2\pi^2)$。$g''$ 只从负变正一次，$g'(0)>0,\ g'(\pi)=0$，故 $g$ 先增后减，两端为零。$x>\pi$ 用 $\sin x\ge-(x-\pi)$ 即可，负半轴由偶性得到。非恒定 $F$ 给出严格的积分不等式
$\langle F\sin F\rangle>(M_2-M_4/\pi^2)/2$。若左边为零，则 $M_4>\pi^2 M_2$，即 (3)。$\square$

<a id="pair"></a>

## 三　能否只消去某一个空间频率

配对 $\theta$ 与 $\theta+\pi$，令 $G=\sin(2\theta+\phi)$，得到
$$
\begin{aligned}
\langle\sin\theta\sin F\rangle
 &=\langle\sin\theta\sin(a\sin\theta)\cos(bG)\rangle,\\
\langle G\sin F\rangle
 &=\langle G\sin(bG)\cos(a\sin\theta)\rangle .
\end{aligned}
\tag{4}
$$
第一式在 $0<a\le\pi,\ 0\le b\le\pi/2$ 时严格为正，第二式在 $0<b\le\pi,\ 0\le a\le\pi/2$ 时严格为正。故在 (2) 所针对的四个系数中，[筛孔实例](3-12-dual-rule.md#model)的两对各自都不能全为零。对于任意大的两个非零振幅，(3) 只是必要条件，没有给出全局分类。

[§12.242　符号与系数](3-12-dual-rule.md#both) · [§12.244　三块相移](3-12-dual-three.md#main)
