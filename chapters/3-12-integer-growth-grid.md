# 第十二章 §12.488　多少种整数商能在同一位置出现

<a id="main"></a>

## 一　日程和检验窗

使用[增长记忆](3-12-long-memory-rule.md#model)和[原前缀](3-12-recursive-lobes-grid.md#main)。写
$$
 \begin{gathered}
 r=4^\ell,\quad b=\log_2 r,\quad R=5\cdot4^r/(4c),\qquad
 I=b^{40},\quad J=b^{42},\\
 G_i=\prod_{h=1}^i p_{r-h+1},\quad H_i=\log_2G_i,\quad
 K=G_J,\quad f=2^r K,\\
 M_m=\prod_{h=1}^{L_m}p_{m-h+1},\qquad
 L_m=\min(m,\lceil64(\log_2(2m))^{45}\rceil).
 \end{gathered}
\tag{1}
$$
$p_h$ 是第 $h$ 个素数。每层 $m$ 有一或两个物理块。在本窗的[层截断](3-12-long-memory-rule.md#formula)中，每列可取任意 $q\mid f$，包括 $q=1$。允许另外保留[指定的非整数商支路](3-12-integer-growth-legacy.md#main)。更一般地，只需其他支路在以下检验投影中的合计谱范数为 $O(b^{-\infty})$，即小于 $b$ 的任意固定负幂。相邻预定窗使用的层截断互不相交。绕数可依赖预留记录，先固定记录，不能随当前的均匀角 $U$ 或位置改变。

取正角侧，写 $y=\omega/f,\ z=\delta/y$。以 $w$ 代替高度变量 $t$，
$$
 w=\sqrt{\frac{5ty}{4z}},\qquad
 t=\frac{4zw^2}{5y}.
\tag{2}
$$
在整数端 $a=f/q$，角阶、空间指标和地址唯一为
$$
 k'=ay,\qquad j'=zM_m/a,\qquad w_{k'}=2^r a w .
\tag{3}
$$
同一 $w$ 下，各波在该端都读相同位置 $u=2^{r-m}aw\in[1,2)$。目标端 $a=1$ 读 $m=r$，以下记 $M=M_r$。检验的空间坐标一律取 $z=j/M$，$j$ 为正奇数。相应各窗都使 $1<w<2$、$1\le t\le2$，$y,z$ 在固定正紧区间内。

## 二　先用空间指标排除偶商

**引理 12.766（同层合计）。** 凡进入上述检验窗的非目标整数端，必有 $a\mid K$。按 $a$ 所含素因子个数 $i$ 分类，每类的全部整数商在所测位置合计只读取 $O(1)$ 个物理块。若以每个候选物理块为单位，每块计一次 $1/\log a$，总和
$$
 \ll \sum_{i=1}^J\frac1{ib}\ll\kappa .
\tag{4}
$$

**证明。** 截断层的物理周期全部为奇数。由 $aM j'=j M_m$，奇数 $j$ 强迫 $a$ 为奇数。故 $a\mid K$。绕数一也已排除。奇数商的地址只需向后走 $O(b^{43})$ 层，相关物理周期均包含 $G_J$。

按[短区间素数界](3-12-actual-frequency-plan.md#primes)，最近 $J$ 个筛孔相对于 $p_r$ 的最大偏差为 $O(Jp_r^{-0.475})$。这里使用 Baker–Harman–Pintz 的无条件结果，可参看 [Alweiss 与 Luo 的引言](https://arxiv.org/pdf/1707.05437#page=2)。逐个取前一素数即可，因 $J$ 只是 $b$ 的固定次幂。因此对任意 $i$ 元子积，一致有
$$
 \log_2a=i\log_2 p_r+O(J^2 p_r^{-0.475})=i\log_2p_r+o(1).
$$
由 (3)，$m-r=\lfloor\log_2 a+\log_2 w\rfloor$，所以只占有界多个层。又 $\log_2p_r\sim b$，$H_i\sim ib$，故 $\kappa\sim 2\log b/b$，(4) 随之成立。$\square$

同一物理块可以有很多不同绕数。[使用原权重时](3-12-integer-growth-cover.md#main)，要先对位置积分并把这些绕数的预算合起来。若对每个子积各给一份预算，(4) 就没有作用。

[§12.487　主结论](3-12-integer-growth-rule.md#main) · [§12.489　共同频率网格](3-12-integer-growth-lift.md#main)
