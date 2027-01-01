# 第十二章 §12.324　固定目标层的多尺度同步聚焦

<a id="model"></a>

## 一　从一段高度回到同一个窗

[高度分布定理](3-12-critical-rule.md#main)对每个后层，合计它能抵消多少个早层的波。现在把求和方向倒过来。在给定的高度窗，先认准一个早层，再问所有后层同时来抵消它，能否让完整均方根降到四次根以下。

沿用[增长记忆模型](3-12-long-memory-rule.md#model)和[原权重条件](3-12-critical-rule.md#model)。记 $N=\sqrt R,\ z=\log_2 N,\ c=\nu/2$，组数层 $r$ 有 $X=2^r$ 个地址及一或两个物理块。$M_r$ 为最近 $L_r$ 个素数的积，$L_r\to\infty,\ L_r\log(2r)=o(\sqrt r)$。给定预留记录，列角为 $q_s U+\phi_s(u,V)$，另按原规则处理端部。允许各块共享记录，绕数是逐列的任意正整数，位置光滑条件不变。假设
$$
 B_*=\sup_B\sum_{k\ge1} k^{-3/2}
 \int_1^2\sum_{1\le j\le M_r/2}
 (j/M_r)^{-3/2}\mathbb E|D_{B,k,j}(u)|^2\,du<\infty .
\tag{1}
$$
这是先在每个物理块内计算、再取上确界的条件。后文另讨论[按角阶区间跨层求和](3-12-sync-energy.md#main)以及[整窗全部角阶的总量](3-12-sync-total.md#main)。全程保留[单行均匀、可逆保面积返回](3-12-wind-return.md#map)与[自伴接合、紧预解式](3-12-merge-return.md#operator)。

<a id="main"></a>

## 二　可以排除多长记忆的稀疏例外

**定理 12.603（固定高度窗的下界）。** 设 $0<\alpha<1/2$，满足 (1)。若 $L_r=O((\log r)^2)$，则对每个充分大的实数 $R$，
$$
 \boxed{\displaystyle V_*(z)=\frac{\mathscr V_R}{\sqrt R}\gg1,\qquad
 \|Y(\nu Rt)-\mathcal M(\nu Rt)\|_2\gg R^{1/4}.}
\tag{2}
$$
范数含 $1\le t\le2$ 和所有模型平均。允许记忆上界前有任意固定常数，允许绕数商无界。特别地，$L_r=2+\lfloor\log_2 r\rfloor$ 的日程不能沿任何稀疏高度子列突破四次根。

更精细的量只数能和目标绕数共同出现的素因子。设 $\omega$ 计不同素因子，令 $I(z)$ 为以下整数的最大值，空集取零。层号满足 $|r-z|,|m-z|\le z^{0.51},\ m>r$，$q$ 遍历层 $r$ 各块中出现的绕数，对记录取本质上确界。所取整数为
$$
 \min\left\{\omega(\gcd(q,M_m)),\
       \left\lfloor\frac{2(m-r)}{\log_2 z}\right\rfloor\right\}.
\tag{3}
$$
对每个固定 $0<\theta\le19/40$，每个充分大且 $I(z)\le z^\theta$ 的窗均满足
$$
 \boxed{\displaystyle
 V_*(z)\gg\frac1{1+I(z)/(\log z)^2},\qquad
 \frac{\|Y-\mathcal M\|_2}{R^{1/4}}
 \gg\frac1{\sqrt{1+I(z)/(\log z)^2}} .}
\tag{4}
$$
这里 $\log$ 不带下标时为自然对数。$I(z)\le\max_{|m-z|\le z^{0.51}} L_m$，故 (4) 包含 (2)。若绕数的素因子只来自已经进入的筛孔，(2) 还可推广至[三次对数记忆](3-12-sync-limits.md#past)。

<a id="guide"></a>

## 三　为何改看整数空间频率

第一角阶的空间均值可能为零。但若许多低角阶的空间均值都很小，角度表在圆上就得分布得很散，这会违反[相位分箱的跨尺度估计](3-12-critical-scale.md#main)。因此同时检测一组角阶 $n$。在角频率 $nf$ 上，取合成频率 $n^2J$，使各阶读到同一目标位置。后层角阶 $k$ 必须同时满足
$$
 k j'=n^2J M_m,\qquad kq'=nf .
$$
同一列在各倍角上产生的是同一个相位的整数倍。先用正核限制它能给出的负贡献，再用一整段 $J$ 检测这种负贡献能否重复。[逐窗证明](3-12-sync-floor.md#main)用的是完整谱中一组投影的下界，不要求其他频带彼此独立。

[§12.323　短区间](3-12-critical-limit.md#main) · [§12.325　低阶矩](3-12-sync-moment.md#main) · [§11.51　有限核验](3-11-sync-focus.md#figure) · [§12.338　整窗总量](3-12-sync-total.md#main)
