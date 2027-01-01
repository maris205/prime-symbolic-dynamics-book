# 第十二章 §12.339　邻近角阶怎样才能跨层相遇

<a id="setup"></a>

## 一　离开中心一步，分母就变了

[反相表的邻近能量](3-12-sync-construction.md#leak)在同频合并前计算。要知道它能否被其他层接走，需同时追踪合成频率、公共角度 $U$ 的 Fourier 频率和物理地址。只要前两个频率有一个不同，就不能在[完整方差公式](3-12-long-memory-rule.md#formula)中直接相消。

设短周期 $K>1$ 整除所在块的周期，也整除目标绕数 $f$。这一组活动列的绕数为 $f/K$，读取空间频率 $1/K$。令 $k=K+\ell>0$。对 $\varepsilon=\pm1$，所考察的两种频率和地址为
$$
 \delta=\frac{k}{K},\qquad
 \xi=\varepsilon\frac{kf}{K},\qquad
 w_k=kN\sqrt{ct/\delta}.
\tag{1}
$$
在中心 $\ell=0$，有 $\delta=1$。若 $\gcd(\ell,K)=1$，则 $\delta$ 的最简分母恰为 $K$。在[整窗同步构造](3-12-sync-construction.md#schedule)中，$K$ 的最小素因子远大于 $H_r^2$，故这一步对整段 $1\le\ell\le c_2 H_r^2$ 同时成立。

<a id="main"></a>

## 二　一个绕数能匹配哪些角阶

**引理 12.620（邻阶的精确匹配条件）。** 设 $\gcd(\ell,K)=1$。对周期 $M'$、绕数 $q'$ 的候选列，写既约比
$$
 \frac{f}{Kq'}=\frac db,\qquad d,b\ge1,\quad \gcd(d,b)=1.
$$
存在正整数角阶 $k'$ 和空间指标 $j'$ 使该列能以同一对频率 $(\delta,\xi)$ 参与求和，当且仅当
$$
 \boxed{\displaystyle Kd\mid M',\qquad b\mid K+\ell .}
\tag{2}
$$
这里暂不检验位置、截断和振幅。整数解唯一，且
$$
 k'=\frac{kd}{b},\qquad j'=\frac{bM'}{Kd},\qquad
 w_{k'}=\frac db\,w_k .
\tag{3}
$$

**证明。** 绕数和角阶均为正，故余弦展开要选相同的符号 $\varepsilon$。同频要求
$$
 k'q'=\frac{kf}{K},\qquad \frac{k'j'}{M'}=\frac{k}{K}.
$$
先后解出 (3) 的前两式。第一式为整数要求 $b\mid k$。又因 $\gcd(k,K)=1$，此时 $\gcd(b,Kd)=1$，故第二式为整数要求 $Kd\mid M'$。反向代入即验证两频率相同。地址比由固定 $\delta$ 下 $w_k$ 与 $k$ 成正比得到。$\square$

给定 $t$，还需 $2^{m'}\le(d/b)w_k<2^{m'+1}$，其中 $m'$ 是候选层号。实际项须在[截断范围](3-12-long-memory-rule.md#formula)内。即使这些条件全部满足，也要按相位表计算系数，才能判断有无抵消。

<a id="spacing"></a>

## 三　分母决定命中间距

同一接收绕数 $q'$ 若能接走两个偏移 $\ell_1,\ell_2$，则 $b\mid\ell_1-\ell_2$。故在连续 $W$ 个与 $K$ 互素的偏移中，至多命中 $1+\lfloor(W-1)/b\rfloor$ 个。若要求同时命中相邻两阶，则必有 $b=1$。这时 $Kd\mid M'$ 使中心 $\ell=0$ 也满足两条同频方程，中心是否实际参与还要检查它自己的地址。

若接收层严格靠后，则 $d>b$。由于 $M'$ 无平方因子，$d$ 只能取自 $M'/K$ 中与 $K$ 不同的筛孔。特别是 $M'=K$ 时，任何严格后层都不能用这张周期表接收上述邻阶。中心波由于分母已约掉，不能套用这一结论。

[§12.338　整窗能量](3-12-sync-total.md#main) · [§12.340　合并后的邻阶下界](3-12-relay-original.md#main)
