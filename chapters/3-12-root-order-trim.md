# 第十二章 §12.545　在公共角圆上分开不同前缀的旧点

<a id="main"></a>

## 一　一个前缀的角计数

固定[共同网格](3-12-root-order-lift.md#main)中的 $C$。对 $i\in\mathcal O_0$，记 $\mu_i$ 为该前缀指定旧细类的提升测度。令
$$
 F=\frac{2R_g}{C}\prod_{l=1}^s C_{g,l}^+ C_{g,l}^-,\qquad
 \Delta=\frac{4Cb^2}{M},\qquad M=G_J,\quad L_i=M/G_i .
$$
由[偏移构造](3-12-odd-scale-crt.md#main)，$F$ 是不依赖 $i$ 的正整数，$\log F=O(b^2)$。以下用 $\eta_{\rm raw}$ 表示位置平移前的原角。第一轮正支的角密度至多为 $2J_{M_i'}(F\eta_{\rm raw})$，其中 $J_m$ 为归一化的平方 Fejér 核。由[实际列公式](3-12-odd-scale-table.md#main)，每次读取时，指定细类内所有原角加上相同的 $\pm C\psi_{ad}(w)/G_i$。

**引理 12.825（分离的旧子表）。** 可以从 $\sum_{i\in\mathcal O_0}\mu_i$ 选出正子测度 $\mu_{\rm cut}$，每次取舍一个角根对应的全部 $Q$ 个空间根，使得
$$
 \mathbb E\|\mu_{\rm cut}\|\gg\kappa/\sigma .
\tag{1}
$$
所选不同前缀的角坐标相距至少 $\Delta$。若 $E$ 为角圆上至多 $n_E$ 个区间的并，则逐样本有
$$
 \mu_{\rm cut}(\mathbb T\times E)
 \ll \sigma^{-2}|E|+\frac{n_E}{M}+O(b^{-\infty}).
\tag{2}
$$
这里 $|E|$ 为长度，末项比 $b$ 的任何固定负幂都小，且与 $E$ 无关。因此 $E$ 可以在看过所有抽样结果后再选。

**证明。** 首先核对 (2) 的离散误差。在一个旧细类内，列数为 $3A_iG_i/2+O(b)$，一个长度为 $x$ 的空间区间截出的列数至多 $O(A_i G_i x+b)$。这由[四类掩码](3-12-odd-scale-table.md#main)和循环舍入偏差得出。每个区间对应至多两个连续编号段。由[输入树置换与输出分层](3-12-recursive-lobes-sampling.md#haar)，长度 $n$ 的连续编号段中，落在长 $p$ 的分位区间内的点数至多 $O(1+np)$。确实，只须用至多两个长度小于 $2n$ 的对齐二进段覆盖。每段在各自的等长分位小格中各有一点，区间两端至多多算两个。

平方包络上确界为 $O(M_i')$。共同平移不影响区间计数。因此在原表上，一个空间区间和一个长 $v$ 的角区间同时选出的点数至多为
$$
 O\big(1+(A_iG_i x+b)M_i'v\big).
\tag{3}
$$
对整张表可用总列数 $O(A_iG_i)$。对提升后的一个角区间 $E'$，若 $|E'|<1/L_i$，映回原角圆时只需分为至多两段，总长 $L_i|E'|$。一个角根连同全部空间根质量为 $1/M$。于是
$$
 \mu_i(\mathbb T\times E')
 \ll A_i M_i'|E'|+1/M\ll\sigma^{-2}|E'|+1/M .
\tag{4}
$$
对较长区间，先分出整段长度 $1/L_i$ 的部分，每一段的质量为 $O(A_i/L_i)$，再处理余段，同样得到 (4)。可先用半开区间分段，再用 (3) 计及端点。这里的 $1/M$ 不能改按每个空间根的质量 $1/N_*$ 计算。

## 二　原来聚集的角带在提升后怎样相交

取充分大的固定常数 $K_0$，令
$$
 E_i=\{\eta:\|F L_i\eta\|\le K_0/M_i'\}.
$$
$\|\cdot\|$ 表示到最近整数的距离。因为 $J_m(v)\ll m(1+m\|v\|)^{-4}$，平移前落在 $\|F\eta_{\rm raw}\|>K_0/(2M_i')$ 的概率为 $O(K_0^{-3})$。平移乘 $F$ 后的大小至多 $O(FC/G_i)=o(1/M_i')$，对所有读取位置一致。故
$$
 \mathbb E\sum_i\mu_i(\mathbb T\times E_i)\gg\kappa/\sigma,\qquad
 \sum_i |E_i|\ll\sigma\kappa .
\tag{5}
$$
本节求和均限于 $\mathcal O_0$。第一式使用每列的边缘律，第二式用 $1/M_i'\asymp\sigma/H_i$。

记 $E_i^+$ 为 $E_i$ 的闭 $\Delta$ 邻域。加厚后的总长度只增加
$$
 O\left(\Delta\sum_i F L_i\right)
 \ll C b^2 F J/G_I=O(b^{-\infty}).
$$
每个集合仍是整数倍映射 $\eta\mapsto F L_i\eta$ 下的一个区间的原像。若 $i<j$，则 $L_i/L_j=G_j/G_i$ 是至少 $2^{b+o(b)}$ 的整数。换元到 $F L_j\eta$ 后，$E_j^+$ 成为一个区间，$E_i^+$ 在其内按周期 $L_j/L_i$ 重复。分出完整周期并估计两端，得
$$
 |E_i^+\cap E_j^+|
 \le |E_i^+|\,|E_j^+|+O(L_j/L_i).
\tag{6}
$$
于是全部两两交长之和为 $O((\sigma\kappa)^2)+O(b^{-\infty})$。这一步只用了筛孔的整除关系，没有对各表作独立假设。

## 三　每个角根只归给一个前缀

在前缀 $i$ 只保留落在 $E_i\setminus\bigcup_{j\ne i}E_j^+$ 内的角根。不同前缀由此相隔至少 $\Delta$。用 (4) 估计被交集删掉的质量时，所有交集的区间数总计至多 $O(J\sum_i F L_i)$。除以 $M$ 后为 $O(J^2 F/G_I)=O(b^{-\infty})$。结合 (6)，总损失至多
$$
 O\big(\sigma^{-2}(\sigma\kappa)^2\big)+O(b^{-\infty})
     =o(\kappa/\sigma),
$$
因为 $\sigma\kappa\to0$。由 (5) 得 (1)。

最后，把剩下的各前缀角区间与任意 $E$ 相交。各前缀保留的区间互不相交，故交长之和至多为 $|E|$，全部交段数至多为 $O(n_E+J\sum_i F L_i)$。逐段使用 (4) 得 (2)。特别地，$n_E/M$ 前不出现前缀总数。$\square$

[§12.544　共同网格](3-12-root-order-lift.md#main) · [§12.546　角窗和计数](3-12-root-order-cover.md#main)
