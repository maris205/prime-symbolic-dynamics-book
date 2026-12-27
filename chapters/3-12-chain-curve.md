# 第十二章 §12.192　平方根门槛怎样分开不同阶

[§12.186](3-12-wind-six.md#odd)在较早的速度组上用线性频率对齐。现在转到 $v_i\asymp R$ 的组。由于离进入计数的高度不远，若把平方根直接换成线性相位，会丢掉一个决定性的区分条件。

<a id="phase"></a>

## 一　把高度平方作为积分变量

沿用[§12.191 的记号](3-12-chain-descent.md#count)，置
$$
x=(y/R)^2,\quad u_i=v_i/R,\quad b_i=u_i^2,\quad
\gamma_i=\pi\nu h_i/u_i,\qquad
\phi_i(x)=\pi z_i(R\sqrt x)=\gamma_i\sqrt{(x-b_i)_+}.
\tag{1}
$$
连续窗积分测度为 $dx/(2\sqrt x)$，在 $[1,4]$ 与 $dx$ 相差固定倍数。以下二范数使用 $dx$。对全部 $\mathcal A_R$ 都有 $\gamma_j\gg H$。这是因为 $v_j\asymp B_j,\ h_j\asymp B_j^\alpha$ 且 $B_j\ll R$。

取一个二进块 $R/4\le B\le R/2$。在该块中选
$$
I=\{i:5B/4\le v_i\le7B/4\}.
$$
则 $|I|\asymp N$，$\gamma_i\asymp H$，且 $u_i$ 一致远离零和一。对 $i\in I$，其他顶层块的 $u_j$ 与 $u_i$ 至少相距固定正常数。以上断言来自[组宽与有界速度移动](3-12-merge-return.md#operator)。

<a id="estimate"></a>

## 二　一个允许跨入口的振荡积分

**引理 12.446（异阶相位分离）。** 对 $i\in I,\ j\in\mathcal A_R$，正整数 $\ell,k$，在 $J_j=[\max(1,b_j),4]$ 上记
$$
I_\pm=\int_{J_j}\exp\big(\mathrm i(\ell\phi_i(x)\pm k\phi_j(x))\big)\,dx.
$$
有只依赖于 $\alpha,\nu$ 与速度比较常数的 $C_0>1$，使
$$
\begin{aligned}
 |I_+|&\ll ((\ell+k)H)^{-1},\\
 |I_-|&\ll(kH)^{-1} &&(k>C_0\ell),\\
 |I_-|&\ll (H|k-\ell|)^{-1/2}
       &&(k\le C_0\ell,\ k\ne\ell).
\end{aligned}
\tag{2}
$$
同阶差频不作小量估计。

**证明。** 正相位导数是正递减函数，两项之和至少为常数倍的 $(\ell+k)H$。若 $k>C_0\ell$，第二项导数至少是第一项的两倍。差相位的二阶导数至多变号一次，因为两个二阶导数绝对值之比是常数乘以 $((x-b_i)/(x-b_j))^{3/2}$。在各单调段上，一阶导数模至少为 $D$ 时，分部积分的上界为 $O(1/D)$。入口处可先从右侧截开，再取极限。由此得到前两式。

令 $a=k\gamma_j/(\ell\gamma_i)$，并令
$$
\Delta=\min(1,\max(|a^2-1|,|b_i-b_j|)).
$$
若差相位导数模小于 $\epsilon\ell H$，则
$$
\left|1-a\sqrt{\frac{x-b_i}{x-b_j}}\right|\ll\epsilon,
\qquad
\left|(a^2-1)(x-b_i)+b_j-b_i\right|\ll\epsilon.
\tag{3}
$$
第二式由第一式平方得到，取 $0<\epsilon\le1$。因为 $x-b_i$ 有正的上下界，若斜率模不小于 $\Delta/10$，(3) 所在集合长 $O(\epsilon/\Delta)$。否则常数项模至少为 $\Delta$，除非 $\epsilon\gg\Delta$，该集合为空。故
$$
|I_-|\ll\epsilon/\Delta+1/(\epsilon\ell H)
 \ll (\ell H\Delta)^{-1/2}
$$
其中取 $\epsilon=\sqrt{\Delta/(\ell H)}$。

若 $j$ 属于别块，$|b_i-b_j|\gg1$。同块时 $h_i=h_j$，故 $a^2 b_j=(k/\ell)^2 b_i$，于是 $\Delta\gg |k-\ell|/\ell$，这里用了 $k\le C_0\ell$。两种情形都给出最后一式。$\square$

这个估计允许有驻点。它利用两条曲线的门槛位置和宽度不能同时任意匹配，控制的是整窗内积。要从一对推广到全部组，还要数清楚有多少个角频率条件可以同时满足。

[§12.191　标号与重数](3-12-chain-descent.md#count) · [§12.193　多阶相遇的总数](3-12-chain-collisions.md#count)
