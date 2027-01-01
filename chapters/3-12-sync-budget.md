# 第十二章 §12.334　稀疏反相表的全部角阶

<a id="main"></a>

## 一　原权重下要付多少

**命题 12.614（稀疏反相表的能量上界）。** 对[上一节的表](3-12-sync-table.md#main)，可以固定整数 $j_t$，使
$$
 \boxed{\displaystyle
 \sum_{l\ge1} l^{-3/2} E_{B',l}
 \ll \sqrt a+\sqrt{aw}\log(2K)+a^2/w,\qquad w=F/K .}
\tag{1}
$$
上界与整周期 $M'$、活动绕数 $q'>1$ 无关。固定整数表不改变上一节的两条读数。

**证明。** 短表重复只在 $M'/K$ 的整数倍指标上有输出，约去重复数后用模 $K$ 的归一化变换。对序列 $Z$ 写
$$
 \mathcal H(Z)=\sum_{j\ne0}\|j/K\|^{-3/2}|\widehat Z(j)|^2 ,
$$
$j$ 取模 $K$ 的非零指标。由正负角频率正交及空间指标反射，只需分别控制 $1-B_s$ 和 $B_s e(l\phi_s)$ 的 $\mathcal H$。

<a id="window"></a>

## 二　用空间短和支付低频

令 $S_LZ(s)=\sum_{i=0}^{L-1} Z(s+i)$，列按周期延拓，横线表示列平均。由 Parseval，
$$
 \mathcal H(Z)\ll
 \sum_{\substack{1\le L\le K\\L\text{ 为二次幂}}}
 L^{-1/2}\overline{|S_L Z|^2}.
\tag{2}
$$
对每个 $x=\|j/K\|$，选不超过 $1/(2x)$ 的最大二次幂 $L$，则该项的几何和模至少为 $2L/\pi$，故有 (2)。可先从 $Z$ 减去任意常数。对 $B_s-a$，短和绝对值至多一，均方还不超过 $2aL$。代入并在 $L=1/a$ 处分开几何和，得到 $\mathcal H(1-B_s)\ll\sqrt a$。

<a id="random"></a>

## 三　分层抽样的波动项

写 $B_s e(l\phi_s)=Z_l(s)+\beta_l B_s e(l\eta_s/K)$，其中
$$
 Z_l(s)=B_s e(l\eta_s/K)(g_l(Y_t)-\beta_l)
$$
在非活动列取零。长度 $L$ 的区间沿周期接缝和 $\eta_s$ 的跳点拆成有界段。每段活动编号连续，故由[连续编号界](3-12-sync-table.md#strata)，对 $u_l=lw$ 有
$$
 \mathbb E\,\overline{|S_L Z_l|^2}\ll
 \min\{aL,\ u_l(1+\log_+(aL/u_l))^2\}.
\tag{3}
$$
第一项直接将活动列个数对起点平均。为见第二项，在 $aL\ge1$ 时各段个数至多 $aL+1\le2aL$。在 $aL<1$ 时每窗至多一个活动列，出现比例 $aL$，用 $aL\min(1,u_l(1+\log_+(1/u_l))^2)$。若 $u_l<aL$，再用 $aL(1+\log(1/(aL)))^2\ll1$。若 $u_l\ge aL$，第一项已足够。

将 (3) 代入 (2)，在 $L=u_l/a$ 处划分。左侧按 $a\sqrt L$ 求和，右侧按 $u_l L^{-1/2}$ 乘对数平方求和，均为 $O(\sqrt{a u_l})$。只用第一项还得到 $O(a\sqrt K)$。故
$$
 \sum_{l\ge1}l^{-3/2}\mathbb E\mathcal H(Z_l)
 \ll\sum_{l\le K}\frac{\sqrt{aw}}l
       +a\sqrt K\sum_{l>K}l^{-3/2}
 \ll\sqrt{aw}\log(2K)+a .
$$

<a id="mean"></a>

## 四　相干项和角阶无穷尾

在 $B_s e(l\eta_s/K)$ 中先分出 $B_s$，其代价已知。剩余项的每个 Fourier 系数绝对值至多为 $C a\min(l/K,1)$，故 $\mathcal H$ 至多为 $C K^{3/2}a^2\min(l/K,1)^2$。另一方面 $\beta_l$ 以 $K$ 为周期，Parseval 给出
$$
 \sum_{l=1}^K|\beta_l|^2=K/F=1/w .
$$
首周期内 $(K/l)^{3/2}(l/K)^2\le1$，以后第 $nK<l\le(n+1)K$ 段的相应因子至多为 $n^{-3/2}$。乘入 $|\beta_l|^2$ 再求和，合计 $O(a^2/w)$。由平方和的三角估计得到 (1) 的期望界。非负性保证有固定表达到同阶上界。$\square$

尤其取 $a\asymp 1/H,\ w\asymp H^{-2}$ 时，最后一项保持常数量级。只要 $\log K=O(H^{3/2})$，就可以在一个块内提供 $1/H$ 量级的反相振幅，同时控制全部角阶。

[§12.333　分层抽样](3-12-sync-table.md#strata) · [§12.335　同步构造](3-12-sync-construction.md#main)
