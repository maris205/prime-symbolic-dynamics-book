# 第十二章 §12.371　支路交点上的共同振幅

<a id="main"></a>

## 一　两个整数条件只留下一个

在[完整展开](3-12-long-memory-rule.md#formula)中取一条支路。用短周期的空间指标 $j$，即物理空间频率为 $j/H$。把余弦按 $U$ 分成两侧，暂去掉 $1/2$。先以 (2) 的权重代替[实际列分类](3-12-mixed-network-schedule.md#table)，再对整数部分取期望，称为理想读数。宽度相位单独处理。

**引理 12.653（共同分布）。** 对 $0<j/H<1/2$，理想读数只可能出现在 $j=nC$，$1\le n\le D$。写
$$
 y=k/\kappa,\qquad \delta=ny,\qquad
 \omega=\varepsilon fy,\qquad
 w_k=2^r\kappa\sqrt{5ty/(4n)},\quad \varepsilon=\pm1.
\tag{1}
$$
全部支路统一在 $y=m/K$ 上读取，支路 $C$ 要求 $C\mid m$。地址有效时，含半格的理想读数是
$$
 \frac{(-1)^{n+1}}{P}\lambda_{C,n}
     B_n(\varepsilon y)\,\beta_F(\varepsilon y),\quad
 B_n(x)=\frac2L\sum_{v=0}^{L-1}e(xv/L)\cos(2\pi n v/L),
 \quad
 \beta_F(x)=\frac1F\sum_{j=0}^{F-1}e(jx).
\tag{2}
$$

**证明。** (2) 的空间计算来自[相位权重](3-12-mixed-network-schedule.md#table)中的余弦。空间常数不进入这一段，负频率的模代表在另一半周期。正频率 $nC$ 的半格恰被 $e(-j/(2H))$ 消去。代入 $A,\tau_n$ 得 (2) 的前两个因子和 $B_n$。

整数部分的均值为 $\beta_F(\varepsilon y)\beta_d(\varepsilon Ky)$。由 $y=kC/(Kd)$，后一个平均非零当且仅当 $d\mid kC$，亦即 $d\mid k$。于是 $m=kC/d$ 是 $C$ 的倍数。反之 $C\mid m$ 时取 $k=dm/C$，该平均为一。两种频率和地址由代入直接得到。$\square$

<a id="range"></a>

## 二　为什么要把相位类取得多一些

令 $h=\lfloor\log_2\kappa\rfloor$。两层覆盖的物理区间为 $[2^{r+h},2^{r+h+2})$，每个位置至多使用一层。由 (1)，一旦活跃就有
$$
 n/10< y <13n .
\tag{3}
$$
若 $|y-n|<1/16$，则 $1<\sqrt{5ty/(4n)}<2$，故每条命中的支路都恰有一层活跃。所有低空间理想项的 $k$ 及物理空间指标都在原截断内，因为各周期的对数仅为 $b$ 的固定次幂。

$B_n$ 的绝对值至多二且有统一 Lipschitz 界。对 $0\le m_0\le13D+1$ 的整数，因 $L=32D+1$，
$$
 B_n(\pm m_0)=\mathbf1_{m_0=n}.
$$
这会消去几何平均在其他整数附近的峰。这里的邻阶是 $y=n+s/K$，允许一切整数 $s$。若只取 $y=n(1+\ell/K)$，会漏掉 $n\nmid s$ 的波，也会改变除数条件。

[§12.370　日程](3-12-mixed-network-schedule.md#main) · [§12.372　完整谱余项](3-12-mixed-network-noise.md#main)
