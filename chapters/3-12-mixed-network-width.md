# 第十二章 §12.376　加宽相位分布也有代价

<a id="main"></a>

## 一　不预设宽度，各个基点可以重新分工

[完整谱定理](3-12-mixed-network-rule.md#main)给出了一个足以控制能量的宽度范围。下面检验能否把每个基点单独加宽，使它只在很少几条邻波上留下输出。

**定理 12.658（同一网络族的必要宽度）。** 保留[日程与列分类](3-12-mixed-network-schedule.md#table)，允许基点各取 $1\le F_i\le K_i$，仅要求 $K_{i-1}\mid F_i$。同一基点各支路仍共享 $F_i$。各基点可取不同的 $|\lambda_{i,C,n}|\le D$，不再要求逐基点的中心读数为一。若逐块原权重有界，则
$$
 w_i=F_i/K_i\ll\frac1{P D^4 b^2}.
\tag{1}
$$
若只要求第一阶中心合计满足 $|P^{-1}\sum_i\lambda_{i,1,1}|\ge c_0>0$，则
$$
 \boxed{\displaystyle V_*\gg_{c_0}\frac{D^4 b^2}{\log D}.}
\tag{2}
$$
若该平均的模小于 $1/2$，则目标中心第一对投影本身给出 $V_*\gg1$。因此这一整族不存在趋零的子列。

<a id="width"></a>

## 二　每个尺度都要支付相位扩散

**证明。** 只看基点 $K=K_i$ 的 $C=1$ 块。活动列占比为 $A+O(L/K)$。相位为 $(\lfloor F_iY_t\rfloor+v/L)/K$。对任意二次幂 $2\le T\le K^{1/3}$，固定一个长度 $1/T$ 的相位箱。在一个类内，允许的 $Y_t$ 构成一个区间，长度至多 $1/(Tw_i)+2/F_i$。由[分层前缀计数](3-12-offcenter-event.md#main)，每类计数误差 $O(\log K)$。因此该绕数在任何一个箱中的质量
$$
 \mu_j\ll A/(Tw_i)+L\log K/K\ll A/(Tw_i).
$$
这对几乎每一份表成立。于是[分箱量](3-12-critical-labels.md#main)满足 $F_T\gg A/\sqrt{1+A/w_i}$。按 $T$ 合计，再对表平均，由[原权重的跨尺度界](3-12-critical-scale.md#main)得
$$
 \frac{A\log K}{\sqrt{1+A/w_i}}\ll1.
$$
由于 $\log K\asymp PD b$ 且 $A=8D^2/P$，有 $A\log K\to\infty$。整理即得 (1)。

<a id="survive"></a>

## 三　把宽度上限换成同频合并后的下界

取 $S_0=\lfloor c_1 P D^4 b^2\rfloor$，$c_1>0$ 充分小。则对 $1\le s\le S_0$，所有基点上 $|\beta_{F_i}(1+s/K_i)|\ge1/2$，由 $|e(x)-1|\le2\pi|x|$ 和 (1) 得到。$B_1(1+s/K_i)$ 也一致趋于一。

对第一阶这些投影先取 $V$ 平均，平方模由 Jensen 不等式给出下界。较早基点分母不合，较晚基点因 $K_{i-1}\mid F_i$ 仍有[几何和零点](3-12-mixed-network-peaks.md#main)。上述论证只依赖整数命中关系。位置有效时所读空间指标恰为 $C$。列舍入误差逐表 $\ll L^2(1+C)/H$，宽度修正仍可整体去掉。绕数一需要超过截断的角阶。因只取多项式数量的投影，全部读数误差的平方和为 $o(1)$。

记 $g_{i,1}$ 为该基点第一阶的除数和。把区间内的整除计数写成长度除以模数加 $O(1)$，并用[二次型最小值](3-12-mixed-network-weights.md#main)的齐次形式，
$$
 \sum_{s=1}^{S_0}g_{i,1}(K_i+s)^2
 \ge S_0\,\lambda_{i,1,1}^2/G_1(D)-O(D^4).
$$
各基点投影互异。除以 $P^2$ 后相加，利用 $\sum_i\lambda_{i,1,1}^2\ge c_0^2P$ 及 $G_1(D)\asymp\log D$，得到 (2)。最后，若该平均的模小于 $1/2$，由中心正侧目标读数 $-1$ 及 $C\mid K_i$ 仅对 $C=1$ 成立，平均后的残差模至少为 $1/2-o(1)$。$\square$

这一限制允许各网络改变送往中心的振幅。关键假设仍是共用给定形状的整数相位分布。下一节将完全去掉此假设。

[§12.375　回路消融](3-12-mixed-network-diamond.md#main) · [§12.377　任意网络的截面](3-12-mixed-network-cut.md#main)
