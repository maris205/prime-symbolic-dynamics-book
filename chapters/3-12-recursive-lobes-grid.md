# 第十二章 §12.425　从一个整数端向多层分配旁瓣

<a id="main"></a>

## 一　共享筛孔与层距

保留[旧日程](3-12-difference-network-schedule.md#main)的目标、记忆与嵌套短周期，替换后层的绕数和相位表。具体取
$$
 \begin{gathered}
 r=4^\ell,\quad b=\log_2 r,\quad R=5\cdot4^r/(4c),
 \quad I=b^{40},\quad J=b^{42},\\
 G_i=\prod_{v=1}^i p_{r-v+1},\quad H_i=\log_2G_i,\quad
 f=2^rG_J,\qquad I\le i\le J,\\
 L_n=\min(n,\lceil64(\log_2(2n))^{45}\rceil).
 \end{gathered}
\tag{1}
$$
目标层指定的一块整块用绕数 $f$、相位零。令 $h_i=\lfloor H_i\rfloor$，$\mathcal G$ 为 $[b/4,b/2]$ 中的偶数。整数端使用层距 $h_i,h_i+1$，在同一对物理块内为所有 $g\in\mathcal G$ 分列。每个 $(i,g)$ 的接收端使用层距 $h=h_i-g,h+1$。每层选一块，各端两块的列分类相同。因为 $H_{i+1}-H_i\sim b$，各层对不相交。每块都可把模 $G_i$ 的短表重复到物理周期。所有其他列仍用绕数一、相位零。

对每个 $(i,g)$ 选 $s=\lceil48\log b\rceil$ 对素数 $C_l^+,C_l^-$，$1\le l\le s$，全体 $(i,g,l,\pm)$ 间互异，均取自
$$
 (3G_i2^{-h}/5,\;9G_i2^{-h}/10).
\tag{2}
$$
每个区间的素数由素数定理知多于 $b$ 的任何固定次幂。它们小于全部前缀筛孔，故与 $G_J$ 互素。这里的素数只决定绕数比。写 $G=G_i$，每端用
$$
 q=f C/G,\qquad a=f/q=G/C.
$$
整数端取 $C=1$，接收端取 (2) 中对应的 $C$。两块首层距恰为 $\lfloor\log_2a\rfloor$。一条波在两块的地址中至多读取一次。

<a id="sizes"></a>

## 二　振幅按层距分配

**引理 12.704（尺度）。** 对一组 $(i,g)$ 定义
$$
 S=\sum_{i,g}H_i^{-1},\qquad A_i=\frac1{S H_i},\qquad
 m_i=\lfloor\theta/A_i\rfloor,\qquad P=\prod_{l=1}^s C_l^+C_l^- .
\tag{3}
$$
则 $S\sim(\log b)/4$，$\sum_{i,g}A_i=1$，$\sum_{i,g}A_i^2 m_i=\theta+o(\theta)$。一致有
$$
 m_i\to\infty,\quad m_i\le b^{45},\quad
 \log P\asymp b\log b,\quad (m_i+s)P=G_i^{o(1)} .
$$

**证明。** $H_i\sim ib$，$|\mathcal G|\sim b/8$，$\sum_{i=I}^J1/i\sim2\log b$。取整损失至多 $\sum A_i^2\le\max A_i=o(S^{-2})$。其余由 $C_l^\pm\asymp2^g$ 及 $H_i\gg b^{41}$ 直接得到。$\square$

以下省略组指标，写 $A=A_i,m=m_i$。所有参数都在安排返回时指定，不根据运行时测得的高度或谱值选取。

[§12.424　结论](3-12-recursive-lobes-rule.md#main) · [§12.426　递归恒等式](3-12-recursive-lobes-product.md#main)
