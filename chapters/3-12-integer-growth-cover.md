# 第十二章 §12.490　用一张角窗遮住所有后层

<a id="main"></a>

## 一　按物理块使用原权重

记 $\mu_1$ 为[提升后的整数端测度](3-12-integer-growth-lift.md#main)。它的总质量可随 $b$ 增长。以下期望可加上证明中辅助选择的随机尺度。实际返回不使用这一选择。

**引理 12.768（统一角窗）。** 任取固定 $\epsilon>0$ 和 $1\le T\le b^3$，存在依赖样本的实三角多项式 $g$，次数不超过 $\epsilon K$，满足
$$
 \begin{gathered}
 0\le g\le1,\qquad \ell_g=\int_0^1g,\qquad
 \mathbb E\ell_g\ll\kappa/\sqrt T,\\
 \mathbb E\int(1-g(\eta))\,d\mu_1\ll\kappa\sqrt T .
 \end{gathered}
\tag{1}
$$
同一张窗适用于该位置的所有空间指标。允许各列、各层共用输入。

**证明。** 固定一个物理块及其中一个整数商 $a>1$。暂时回到取根前的坐标，在各列的 $(\phi_s,(s+1/2)/M')$ 上放质量 $1/M'$。用[矩形检验](3-12-root-strata-kernel.md#main)的 $\mathcal B_a$ 表示这一批列的双侧原权重，用 $p_t$ 表示角圆均分为 $W$ 格后的各格质量，置
$$
 D_t=W\sum_s p_s(1+\operatorname{dist}_W(t,s))^{-8}.
$$
从 $a^{.02}\le W\le a^{.04}$ 的二次幂中均匀取一个。对 $1\le u\le a^{.01}$ 有
$$
 \mathbb E_W\sum_{D_t\le u}p_t\ll
       \sqrt u\,\mathcal B_a/\log a .
\tag{2}
$$
确实，对 $D_t\le u$ 的全部原子用该检验，取空间截止 $\lceil C u M'/W\rceil$。因 $M'\ge a$ 且 $u\ge1$，可吸收两轴。对 $W$ 使用[尺度求和](3-12-root-strata-kernel.md#sum)后除以 $u$ 和尺度数即得 (2)。该证明只要求这些大小关系。

对于同一物理块，先限制 $w$ 到各 $a$ 实际读取此块的区间，再分别换元 $u_{\rm pos}=2^{r-m}aw$，雅可比和逆雅可比均有界。把非负积分扩大到 $[1,2]$。在相同的 $u_{\rm pos}$，不同绕数的两侧正交。由[逐块原权重](3-12-sync-rule.md#model)得到
$$
 \sum_a\mathbb E\mathcal B_a\ll1
$$
其中每项只在读取该块时计入。各 $a$ 的总列质量之和也至多为一。故可以对 (2) 按块使用[倒对数和](3-12-integer-growth-grid.md#main)。

## 二　既估漏掉的质量，也估遮住的长度

把 $D_t>T$ 的格标出。未标格的总质量按 (2) 至多为期望 $O(\kappa\sqrt T)$。为估计标出格的总长度，令
$$
 Q_T=\sum_t p_t(1+D_t/T)^{-3/4}.
$$
对 $D_t\le T$ 和 $2^hT<D_t\le 2^{h+1}T$ 分别用 (2)，每提高一档只付 $O(2^{-h/4})$ 倍。超过可用的最大档后，用总质量乘 $O((T/a^{.01})^{3/4})$。因 $a\ge 2^{b(1+o(1))}$，按块合计的这笔尾项是 $O(b^{-\infty})$。故所有 $Q_T$ 的期望之和为 $O(\kappa\sqrt T)$。

[角带覆盖引理](3-12-root-strata-cover.md#main)的全圆证明对一切 $T>0$ 有效。具体地，$D_t\ge D_s/(1+\operatorname{dist}_W(s,t))^8$ 给出
$$
 T\,\frac{\#\{t:D_t>T\}}{W}
 \ll \frac1W\sum_t D_t(1+D_t/T)^{-3/4}\ll Q_T ,
$$
第二步展开 $D_t/W$ 后只需求和 $(1+\operatorname{dist})^{-2}$。每个标出格向两边各扩一格，长度至多乘三。

## 三　取根后仍能用小于一个中心间距的频带

将各端的扩张集合取 $A=K/a$ 个角根并求并集 $E$。取全体原像保持长度，所以 $\mathbb E|E|\ll\kappa/\sqrt T$。每个原标出格的提升点到补集的距离至少为 $1/(AW)$。令
$$
 g=\mathbf1_E*F_{\lfloor\epsilon K\rfloor},\qquad
 F_m(x)=m^{-1}\left|\sum_{h=0}^{m-1}e(hx)\right|^2 .
$$
卷积保持积分，且 $0\le g\le1$。由 $F_m(x)\ll1/(m\|x\|^2)$，原标出格各点的损失 $1-g$ 至多为 $O_\epsilon(AW/K)=O_\epsilon(a^{-.96})$。全部质量至多为候选块数，只有 $b$ 的多项式量级。加回未标格即得 (1)。$\square$

这张窗可以和待测系数相关。下一节只在每个样本内用 Fourier 展开，最后才取期望。

[§12.489　取根](3-12-integer-growth-lift.md#main) · [§12.491　中心和旁瓣](3-12-integer-growth-cost.md#main)
