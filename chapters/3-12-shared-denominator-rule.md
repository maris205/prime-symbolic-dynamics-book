# 第十二章 §12.437　跨层复用同一分母的递归返回

<a id="main"></a>

## 一　怎样给孤立的空间模找伙伴

[上一组下界](3-12-recursive-lobes-trade.md#separate)用到了分母的唯一性。对绕数 $q=fC/G$，角阶 $k$ 和短表指标 $j$ 给出
$$
 y=|\omega|/f=kC/G,\qquad \delta=kj/G,\qquad \delta/y=j/C.
\tag{1}
$$
把新筛孔乘积 $P$ 加到周期里，保留 $C$，将绕数除以 $P$。新层的 $(Pk,j)$ 读到相同的两个频率。能否让它读到相反的振幅，且不把另一段波放大？

仍取 $0<\alpha<1/3$，[原权重按物理块平均有界](3-12-sync-rule.md#model)，记 $V_*=\mathscr V_R/\sqrt R$。沿[下节日程](3-12-shared-denominator-grid.md#main)定义 $S\to\infty$，取 $\theta=S^{-2}$，$X=\sqrt\theta/64$。每个接收分母都参加复制，整数端保留原表。令 $\mathcal B_X$ 为下列正角侧投影在[完整方差](3-12-long-memory-rule.md#formula)中的贡献，保留权重、余弦系数和高度积分。每个原接收端取
$$
 a=G/C,\qquad X\le k/a\le1.01X,\qquad X\le j/C\le1.01X .
\tag{2}
$$
在每个投影中先加上所有命中的层，再平方。这里包括[原来证明下界所用的全部矩形](3-12-recursive-lobes-lower.md#main)。$\mathcal P_1$ 仍指[第一阶整段](3-12-recursive-lobes-rule.md#main)。

**定理 12.716（局部抵消和完整方差）。** 存在 $L\to\infty$、$D=3^L$ 的等质量复制返回，保持单行均匀、可逆保面积、自伴接合及紧预解式。沿预定的稀疏高度窗，
$$
 \begin{gathered}
 \mathcal P_1=(151/140+o(1))S^{-2},\qquad
 \mathcal B_X\ll S\,10^{-2L}=o(1),\\
 \boxed{\displaystyle
 \frac{D^2}{\sqrt L}\,S\ll V_*\ll D^2S .}
 \end{gathered}
\tag{3}
$$
同一日程上不加复制时 $\mathcal B_X\asymp S$。此外，即使每个分母的每一份复制都能任意选择确定的空间平移和常角平移，仍有 $V_*\gg S$，常数与复制份数无关。

## 二　两个限制分别用到了什么

- [三叉递归](3-12-shared-denominator-recursion.md#main)让指定频段的振幅指数衰减。约三倍位置出现窄峰，给出 (3) 的下界。上、下界还差 $\sqrt L$。
- [双变量正核](3-12-shared-denominator-fejer.md#main)同时检验一批空间和角度斜率。它排除了本章这类整表平移复制的所有选择，包括不保持第一阶抵消的选择。
- 再允许逐列重排、替换相位并共享旧输入，[多尺度检验](3-12-shared-denominator-cost.md#main)给出新增活动列总量的必要下界。这个更宽的模型仍有开放区域。

[§12.436　整除条件](3-12-recursive-lobes-limits.md#next) · [§12.438　日程与列角](3-12-shared-denominator-grid.md#main) · [§11.59　图与复算](3-11-shared-denominator.md#figure)
