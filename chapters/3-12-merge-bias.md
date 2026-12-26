# 第十二章 §12.170　等速化的代价集中在计数起点

<a id="bound"></a>

## 一　两种连续平均之差

用[§12.168](3-12-merge-fold.md#scale)的标号。取 $y=X/\nu$，写
$$
f_y(t)=\nu\sqrt{((yt)^2-1)_+},\qquad
S_0(\nu y)=\sum_{p\ge1}f_y(1/p),\qquad
S_H(\nu y)=\sum_I h_I f_y(1/H_I).
$$
由[§12.63 的求和](3-12-mixed-average.md#mean)，$S_0(X)=\mathcal M(X)+O(1)$。我们把调和平均引起的偏差和[反馈引起的改变量](3-12-merge-return.md#couple)分开记为
$$
\Delta(y)=S_H(\nu y)-S_0(\nu y),\qquad
D_v(y)=S_v(\nu y)-S_H(\nu y).
\tag{1}
$$
在高度窗上用 $\|a\|_R^2=R^{-1}\int_R^{2R}|a(y)|^2dy$。假设在每个充分大的顶层块 $[B-1,2B-2]$ 中
$$
c_1 B^\alpha\le h_I\le c_2 B^\alpha,\qquad 0<\alpha<1 .
\tag{2}
$$
$h_I$ 可以不同，常数固定。记 $H=R^\alpha$，与带下标的调和平均 $H_I$ 区分。

**定理 12.416（平方根起点的代价）。** 在 (2) 下，一致有
$$
\|\Delta\|_R\asymp R^{(3\alpha-1)/2},\qquad
\sup_{R\le y\le2R}|\Delta(y)|\ll R^{(3\alpha-1)/2},\qquad
\sup_{R\le y\le2R}|D_v(y)|\ll 1+R^{\alpha-1/2}.
\tag{3}
$$
前两个界比较等速化前后的连续平均。最后一个界对 (1) 中全部符号选择一致。特别地，若 $\alpha>1/3$，则 $S_v-\mathcal M$ 与 $\Delta$ 的均方根等价到相对误差 $o(1)$。

**证明第一步，已全部进入的组。** 写 $\Delta_I=h_If_y(1/H_I)-\sum_{p\in I}f_y(1/p)$。若 $b_I=\max I\le y$，则 $f_y$ 在有关区间上凹，$\Delta_I\ge0$。离开起点时
$$
-f_y''(t)=\frac{\nu y^2}{((yt)^2-1)^{3/2}} .
\tag{4}
$$
在远处 $p\asymp B$、$b_I\le y/2$，有 $-f_y''\ll_\nu B^3/y$，倒速度的组内方差为 $O(h_I^2/B^4)$。按平均点 Taylor 展开，线性项消失，每组贡献 $O(h_I^3/(By))$。按顶层块求和得 $O(R^{2\alpha-1})$。

对 $p\asymp R$ 且 $d=y-b_I\ge H$ 的组，用 $-f_y''\ll R^{7/2}d^{-3/2}$，得到
$$
0\le\Delta_I\ll \frac{h_I^3}{\sqrt R\,d^{3/2}} .
\tag{5}
$$
每个长度 $H$ 的距离带内只有有界多个组端点，按带求和为 $O(H^{3/2}/\sqrt R)$。距起点 $O(H)$ 的有界多个组，包括可能跨过起点的那一组，单个分支原值和新值均为 $O(\sqrt{H/R})$。更远的未进入组贡献为零。这证明了上界。

**第二步，反馈不会产生同阶的起点偏差。** 对 $v$ 先从 $f_y(1/v)$ 中减去 $\nu y/v$。由[倒速度守恒](3-12-merge-return.md#operator)，在所有已开始贡献的完整顶层块及包含门槛的顶层块上可以这样相减。只需取 $B\le C R$，更远处原和与新和同时为零。所得函数在 $v\le y/2$ 的导数为 $O(1/y)$，在 $v\asymp R$、$v\ne y$ 的导数为
$$
O\left(R^{-1}+(R|y-v|)^{-1/2}\right).
$$
每组移动 $O(1)$。远区求和为 $O(1)$。在近区，每条长 $H$ 的距离带有有界多个组中心，除去最近的带，求和至多为
$$
O\left(1+\sum_{1\le j\ll R/H}\frac{H}{\sqrt{RjH}}\right)=O(1).
$$
最近带跨越奇点时直接积分，至多再付 $O(H/\sqrt R)$。得第三界。

<a id="irregular"></a>

## 二　不等长组也必须付出的代价

**引理 12.417（任意连续分组的下界）。** 不要求 (2)。取完全包含在 $[5R/4,7R/4]$ 中、长度 $h_I\ge2$ 的任意一批连续组，则
$$
\|\Delta\|_R^2\gg_\nu R^{-2}\sum_I h_I^4.
\tag{6}
$$
若这批组覆盖至少固定正比例的 $R$ 个标号，且组数为 $K$，则 $\|\Delta\|_R^2\gg R^2/K^3$。

**证明。** 对一组 $I$，在
$$
b_I\le y\le b_I+\epsilon h_I
$$
上，(4) 在相关区间内的下界为 $c_\nu R^{7/2}/h_I^{3/2}$，倒数的方差至少为常数倍的 $h_I^2/R^4$。后者可将方差写成两两差平方的平均，再用 $|1/p-1/q|\gg|p-q|/R^2$。用凹性余量，得到 $\Delta_I\gg h_I^{3/2}/\sqrt R$，端点用连续性。其他完整进入的组都非负。唯一可能为负的是跨过 $y$ 的一组，其已经进入的原标号都在 $(b_I,y]$，负部不超过 $C_\nu(\epsilon h_I)^{3/2}/\sqrt R$。固定充分小的 $\epsilon$，整个 $\Delta$ 在该短区间有同样的正下界。

若多个短区间重叠，在 $2^j\le h_I<2^{j+1}$ 的每档内至多一个，因为右端点间隔至少 $2^j$。所以重叠处的 $\sum h_I^3$ 由最大一项的常数倍控制。将下界平方积分并除以 $R$ 即得 (6)。最后用 $\sum h_I^4\ge(\sum h_I)^4/K^3$。$\square$

在 (2) 下，舍去两端的组后可取 $\asymp R/H$ 个完整组。代入 (6) 得到定理 12.416 的下界，证明完成。$\square$

这项估计不需要角度独立。对于 $\alpha\ge1/2$，即使[反馈](3-12-merge-return.md#moments)使各组取整误差有负相关，只要给定速度后的单组相位仍然均匀，条件均值本身就会留下至少四次根的偏差。

[§12.169　倒速度守恒](3-12-merge-return.md#operator) · [§12.171　重整化极限](3-12-merge-profile.md#shape) · [§11.34　复算](3-11-merge.md#figure)
