# 第十二章 §12.390　合并公共波后的完整方差

<a id="main"></a>

## 一　保留背景，单独记录抽样误差

令 $V_{\rm base}$ 为保留目标块、将每个后层顶点整块改为绕数一相位零时的归一化方差，其他日程不动。$C_c=\sqrt c\int_1^2\sqrt t\,dt/(2\pi^2)$。令
$$
 H_6=\sum_{n=1}^6 n^{-3},\qquad
 \mathcal Q_\lambda=\sum_{n=1}^6 n^{-3}\sum_e Q_{e,n}.
$$

**定理 12.671（非嵌套回路的完整谱）。** 对[§12.388 的表](3-12-shared-grid-table.md#setup)，$V_{\rm base}=O(1)$，且一致于 $\xi\le m\le1$ 及允许的权重，
$$
 \boxed{\displaystyle
 V_*=V_{\rm base}
   +C_c\big[(m^2-2m)H_6+X\mathcal Q_\lambda\big]
   +\mathcal R+o(m),\qquad 0\le\mathcal R\ll m .}
\tag{1}
$$
这里 $X=m^3/\xi^2$。$\mathcal R$ 为中心化抽样产生的谱范数平方。方差和原权重均对 $V$ 平均。

<a id="peaks"></a>

## 二　为什么可以按边求平方

**证明。** 采用[完整谱范数](3-12-mixed-network-noise.md#main)及其截断。所有本组短周期的对数均为 $O(b^{11})$，层截断中没有其他目标组。展开与宽度误差优于 $b$ 的任意固定负幂，见[移动投影中的全谱误差](3-12-relay-packet.md#main)。先取各边的理想低空间读数。由 $(\delta,\omega)=(ny,\pm fy)$ 先确定 $n$，再确定 $y$。取 $S=b^{80}$，在第 $n$ 阶保留
$$
 y=n+s/G_{j,e},\qquad 0<|s|\le S .
$$
所有筛孔均大于 $S$，所以这一点的最简分母为 $G_{j,e}$。其他网格都不是它的倍数，[复制后的理想读数](3-12-shared-grid-table.md#main)在此严格为零。边上两端却可能同时非零。去掉余弦因子后，合并读数为
$$
 (-1)^{n+1}a_j B_n(\varepsilon y)\beta_F(\varepsilon y)
     g_{e,n}(nG_{j,e}+s).
\tag{2}
$$
实际在两端读到的角阶一般不同，合并依据是相同的 $(\delta,\omega)$。

在 $s=0$ 处全部网格相遇。因 $G_{j,e}$ 与六互素，$g_{e,n}(nG_{j,e})=g_{e,n}(n)$。由[中心约束](3-12-shared-grid-weights.md#main)，恰好补回 $(-1)^{n+1}m$。该点基准读数为目标块的 $(-1)^n$。绕数一不进入这些投影，因为所需角阶大于截断。目标块不进入任何非零偏移。基准方差有界，理由是[常数表求和](3-12-mixed-network-noise.md#background)及目标块的 $\sum_{k,l\ge1}(kl)^{-3/2}<\infty$。

令 $U_{j,e}=G_{j,e}/F\sim 1/w_j\ll b^{12}$。中心两侧的全部非零偏移使用[带权剩余类求和](3-12-mixed-network-total.md#main)，模数至多六，得
$$
 \sum_{0<|s|\le S}|\beta_F(s/G_{j,e})|^2
                  g_{e,n}(nG_{j,e}+s)^2
 = U_{j,e}Q_{e,n}+O(1).
$$
$U_{j,e}-1/w_j=O(1/(G_{j,e}w_j^2))$。$B_n$ 和频率权重替换为中心值的误差均为 $O_D(S/G_{j,e})$。两侧各有余弦平方因子 $1/4$，积分给出 $C_c$。按 $j$ 合计，$\sum_j a_j^2/w_j=X$，而 $\sum_j a_j^2\ll m^2/(IT^2)=o(m)$。这证明了 (1) 的两个显式变化项。

<a id="errors"></a>

## 三　所有未保留的项

每边每端的[其他整数峰及旁瓣](3-12-mixed-network-peaks.md#tail)范数至多
$$
 O_D\big(a_j U_{j,e}(G_{j,e}^{-1/2}+S^{-1/2})\big).
$$
全加为 $O(m b^{-28})$。即使与范数为 $O(1+\sqrt X)=O(b)$ 的主项交叉也只影响 $o(m)$。由[高空间模与舍入估计](3-12-mixed-network-noise.md#round)，每个顶点在低空间模去掉确定舍入误差及扣去已占用的绕数一列时，误差范数平方至多 $O_D(H^{-1/2})$。高空间模同界。这里用到角阶 $k\gg H/C^2$ 以及有限类的前缀偏差。多项式数量的块合计后仍比 $b$ 的任意固定负幂小。

最后将每个活动块的低空间随机读数减去其 $V$ 均值。不同块使用独立位，故在同一投影上的协方差也为零。这些部分与确定读数正交。由[短窗估计](3-12-shared-grid-budget.md#main)的第一项，每块在本窗内的范数平方至多
$$
 O_D\left(A_j\sqrt H\sum_{k\gg H/C^2}k^{-3/2}\right)=O_D(A_j).
$$
八块一组，合计为 $O(m)$。取这部分的总范数平方为 $\mathcal R$，所有忽略的误差交叉项仍是 $o(m)$。$\square$

[§12.389　预算](3-12-shared-grid-budget.md#main) · [§12.391　达到下界](3-12-shared-grid-sharp.md#main)
