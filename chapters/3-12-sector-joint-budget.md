# 第十二章 §12.553　同色扇区复用时的逐块原权重

<a id="main"></a>

## 一　哪些项必须留到真实地址上计算

沿用[扇区表](3-12-sector-joint-table.md#main)和[物理列匹配](3-12-sector-joint-place.md#main)。固定一条第 $l$ 轮的奇分母支路，写 $A=A_i$、$G_0=Hm$、$\theta=G_0/G$、$\beta=23/24$。每个细类先固定舍入掩码，将抽样角指数减去该类相位均值，得到**中心化项**。把掩码换成它的概率、角指数换成均值，得到**理想项**。二者之外还要计入掩码舍入及列搬动的误差。

**命题 12.832（分色复用的预算）。** 对 $1\le L\le S$，每一细类的虚表中心化项对[逐块原权重](3-12-sync-rule.md#model)的贡献至多为
$$
 \boxed{\displaystyle
 O\!\left(\sqrt A\,\big[b^2+\sqrt L\big]+\beta^{l-1}\right).}
\tag{1}
$$
全部物理块的原权重一致有界。在实际高度窗中，所有奇分母支路只须保留 $0<j<G/2$ 的虚表理想项和中心化项，理想项只读 $j=H=dC$。其余项连同被替换的普通列，合计谱范数为 $O(b^{-\infty})$。

## 二　先算一扇区以内的短和

在虚表上按 $G_0$ 归一化，记单类单角阶的中心化序列为 $Z_k$，类外补零。共同的位置补偿暂略。令 $\mathcal H_{G_0}$ 为按非零余数及权 $\|j/G_0\|^{-3/2}$ 定义的空间模方和。物理低频 $1\le j\le G/2$ 中，每个余数至多出现一次，且不含零余数。由 $j/G=\theta j/G_0$，实际所需的虚表加权和至多为 $\theta^{1/2}\mathcal H_{G_0}$。此处已计入系数的 $\theta^2$。

把角圆等分成 $Q=\lceil(2D_0)^8\rceil$ 段，$D_0$ 取自[偏移构造](3-12-odd-scale-crt.md#main)。令 $\Delta_e=1/Q$，第 $e$ 段的相位概率为 $u_e$。由[平方根积分估计](3-12-odd-scale-budget.md#main)，
$$
 B_\rho=\sum_e\sqrt{u_e\Delta_e}\ll (M_i')^{-1/2}\beta^{l-1},
 \qquad \log Q=O(b^2).
$$
定义
$$
 \psi_v(x)=v\log(1+x/v),\quad \psi_0=0,\qquad
 \Xi_k(x)=\psi_{\min(k,Q)}(x)+\sum_e\psi_{k\Delta_e}(x u_e).
$$
一扇区内任意连续的 $n$ 个活动编号，其中心化和的均方 $\ll\Xi_k(n)$，见[两次随机化](3-12-recursive-lobes-sampling.md#main)。同一颜色复用同一序列，两个颜色的序列独立。以下估计也允许在给定筛除记录后统一置换颜色，只要保持这条条件联合律。

用[二进短和界](3-12-sync-budget.md#window)控制 $\mathcal H_{G_0}$。对于每个窗长 $Y$，只用非零频率，因而可单独决定是否在短和中扣除全表空间均值。先取二次幂 $Y\le m$，直接用 $Z_k$。每窗至多有两个扇区片段，分别估计再用平方和的两倍。以横线表示对起点平均，由活动数的平均为 $O(AY)$ 和 $\Xi_k$ 的凹性得
$$
 \mathbb E\,\overline{|S_Y Z_k|^2}\ll\Xi_k(AY)\ll AY .
\tag{2}
$$
对 $Y$ 乘 $Y^{-1/2}$ 后求和。由
$\sum_{Y=1,2,4,\ldots}Y^{-1/2}\psi_v(uY)\ll\sqrt{uv}$
以及 (2) 的末项，短窗部分至多为
$$
 O\!\left(\min\left\{\sqrt{A\min(k,Q)}+B_\rho\sqrt{Ak},\
                         A\sqrt m\right\}\right).
$$
乘 $k^{-3/2}$ 后，在 $k\le m$ 用第一界，以上用第二界。短窗对全部角阶的贡献为
$$
 \ll\sqrt A\big[\log(2Q)+B_\rho\log(2m)\big]+A
 \ll b^2\sqrt A+\beta^{l-1},
\tag{3}
$$
最后用 $\sqrt{A/M_i'}\asymp1/H_i$ 和 $\log m\ll H_i$。

## 三　长窗中的完整扇区

设 $m<Y\le G_0$，$y=Y/m$，这次从 $Z_k$ 扣除它在全表上的空间均值。写 $R_c$ 为颜色 $c$ 的完整扇区和，$n_c$ 为该颜色在全表中出现的次数，$n'_c$ 为窗中完整包含的该色扇区数。扣除均值以后的短和，除首尾至多两个片段外，等于
$$
 \sum_{c=0}^{L-1}\left(n'_c-\frac yH n_c\right)R_c .
$$
即使 $L\nmid H$，也有
$$
 \sum_c\left|n'_c-\frac yH n_c\right|^2\ll\min(y,L).
\tag{4}
$$
确实，$n_c=H/L+O(1)$。在表的接缝处拆开，完整扇区组成至多两段，故 $n'_c=y/L+O(1)$。这给出 $O(L)$。若 $y<L$，每种颜色只出现有界次，$\sum_c(n'_c)^2\ll y$，且 $(y/H)^2\sum_c n_c^2\ll y^2/L\le y$。

不同颜色的 $R_c$ 独立且均值为零，每个完整扇区及首尾片段的均方均 $\ll\Xi_k(Am)$。故长窗部分至多为
$$
 \ll\Xi_k(Am)\sum_{Y>m,\ Y=2^j}Y^{-1/2}\min(Y/m,L)
 \ll\sqrt{L/m}\,\Xi_k(Am).
$$
求角阶和时，用 $\psi_{\min(k,Q)}\le\psi_k$ 及
$$
 \sum_{k\ge1}k^{-3/2}\psi_{k\Delta}(u)\ll\sqrt{u\Delta}.
$$
后式可将递减函数 $\Delta x^{-1/2}\log(1+u/(x\Delta))$ 在正半轴积分得到。由 $B_\rho\le1$，长窗合计 $\ll\sqrt{AL}$。与 (3) 合并即得 (1)。若把每个长窗内的同色扇区直接按份数相加而不扣全表均值，(4) 中的饱和界就会丢失。

## 四　确定部分与真实地址

每支掩码在 $H$ 个扇区精确重复。故其舍入误差只在 $H\mid j$ 出现，约去 $H$ 后就是周期 $m$ 的空间变换，仍有系数 $\theta$。单扇区的[前缀偏差估计](3-12-offcenter-energy.md#mean)给出每角阶 $O(\sqrt A)$ 的加权模方和，对普通列的扣除也适用。[搬动误差](3-12-sector-joint-place.md#main)另付 $O(AT^{3/2})$。两界均可乘 $k^{-3/2}$ 求和。

虚表的理想活动概率在每个扇区内只有常数和一次余弦。重复后，低空间范围内的正指标只可能是 $H$。四类相加时，常数概率对应的普通列在此范围无读数，余弦部分只留下角载频附近的包络。由于 $\theta$ 与概率中的 $1/\theta$ 相消，所得系数就是[旧的共同乘子](3-12-odd-scale-table.md#main)。在此频带上 $kH/G\asymp ad\ge1$，按角变量用 Parseval，理想部分的原权重
$$
 \ll A^2 M_i'(3/2)^{l-1}\ll A b^{20}.
$$
同一块每轮只有有界个细类。中心化项按独立性相加，(1) 中的 $\beta^{l-1}$ 可按深度求和，其余项因 $A\ll b^{-41}$、$L\le S\ll\log b$ 而合计有界。确定项即使先加范数再平方也为 $o(1)$。整数端的预算由[原估计](3-12-odd-scale-budget.md#main)给出。负角侧同理。

最后以 $x=j/G$ 记**物理**空间频率，令 $\gamma=(G/C)\sqrt{a/d}$。在该支实际层位，记 $N$ 为所有标签分量的最大值，$N\le S$。地址要求 $k/x\asymp\gamma^2$。即使同块有几支，分别用各自的 $\gamma$ 即可。于是
$$
 \begin{array}{ll}
 0<x<1/2:\quad & k\gg G/(NC^2),\\
 x\ge1/2:\quad & k\gg\gamma^2.
 \end{array}
$$
低空间范围内，舍入和搬动的逐阶界乘角阶尾和 $O(\sqrt N C/\sqrt G)$ 后可忽略。高空间范围对物理表逐周期使用 Parseval，权 $x^{-3/2}$ 在各周期上的上界可和，故每支的高空间能量为 $O(1/\gamma)$。若虚表在 $G_0/2\le j<G/2$ 有折回的余数，这段同样有 $x\asymp1$，直接用虚表 Parseval 也只付 $O(1/\gamma)$。上述估计包括移去的普通列。各细类的共同位置因子模为一，固定细类与角侧后不同 $(k,j)$ 的频率对互异，故可先对各类估计谱范数再相加。所有支路数是 $b$ 的多项式量级，而 $G/C^2$ 比 $b$ 的任何固定次幂都大，合计误差仍为 $O(b^{-\infty})$。$\square$

[§12.552　物理列匹配](3-12-sector-joint-place.md#main) · [§12.554　扇区频谱](3-12-sector-joint-spectrum.md#main)
