# 第十二章 §12.469　分散的质量与集中的角带能否同时很大

<a id="main"></a>

## 一　一个带有邻域的覆盖估计

用[上节的角带密度](3-12-root-strata-kernel.md#main) $D_t$。若 $z$ 是检验门槛，$D_t\le z$ 的带可以直接用矩形检验。密度很高的角带还可能影响相邻的空带。估计它们的总长度时，不能只数有原子的格。

令 $0<\tau\le1$，$\gamma=3/4$，$\mathcal A$ 为一组格号。定义
$$
 Q_\tau(\mathcal A)=\sum_{t\in\mathcal A}
                  p_t(1+D_t/\tau)^{-\gamma}.
\tag{1}
$$
省略集合表示全部格。$Q_\tau$ 是对各角带的质量加权，高密度带的权重较小。

**引理 12.747（角带覆盖）。** 对任意 $\mathcal A$ 和整数 $L\ge1$，写 $\mathcal A^{+L}$ 为其循环格距不超过 $L$ 的邻域，则
$$
 \begin{aligned}
 \sum_{t\in\mathcal A,\ D_t\le\tau}p_t&\ll Q_\tau(\mathcal A),\\
 \frac1W\sum_{t\in\mathcal A}D_t(1+D_t/\tau)^{-\gamma}
 &\ll Q_\tau(\mathcal A^{+L})+L^{-7}.
 \end{aligned}
\tag{2}
$$
第二行左边至少为常数倍的 $\tau$ 乘 $\mathcal A$ 中 $D_t>\tau$ 的带长之和。取全圆时可去掉尾项。

**证明。** 第一行直接比较权重。把第二行中的 $D_t/W$ 按定义展开。令 $r=\operatorname{dist}_W(s,t)$，由三角不等式有 $D_t\ge D_s/(1+r)^8$，所以
$$
 (1+r)^{-8}(1+D_t/\tau)^{-\gamma}
 \le (1+r)^{-8(1-\gamma)}(1+D_s/\tau)^{-\gamma}.
$$
因 $8(1-\gamma)=2$，对 $r\le L$ 的近项求和得所需第一项。远项直接用 $\sum_{r>L}(1+r)^{-8}\ll L^{-7}$ 和总质量至多一。函数 $v(1+v)^{-\gamma}$ 在 $v\ge1$ 上有正下界。$\square$

## 二　先作一次粗分层

在 $[G^{.02},G^{.04}]$ 内等概率取一个二次幂 $H$ 当粗带数，独立于记录。这只是证明中选择测试尺度，返回本身不读取 $H$。用 $D_t(H)$ 计算 $Q=Q_1$。由[矩形检验及尺度求和](3-12-root-strata-kernel.md#sum)，对 $1\le z\le G^{.01}$ 有
$$
 \mathbb E\sum_{D_t(H)\le z}p_t
 \ll \frac{\sqrt z}{\log G}\ll \sqrt z\,SA .
\tag{3}
$$
这里 $\log G\asymp H_i$，因而 $1/\log G\asymp SA$。在 $D_t\le1$ 和 $2^{h-1}<D_t\le2^h$ 上分别用 (3)。权重按 $2^{-3h/4}$ 衰减，故
$$
 \mathbb E Q\ll SA .
\tag{4}
$$
最后超过最大可用二次幂的部分只付 $O(G^{-.0075})$，小于 $SA$。所以以下粗事件的例外概率满足
$$
 \mathcal G=\{Q\le A^{7/10},\ \mathcal B\le G^{.01}\},
 \qquad
 \mathbb P(\mathcal G^c)\ll S A^{3/10}+G^{-.01}.
\tag{5}
$$
即使对一组的 $d$ 个后层取并集，这个概率也是 $o(1)$。粗分层的作用是为下一步控制空间轴找到一个角度上足够空的区间。

[§12.468　矩形检验](3-12-root-strata-kernel.md#main) · [§12.470　活动列位置](3-12-root-strata-axis.md#main)
