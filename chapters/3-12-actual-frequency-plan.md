# 第十二章 §12.402　每次增加一个新素数分母

<a id="main"></a>

## 一　把层距排密，同时保留长段连续角阶

设 $0<\alpha<1/3$，$c=\nu/2$。沿用[增长记忆模型](3-12-long-memory-rule.md#model)，在稀疏目标层 $r=4^l$，取
$$
 b=\log_2 r,\quad H=2b^4,\quad J=b^5,\quad
 R=\frac{5\cdot4^r}{4c},\quad
 L_m=\min\{m,\lceil64(\log_2(2m))^{12}\rceil\}.
$$
选取偶数层距
$$
 \mathcal A=\{h\in2\mathbb N:\ 2b\le h\le H/\log b
                       \ \text{或}\ H/2\le h\le H\}.
$$
令 $s=|\mathcal A|$，$s_+$ 为上半段 $h\ge H/2$ 的个数。则
$$
 s_+=H/4+1,\qquad s_+/s\to1,\qquad
 \sum_{h\in\mathcal A}1/h\asymp\log b .
\tag{1}
$$
第一段提供发散的层距倒数和，第二段提供大量长的连续频率段。取 $\pi_i=p_{r-i+1}$，定义
$$
 G_h=\pi_{2J+h}\prod_{i=1}^{J+h}\pi_i,\qquad
 f=2^r\prod_{i=1}^{3J}\pi_i .
$$
每张网格有私有筛孔 $\pi_{2J+h}$，故互不整除。$\log_2 G_h\sim b^6$ 一致成立，相邻选定层距的 $\log_2 G_h$ 至少相差 $b$。这些结论用到 $\pi_i/p_r\to1$ 一致于 $i\le3J$。

<a id="primes"></a>

## 二　让各分母满足同一个近整数条件

固定无理数 $0<\theta<1$，例如 $\sqrt2-1$，记 $L=2^H+\theta$，与记忆长度 $L_m$ 区分。取
$$
 x_h=G_h\,2^{H-h}/L,\qquad
 x_h-x_h^{0.525}\le C_h\le x_h,\qquad C_h\text{ 为素数}.
\tag{2}
$$
这里使用 Baker–Harman–Pintz 的无条件短区间素数结果，见 [Alweiss–Luo 引言式 (1.3) 及后文](https://arxiv.org/pdf/1707.05437#page=2)。实际只需区间中存在一个素数。可固定取不超过 $x_h$ 的最大素数。

**引理 12.683（素数分母日程）。** 所有 $C_h$ 互异且大于 $p_r$。令 $a_h=G_h/C_h$，则
$$
 \lfloor\log_2 a_h\rfloor=h,\qquad
 \Delta_b:=\max_{h\in\mathcal A}2^h
    |LC_h/G_h-2^{H-h}|\le2^H\max_h x_h^{-0.475}
    \le2^{-b^6/3}
\tag{3}
$$
对充分大 $b$ 成立。

**证明。** $\log_2 x_h\sim b^6$，从一个所用的 $h$ 到下一个，前缀多出的每个素因子贡献约 $b$ 位，$2^{-h}$ 每步只扣去一位，私有因子比为 $1+o(1)$。故各区间分离。将 (2) 除以 $x_h$ 即得 (3) 的误差界。又 $a_h/2^h=(1+\theta 2^{-H})x_h/C_h$ 介于一与二之间。$\square$

<a id="address"></a>

## 三　每个大分母配一张整数网格

目标层一块取绕数 $f$、相位零。对每个 $h$ 放置两种顶点，每个顶点均用相邻层的一对物理块，每层选一块。

| 顶点 | 绕数 $q$ | 比值 $f/q$ | 使用的层距 |
|---|---|---|---|
| 大分母端 | $f C_h/G_h$ | $a_h$ | $h,h+1$ |
| 整数端 | $f/G_h$ | $G_h$ | $h'_h,h'_h+1$，$h'_h=\lfloor\log_2 G_h\rfloor$ |

选择偶数层距使第一组层对互不交叠。第二组彼此分离且远在第一组之后。最大的层距加 $3J+2$ 小于相应记忆长度，故 $G_h$ 可作两端的短周期。整数端的层距倒数和只有 $O(b^{-2})$。不同目标组在层截断内分离。除明确指定的列外，仍用绕数一、相位零。

[§12.401　差集下界](3-12-actual-frequency-rank.md#main) · [§12.403　两点筛选](3-12-actual-frequency-sieve.md#main)
