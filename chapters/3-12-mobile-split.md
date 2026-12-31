# 第十二章 §12.258　整数频带与移动频带各有多大

<a id="main"></a>

## 一　两种角阶的计数方法

采用[有理频带公式](3-12-mobile-rational.md#main)。记 $\mathcal B_R$ 为去掉附加剪切后[整块公共角公式](3-12-joint-energy.md#main)的右侧主和，保留相同的 $q_B,m_B,\eta_B$ 和真实相位修正。由[双带下界](3-12-joint-floor.md#main)，$\mathcal B_R\asymp1$。

**命题 12.535（两类能量的上界）。** 对任意预定的 $0\le\epsilon_r\le1$，有 $\mathcal I_R\ll1$。若 $\epsilon_r=O(M_r^{-s})$，$s\ge0$ 固定，则
$$
 \mathcal D_R\ll m^{(3-s)/2}.
\tag{1}
$$
若 $s>1$，则 $\mathcal I_R=\mathcal B_R+o(1)$。常数与绕数的大小无关。

<a id="integer"></a>

## 二　回到整数频带的两条路径

**证明。** 固定整数 $\delta=d$。因为 $kj=dM_r$，每一项都属于下列至少一类，重合时只数一次。

| 条件 | 分解 | 地址 $w_k$ |
|---|---|---|
| $j=M_r l$ | $kl=d$ | $N\sqrt{ct\,k/l}$ |
| $k=M_r l$ | $lj=d$ | $N M_r\sqrt{ct\,l/j}$ |

第一行的每次分解至多给出两块。第二行由于 $M_r/m=1+o(1)$，所有候选组数 $X$ 都在同一固定倍数范围内，故每次分解只给出有界多个物理块。因此 $|A_d|\ll\tau(d)$，用[约数平方可和性](3-12-joint-energy.md#main)即得 $\mathcal I_R\ll1$。

若 $s>1$，先固定 $d$，再令 $R\to\infty$。第一行的 $D_{B,k,j}$ 趋于一，格点因子为 $(-1)^l$。第二行有 $k\epsilon_r=O_d(m^{1-s})=o(1)$，而 $1\le j\le d<M_r$，故在[§12.257 式 (1)](3-12-mobile-rational.md#main)中将离散指数减去常数一以后只留下 $o(1)$。固定 $d$ 的这些项最终全在截断内。先用 $\sum_d\tau(d)^2d^{-3/2}<\infty$ 控制高频，再在有限个 $d$ 上取极限，即得 $\mathcal I_R=\mathcal B_R+o(1)$。比较的是两套随 $R$ 变化的表达式，未要求 $\mathcal B_R$ 有常数极限。

<a id="moving"></a>

## 三　移动能量集中在哪些角阶

现在 $\delta$ 非整数。它的分母锁定一层，至多有两个块。块内固定 $k$ 后 $j$ 唯一，不同 $k$ 在 $U$ 上正交。对两个块用平方和界即可，不需要估计 $kj$ 的因数个数。由于 $M_r\nmid j$，在[离散系数](3-12-mobile-rational.md#main)中减去常数一得
$$
 |D_{B,k,\pm j}|\ll\min(1,k\epsilon_r).
$$
固定 $k,j,t$，候选 $X$ 需满足 $X\asymp N\sqrt{mk/j}$，故仍只有有界多个物理块。写 $K_0=m^s$，得到
$$
\begin{aligned}
\mathcal D_R
 &\ll m^{3/2}\sum_{j\ge1}j^{-3/2}
       \sum_{k\ge1}k^{-3/2}\min(1,k/K_0)^2 \\
 &\ll m^{3/2}K_0^{-1/2}.
\end{aligned}
\tag{2}
$$
在 $K_0$ 两侧分别求和即证 (1)。$\square$

更精确地，令 $0<a<1<b$，$J_0\ge1$。只取 $k<aK_0$、$k>bK_0$ 或 $j>J_0$ 的信号，其移动能量除以 $m^{3/2}K_0^{-1/2}$ 至多为
$$
 C(a^{3/2}+b^{-1/2}+J_0^{-1/2}).
\tag{3}
$$
若比较删项前后的能量差，应先对信号取二范数再用三角不等式。这里没有假设重复层内两块正交。

例如 $s=1$ 时，只看第一角阶会得到至多 $O(m^{-1/2})$ 的归一化移动能量。整个角阶群却可以达到 $m$ 量级。差别来自约 $m$ 个角阶都在读取常数量级的剪切。下一节证明这种贡献在允许的所有绕数与角平移下都不可忽略。

[§12.257　有理频带](3-12-mobile-rational.md#main) · [§12.259　同一地址的两个角阶](3-12-mobile-pair.md#main)
