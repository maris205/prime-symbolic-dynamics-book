# 第十二章 §12.487　目标和整数端一起增长，抵消能持续到哪一步

<a id="main"></a>

## 一　允许总质量趋于无穷

[第 12.479 节](3-12-growth-exponent-target.md#main)发现，若目标是一整块同相位的列，抵消越来越多的倍角至少需要越来越多的质量。现在给足这些质量。还允许目标随记录、位置和筛层一起变动。我们要比较两种读数。

- 在倍角射线上，只看 $(|\omega|,\delta)=(nf,n^2)$，其中 $n=1,2,\ldots$。
- 在完整计数中，每一个与中心相距极小的不同频率也要计入。仍先合并同频的复振幅，再取模方。

沿用[稀疏高度日程](3-12-integer-growth-grid.md#main)，$0<\alpha<1/3$。写 $V_*=\mathscr V_R/\sqrt R$，$b=\log_2 r$，$H_i=\log_2G_i$。以下量只由预定的筛孔决定，
$$
 \kappa=\sum_{i=b^{40}}^{b^{42}}\frac1{H_i}
       \sim\frac{2\log b}{b}\longrightarrow0 .
$$
整数端指 $a=f/q$ 为大于一的整数的列。假设[逐块原权重](3-12-sync-rule.md#model)一致有界。给定记录后各行使用同一个均匀角输入。保留原来的速度、端部与自伴接合。

**定理 12.765（共同演化的整数端）。** 目标层绕数 $f$ 的列所占比例在期望中有固定正下界。允许同层两个物理块分担目标，列相位可以不同。允许[所有整数商](3-12-integer-growth-grid.md#main)和[原有的三叉复制支路](3-12-integer-growth-legacy.md#main)。在预定高度窗上有以下结论。

1. 无须限制整数端的总列质量，仍有 $V_*\gg1$。若把[第二、第四角阶的整组中心读数](3-12-integer-growth-moving.md#main)同时压到趋零，邻近的非中心波已给出 $V_*\gg\kappa^{-2}$。
2. 对一整块相位共同变化的目标，若该层其余列都不用 $f$，仅把第三倍角 $(3f,9)$ 的均方根振幅压低固定比例，就在[该中心的邻频](3-12-integer-growth-cost.md#main)付出 $\gg\kappa^{-2}$。这里可取任意固定的小邻域。
3. 对这种共同相位目标，存在[逐组加入的整数端返回](3-12-integer-growth-packet.md#main)，令 $L=2^{1+\lfloor\log_2 b\rfloor}-1$。在共同地址上，扣除绕数一背景后实际读取的整数端总列质量为 $4L+o(1)$，前 $L$ 个倍角在正负两侧的合计加权残差小于 $b$ 的任意固定负幂。记整条倍角射线在去宽度展开中的贡献为 $\mathcal D$，则
$$
 \boxed{\displaystyle
 \mathcal D\sim\frac{C_c}{2L^2},\qquad
 V_*\asymp\kappa^{-2},\qquad
 C_c=\frac{\sqrt c}{2\pi^2}\int_1^2\sqrt t\,dt .}
\tag{1}
$$
第三项的构造只使用整数端和普通背景。[完整方差的首项](3-12-integer-growth-full.md#main)还可在指定的分组族内优化。

## 二　两种尺度都能达到

第一项由[角带覆盖](3-12-integer-growth-cover.md#main)和[空间模检验](3-12-integer-growth-moving.md#main)给出。第二项和第三项合起来说明，从第一阶起把前 $L\to\infty$ 个倍角的合计加权残差压到趋零时，第三倍角的邻频已给出完整方差的下界。取第三项的 $L\asymp b$ 时，这个下界可以同阶达到。与此同时，(1) 在倍角射线上达到了[正测度问题](3-12-growth-exponent-target.md#relax)的质量幂次。第三项确实产生跨层负相关，完整均方根却达到 $R^{1/4}$ 的约 $b/\log b$ 倍。

这里的下界没有借用未改动的绕数一背景。若引入任意新的非整数商并让它们进入所测频带，则要重新估计这些支路。[最后一节](3-12-integer-growth-limits.md#main)说明剩下的自由度。

[§12.486　出发点](3-12-growth-exponent-limits.md#next) · [§11.63　有限表](3-11-integer-growth.md#figure) · [§12.488　增长日程](3-12-integer-growth-grid.md#main) · [§12.497　完整代价](3-12-integer-growth-full.md#main)
