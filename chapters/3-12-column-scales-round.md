# 第十二章 §12.460　把连续补偿放到新增筛孔的真实列上

<a id="main"></a>

## 一　先固定活动掩码，再根据旧相位抽样

[连续正密度](3-12-column-scales-relax.md#kernels)的联合密度可能很高。要让活动掩码和绕数在抽取面积坐标以前就能确定，我们先证明它的空间边缘有一致上界。本节暂时放下原权重限制，下节核算新增的代价。

**命题 12.739（旧锥上的离散实现）。** 对 $2\le T\le S^2$，每组选一个新前缀 $P=G_{i+1}/G_i$、短周期 $M=PG$ 和绕数 $q'=q/P$，只用[一对物理块](3-12-shared-denominator-grid.md#main)。存在固定掩码的随机列规则，使总新增质量 $\asymp T$，旧锥上的匹配能量 $\ll S/T$，仍保留单行均匀、可逆保面积、自伴性与紧预解式。这里的旧锥只读新增角阶 $Pk$ 和旧角阶 $k$ 重合的部分，未要求逐块原权重有界。

**证明。** 取[引理 12.737](3-12-column-scales-relax.md#main)的 $\nu$，记其空间边缘密度为 $m_x$。因 $P_0,P_1$ 在角变量上积分相同，按该节式 (8) 有
$$
 m_x(x)=\sum_l\left[KT\int H_l
       -(\operatorname{pr}_x\mu_l)*D_{n'_l}(x)\right].
\tag{1}
$$
这里 $\operatorname{pr}_x$ 表示投影到空间变量。设 $Q=P_{\rm aux}/C$，$p_{l,\sigma}=\int_{E_l}\rho_\sigma$。对任意空间区间 $I$，
$$
 (\operatorname{pr}_x\mu_l)(I)
 \ll A\,2^{-3l}|I|+(b+Q\log G)/G .
\tag{2}
$$
确实，旧表每个细类在该区间截出 $O(AG|I|+b)$ 个连续编号。拆成 $O(\log G)$ 个对齐二进段。因为 $E_l$ 只有 $O(Q)$ 个区间，每段命中数至多为段长乘 $p_{l,\sigma}$ 加 $O(Q)$，再用 $p_{l,\sigma}\ll2^{-3l}$。这只用旧表的[分层性](3-12-recursive-lobes-sampling.md#haar)。

按长度 $1/n'_l$ 分格，用 $D_{n'_l}$ 的衰减和 (2)，卷积模至多为常数乘 $A2^{-3l}+n'_l(b+Q\log G)/G$。后一项为 $G^{-1+o(1)}$。对 $O(\log(2m))$ 层求和并用[补足负部的积分界](3-12-column-scales-relax.md#kernels)，得 $0\le m_x(x)\le K_2TA$，其中 $K_2\ge1$ 固定，与旧样本无关。

<a id="sample"></a>

## 二　每个等长区间分配一个活动位置

预取 $n_0=\lceil K_2TAM\rceil<M$，$B=n_0/M\asymp TA$。在 $\nu$ 上加密度 $B-m_x(x)$，得到 $\widetilde\nu$。它非负，空间边缘恒为 $B$，角阶 $k\ne0$ 的读数不变。把圆等分为 $n_0$ 格，每格质量恰为 $1/M$。给每格选最接近其中点的短表列，平局时按同一方向取。各位置互异，且与旧样本无关。

固定旧表，按每格的归一化角边缘独立取 $u_s$，另独立取 $v_s$ 均匀于 $\{0,\ldots,P-1\}$，新相位为 $(u_s+v_s)/P$。其余列用绕数一相位零。同一对物理块复用整张表。新增角抽样可从 $V$ 的预留位生成，角度实现仍用[原分条双射](3-12-dual-rule.md#model)。

在角阶 $Pk$ 上，根编号消失。令 $Z'(k,j)$ 为活动列归一化指数和，含半格相位。直接逐列计算得
$$
 \left|\mathbb E_0 Z'(k,j)-\widehat{\widetilde\nu}(k,j)\right|
 \ll B\min(1,j/n_0),\qquad
 \operatorname{Var}_0 Z'(k,j)\le B/M .
\tag{3}
$$
$\mathbb E_0$ 仅对新列角度取平均。第一项来自每点到所选列中心的距离至多 $1/n_0$。第二项由 $n_0=MB$ 得到。

在[旧锥](3-12-column-scales-relax.md#main)内，固定 $j$ 后的总权重 $\ll a C^2/j^2$，负侧同界。由 $\sum_{j\ge1} j^{-2}\min(1,j/n_0)^2\ll1/n_0$，(3) 的加权均方误差至多
$$
 \ll (B/M+B^2/n_0)\,a C^2\ll B C/P .
\tag{4}
$$
因 $P>2^b$ 而 $C\ll2^{b/2}$，求和仍为 $O(b^{-\infty})$。由[旧锥上界](3-12-column-scales-tail.md#main)及三角不等式得结论。这里的采样只控制旧角阶所见的读数。$\square$

[§12.459　放松问题](3-12-column-scales-tail.md#main) · [§12.461　新角阶的代价](3-12-column-scales-leak.md#main)
