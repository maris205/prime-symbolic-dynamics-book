# 第十章 §10.7　用奇异值检验允许词的比例

[上一节](3-10-endpoint-spectrum.md#same-spectrum)得到了一个障碍。日程只要满足 $M_i\to\infty$，所有 $\mathcal S(1/2)$ 都有同一个谱圆盘。要分辨允许词比例是否趋于零，可以从矩阵中减去已知的极限部分，再测量差的奇异值。

本节用两种权重。取 $z=1/2$ 时，奇异值之和给出正比例的充要条件。取 $z=1/\sqrt2$ 时，奇异值的平方和还能读出损失的首项。两种权重来自同一组端点符号。

<a id="entry-weight"></a>

## 一　每行首个非零项的位置

沿用 $\mathcal S_\infty(z)=(I-2zU)(I-zU)^{-1}$ 和 $E(z)=\mathcal S(z)-\mathcal S_\infty(z)$。取 $0<z<1$。对于复权重，对角酉变换可把 $z$ 换成 $|z|$。这里
$$
E(z)_{i,i+r}=(1+s_{i,r})z^r\quad(r\ge1),\qquad E(z)_{ii}=0 .
$$
有限主块为 $E_N(z)$。若 $M_i<\infty$，令
$$
c_i=i+M_i+1,\qquad w_i(z)=2z^{M_i+1}.
$$
若 $M_i=\infty$，第 $i$ 行全零，置 $w_i=0$，不为它指定首列。由[端点方向的首个变化](2-6-entropy-profile.md#loss-sum)，
$$
E_{i,c_i}=w_i,\qquad E_{i,j}=0\ (j<c_i),\qquad
0\le E_{i,c_i+l}\le w_i z^l\quad(l\ge0).
\tag{1}
$$
同一列 $c$ 可以是多行的首列。若 $c_i=c$，则 $w_i=2z^{c-i}$。因此该组中最大的权重 $W_c$ 来自最大的行号，其他项依次至多为 $z W_c,z^2 W_c,\ldots$。对空组记 $W_c=0$。

**引理 10.7（有限块的迹范数）。** 记 $\|A\|_1=\sum_j\sigma_j(A)$，奇异值按非增顺序排列。则
$$
\sum_{c<N}W_c
\ \le\ \|E_N(z)\|_1
\ \le\ \sum_{i,j<N} E(z)_{ij}
\ \le\ \frac1{1-z}\sum_{i:\,c_i<N} w_i
\ \le\ \frac1{(1-z)^2}\sum_{c<N}W_c .
\tag{2}
$$

**证明。** 在每个非空首列组中选出最大项。这些选中的位置行列都不重复，在其上置 $1$、余处置零得算子范数至多为 $1$ 的部分置换矩阵 $V$。令 $E_N=\sum_j\sigma_j u_j v_j^*$，则 $\sum W_c=\operatorname{tr}(V^*E_N)\le\sum_j\sigma_j$。把矩阵逐个元素拆成秩一矩阵给第二个不等式。最后两步分别对每行、每组求几何级数。$\square$

[EndpointSpectrum.lean](../lean/EndpointSpectrum.lean) 在清分母后证明有限行与首列碰撞组的几何界，整数底数为 $2$ 时对应 $z=1/2$，底数为 $4$ 时对应这些权重的平方。算子范数和无限维结论在下文证明。

<a id="schatten"></a>

## 二　整个奇异值序列的判据

设 $A$ 是紧算子，记 $\sigma_1(A)\ge\sigma_2(A)\ge\cdots\ge0$ 为 $|A|=(A^*A)^{1/2}$ 的特征值，按重数排列。对 $p>0$，若 $\sum_n\sigma_n(A)^p<\infty$，称 $A$ 属于 Schatten 类 $\mathcal S_p$。下标 $1$ 对应迹类，$2$ 对应 Hilbert–Schmidt 类。这里 $p$ 是可和性指数，$p_L$ 仍表示允许词比例。

证明只用奇异值的两个基本性质。秩小于 $n$ 的近似中，最小算子范数误差是 $\sigma_n$。用等距嵌入和正交投影压缩矩阵，各阶奇异值不会增大。第一条由奇异值展开截断和前 $n$ 个右奇异向量张成的子空间得到，第二条由压缩近似矩阵即得。可参阅 [Bell 的紧算子奇异值讲义](https://jordanbell.info/LaTeX/mathematics/SVD/)。

**定理 10.8（端点误差的奇异值）。** $E(z)$ 紧当且仅当 $M_i\to\infty$。在此条件下，$w_n^*$ 表示各行首项的非增重排，从 $n=1$ 起编号。则
$$
\sigma_n(E(z))\le(1-z)^{-3/2}w_n^*,\qquad
\sum_{n\ge1}\sigma_n(E(z))^p\asymp_{z,p}\sum_{i\ge0}z^{pM_i}
\quad(p>0).
\tag{3}
$$
特别地，两侧的级数同时收敛或同时发散。

**证明。** 紧性的充分性见 §10.6 式 (6)。若 $E(z)$ 紧，则 $\|E(z)^*e_i\|\to0$，因为标准基向量弱收敛到零。行范数至少为 $w_i$，故 $M_i\to\infty$。

为证上界，删去权重最大的 $n-1$ 行，记 $t=w_n^*$。剩余矩阵的每行和至多为 $t/(1-z)$。计算第 $j$ 列的列和时，按首列 $c\le j$ 分组。每组的首项总和至多为 $t/(1-z)$，在第 $j$ 列再乘 $z^{j-c}$，合计至多为 $t/(1-z)^2$。由柯西不等式，算子范数不超过最大行和与最大列和乘积的平方根。这给出 (3) 第一式，进而得到级数的上界。

为证下界，取整数 $l$ 使 $z^l\le1/3$，将首列按模 $l$ 分组。只看某一组，任选其中有限多个非空首列，按列号递增排列，每一列配上取得 $W_c$ 的那一行。压缩到所选行列并按配对次序排列，所得矩阵为
$$
\operatorname{diag}(W_c)(I+H).
$$
由 (1)，$H$ 严格上三角，第 $k$ 条上斜线的元素绝对值不超过 $z^{kl}$。所以 $\|H\|\le z^l/(1-z^l)\le1/2$，$\|(I+H)^{-1}\|\le2$。将压缩矩阵右乘这个逆，得到 $\operatorname{diag}(W_c)$。由秩近似性质，所选最大项的第 $n$ 大值至多为 $2\sigma_n(E(z))$。取 $p$ 次幂再求和，对所有同余类合并，得到
$$
\sum_i w_i^p\le\frac1{1-z^p}\sum_c W_c^p
\le\frac{l\,2^p}{1-z^p}\sum_n\sigma_n(E(z))^p .
$$
又 $w_i^p=(2z)^p z^{pM_i}$。证明不需要在 $p<1$ 时使用范数三角不等式。$\square$

<a id="trace-test"></a>

## 三　相变的两个等价谱判据

**推论 10.9（正比例与迹类）。** 在 §6.15 式 (1) 的一般偶映射序列上，有
$$
\boxed{\quad
p_\infty>0
\quad\Longleftrightarrow\quad E(1/2)\in\mathcal S_1
\quad\Longleftrightarrow\quad E(1/\sqrt2)\in\mathcal S_2 .
\quad}
\tag{4}
$$

**证明。** 三个条件分别由[定理 6.34](2-6-driven-language-phase.md#phase-theorem)和 (3) 化为同一个级数 $\sum_i2^{-M_i}<\infty$。若 $M_i$ 不趋于无穷，级数发散且两个算子都不紧。$\square$

特别要区分 $\operatorname{tr} E_N$ 和 $\operatorname{tr}|E_N|$。前者恒为零，后者是奇异值之和。即使 $E$ 属于迹类，直接求它的迹仍只能得到零。

**定理 10.10（用谱平方和读出词数损失）。** 定义
$$
H_N=\sum_{j=1}^N\sigma_j(E_N(1/\sqrt2))^2 .
$$
则精确地有
$$
\frac{H_N}{4}
=\frac12\sum_{i<N}\sum_{1\le r<N-i} e_{i,r},\qquad
e_{i,r}=(1+s_{i,r})2^{-r}.
\tag{5}
$$
$H_N$ 有界当且仅当 $p_\infty>0$。若 $M_i\to\infty$ 且 $p_\infty=0$，则
$$
\boxed{\quad -\log p_N\sim H_N/4 .\quad}
\tag{6}
$$
对第六章单调趋向带合并点的二次日程，在同一发散条件下还有
$$
H_N/4\sim\sum_{i<N}\bigl(\log2-h(u_{t_i-1})\bigr).
\tag{7}
$$

**证明。** 平方奇异值之和等于所有矩阵元的模平方和。对 $s=\pm1$ 有 $(1+s)^2=2(1+s)$，得到 (5)。把 (5) 的各行补到无穷，漏掉的总量至多为
$$
\frac12\sum_{i<N}\sum_{r\ge N-i}2^{1-r}<2 .
$$
各行的完整和 $D_i^{\rm end}=\sum_{r\ge1}e_{i,r}$ 介于 $2^{-M_i}$ 与 $2^{1-M_i}$ 之间，故有界判据成立。在发散情形使用[定理 6.38](2-6-entropy-profile.md#loss-sum)和[定理 6.40](2-6-entropy-profile.md#same-profile)，即得 (6)、(7)。$\square$

这里的维数是 $N$，精确读出 $p_N$ 用的是 $N+1$ 维的逆。两者的关系是首项等价。若 $p_\infty>0$，不能用 $H_\infty/4$ 直接代替 $-\log p_\infty$。

<a id="decay"></a>

## 四　从奇异值下降的速度辨认日程

沿用 $d_i=c-u_{t_i-1}$、$\gamma=\log2/\log\Lambda$。在[定理 6.35](2-6-driven-language-phase.md#quadratic-drift)的条件下，$w_i(1/2)=2^{-M_i}\asymp d_i^\gamma$。因此对 $c-u_t\asymp t^{-\alpha}$，
$$
E(1/2)\in\mathcal S_p
\quad\Longleftrightarrow\quad
p\alpha\gamma>1 .
\tag{8}
$$
在 $c-u_t\asymp(\log t)^{-2}$ 时，$E(1/2)$ 是紧算子，却不属于任何有限指数的 Schatten 类。

**推论 10.11（逐项下降阶）。** 对上述两类单调日程有
$$
\sigma_n(E(1/2))\asymp
\begin{cases}
n^{-\alpha\gamma},&c-u_t\asymp t^{-\alpha},\\
(\log n)^{-2\gamma},&c-u_t\asymp(\log t)^{-2}.
\end{cases}
$$

**证明。** $w_i$ 与非增数列 $d_i^\gamma$ 上下可比，所以 (3) 的上界已有所需阶。若 $i<j$ 且 $c_i=c_j$，则 $w_j/w_i=2^{j-i}$。由 $d_j\le d_i$ 及两侧比较常数可知 $j-i$ 一致有界，故每个首列至多有固定数目 $C$ 行。在前 $2Cn$ 行中至少有 $2n$ 个不同首列，其中至少 $n$ 个同奇偶。按定理 10.8 下界的证明取 $l=2$，所选首项至少为常数乘 $d_{2Cn}^\gamma$。两种日程都有 $d_{2Cn}\asymp d_n$，故得下界。$\square$

临界速度 $\alpha=1/\gamma$ 时，奇异值恰为 $1/n$ 阶。它们的平方可和，绝对值和却发散。若此时只看 $E(1/2)$ 的平方和，就会错过正比例的分界。这也解释了式 (4) 为什么要改变一次权重。

[下一节　从原矩阵的奇异值恢复重整化轮廓](3-10-entropy-recovery.md)
