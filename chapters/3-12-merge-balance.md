# 第十二章 §12.172　两种误差在平方根组长相遇

用 $y=X/\nu$，定义连续窗平均
$$
\langle f\rangle_R=\frac1R\int_R^{2R} f(y)\,dy,\qquad
\mathcal E_R=\left\langle\mathbb E|Y(\nu y)-\mathcal M(\nu y)|^2\right\rangle_R .
$$
$\mathcal E_R$ 与原来 $X\in[T,2T]$ 的均方误差完全相同，只需令 $T=\nu R$。组长遵守[§12.170 式 (2)](3-12-merge-bias.md#bound)。本节包括各组独立的对照以及[两组之间的速度反馈](3-12-merge-return.md#couple)。

<a id="variance"></a>

## 一　组间相关项是否影响首项

**定理 12.420（条件方差的首项）。** 对任意固定 $0<\alpha<1$，
$$
\begin{aligned}
\left\langle\mathbb E\operatorname{Var}(Y(\nu y)\mid\mathcal V)\right\rangle_R
 &=\frac16\sum_I w(H_I/R)+o(R^{1-\alpha}),\\
w(x)&=\min(1,(2-x)_+).
\end{aligned}
\tag{1}
$$
主和为 $\asymp R^{1-\alpha}$。允许每个顶层块自行决定哪些相邻等长组配对。

**证明第一步，单组取整。** 在 $y>v_I$ 上
$$
z_I(\nu y)=\nu h_I\sqrt{(y/v_I)^2-1}.
$$
相位严格递增，其逆函数的导数单调增加且不超过 $v_I/(\nu h_I)$。[式 (4)](3-12-merge-return.md#moments) 中 $P(z)$ 的周期平均为 $1/6$。$P-1/6$ 有有界周期原函数，换元后分部积分给出
$$
\int_R^{2R}P(z_I(\nu y))\,dy
=\tfrac16 Rw(v_I/R)+O_\nu(v_I/h_I)
$$
对活跃组成立。在每个尺度 $B$ 有 $O(B^{1-\alpha})$ 组。误差求和再除以 $R$ 为 $O(R^{1-2\alpha})$。将 $v_I$ 换回 $H_I$，每组代价 $O(1/R)$。整个主和的上界由组数给出，下界只须取 $R/4$ 至 $R/2$ 附近的整块。

**第二步，同一次反馈的相关。** 对一对组，若用未加反馈的速度代入两个相位，则
$$
\mathbb E_r\!\left[(-1)^{r+e}\Phi(z_I^0)\Phi(z_J^0)\right]=0 .
$$
实际速度随 $r$ 变化，不能直接作此消去。先取固定 $\epsilon>0$，只考察 $\epsilon R\le B\le C R$。函数 $\Phi$ 的绝对值至多为 $1/2$，且是分段线性的 Lipschitz 函数。改变一个速度 $O(1)$ 时有
$$
\frac1R\int_R^{2R}|z_I(\nu y)-z_I^0(\nu y)|\,dy
\ll_{\epsilon,\nu}h_I/R .
\tag{2}
$$
实际上，对速度求导后除去 $\nu h_I$，在紧尺度上的模至多为 $C_\epsilon/\sqrt{R(y-v_I)}$，只在 $y>v_I$ 非零。沿速度区间和高度窗积分即可。于是这些组的相关项总计只有 $O_{\epsilon,\nu}(1)$。其余较小尺度至多有 $O((\epsilon R)^{1-\alpha})$ 项，每项有界。先增大 $R$ 再令 $\epsilon\downarrow0$，得到 (1)。$\square$

固定速度状态和高度时，两个取整误差可以有明显的负相关。上面的证明说明，对反馈位和整个高度窗平均后，相关项与单组方差之和的比值趋于零。

<a id="main"></a>

## 二　幂次选择的精确分界

**定理 12.421（增长组长的均方根指数）。** 在本节假设下
$$
\boxed{\quad
\mathcal E_R^{1/2}\asymp
 R^{\max\{(1-\alpha)/2,\,(3\alpha-1)/2\}} .
\quad}
\tag{3}
$$
最小指数为 $1/4$，只在 $\alpha=1/2$ 取得。

**证明。** 将[条件方差分解](3-12-merge-return.md#moments)与 (1) 合用。由[定理 12.416](3-12-merge-bias.md#bound)，条件均值相对共同主部的均方根至多为 $O(1+R^{(3\alpha-1)/2})$。$\alpha\ge1/2$ 时它还有匹配下界。较小的 $\alpha$ 只需使用方差下界。两项非负，较大的幂次决定总量。$\square$

| 每组行数的量级 | 取整标准差指数 | 等速化偏差的均方根指数 | 总均方根指数 |
|---|---:|---:|---:|
| $M^{1/3}$ | $1/3$ | $0$ | $1/3$ |
| $M^{1/2}$ | $1/4$ | $1/4$ | $1/4$ |
| $M^{2/3}$ | $1/6$ | $1/2$ | $1/2$ |

这是实际算子的结论，使用的是等速双通道、零位置势、固定 $\nu>0$ 和给定两孔后的平均。这里各组对的输入相互独立。要把结论扩展到更一般的相关结构，还须另外证明相应的下界。

[§12.171　偏差波形](3-12-merge-profile.md#shape) · [§12.173　不规则分组](3-12-merge-irregular.md#main) · [§12.174　不平均相位](3-12-merge-fixed.md#main)
