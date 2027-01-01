# 第十二章 §12.410　不用调准素数，也能用一次平移

<a id="main"></a>

## 一　按顺序检查每个周期独有的因子

采用[上一节的分配](3-12-actual-frequency-relation.md#main)。将不同的绕数按任意次序排列，令
$$
 f/q_i=T_i/C_i,\qquad
 B_i=\operatorname{lcm}_{j>i}T_j,\qquad
 P_i=T_i/\gcd(T_i,B_i)
$$
其中空最小公倍数为一。$P_i$ 只计算对后面顶点而言新出现的因子。它不必与前面顶点的周期互素。

**命题 12.691（逐次同余选择）。** 存在一个两点正平均使
$$
 \mathcal R_n\le\frac{\pi^2}{4}\sum_i A_i/P_i^2 .
\tag{1}
$$
若右侧为 $o(\epsilon_z^{-2})$，且每阶在概率趋一的同一批输入上均有这样的统一估计，则 [§12.398 的判据](3-12-actual-frequency-cost.md#test)排除 $V_*\to0$。

**证明。** 取 $t=(u+1/(2n))/f$，其中 $u$ 为待选整数。则 $e(Nt)=-1$。从最后一个顶点向前，已处理完 $j>i$ 后，令 $u$ 增加任意整数倍的 $B_i$。这不改变之前各个 $q_jt$ 的小数部分。由于 $C_i,T_i$ 互素，$q_i t=C_i(u+1/(2n))/T_i$ 的小数部分可以在间距 $1/P_i$ 的平移网格上取遍。选离整数最近者，得 $\|q_i t\|\le1/(2P_i)$。有限步结束。使用 $(I+\tau_t)/2$，在 $d=k_d q_i-N$ 上的乘子模为 $|1-e(k_dq_it)|/2\le\pi k_d/(2P_i)$。逐项平方即得 (1)。$\square$

与[整数关系检验](3-12-actual-frequency-relation.md#main)的联系也很直接。若 $nf=\sum l_i q_i$ 且 $|l_i|<P_i$，除以 $f$ 并乘 $B_1$ 可得 $P_1\mid l_1$，故 $l_1=0$。依次递推得到矛盾。这里的直接构造还保证两个系数均为 $1/2$。

<a id="example"></a>

## 二　每个大分母端都有一组独有筛孔

对[稠密日程](3-12-actual-frequency-plan.md#main)作如下改动。保留前缀 $\prod_{i\le J+h}\pi_i$，将每张网格的单个私有素数改为 $l=\lceil3H/b\rceil$ 个私有素数的积。依次使用 $\pi_{2J+1}$ 开始互不重叠的连续组，目标绕数改为
$$
 f=2^r\prod_{i=1}^{2J+sl}\pi_i .
$$
$2J+sl=O(b^7)$ 仍在原记忆内。各私有组大小相同，所有这些素数的对数均为 $(1+o(1))b$，故每个私有乘积至少为 $2^{2H}$。每个 $h$ 任选满足
$$
 G_h/2^{h+1}<C_h<G_h/2^h
$$
的素数。存在性由 Bertrand 定理得到，也可用[更短区间的结果](3-12-actual-frequency-plan.md#primes)。这些素数大于所有筛孔，因而 $T_i=G_h$。为核对网格的大小次序，注意相邻私有组的对数之差至多为 $o(1)$。事实上由[短区间素数界](3-12-actual-frequency-plan.md#primes)，这 $O(b^7)$ 个连续素数的最大相对差为 $O(b^7 p_r^{-0.475})$，再乘 $l$ 仍趋于零。故整数端的层对仍然分离，各个 $C_h$ 仍然互异。

此时每个 $P_i\ge2^{2H}$，而 $k_d\ll_D 2^H$。由[检测段的粗能量界](3-12-actual-frequency-sieve.md#main)，(1) 右侧至多为
$$
 O_D(2^{-2H}s^2 2^H)=o(1).
$$
所以即使在整段二倍区间内自由选择大素数分母，仍然有一致四次根下界。这里每个整数端与其对应的大分母端共用私有组，所谓独有只在参与筛选的各个大分母端之间计算。

[§12.409　整数关系](3-12-actual-frequency-relation.md#main) · [§12.411　连续偏移](3-12-actual-frequency-hard.md#main)
