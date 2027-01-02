# 第十二章 §12.513　共有分母、共有地址和共有频率

<a id="main"></a>

## 一　先看两条波能否同时出现

把早层 $r-h$ 的主绕数记为 $q_h\mid f$。接收端用短周期 $D\mid q_h$，取奇素数 $C\nmid f$，绕数 $q'=q_h C/D$。令 $a=D/C$，在
$$
 m=r-h+\lfloor\log_2 a\rfloor,\qquad m+1
\tag{1}
$$
各预留一块，要求 $D$ 整除两个物理周期。把短表重复到整块。[半格空间指数](3-12-long-memory-rule.md#formula)在重复后恰为短表的半格指数，因为只有物理指标为 $M_m/D$ 的倍数时读数才非零。

**引理 12.793（两道相遇条件）。** 对同一 $(|\omega|,\delta,t)$ 令
$$
 W=y\sqrt{5t/(4\delta)},\qquad
 \lambda_h=2^{-h}q_h/f,\quad \lambda(m,q')=2^{m-r}q'/f .
$$
若此波在 (1) 中出现，必有 $\lambda_h/2<W<4\lambda_h$。反之，当 $1\le W/\lambda_h<2$ 且频率指标合法时，恰好读到两块之一。因而两端基准 $\lambda_h$ 的比值达到八或以上时，不可能在同一高度相遇。

现取 $h_B=h_A+3$，令 $q_{h_A}=f/8,\ q_{h_B}=f$。两短周期分别为 $D_A=PG,\ D_B=QG$，$P,Q$ 互素且为奇数。对同一角侧，正角阶和正空间指标给出相同 $(|\omega|,\delta)$ 的充要条件是
$$
 k_A=8Pn,\quad k_B=Qn,\quad j_A=j,\quad j_B=8j,\qquad n,j\ge1 .
\tag{2}
$$
此时
$$
 y=nC/G,\qquad \delta=8nj/G,\qquad z=8j/C .
\tag{3}
$$
所以只要 $C\nmid j$，就有既约分母恰为 $C$ 的共同空间模。

**证明。** 由 $w_k=2^r k\sqrt{5t/(4\delta)}$ 和 $|\omega|=kq'$，块 $m$ 的实际条件为 $\lambda(m,q')\le W<2\lambda(m,q')$。首块的 $\lambda/\lambda_h=2^{\lfloor\log_2 a\rfloor}/a$ 属于 $(1/2,1]$，次块恰为两倍。合并半开区间即得地址结论，端点相切也无交集。

角频相等给 $Q k_A=8P k_B$。因 $\gcd(Q,8P)=1$，得到 (2) 中的共同乘子。再用 $k_Aj_A/(PG)=k_Bj_B/(QG)$ 得 $j_B=8j_A$。代回即得逆向和 (3)。$\square$

## 二　两个相同的量和一个不同的量

若让两个早层沿用同一个主绕数，就恰好遇到八倍分离。改用 (2) 前的选择，两个 $\lambda_h$ 都等于 $2^{-h_B}$，归一化早层位置 $W/\lambda_h$ 相同。各块内部位置 $W/\lambda(m,q')$ 仍可不同。后文构造使相位对这个内部位置为常数。

端 $A$ 的共同角阶一定是八的倍数，端 $B$ 的共同空间指标一定是八的倍数。把短表重复到奇数物理周期不会改变空间指标的奇偶性。这解释了后面的[奇数行检验](3-12-moving-receivers-guard.md#main)为何还能读到信号。

[Lean 有限算术](../lean/MovingReceivers.lean)核验正整数指标与通分后的地址不等式。[§11.65](3-11-moving-receivers.md#figure)另用一对半格表检验振幅。

[§12.512　结论](3-12-moving-receivers-rule.md#main) · [§12.514　实际筛孔与日程](3-12-moving-receivers-grid.md#main)
