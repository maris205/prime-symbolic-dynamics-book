# 第十二章 §12.533　用一张角窗同时遮住远层的密集角带

<a id="main"></a>

## 一　角窗长度和剩余质量

沿用[普遍网格](3-12-odd-scale-grid.md#main)。我们希望尽量多地保留目标，同时使留下的远层质量小于检验角阶数。两者可以通过一个密度门槛调节。取
$$
 \tau=(C_2 L)^2,\qquad C_2\ge1 .
$$
以下先固定 $C_1,C_2$，再令 $b$ 趋于无穷。主项估计的隐常数不依赖这两个常数。

**引理 12.813（远层遮罩）。** 存在实三角多项式 $g$，满足 $0\le g\le1$、$\deg g\le\epsilon q_0$，且
$$
 \mathbb E\int_0^1g(\eta)\,d\eta
 \ll B_*L/\sqrt\tau+o(1),\qquad
 \mathbb E\int(1-g(\eta))\,d\mu_{\rm far}
 \ll B_*L\sqrt\tau+o(1).
\tag{1}
$$
$g$ 可以依赖记录、$u,V$ 和证明中加入的辅助随机数。同一位置对全部 $n,v,j$ 共用一张窗。期望包括对辅助随机数的平均。

**证明。** 固定记录、$u,V$ 和满足[上节式 (2)](3-12-odd-scale-grid.md#main) 的一个远层绕数类 $(B,q)$。记列比例为 $a_q$。回到物理表，在每列的 $(\phi_{B,s}(u',V),(s+1/2)/M_m)$ 上放质量 $1/M_m$。记 $\mathcal B_{B,q}(u',V)$ 为[该类双侧原权重](3-12-moving-receivers-weight.md#main)在积分前的值。

均匀随机选取 $[A^{.02},A^{.04}]$ 中的一个二次幂 $W$。将角圆等分成 $W$ 格，格质量为 $p_i$，令
$$
 D_i=W\sum_l p_l(1+\operatorname{dist}_W(i,l))^{-8}.
$$
这里用循环格距。对 $1\le z\le A^{.01}$，有
$$
 \mathbb E_W\sum_{D_i\le z}p_i
 \ll\sqrt z\,\mathcal B_{B,q}(u',V)/\log A .
\tag{2}
$$
核对[矩形检验](3-12-root-strata-kernel.md#main)所需的范围时须注意 $A$ 可能超过 $M_m$。由 $A\le2NJ_0M_m$ 和 $A\ge L^{1000}$ 仍有 $M_m/W\gg A^{.96}/(NJ_0)\to\infty$。空间截止 $J'=\lceil C_3 z M_m/W\rceil$ 满足 $1\le J'<M_m/2$，其中 $C_3$ 是充分大的绝对常数。因 $z\ge1$，两条坐标轴均可吸收，故 $z\sum_{D_i\le z}p_i\ll E_{J',W}$，右端为非零双指标矩形中的无权平方和。[逐指标求和](3-12-root-strata-kernel.md#sum)给出 $\sum_W E_{J',W}\ll z^{3/2}\mathcal B_{B,q}(u',V)$。除以 $z$ 和尺度数即得 (2)。

## 二　覆盖的长度不按绕数个数收费

标出 $D_i>\tau$ 的格，向两侧各扩一格。因 $\tau=o(A^{.01})$，未标格质量由 (2) 控制。令 $Q_\tau=\sum_i p_i(1+D_i/\tau)^{-3/4}$。由[全圆覆盖估计](3-12-root-strata-cover.md#main)，标出格的总长至多为 $O(Q_\tau/\tau)$。该估计对任意 $\tau>0$ 成立，因为展开 $D_i/W$ 后，只用到
$$
 D_i\ge D_l/(1+\operatorname{dist}_W(i,l))^8
$$
及距离权 $(1+\operatorname{dist})^{-2}$ 的可和性。扩张至多把长度乘三。对 $D_i\le\tau$ 和 $2^a\tau<D_i\le2^{a+1}\tau$ 分档用 (2)，各档上界含可和因子 $2^{-a/4}$。超出最后可用档后直接用总质量，得
$$
 \mathbb E_W Q_\tau\ll
 \frac{\sqrt\tau}{\log A}\mathcal B_{B,q}(u',V)
       +a_q\tau^{3/4} A^{-.0075}.
\tag{3}
$$

将每类扩张后的集合取 $q$ 个角根，即取 $\eta\mapsto q\eta$ 下的全体原像。长度不变。取所有远层这些原像的并集 $E$。若没有远层，取 $g=0$。否则 $q_0=Aq\ge L^{1000}$，令
$$
 g=\mathbf1_E*F_{\lfloor\epsilon q_0\rfloor},\qquad
 F_d(x)=d^{-1}\left|\sum_{l=0}^{d-1}e(lx)\right|^2 .
$$
这给出所需的次数和取值范围，且 $\int g=|E|$。原标出格各点提升后到补集的距离至少为 $1/(qW)$。由 $F_d(x)\ll1/(d\|x\|^2)$，卷积使该类多漏掉的质量至多为
$$
 O(a_q q W/q_0)=O(a_q A^{-.96}).
$$
空间平移保持每列的总质量，不影响这一步。

## 三　对实际层距作调和求和

对每个物理块先限制在各绕数类真正读取的 $u$ 区间，按 $u'=2^{m_0-m}Au$ 分别换元。雅可比和逆雅可比均有统一上界。再把非负积分扩大到 $1\le u'\le2$，在相同位置按绕数合计。由角正交性，[每块的平均总预算](3-12-moving-receivers-weight.md#main)至多为 $8B_*$。这也适用于依赖记录的类选择。因 $\log A\asymp m-m_0$，取固定常数 $C_4$ 使 $m-m_0\le C_4 b^{46}$，则
$$
 \sum_{1\le k\le C_4 b^{46}}\frac1k\ll L .
$$
故 (2) 取 $z=\tau$ 后合计至多为 $O(B_*L\sqrt\tau)$，(3) 主项除以 $\tau$ 再合计至多为 $O(B_*L/\sqrt\tau)$。

每块 $\sum_q a_q\le1$。远层的最小层距至少为 $1000\log_2 L-O(1)$。按层距作几何求和，(3) 的尾项在除以 $\tau$ 之前合计也只有 $O(\tau^{3/4}L^{-7.5})=o(1)$，卷积尾更小。由此得到 (1)。$\square$

[§12.532　普遍网格](3-12-odd-scale-grid.md#main) · [§12.534　两个正核](3-12-odd-scale-positive.md#main)
