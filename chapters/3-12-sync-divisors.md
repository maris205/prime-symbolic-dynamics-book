# 第十二章 §12.327　每一列能给出多少负贡献

<a id="setup"></a>

## 一　拆开角阶中的共同因子

将[位置比](3-12-sync-test.md#setup)写成既约分数 $a=t_0/c_0$，再写
$$
 d=\gcd(t_0,M'),\qquad b=t_0/d,\qquad
 a=bd/c_0,\qquad (bd,c_0)=1 .
$$
因为 $M'$ 无平方因子，$d$ 是一组不同筛孔之积。由 $f/q'=t_0/c_0$ 有 $d\mid f$。由 (1) 的[两个整数条件](3-12-sync-test.md#setup)，
$$
 c_0\mid n,\qquad b\mid nJ .
\tag{1}
$$
确实 $(b,M'/d)=1$ 且 $(b,c_0)=1$。所以参与的列满足 $c_0<D,\ b\le DA$。固定 $J$ 时，可用的 $n$ 恰好是
$$
 l_J=\operatorname{lcm}(c_0,b/\gcd(b,J))
$$
的倍数。固定 $n$ 且 $c_0\mid n$ 时，可用的 $J$ 恰好是 $a_n=b/\gcd(b,n)$ 的倍数。[Lean 核验](../lean/SynchronousFocus.lean)以 $k=na$ 和目标整数 $n^2$ 计算同一个间距，直接从 $k\mid n^2JM'$ 出发。

<a id="main"></a>

## 二　不能让所有倍角都取负一

**引理 12.606（单列的负贡献上界）。** 令 $p_b=\min(1,D^2/b)$。剥去块内列权 $1/M'$ 后，一列对[检测量](3-12-sync-test.md#main)的贡献下界为 $-C p_b$，其中 $C$ 是绝对常数。还可把这一列乘以任何与 $n,J$ 无关的非负权，右端相应乘同一个权。

**证明。** 对 (2) 的[列相位](3-12-sync-test.md#setup)减去一条目标列的相位，写相位差为 $ny$。固定 $J,u$ 后，$y$ 不依赖 $n$。根单位平均给出
$$
 2\Re\sum_{\substack{1\le n<D\\l_J\mid n}}(1-n/D)e(ny)
 =\frac1{l_J}\sum_{i=0}^{l_J-1}\Phi_D(y+i/l_J)-1\ge-1 .
\tag{2}
$$
目标列权合计 $\mu\le1$。若没有任何 $n$ 命中，左端为零。按 $\lambda_J$ 平均，命中概率不超过
$$
 \min\left(1,\ C\sum_{1\le n<D}(a_n^{-1}+A^{-1})\right)
 \ll p_b ,
$$
其中 $a_n\ge b/D$，且有命中才需考虑 $b\le DA$。这就证明了断言。$\square$

<a id="cost"></a>

## 三　把候选列按层分组

若 $d=1$，则 $a=b/c_0$，$K/2<a<2K$。在同一块对所有绕数合并使用 (2)，只需取 $p_b$ 的最大值，因为列质量总和为一。可能的 $K$ 满足 $K>1/(2D)$，且 $p_b\le\min(1,2D^2/K)$。对二次幂 $K$ 求和，包含早层和同层其他列，负贡献合计至多 $O(\log(2D))$。目标块中绕数 $f$ 的列已经计入正和，应当剔除。

若 $d>1$，按 $g=\lfloor\log_2 d\rfloor$ 分组。固定 $g$ 时，
$$
 h\ge g-\log_2 D-1,\qquad
 p_b\le p_{g,h}:=\min(1,4D^2\,2^{g-h}),\qquad
 \sum_{h\ge g-\log_2D-1}p_{g,h}\ll\log(2D).
\tag{3}
$$
这里 $b\ge a/d>K/(4\cdot2^g)$。同理对 $0<\gamma\le1$，$\sum_h p_{g,h}^{\gamma}\ll_\gamma\log(2D)$。给定 $g,h$ 时，不管可选多少个素因子子集，所有对应的列质量合计仍不超过一。要同时处理增长的 $g$ 集合，还需使用原谱权重。

[§12.326　检测量](3-12-sync-test.md#main) · [§12.328　截住尖峰](3-12-sync-mask.md#main)
