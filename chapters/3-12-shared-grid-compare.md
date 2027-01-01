# 第十二章 §12.392　只改远层，完整方差最多能省多少

<a id="main"></a>

## 一　去掉对网格和相位分布的限制

上一节的小补偿区间还留有一个符号问题。下面直接限制最大可能的节省量。这里固定基准的近层，不固定后层如何生成波。

**定理 12.673（任意远层重排的比较）。** 取[§12.386 的目标窗和目标块](3-12-shared-grid-schedule.md#layers)。基准在层截断内除目标块外，全用绕数一、相位零。目标块绕数 $f$，相位零。令 $\mathcal B$ 为截断内任意一批正层距的物理块，$\eta=\sum_{B\in\mathcal B}h_B^{-1}\to0$。只在这些块中重选[原模型](3-12-sync-rule.md#model)允许的任意返回，仍要求逐块原权重平均一致有界。则沿这些窗有
$$
 \boxed{\displaystyle
 V_*\ge V_{\rm base}-O(\eta)-O(z^{-2}),\qquad
 V_{\rm base}\asymp1.}
\tag{1}
$$
允许非嵌套短周期、任意多段分布、任意正整数绕数及共享随机输入。$\mathcal B$ 是确定的候选集，允许其中一些列不变。结论比较实际完整谱，不要求先给定要消去的中心振幅。

<a id="truncate"></a>

## 二　同时保护基准的各个谱系数

**证明。** 若 $\mathcal B$ 为空，直接用全谱截断。否则 $\min h_B\ge1/\eta$，且 $1/\eta=O(\sqrt z)$。置
$$
 K=\lceil\eta^{-2}\rceil,\quad \rho=\eta/100,\quad
 I_\eta=[1+\eta,2-\eta].
$$
全程用[去宽度的展开](3-12-sync-test.md#setup)，最后恢复误差。基准的角阶、空间频率均为正整数 $k,l$，投影为 $(\delta,\omega)=(kl,\pm kq)$，$q=1$ 或 $f$。由于 $f\ge2^r$ 超过角阶截断，两类投影不重叠。固定 $k,l,t$ 后，地址只选一层，每层至多两个物理块。故总量有界，丢掉 $k>K$、$l>K$ 或 $t\notin I_\eta$ 的基准损失为
$$
 O\left(\sum_{\max(k,l)>K}(kl)^{-3/2}+\eta\right)=O(\eta).
$$
$k=l=1$ 的目标在整窗有效，给出统一正下界。

在剩下的绕数一投影上，新列若参与，角阶 $k'$ 必满足 $k'\le k\le K$。其地址至多 $O(K2^r)$，到不了 $h_B\ge1/\eta$ 的块。基准中被替换的列也到不了。于是这些投影完整保留。

<a id="packet"></a>

## 三　为每个目标中心留一小段频率

对 $1\le k,l\le K$，在基准目标的有效地址上写
$$
 t_0\in I_\eta,\qquad u=\sqrt{A t_0 k/l}\in[1,2),\qquad A=5/4.
$$
对每一侧分别取正数 $y=|\omega|/f$，令
$$
 |y-k|<\rho,\qquad \delta=ly,\qquad t=kt_0/y .
\tag{2}
$$
则 $1\le t\le2$，且
$$
 (ly)^{-3/2}\sqrt t\,dt=(kl)^{-3/2}(k/y)^3\sqrt{t_0}\,dt_0.
\tag{3}
$$
这些段在 $(\delta,\omega)$ 上两两不交，因为 $y$ 先确定 $k$，再由 $\delta$ 确定 $l$。也不会碰到前面保留的绕数一投影。基准在一段内只有中心读数 $(-1)^l$，已经去掉余弦因子。

给定 $k,l$ 和一侧，记新选远层在段内的读数为 $Z_y$。对候选绕数 $q$ 写 $a=f/q$。角阶为 $k'=ay$，空间指标为 $lM_B/a$，地址为 $2^rau$。空间和地址条件均与 $y$ 无关，$k'j'=ly M_B\ll K^2M_B$ 保证整数指标都在截断内。$u$ 的有效区间可以很短，但在此区间有 $k/l\asymp1$，$dt_0/du\asymp1$。以下对 $t_0$ 用未归一化积分，常数与区间长度无关。

令 $W_\rho(x)=(1-|x|/\rho)_+$，合成
$$
 T_{kl}(U_1)=\sum_y W_\rho(y-k)Z_y e((y-k)fU_1).
$$
只要固定同一侧，单列核仍满足
$$
 \left|\sum_{k'} W_\rho(k'/a-k)e(k'\theta)\right|
 \ll \frac{a\rho}{(1+a\rho\|\theta\|)^2},
$$
其中 $\theta=qU_1\pm\phi_s$，绝对常数来自计项与两次差分，$a\rho\gg2^{h_B}\eta\gg1$。故在[集中估计](3-12-shared-grid-cost.md#main)中取 $L=1$，只有密箱尾改成 $O(2^{-h_B/2}/\rho)$。因 $1/\eta\le h_B$，此项仍为 $O(1/h_B)$。换元后把非负量扩到整块，得
$$
 \int\mathbb E |E_{kl}|\,dt_0+
 \int\mathbb E\int_{E_{kl}^c}|T_{kl}|\,dU_1\,dt_0\ll\eta .
\tag{4}
$$
这里 $\mathbb E$ 只平均记录和 $V$，积分限为该目标有效区间。每一段可以各自选择坏集，无需对所有 $k,l$ 的坏集取并。

<a id="sum"></a>

## 四　按可和的原谱权重累加

每一段先在频率上乘以 $W_\rho$，能量只会减小。由 Parseval，合成后的能量为 $\int|(-1)^l+T_{kl}|^2dU_1$。坏集上用零作下界，余集上用 $1-2|T_{kl}|$。结合 (3)、(4)、$(k/y)^3\ge1-O(\eta)$ 及 $\sqrt{t_0}\asymp1$，这段比基准至多损失 $O(\eta(kl)^{-3/2})$，其中已含余弦因子和积分常数。两侧求和再加到所有 $k,l$，因 $\sum(kl)^{-3/2}<\infty$，损失仍为 $O(\eta)$。连同保留的绕数一投影及截断误差，即得 (1)。$\square$

此结论不要求 $V_*$ 有先验上界。对任意原模型，若近层本来就含有大量互相靠近的非整数频率，则上面逐段分离的依据可能失效。因此 (1) 只陈述对本节基准的比较。

[§12.391　达到下界](3-12-shared-grid-sharp.md#main) · [§12.393　素数平移](3-12-shared-grid-filter.md#main)
