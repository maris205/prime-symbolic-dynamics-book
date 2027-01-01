# 第十二章 §12.373　哪些峰在同频合并后保留下来

<a id="main"></a>

## 一　不同基点的分母与中心的精确对消

取 $S=b^{60}$。对每个基点 $K=K_i$ 和 $1\le n\le D$，保留
$$
 y=n+s/K,\qquad 0<|s|\le S .
$$
**引理 12.655（主峰分离）。** 在[理想读数](3-12-mixed-network-envelope.md#main)中，这些频率的合并振幅去掉余弦因子 $1/2$ 后为
$$
 \frac{(-1)^{n+1}}{P}\, B_n(\varepsilon y)\beta_F(\varepsilon y)
       g_n(nK+s).
\tag{1}
$$
中心 $y=n$、$n\le D$ 的理想振幅含目标块后恰为零。其余理想项合计的谱范数为 $O(1)$。

**证明。** 由 (1) 的[双频坐标](3-12-mixed-network-envelope.md#main)，$(\delta,\omega)$ 先确定 $n=f\delta/|\omega|$，再确定 $y$。最小筛孔远大于 $S$，所以 $s\ne0$ 时最简分母为 $K$。较早基点不可能命中。较晚基点的 $F$ 是当前 $K$ 的倍数，故 $\beta_F(y)=0$。目标块只读整数 $y$。在本基点，$|s|/K<1/16$，所有 $C\mid nK+s$ 的支路都恰有一层读取。相加得到 (1)。

若 $s=0$，每个基点的 $g_n(nK)=g_n(n)=1$，且 $B_n(\pm n)=1$。$P$ 个基点相加得 $(-1)^{n+1}$。目标块在该投影上角阶为 $n$、空间频率为 $n$，地址因子 $\sqrt{5t/4}\in(1,2)$，半格读数为 $(-1)^n$。两者对消。目标块的其他项只取正整数空间频率和正整数角阶，其总能量 $O(1)$。

<a id="tail"></a>

## 二　其余峰与全部旁瓣

对固定基点和 $n$，将活跃的 $y$ 按最近整数 $j$ 分组，写 $y=j+s/K$，$|s|\le K/2$。由[地址范围](3-12-mixed-network-envelope.md#range)，$0\le j\le13D+1$，且 $(ny)^{-3/2}\ll n^{-3}$。记 $U_i=K/F\sim1/w$。几何和给出
$$
 |\beta_F(y)|\ll\min(1,U_i/|s|)\quad(s\ne0).
$$
当 $j\ne n$ 时，$|B_n(\varepsilon y)|\ll |s|/K$，故一个整数附近的乘积平方和至多为 $O(U_i^2/K)$，包括 $s=0$ 的严格零点。当 $j=n$ 时，剩下 $|s|>S$ 的平方和至多为 $O(U_i^2/S)$。

即使各支路活跃区间不同，任一 $y$ 上的权重绝对值之和仍至多 $D^2$。一个基点的这些余项范数平方至多
$$
 \ll \frac{D^4}{P^2}U_i^2\left(\frac D K+\frac1S\right).
$$
跨基点用三角不等式，即便平方后损失 $P^2$ 倍的单基点上界，仍有 $D^4 w^{-2}/S\le b^{-8}$。这就证明余项断言。$\square$

[§12.372　随机余项](3-12-mixed-network-noise.md#random) · [§12.374　整段求和](3-12-mixed-network-total.md#main)
