# 第十二章 §12.411　真实返回也能产生难以筛掉的连续偏移

<a id="main"></a>

## 一　两点的强衰减并不普遍

[差集秩下界](3-12-actual-frequency-rank.md#main)可以在真实角度表中检验。以下例子只用一个物理块，目的是检验平移方法的局限。

**命题 12.692（连续偏移的实际代价）。** 存在逐块原权重平均有界、单行均匀且保持自伴接合的返回表，令 $P=p_r,L=\lfloor\sqrt P\rfloor$。第一阶大分母段的所有实际偏移为
$$
 d=2^r j,\qquad 1\le |j|\le L .
$$
写总能量为 $E$，则 $E\sim 2L/P^2$，而
$$
 \inf_{\#\mathrm{supp}\le m,\ p(0)=1}
      \frac{\mathcal R_1(p)}E\asymp\frac1m,\qquad
 1\le m\le L/2 .
\tag{1}
$$
精确消去最少需要 $L+1$ 个点。下界对任意复系数成立。

<a id="physical"></a>

## 二　用稀疏列生成整段偏移

**证明。** 保留[稀疏目标窗和记忆长度](3-12-actual-frequency-plan.md#main)，另选一套绕数。只在目标层的一块上使用短周期 $P$。取 $f=2^rP$，$\beta=2L/P$。列 $s$ 由
$$
 B_s=\lfloor(s+1)\beta\rfloor-\lfloor s\beta\rfloor
$$
标记。$B_s=0$ 的列用 $f$。其余恰有 $2L$ 列，分别使用 $q_j=2^r(P+j)$，每个 $j$ 用一列。相位全为零，除下文的连接列外，其余块绕数一。$f$ 仍是最大比例绕数。每个单列的非零空间模系数绝对值为 $1/P$，按空间权重求和为 $O(P^{-1/2})$，所有单列合计 $O(1)$。$f$ 的列指示由[短和估计](3-12-sync-budget.md#window)得 $\mathcal H(1-B)\ll\sqrt\beta$。角阶权重可和，[单行与算子性质](3-12-dual-rule.md#model)不变。

取 $u\in[6/5,7/5]$。对充分大 $P$，$a_j=P/(P+j)$，$a_j u$ 在本层。空间指标为 $P+j$，角阶仅 $k=1$ 进入第一阶邻域。因 $P$ 为素数且 $0<|j|<P$，约分分母为 $P+j$，均超过固定的 $Q=D$。这些单列本身不命中中心。为把它们连到目标分量，在层距 $\lfloor\log_2P\rfloor$ 和下一层各取一块，各放一条模 $P$ 的列，绕数 $2^r$、相位零，其余列绕数一。这一对块的网格 $P^{-1}\mathbb Z$ 含全部上述频率和中心，约分分母为一，不增加大分母侧权重。其预算仍由单列估计保证。

因此实际权重为
$$
 w_{2^r j}=P^{-2} W_\rho(j/P)^2=(1+o(1))P^{-2}
$$
且误差一致。取 $A=\{0,2^r,\ldots,L\cdot2^r\}$，用 $r_A(d)\le L$ 及[秩下界](3-12-actual-frequency-rank.md#main)可得 $\mathcal R_1\gg L/(mP^2)$。均匀取 $t_i=i/(m2^r)$，只保留 $m\mid j$，即达同阶。秩下界在 $m<L+1$ 时严格为正，取 $m=L+1$ 全部消去。$\square$

<a id="scope"></a>

## 三　分母也需要越来越多种素因子

设 $s$ 个素数覆盖所有正侧分母 $P+1,\ldots,P+L$，即每个分母至少含其中一个素数。按容斥，没有被覆盖的数至少为
$$
 L\prod_{p\text{ 被选}}(1-1/p)-2^s\ \ge\ L/(s+1)-2^s ,
$$
末步用第 $i$ 个所选素数至少为 $i+1$。所以 $s$ 必趋于无穷。这个例子在相对意义上难筛，但绝对能量趋零，远不足以满足[截尾必要条件](3-12-actual-frequency-tail.md#main)。

[§12.410　同余选择](3-12-actual-frequency-crt.md#main) · [§12.412　结论与后续](3-12-actual-frequency-limits.md#main)
