# 第十二章 §12.398　若要突破，实际频率必须抗拒近似筛选

<a id="main"></a>

## 一　同一个输入上同时检验所有滤子

**定理 12.679（必要残差）。** 在[上一节](3-12-actual-frequency-rule.md#setup)的假设下，若沿一列窗 $V_*\to0$，则对每个固定 $K\ge1$，存在 $p_*,c_*,\delta>0$，使沿此列每个充分大的窗都有概率至少 $p_*$ 的输入集。在其中每份输入上都有某个 $1\le n<D$，同时对所有满足
$$
 1\le m\le\delta/\epsilon_z^2,\qquad
 \sum_j c_j=1,\quad\sum_j|c_j|\le K
$$
的至多 $m$ 项平移滤子成立
$$
 \boxed{\displaystyle
 \mathcal R_n(\mathcal L)\ge\frac{c_*}{m\epsilon_z^2}.}
\tag{1}
$$
各常数允许依赖固定的模型上界和 $K,D$。阶数在选择滤子以前确定。

**证明。** 沿用[中心正量和换元界](3-12-shared-grid-cover.md#near)，在概率至少 $p_0$ 的输入集上 $\max_n|b_n|\ge c_D$，且 $\mathbb E_0\sum_n\|T_n\|_2^2=o(1)$。对小分母远层 $F_n$ 取[集中估计](3-12-shared-grid-cover.md#far)中平移以前的集合，门槛平方根为 $\gamma/\epsilon_z$。先取足够小的常数 $\gamma$，再取足够大的 $C$。由 Markov 不等式和有限项求和，在概率至少 $p_0/2$ 的输入上可同时要求
$$
 |b_n|\ge c_D,\quad \|T_n\|_2\le c_D/(8K),\quad
 |E_n|\le C\epsilon_z^2,\quad
 \int_{E_n^c}|F_n|\le c_D/(8K),
$$
其中 $n$ 取 $|b_n|$ 最大的一阶。后面三条可对所有阶同时要求。

固定这样的输入。令 $E'=\bigcup_j(E_n-t_j)$，则 $|E'|\le Cm\epsilon_z^2$，且
$$
 \int_{(E')^c}|\mathcal L F_n|\le c_D/8,\qquad
 \left|\int \mathcal L F_n\right|\ge |b_n|-c_D/8.
$$
第二式因为 $\int H_n=0$ 且 $\mathcal L$ 保留常数。因此
$$
 \|\mathcal L F_n\|_2\ge
  \frac{3|b_n|}{4\sqrt{Cm}\,\epsilon_z}.
$$
从 $\mathcal L T_n=b_n+\mathcal L F_n+\mathcal L H_n$ 用反三角不等式，至多扣除 $|b_n|+c_D/8$。取 $\delta$ 足够小即可平方得到 (1)。$\square$

<a id="test"></a>

## 二　可直接使用的充分条件

若沿一列窗，对几乎所有输入和每个 $n$ 都能以统一的 $K$ 选到滤子，使
$$
 m\epsilon_z^2=o(1),\qquad m\epsilon_z^2\mathcal R_n=o(1)
\tag{2}
$$
一致成立，则沿此列 $V_*\gg1$。否则抽出趋零子列与 (1) 矛盾。只要上述统一条件在概率趋一的集合上成立，证明也相同。滤子的存在性已经足够，无需使一个极小化选择可测。

[§12.397　实际权重](3-12-actual-frequency-rule.md#main) · [§12.399　保留强频率约束](3-12-actual-frequency-rounding.md#main)
