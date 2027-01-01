# 第十二章 §12.403　不同素数共用同一次平移

<a id="main"></a>

## 一　只要求命中的有限段接近零

取[上一节的日程](3-12-actual-frequency-plan.md#address)。先不规定两个端点各用哪些列、何种相位，目标块仍为常数表，其他列绕数一。每个顶点只在指定的两个物理块内使用，并保持[原权重条件](3-12-sync-rule.md#model)。取固定的充分大 $D$，$Q=D$，适用[实际频率检测](3-12-actual-frequency-rule.md#setup)。此时 $\epsilon_z\ll_D(\log b)/b$。

**定理 12.684（两点近似筛选）。** 对 $1\le n<D$ 取
$$
 t_*=L/f,\qquad \zeta_n=e(-n\theta),\qquad
 \mathcal L_n=\frac{\tau_{\tau}-\zeta_n I}{1-\zeta_n},
 \qquad (\tau_t g)(x)=g(x+t).
\tag{1}
$$
所有阶使用同一对平移位置，系数绝对值之和一致为 $O_{D,\theta}(1)$，中心乘子为一。对每份输入，
$$
 \mathcal R_n(\mathcal L_n)\ll_{D,\theta}
       \Delta_b^2\sum_d w_d .
\tag{2}
$$
因此 $V_*\gg1$。结论允许在两个端点之间任意共享相位记忆，也不要求下文采用的特殊反相选择。

**证明。** 目标绕数 $f$ 超过[角阶截断](3-12-long-memory-rule.md#formula)，绕数一的列不能进入检测段。整数端 $f/q=G_h$ 约分分母为一。故大分母组只来自 $q=f C_h/G_h$。若 $\omega=kq$ 满足 $|y-n|<\rho$，则 $k=a_h y\le2^{h+1}D$。乘子的模恰为
$$
 \frac{|e(k LC_h/G_h)-1|}{|1-e(-n\theta)|}
 \le\frac{2\pi k |LC_h/G_h-2^{H-h}|}{|1-e(-n\theta)|}
 \ll_{D,\theta}\Delta_b .
\tag{3}
$$
这个估计直接对实际频率成立，合并以前若有多个来源，乘子也是同一个。代入平方和得到 (2)。

每个顶点的单个读数模至多一，每对层的角阶个数至多 $O_D(2^h)$。在每频率处先用 Cauchy 不等式，即使允许全部 $s$ 个顶点相遇，也有 $\sum w_d\ll_D s^2 2^H$。由[近整数界](3-12-actual-frequency-plan.md#primes)，(2) 右侧一致趋零。于是 $m=2$ 满足[充分条件](3-12-actual-frequency-cost.md#test)，得证。$\square$

<a id="why"></a>

## 二　这次消去的是什么

固定一个目标窗，把角阶 $k$ 无限制地放大，(3) 右侧随 $k$ 增长，不能消去整条倍数类。观测窗恰好把 $k$ 截在可控范围内。即便每个大分母都是新素数，所有这些有限段仍能共享近整数关系。

对第一阶，若取 $\theta=1/2$，(1) 就是普通的两点正平均。为处理所有固定阶，本文取无理 $\theta$，避免某阶的分母为零。滤子只是证明下界的工具，滤去大分母一侧的波，反而让原来可能被遮住的中心显露出来。

[§12.402　素数日程](3-12-actual-frequency-plan.md#main) · [§12.404　真实返回](3-12-actual-frequency-table.md#main)
