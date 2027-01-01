# 第十二章 §12.417　同一整数端能容纳多少配对

<a id="main"></a>

## 一　均值的交叉项

**引理 12.697（逐块原权重）。** [共用列的返回表](3-12-difference-network-table.md#main)满足[原权重条件](3-12-sync-rule.md#model)，常数独立于 $b,i,\lambda$。

**证明。** 条件于标签串的循环平移。用[短和范数](3-12-sync-budget.md#main) $\mathcal H$ 并按角阶 $k^{-3/2}$ 求和。短表重复不改变归一化频率。设块内总活动比例的设计值为 $A$，有 $A\ll t_i$。每细类前缀偏差 $O(L)$，且 $AG\gg L$。由[短和与前缀估计](3-12-offcenter-energy.md#mean)，合计所有细类的确定舍入和不活动列的代价为
$$
 O(L^4\sqrt A)=O(b^{-4}).
$$
这一步即使逐类取范数再相加也成立。

先用概率代替分类并对相位的整数部分取平均。除空间常数外只有模 $G$ 的 $\pm P$。由两值 $\ell$ 作差，每个标签的系数模至多为
$$
 O(A_a|\beta_k|\min(1,k/\kappa)),\qquad
 \beta_k=\begin{cases}
 1&\text{大分母端},\\
 \mathbf1_{C\mid k}&\text{整数端的标签 }C,\\
 F_i^{-1}\sum_{j=0}^{F_i-1}e(kj/G)&\text{标签 }0 .
 \end{cases}
\tag{1}
$$
大分母端各绕数在 $U$ 中正交，以 $k=\kappa$ 分段，每个代价 $O(A_C^2a_C)=O(1/L)$。整数端须把同一绕数的标签相加。令 $P_0(x)=x^{-3/2}\min(1,x)^2$。由于 $\sum_{l\ge1}P_0(lD/G)\ll G/D$ 对 $1\le D\le G$ 成立，所有非零标签合计代价至多
$$
 \ll\sum_{C,D\in\mathcal C_i} A_C A_D\,G/[C,D]
 \ll 1+\sum_{C\ne D}\frac1{L\sqrt{CD}}=O(1).
\tag{2}
$$
$[C,D]$ 是最小公倍数。不同分母的互素性在此支付了交叉项。标签零单独估计，按 $G$ 为周期分段，每周期的 $\sum|\beta_k|^2=G/F_i$，且 $P_0$ 在各段的上确界可和，所以代价为 $O(t_i^2/w_i)=O(b^2/(iT^3))$。再用二项平方和界。

## 二　抽样部分

整数端各细类中心化后条件独立。由[实际段长估计](3-12-shared-grid-budget.md#main)，每个标签的期望空间范数平方
$$
 \ll\min\{A_a\sqrt G,\sqrt{A_a v_k}\},\qquad
 v_k=\begin{cases}
 \min(k,C)&a=C,\\
 k w_i&a=0 .
 \end{cases}
$$
这里用到[整数抽样](3-12-difference-network-table.md#main)中指数函数的总变差，标签零的取整只会减小总位移。按 $k^{-3/2}$ 求和，非零标签合计 $\ll\sum_C\sqrt{A_C}\log(2C)=o(1)$。标签零以 $G$ 分段得到 $O(\sqrt{t_iw_i}\log(2G)+t_i)=O(1)$。负角阶相同。以上均一致于位置和条件平移，故可以解除条件。$\square$

[§12.416　相位表](3-12-difference-network-table.md#main) · [§12.418　波的合并](3-12-difference-network-coupling.md#main)
