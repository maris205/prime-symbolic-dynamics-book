# 第十二章 §12.351　任意接力下的逐窗定量界

<a id="main"></a>

## 一　允许所有后层参与

**定理 12.633（邻阶检测的下界）。** 沿用[定理 12.623](3-12-relay-rule.md#general)的假设和记号 $\Lambda=\max_{|m-z|\le z^{0.51}}L_m$。对所有充分大的实数高度窗，
$$
 \boxed{\displaystyle
 V_*(z)\gg\exp(-C\sqrt{\log(2+\Lambda)}),\qquad
 \|Y-\mathcal M\|_2\gg R^{1/4}\exp(-C'\sqrt{\log(2+\Lambda)}) .}
\tag{1}
$$
在这一估计中无需限制共同素因子数、绕数约分后的分母或整窗能量。

**证明。** 取 $0<\alpha<1/3$，其余情形已有[宽度下界](3-12-sync-rule.md#guide)。$\Lambda\le(\log z)^2$ 的窗由[定理 12.603](3-12-sync-rule.md#main)已有常数下界。以下 $\Lambda>(\log z)^2$。令
$$
 B=\log(2+\Lambda),\quad L=C_2 B^2,\qquad
 D=2^{\lceil C_3\sqrt B\rceil}.
$$
先定 $C_2$，再定 $C_3$。采用[移动检测](3-12-relay-packet.md#setup)，其中 $A\in[D^3,4D^3)$。这一选择满足 $D,A=z^{o(1)}$。所有候选层距 $h$ 满足
$$
 -O(\log(2D))\le h\ll\sqrt z .
$$
下端来自 $k\ge1$、$k/a<D+\rho$ 和 $a<2^{h+1}$，上端来自原截断及 $|r-z|\ll1+\log A$。每层至多两个物理块。 由 $j'=nJM'/a\ge1$ 还知 $2^{h-1}<a\le DA M'$，所以 $h\ll\log(DA)+\Lambda\log(2z)$。这些正层距的倒数和为 $O(B)$，这里用到了 $\Lambda>(\log z)^2$。

先在[目标较强的集合](3-12-relay-guard.md#main)中移去所有 $h>h_0$ 块的密箱坏集。由[坏集界](3-12-relay-guard.md#dense)，损失概率至多为
$$
 C\sum_{h_0<h\ll\sqrt z}\frac1{h\sqrt L}\le C'/\sqrt{C_2}.
$$
取 $C_2$ 足够大，使余集 $E$ 概率至少 $p_0/2$。此操作在记录、位置、$V,U_1$ 的乘积空间中进行，不需要不同块独立。

<a id="sum"></a>

## 二　正和与负贡献的不同增长率

只在 $E$ 上积分。$h\le h_0$ 的非目标列用[单块代价](3-12-relay-positive.md#decay)，合计 $O(\log(DA))$。更远的密箱列在好集上的总负贡献 $O(1)$。由[疏箱界](3-12-relay-mask.md#main)，其余列至多减去
$$
 C\left(B+\frac{DB\sqrt L}{A}
    +\sum_{h>h_0} M_0^{7/4}\,2^{-3h/8}\right).
$$
末项 $O(1)$，因为 $M_0\le2(DA)^6$，$h_0\ge100\log_2(DA)$。中间项 $\ll_{C_2}B^2/D^2=o(1)$。目标贡献至少为常数乘 $(\log D)^2$ 再减去常数。因此
$$
 \int_E\mathcal T\ge c_4(\log D)^2-C_4 B-C_5\log(DA)-O(1).
$$
前两项的系数不依赖 $C_3$。取足够大的固定 $C_3$，上式对充分大 $z$ 至少为一。

由 Cauchy 不等式和[检测范数](3-12-relay-packet.md#main)，
$$
 V_*(z)+O(z^{-2})\gg D^{-4}A^{-1/2}\gg D^{-11/2}.
$$
右侧为 $z^{-o(1)}$，可吸收误差。再由[主部偏差](3-12-phase-scale.md#linear)即得 (1)。$\square$

<a id="compare"></a>

## 三　该下界仍允许什么

因为 $z=\log_2\sqrt R$，(1) 排除了任何固定 $\varepsilon>0$ 的 $R^{1/4}/(\log R)^\varepsilon$ 级完整均方根上界，即使只沿任意稀疏子列要求也不行。它仍允许例如 $R^{1/4}/\log\log R$ 这样的缓慢改善。对于[整窗能量足够小](3-12-sync-total.md#main)或[共同因子数很少](3-12-sync-rule.md#main)的窗，应保留原来的常数下界。 更精确地，若 $\Lambda\le(\log z)^a$，$a$ 固定，则指数中的损失至多为 $O_a(\sqrt{\log\log z})$。

[§12.350　空间核](3-12-relay-mask.md#main) · [§12.352　哪些接力能去掉损失](3-12-relay-harmonic.md#main)
