# 第十二章 §12.414　许多绕数共用一个筛孔前缀

<a id="main"></a>

## 一　嵌套的短周期

取 $r=4^\ell,\ b=\log_2 r,\ R=5\cdot4^r/(4c)$。预先给所有充分大的 $r$ 指定以下规则，其余位置保持绕数一和相位零。记
$$
 \begin{gathered}
 I=b^{40},\quad J=b^{42},\quad N=J-I+1,\quad
 T=\sum_{i=I}^J 1/i,\quad \xi=T/b,\\
 G_i=\prod_{v=1}^i p_{r-v+1},\quad f=2^r G_J,\qquad
 L_s=\min\{s,\lceil64(\log_2(2s))^{45}\rceil\}.
 \end{gathered}
\tag{1}
$$
$L_s$ 是层 $s$ 的记忆长度。目标层一块整块用绕数 $f$、相位零。第 $i$ 组使用模 $G_i$ 的列，$H_i=\log_2G_i\sim ib$，$H_{i+1}-H_i\sim b$，均匀于上述指标。这里只用素数定理的 $p_n\sim n\log n$。相邻短周期共用旧周期的所有筛孔。

令 $g_i=\lfloor H_i\rfloor$。整数端占用层距 $g_i,g_i+1$ 各一块。另从
$$
 \lfloor3H_i/4\rfloor\le h\le
 \lfloor3H_i/4\rfloor+\lfloor b/3\rfloor
$$
中从左到右选 $J_0=\lfloor b/10\rfloor$ 个不交的相邻层对 $(h,h+1)$，跳过接触任一整数端的层对。不同组的候选区间彼此分离，每个区间只须避开至多一个整数端的两层，故能取足。

<a id="grid"></a>

## 二　把大分母端铺到许多层距

对每个选定的 $h$ 取 $B=b^3$ 个不同素数
$$
 \frac35G_i2^{-h}<C<\frac9{10}G_i2^{-h}.
\tag{2}
$$
全组的集合记为 $\mathcal C_i$，$L=BJ_0$。不同组也避开已经用过的素数。区间内由素数定理可选的数目超过 $b$ 的任何固定幂。它们都大于 $p_r$。这些素数由我们选作绕数比分母，物理筛孔仍是 (1) 中的素数。

| 端点 | 绕数 $q$ | $\kappa=f/q$ | 层距 | 短周期 |
|---|---|---|---|---|
| 每组唯一的整数端 | $f/G_i$ | $G_i$ | $g_i,g_i+1$ | $G_i$ |
| 大分母端 $C$ | $f C/G_i$ | $a_C=G_i/C$ | $h,h+1$ | $G_i$ |

同一 $h$ 的 $B$ 个大分母端共用两块，在每块内分列。每端的首层距都是 $\lfloor\log_2\kappa\rfloor$。最大层距 $O(b^{43})$ 加 $J+2$ 小于所用各层的记忆长度，故每一短周期整除相应的物理周期。$L_s\log(2s)=o(\sqrt s)$，其他目标组距本层 $\gg r$，在截断外。

**引理 12.694（两组层距的不同规模）。** 对每组记 $C_*=\max\mathcal C_i$，则一致有
$$
 C=G_i^{1/4+o(1)},\quad C_*^2=o(G_i),\quad
 \eta_{\rm int}=\sum_i(1/g_i+1/(g_i+1))\sim2\xi,\quad
 \eta_{\rm large}\asymp T .
\tag{3}
$$
$\eta_{\rm large}$ 同样对物理块求和。前三式由 (1)、(2) 直接得到。后一式因为每组约有 $b/5$ 个块，每块层距 $\asymp ib$。所以即使每块只计一次，全部层距的倒数和也发散。只看整数端时它却趋零。$\square$

[§12.413　结论](3-12-difference-network-rule.md#main) · [§12.415　整数关系](3-12-difference-network-relation.md#main)
