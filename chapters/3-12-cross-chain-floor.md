# 第十二章 §12.310　所有后层合起来仍留下正比例能量

<a id="main"></a>

## 一　大角阶只读很低的空间频率

**命题 12.589（大角阶的总代价）。** 在[检测向量](3-12-cross-chain-test.md#main)上，对固定 $Q$ 有
$$
 \sum_{K>A}|\langle F,G_K\rangle|=o_Q(A)
\tag{1}
$$
当 $A_0\to\infty$ 时成立。这里仍按二次幂 $K$ 求和，界对充分大 $N$ 一致。

**证明。** 对每个 $K$，以 $\tau\in(0,1)$ 为界，比例不超过 $\tau$ 的候选列由[光滑核估计](3-12-cross-chain-kernel.md#rare)给出 $O_Q(A\tau^\sigma)$。处理较大比例的项时，对固定候选块 $B'$，每份记录中至多有 $1/\tau$ 个角阶入选。这是因为所有 $f/k$ 互异。由[式 (3)](3-12-cross-chain-test.md#main)和 Cauchy 不等式，这部分的交叉代价至多为
$$
 C\sqrt{A/\tau},\qquad K>A .
\tag{2}
$$
事实上 $\sum_k\mu_{B'}(f/k)\le1$，目标的范数上界为 $C\sqrt A$。

当 $K>2A$ 时还有一个更好的界。各检测频率在后层读取 $j'/M'=\delta/k\le A/K<1/2$，固定 $k$ 时所有 $j'$ 互异。设 $G_{k,B'}$ 只含这一个角阶和候选块，保留正角频率 $f$。则
$$
 \sum_{K\le k<2K}\|G_{k,B'}\|^2
 \ll (A/K)^{3/2}\sum_{K\le k<2K} E_{B',k}
 \ll A^{3/2} K^{-\sigma}.
\tag{3}
$$
第一步在每份记录上把投影能量放大为全部角能量，按 $u'=kuX/X'$ 改元，因 $X'\asymp KX$，Jacobian 有统一上界。再把各自的活动子区间扩大到 $[1,2]$，便可使用[低频定义](3-12-cross-chain-rule.md#model)。第二步用定理 12.580 的假设。对每份记录先用至多 $1/\tau$ 项的平方和不等式，再取平均，与目标作内积，得较大比例部分的另一上界
$$
 C A^{5/4} K^{-\sigma/2}\tau^{-1/2}.
\tag{4}
$$
整个二进段只涉及有界多个候选块。

<a id="split"></a>

## 二　两次选择比例门槛

取 $D_*=4/\sigma$。当 $A<K\le A^{D_*}$ 时取 $\tau=A^{-1/2}$，合计 (2) 及小比例项得到
$$
 O_Q\big((A^{3/4}+A^{1-\sigma/2})\log A\big)=o_Q(A).
$$
当 $K>A^{D_*}$ 时取 $\tau=K^{-\sigma/2}$。每段两部分之和由 (4) 和光滑核估计控制，
$$
 \ll_Q A^{5/4}K^{-\sigma/4}+A K^{-\sigma^2/2}.
$$
两项都是二进可和的，尾和为 $O_Q(A^{1/4}+A^{1-2\sigma})$，这就证明 (1)。$\square$

<a id="finish"></a>

## 三　完成一般下界

先取 $Q$ 充分大，由[检测密度](3-12-cross-chain-test.md#setup)知 $Q^{-\sigma/4}=o(\rho)$。所以中等角阶的总交叉代价可压到目标下界的八分之一以内。再取 $A_0$ 充分大，使 (1) 也不超过同一下界的八分之一。最后令 $N$ 充分大。展开模方并舍去所有竞争项之和的非负模方，得到
$$
 \left\|F+\sum_{K\ge Q}G_K\right\|^2\gg\rho A .
$$
选取一个正角频率是对每份记录作正交投影，检测权重不超过一，每条检测带只用原高度窗的一个子区间。由[统一位置的权重](3-12-long-memory-bands.md#position)及[全谱展开](3-12-long-memory-rule.md#formula)，
$$
 \frac{\mathscr V_R}{N}\gg \rho A^{-1/2}\gg_{\alpha,\nu,Q,A_0}1 .
$$
因[条件均值与主部之差](3-12-phase-scale.md#linear)是 $o(R^{1/4})$，便得[定理 12.580](3-12-cross-chain-rule.md#main)。证明没有沿单条路径追踪能量。即使各链重叠、共用任意多份预留记录，所有竞争波之间的内积也都包含在舍去的非负项中。$\square$

[§12.309　光滑核](3-12-cross-chain-kernel.md#main) · [§12.311　临界条件](3-12-cross-chain-edge.md#main)
