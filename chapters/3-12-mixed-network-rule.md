# 第十二章 §12.367　整倍数与非整倍数共同生成频率网络

<a id="setup"></a>

## 一　先定哪些波要相遇

[原来的增补问题](3-12-offcenter-rule.md#lower)先固定整条链，再用其他列接走末波。现在一开始就让各支路共用一个短周期 $K$ 和同一个相位分布的整数部分。给每个分母 $C$ 安排一条支路。对第 $n$ 个谐波，中心分子为 $nK$，相邻的分子记为 $m=nK+s$。支路 $C$ 只读 $C\mid m$ 的波。合并振幅正比于
$$
 g_n(m)=\sum_{\substack{C\le D\\ C\mid m}}\lambda_{C,n}.
\tag{1}
$$
$C=1$ 给出整倍数，其余是非整倍数。$K$ 与所有 $C\le D$ 互素。因此只要 $g_n(n)=1$，就保留整个网络应当提供的中心振幅。$n>1$ 时，中心也允许多条支路合做。不同谐波共用同一张物理相位表。

沿用[增长记忆与完整方差](3-12-long-memory-rule.md#formula)，$0<\alpha<1/3$，$c=\nu/2$，$r=4^j$，$b=\log_2 r$，$R=5\cdot4^r/(4c)$，$V_*=\mathscr V_R/\sqrt R$。取整数 $6\le D\le b$，$D\to\infty$。设
$$
 P=b^{14},\quad b^{-24}\le w\le
 \frac{1}{P D^7 b^2(\log b)^4},\quad
 X_0=\frac1{Pw},\quad
 C_c=\frac{\sqrt c}{2\pi^2}\int_1^2\sqrt t\,dt .
\tag{2}
$$
$P$ 是基点数，每个基点下的支路共用一个基础周期，$w$ 控制整数相位分布的宽度。$X_0$ 是全体网络的能量尺度。

<a id="main"></a>

## 二　完整方差的主项

**定理 12.648（混合网络的完整谱）。** 任取实权重 $|\lambda_{C,n}|\le D$，$g_n(n)=1$，$1\le C,n\le D$。存在一套预定的[返回规则](3-12-mixed-network-schedule.md#main)，保持逐块原权重有界、单行角度均匀、保面积双射和自伴接合。沿上述高度窗，一致有
$$
 \boxed{\displaystyle
 V_*=C_c X_0\sum_{n=1}^D\frac{Q_n}{n^3}
       +o(X_0/\log D),\qquad
 Q_n=\sum_{C,E\le D}\frac{\lambda_{C,n}\lambda_{E,n}}{[C,E]}.}
\tag{3}
$$
$[C,E]$ 表示最小公倍数。公式包括全部空间频率、两侧角频率和未指定的高阶尾。相位表使用原有面积坐标 $V$ 的不同二进位，逐块预算及方差均按模型定义取平均。

**定理 12.649（共同分布下的最优增益）。** 在上述权重族中，记最优方案为 $\mathrm{mix}$，只让 $\lambda_{1,n}=1$、其余系数为零的方案为 $\mathrm{one}$。则
$$
 V_*^{\rm mix}\sim C_c X_0\frac{\zeta(4)}{\log D},\qquad
 V_*^{\rm one}\sim C_c X_0\zeta(3),\qquad
 \frac{V_*^{\rm mix}}{V_*^{\rm one}}
 \sim\frac{\zeta(4)}{\zeta(3)\log D}.
\tag{4}
$$
这里 $\zeta(s)=\sum_{n\ge1}n^{-s}$ 只用到绝对收敛的正项级数。最优指主项最小，且误差对所有这些表一致。

<a id="scope"></a>

## 三　相对收益与绝对下界

式 (4) 给出趋零的相对方差比。两套返回的绝对归一化方差仍然都趋于无穷。取 $D=b,w=b^{-24}$ 时，最优方差量级为 $b^{10}/\log b$。令 $D=\lfloor\log b\rfloor$ 并取 (2) 的最大宽度，则降至 $b^2(\log b)^{11}/\log\log b$ 量级。这两套日程重新生成了所有源，不能套用固定旧链的结论。

[§12.368　权重](3-12-mixed-network-weights.md#main) · [§12.374　完整求和](3-12-mixed-network-total.md#main) · [§12.382　结论](3-12-mixed-network-limits.md#main) · [§11.54　复算](3-11-mixed-network.md#run)
