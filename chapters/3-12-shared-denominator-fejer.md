# 第十二章 §12.443　同时改变角度和空间也要付出的代价

<a id="main"></a>

## 一　沿不同斜率各放一个正核

对任意至多 $D$ 个点 $(\beta_v,\tau_v)$ 和非负实权 $c_v$，定义
$$
 F(k,j)=\sum_v c_v e(k\beta_v-j\tau_v),\quad
 B=\sum_v c_v>0,\quad E=\sum_v c_v^2,\quad d_*=B^2/E\le D .
\tag{1}
$$
相同的点可先并成一项。$c_v$ 是本节不等式的参数，尚未断言任意实权都可由真实列实现。

**定理 12.722（带权平移和的下界）。** 在[上节的斜率范围](3-12-shared-denominator-cone.md#main)内，
$$
 \boxed{\displaystyle
 \frac1G\sum_{(k,j)\in\mathcal C}(j/C)^{-3}|F(k,j)|^2
   \gg \frac1X\left(\frac EB\right)^2 .}
\tag{2}
$$
特别地，任意份数的等质量平移复制，在本日程范围内都有 $V_*\gg S$。

**证明。** 取 $J_0=\lceil6d_*CX\rceil$，$W=\lfloor0.005aX\rfloor$。对区间 $[1.02a/C,1.04a/C]$ 内每个整数 $h$，写 $w_n(u)=(1-|u|/n)_+$。有
$$
 \sum_{j,l\in\mathbb Z}w_{J_0}(j)w_W(l)
              |F(hj+l,j)|^2\ge J_0 W E .
\tag{3}
$$
将平方展开，每对点得到两个 Fejér 核的乘积，变量分别为 $h(\beta_v-\beta_{v'})-(\tau_v-\tau_{v'})$ 和 $\beta_v-\beta_{v'}$。由
$$
 \sum_{u\in\mathbb Z} w_n(u)e(ux)=n^{-1}\left|\sum_{r=0}^{n-1}e(rx)\right|^2
$$
各项非负，保留对角即得 (3)。

删去 $|j|<CX$ 的损失至多 $(2CX+1)WB^2$，由 $CX\to\infty$ 和 $J_0$ 的选取，至少剩下常数乘 $CXWB^2$。关于原点对称，取正 $j$ 仍有此量级。余项满足 $1.015\le (k/a)/(j/C)\le1.045$，且 $j<J_0\le7DCX$。

<a id="count"></a>

## 二　为什么斜率间的重叠正好有用

可用的 $h$ 有 $\asymp a/C$ 个。固定 $(k,j)$ 后，$|k-hj|<W$ 对应至多 $1+2W/j\ll W/j$ 个整数，因为 $W/J_0\to\infty$。因此
$$
 \sum_{\substack{(k,j)\in\mathcal C\\j<J_0}}
              \frac{|F(k,j)|^2}{j}\gg a X B^2 .
\tag{4}
$$
这里必须保留 $1/j$。用 $(j/C)^{-3}\ge C^3/(J_0^2 j)$，再用 $aC=G$，得 (2)。若各份权重为一且不合并重复点，则 $B=E$，把 (2) 代入[方差下界](3-12-shared-denominator-cone.md#main)，由 $\sum A=1$ 得 $V_*\gg1/X$。$\square$

只看一个空间平移和的[三角权平均](3-11-shared-denominator.md#fejer)还包含零频，并未要求角阶进入真实地址。这里先在每条带内去掉零频附近的部分，再计重叠，才能保留完整谱所需的权重。

[§12.442　旧表方差](3-12-shared-denominator-cone.md#main) · [§12.444　三叉返回的完整方差](3-12-shared-denominator-total.md#main)
