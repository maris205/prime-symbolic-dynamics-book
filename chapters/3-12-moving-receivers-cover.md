# 第十二章 §12.520　同一张角窗处理所有移动接收端

<a id="main"></a>

## 一　跟随被检测的早层

沿用[不同位置的检验](3-12-joint-modes-mass.md#main)。从 $3s,3s+1$ 中选 $h=h_s$，使 $m_0=r-h$ 只有一个物理块。保留 $h_0\le h\le b/2$，$h_0$ 是充分大的固定整数。逐记录取该块最大绕数类 $q_s$，有并列时取较小者。由[假设 (1)](3-12-moving-receivers-weight.md#main)和[最大类引理](3-12-critical-scale.md#mass)，$q_s\mid f$ 且其平均比例至少为固定 $c>0$。

记 $\lambda_s=2^{-h}q_s/f,\ \lambda(m,q)=2^{m-r}q/f$。后层 $q\nmid f$ 的候选集 $\mathcal C_s$ 取所有 $r\le m\le r+D_{\max}$ 的 $(B,q)$，满足
$$
 \nu_2(q)=\nu_2(q_s),\qquad
 1.005\,\lambda_s/2<\lambda(m,q)\le1.01\,\lambda_s .
\tag{1}
$$
令
$$
 D_s=\mathbb E_{\rm rec}\sum_{(B,q)\in\mathcal C_s}
 \frac{\mathcal B_{B,q}}{m-r+h},\qquad
 \kappa=\frac{\log(2b)}b.
\tag{2}
$$
不同 $s$ 的候选集逐记录不交。事实上，若二指数相同，由[前缀子积估计](3-12-integer-growth-grid.md#main)，两个 $\lambda_s$ 之比的二对数为 $h_{s'}-h_s+l\log_2 p_r+o(1)$，$l$ 为整数。$l=0$ 时绝对值至少 $2-o(1)$，$l\ne0$ 时至少 $b/2+o(b)$。均与 (1) 矛盾。故 $\sum_s D_s\le\mathscr D$。

写 $M_0=M_{m_0}$，用正角侧，在
$$
 Y=\omega/q_s=1+2v/K_*,\quad |Y-1|\le .005,\qquad
 Z=\delta/Y=j/M_0\in4^h(1.26,2.42),\quad j\ \text{奇},
 \quad u=2^h\sqrt{5tY/(4Z)}\in[1.005,1.01]
\tag{3}
$$
作检验，$v,j$ 为整数。所有读数的 $t=4Zu^2/(5\cdot4^hY)$ 在 $(1,2)$ 内。令 $A=q_s/q$，实际指标和位置为
$$
 k'=AY,\quad j'=j M_m/(A M_0),\qquad
 u'=2^{r-h-m} A u\in[1,2).
\tag{4}
$$
因 $Y$ 为奇数比，$j,M_m,M_0$ 为奇数，两个整数指标迫使 $A=T/C'$ 的最简分子分母均为奇数。故 $T\mid K_*$，$A\le K_*$，后层自动落在所计范围。地址给出 (1) 中的不等式，且 $A\asymp 2^{m-r+h}$。对 $q\mid f$，按[提前观测的分类](3-12-joint-modes-early.md#main)，能进入的只有同层 $k'=1$ 的类，以及 $\log_2 A=l\log_2p_r+o(1)$、$l>0$ 的后层。后者的候选块按 $1/\log A$ 合计为 $O(\kappa)$。

## 二　把单个绕数的支出保留下来

固定记录、$u,V$。对地址合格、二指数相同的后层类，用[有理取根](3-12-joint-modes-guard.md#main)，把列质量 $1/M_m$ 平均分到
$$
 \eta=(\phi_{s_{\rm col}}(u',V)+a')/L',\qquad
 x=(s_{\rm col}+1/2)/(A M_0)+b'/B',\qquad
 L'=K_*/A,\quad B'=\frac{T M_0}{\gcd(T M_0,C'M_m)} .
\tag{5}
$$
这里 $a',b'$ 各遍历模 $L',B'$ 的代表。两种根的指数平均恰好实现 (4) 的两次整除。记后层合计测度为 $\mu$。

**引理 12.800（分位置角窗）。** 存在次数至多 $.0025 K_*$ 的实三角多项式 $0\le g\le1$，可依赖样本和辅助随机数，同一 $u$ 下对 (3) 的所有 $j$ 共用，使
$$
 \mathbb E\int_0^1g+
 \mathbb E\int(1-g(2\eta))\,d\mu
 \ll \kappa+D_s+2^{-c' h}
\tag{6}
$$
其中 $c'>0$ 固定，期望含 $u$ 的均匀平均。

**证明。** 对一个实际读取的 $(B,q)$，记其列质量为 $a_q$，(2) 所用双侧原权重在积分前的值为 $\mathcal B_{B,q}(u',V)$。在 $A^{.02}\le W\le A^{.04}$ 之间均匀选二的幂，按角圆的 $W$ 格分箱，采用[统一角窗证明](3-12-integer-growth-cover.md#main)的密度与门槛一。这里 $M_m$ 包含 $K_*$，故 $M_m\ge A$。该证明的矩形检验只用这个大小关系。具体地，对格质量 $p_i$ 和平滑密度 $D_i=W\sum_l p_l(1+\operatorname{dist}_W(i,l))^{-8}$，
$$
 \mathbb E_W\sum_{D_i\le z}p_i
 \ll \sqrt z\,\mathcal B_{B,q}(u',V)/\log A
 \qquad(1\le z\le A^{.01}) .
$$
这是[矩形检验及尺度求和](3-12-root-strata-kernel.md#sum)以空间截止 $\lceil C z M_m/W\rceil$ 应用的结果。标出 $D_i>1$ 的格并各扩一格。遗漏质量取 $z=1$。标出长度用 $\sum_i p_i(1+D_i)^{-3/4}$ 控制，按 $z$ 的二次幂求和，每档衰减 $z^{-1/4}$，超出范围用 $a_q A^{-.0075}$。所以两项期望之和
$$
 \ll \mathcal B_{B,q}(u',V)/\log A+a_q A^{-.0075}.
$$
取 $L'$ 个根后再映到 $2\eta$，长度至多加倍。把所有集合求并，用次数不超过 $.0025K_*$ 的 Fejér 核卷积。原标出点到补集的保护距离至少为 $1/(L'W)$，故每类额外损失 $\ll a_q L'W/K_*\ll a_q A^{-.96}$。

在实际读取的区间内 $u\mapsto u'$ 的雅可比和逆雅可比都有统一上界。扩大到整个块内位置积分后，第一项对非整数商按 (2) 合计，整数商按前述 $O(\kappa)$ 合计。尾项用每块 $\sum_q a_q\le1$，按 $m-r+h$ 作几何求和。没有按绕数个数或分母个数重复计费。得到 (6)。$\square$

[§12.519　必要条件](3-12-moving-receivers-weight.md#main) · [§12.521　空间窗平均](3-12-moving-receivers-guard.md#main)
