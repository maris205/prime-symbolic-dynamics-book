# 第十二章 §12.506　两条邻带怎样分配精度

<a id="main"></a>

## 一　同一份代价由两阶共用

取 $\Theta_h=\sum_\lambda A_\lambda\theta_{\lambda,h}$，$\Theta_{\min}=\min(\Theta_1,\Theta_3)$。分数模的代价由[第 12.505 节](3-12-joint-modes-fraction.md#main)中的 $B$ 控制。

**推论 12.786（两阶共同的精度限制）。** 允许每组分别选取两个包络次数。在四类联合返回中有
$$
 B\ge\Theta_{\min}^{-1/2},\qquad
 \mathcal F^2\min(\mathcal P_1,27\mathcal P_3)\gg1 .
\tag{1}
$$
对于指定的 $\Theta_1,\Theta_3$，第一式能取到等号，第二式能达到常数量级。

**证明。** 对每个 $h$，$\theta_{\lambda,-}\le\theta_{\lambda,h}$。用 $\sum A_\lambda=1$ 及 $x^{-1/2}$ 的凸性得
$$
 B\ge\sum_\lambda A_\lambda\theta_{\lambda,h}^{-1/2}\ge\Theta_h^{-1/2}.
$$
用[邻带公式](3-12-joint-modes-bands.md#main)与[分数模上下界](3-12-joint-modes-fraction.md#main)即得结论。所有组都取 $\theta_{\lambda,h}=\Theta_h$ 时第一式为等号。这也完成[定理 12.779](3-12-joint-modes-rule.md#main)。$\square$

| 第一阶参数 | 第三阶参数 | $\mathcal P_1/C_c$ 的主项 | $27\mathcal P_3/C_c$ 的主项 | $\mathcal F$ 量级 |
|---|---|---|---|---|
| $1$ | $1$ | $151/140$ | $151/140$ | $1$ |
| $S^{-1}$ | $S^{-1}$ | $151/(140S)$ | $151/(140S)$ | $\sqrt S$ |
| $1$ | $S^{-2}$ | $151/140$ | $151/(140S^2)$ | $S$ |
| $S^{-2}$ | $S^{-2}$ | $151/(140S^2)$ | $151/(140S^2)$ | $S$ |

第三行到第四行，第一阶可以一起提高精度而不增加代价的阶数。这里没有比较两行分数模能量的首项常数。

## 二　与原整数端下界的关系

在[冻结的上次整数表](3-12-joint-modes-fixed.md#main)上，第三阶的偏移逐个占满一段连续整数，任一足够大的接收素数在每个前缀上最多截到一个。新整数表的旁瓣由 $3d_l$ 和 $3P$ 生成，满足接收素数的整除条件，最后只剩 $3P$ 的倍数。它改变了原来要补偿的波，也改变了接收端能接走的波。

当两条邻带都要趋零，(1) 强迫分数空间模代价发散。但是将精度固定为任意给定的正常数，就有一致有界的分数模代价。这里的常数可以依赖精度。若只允许在同一块中重新关联细类，[后面的提前观测](3-12-joint-modes-guard.md#main)仍可检验完整方差。

[§12.502　同一张表](3-12-joint-modes-table.md#main) · [§12.507　全部倍角邻带](3-12-joint-modes-ladder.md#main)
