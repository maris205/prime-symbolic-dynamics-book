# 第十二章 §12.264　两个素因子留下的三类频带

<a id="main"></a>

## 一　有理频带展开仍然适用

继续证明[定理 12.543](3-12-shared-rule.md#main)。令 $H=\exp(\sqrt{\log N})$，取 $N/H\le X\le NH,\ k\le H^4,\ 1\le j\le H^{10}$。按[§12.257 式 (1)–(5)](3-12-mobile-rational.md#main)定义 $D_{B,k,j},B_{B,k,j},A_\delta$ 和归一化能量，空间平移 $\tau_B$ 加进慢相位。在 $A_\delta$ 中按实际的 $kj/M_r$ 合并，绝不把相邻的两个周期预先换成同一个数。

**命题 12.544（三类能量）。** 按 $\delta$ 的既约分母分别为一、一个素数、两个素数，记相应能量为 $\mathcal I_R,\mathcal S_R,\mathcal P_R$。则
$$
 \mathscr V_R/N=\mathcal I_R+\mathcal S_R+\mathcal P_R+o(1).
\tag{1}
$$
对任意振幅，$\mathcal I_R\ll1$。若 $\epsilon_r=O(M_r^{-s})$，$s\ge0$ 固定，则
$$
 \mathcal P_R\ll m^{3-s},\qquad
 \mathcal S_R\ll\min(m^{3/2},m^{2-s}).
\tag{2}
$$
第二个界也控制这类频带里所有跨层交叉项的绝对值之和。

**证明。** [统一截尾](3-12-mobile-tail.md#main)只需活跃块的最大周期为 $H^{o(1)}$，现在至多 $O((\log R\log\log R)^2)$。分列端部长 $L/M_r$ 仍可按原方法补零，步长求积中的 $M_r^2$ 和入口界中的 $M_r^3$ 都是 $H^{o(1)}$。[驻相展开与根号间隔](3-12-mobile-rational.md#stationary)只用这些上界、非等有理数的交叉乘积至少为一及慢相位导数界，故误差仍为 $o(1)$。直到按分母分类前，都没有用到周期本身为素数。

对整数 $n=\delta$，把 $M_r$ 的两个素因子各自分配给 $k$ 或 $j$，得到
$$
 k=P h,\quad j=Q l,\qquad PQ=M_r,\quad hl=n,\qquad
 X\asymp NP\sqrt{h/l}.
\tag{3}
$$
有重复分配时只计一次。$P$ 只有 $1,a,b,ab$ 四种形式，分别为 $1,\asymp m,\asymp m,\asymp m^2$。固定一种形式和 $h,l$，只可能有有界多个层。由 $|A_n|\ll\tau(n)$ 和[约数平方可和性](3-12-joint-energy.md#main)得整数界。

<a id="share"></a>

## 二　可共享的角阶与格点指标

非整数频带的分母至多属于相邻两层，每层至多两块。各块内不同 $k$ 在 $U$ 上正交。对固定 $\delta$ 和给定的公共角频率，每块也至多提供一项。因此把同频同角的项按块用平方和控制，只损失固定因子。这一估计同样控制交叉项绝对值之和，因为 $2|uv|\le|u|^2+|v|^2$。

记 $K_0=m^{2s}$。非整数标号必有 $M_r\nmid j$，故在[余数系数](3-12-mobile-rational.md#main)中减去一，得
$$
 |D_{B,k,\pm j}|\ll\min(1,k/K_0).
$$
固定 $k,j,t$，候选 $X\asymp Nm\sqrt{k/j}$，只可能有有界多个层。因此
$$
 \mathcal P_R\ll
 m^3\sum_j j^{-3/2}\sum_k k^{-3/2}\min(1,k/K_0)^2
 \ll m^3 K_0^{-1/2}.
\tag{4}
$$
若只剩一个素因子作分母，被约掉的素数 $P$ 必整除 $k$ 或 $j$。这两种情形在下表中分别求和。

| 约掉的因子 | 候选 $X$ | 方差除以 $N$ 后的上界 |
|---|---|---|
| $k=P h$ | $\asymp N m^{3/2}\sqrt{h/j}$ | $C m^{3/2}\sum_{h\ge1} h^{-3/2}\min(1,mh/K_0)^2$ |
| $j=P l$ | $\asymp N m^{1/2}\sqrt{k/l}$ | $C m^{3/2}K_0^{-1/2}$ |

表内固定其余两个整数以后，$P$ 可依赖层，但层的个数仍有统一上界。第一行以 $K_0/m$ 为界分别求和，得到 $O(m^{3/2}\min(1,\sqrt{m/K_0}))$。这就证明 (2)。$\square$

<a id="private"></a>

## 三　为什么双素数频带不能全消失

若 $\gcd(k,ab)=1$、$3\nmid k$，则 $\delta=k/(ab)$ 与 $4\delta$ 的分母都是 $ab$。这只允许本层进入。[两带共址引理](3-12-mobile-pair.md#main)的证明完全保留。在 $X\le w=N\sqrt{ctkM_r}<2X$ 时，两带分别只有 $(k,1),(2k,2)$。若同层两个块的空间偏移不同，对连续主系数而言第一带的相位比再乘 $e(\tau_2-\tau_1)$，第二带乘其平方。对负公共角符号也是同一空间因子，因为取了负阶系数的共轭。

这一说法对有限 $M_r$ 的全部折回系数未必精确。当 $k\epsilon_r$ 在固定正紧区间时，[余数展开](3-12-mobile-rational.md#main)中除主系数外的项由一致光滑性给出 $o(1)$，故[两带正下界](3-12-mobile-pair.md#analytic)仍成立。实际宽度修正的倍角等式保持精确。

当 $\epsilon_r=M_r^{-s}$，$s>0$，取 $0.4K_0\le k\le0.6K_0$，去掉三的倍数。逐个 $t,k$ 取最小的充分大层号 $r$ 使 $4^{r+1}/M_r>N^2ctk$。由 $M_r$ 递增，地址在本层。候选 $X\asymp Nm\sqrt{K_0}$，所有 $t,k$ 合计只遇到有界多个层。删去这些层的两个素因子的倍数，总共至多再删 $O(1+K_0/m)$ 个角阶。余下 $\gg K_0$ 对频带不重合，各对贡献 $\gg(m^2/K_0)^{3/2}$。$s=0$ 只取 $k=1$。于是
$$
 \mathcal P_R\asymp m^{3-s}.
\tag{5}
$$
相同证明允许 $\epsilon_r\asymp M_r^{-s}$，只须改用任意正紧区间的双支积分下界。即使 $s>3$，(5) 仍是截断中这一类能量的估计，不能把总方差的 $o(1)$ 余项说成相对它的小量。

[§12.263　模型](3-12-shared-rule.md#main) · [§12.265　任意强度下界](3-12-shared-floor.md#main)
