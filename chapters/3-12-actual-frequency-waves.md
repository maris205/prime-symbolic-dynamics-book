# 第十二章 §12.405　把整段邻波接到整数端

<a id="main"></a>

## 一　两张表在同一高度读到同一个函数值

在[上一节的表](3-12-actual-frequency-table.md#main)中，先以概率代替实际列分类，再平均整数平移。沿用[去宽度的频率展开](3-12-long-memory-rule.md#formula)，空间指标记为 $j$，每个角阶的正负侧用 $\varepsilon=\pm1$ 表示。先不乘余弦因子 $1/2$。

**引理 12.686（理想读数的全段对消）。** 两端在 $0<j/G<1/2$ 内，非零的理想读数只可能出现在 $j=B$。大分母端的角阶 $k$ 和整数端的角阶 $k'=Ck$ 同时产生
$$
 y=k/a=k'/G,\qquad
 (\delta,\omega)=(y,\varepsilon fy),\qquad
 v=\sqrt{5ty/4}.
$$
将一对相邻物理块合计，两个读数依次为
$$
 \boxed{\displaystyle
 D_h^\varepsilon(y,t)=
   \frac{e(\varepsilon y g(v))-1}{4\sqrt a},
 \qquad -D_h^\varepsilon(y,t).}
\tag{1}
$$
整数端的其他角阶在这一段的理想读数为零。对每个 $h$，两端在整个低空间频段的理想和恒为零。

**证明。** (1) 中的差来自[两类概率](3-12-actual-frequency-table.md#main)中相反的空间余弦。空间常数不在该频段内，负空间指数的模代表大于 $G/2$。正空间指数的半格恰与完整展开中的半格相位抵消。于是 $j=B$ 时剩下
$$
 \sigma A\beta_k\big(e(\varepsilon k g(v)/\kappa)-1\big)/4 .
$$
整数端的 $\beta_{k'}$ 在 $C\mid k'$ 时为一，其余为零。空间指标与角阶给出 $\delta=kB/G$ 和 $\omega=\varepsilon k f/\kappa$。驻相地址为 $2^r\kappa\sqrt{5ty/4}$，故两端在各自位置取到同一个 $v$。

令 $l=\lfloor\log_2\kappa\rfloor$。两块的地址合并后覆盖 $2^r[2^l,2^{l+2})$，除以 $2^r\kappa$ 后包含 $[1,2)$，且每个有效位置只读一次。超出共同部分时 $g=0$。这解释了为何在 (2) 的[相位](3-12-actual-frequency-table.md#main)中保留光滑的位置依赖。非零项满足 $2/5<y<16/5$，所有相应的角阶和空间指标都在截断内，因为 $\log G=O(b^6)$。$\square$

<a id="real"></a>

## 二　这些确实是实际出现的频率

对第一阶取 $|y-1|<\rho\le1/64$。无论 $1\le t\le2$，此时 $1.09<v<1.61$，故 $g(v)=1/2$。整数端在 $k'=Ck$ 处逐列消去整数平移，无需再对 $V$ 取期望。两端的[前缀舍入](3-12-offcenter-table.md#main)误差由分部求和分别为 $O(C/G)=O(1/a)$ 和 $O(1/G)$。而 (1) 的模一致为 $\asymp1/\sqrt a$。因此两端在每个这样的频率上确有非零读数，实际相加后误差至多 $O(1/a)$。

不同 $h$ 的大分母端在 $0<y<16/5$ 内没有共同波。因为若 $kC_h/G_h=k'C_l/G_l$，则 $C_h\mid k'$，而 $k'\ll2^H<C_h$。该论证同样适用于固定 $D$ 的全部检测段。每个大分母端通过相同 $h$ 的整数端连到中心分量，整数端的允许网格含 $y=1$。网格允许中心不保证实际中心读数大。

[§12.404　相位表](3-12-actual-frequency-table.md#main) · [§12.406　完整谱](3-12-actual-frequency-total.md#main)
