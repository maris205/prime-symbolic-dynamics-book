# 第十二章 §12.280　新增素数决定整组余数类

<a id="model"></a>

## 一　每次加入一个筛孔，重划一次地址

[上一节](3-12-joint-threshold.md#scope)留下的问题是，当地址类数本身增长时，能否把能量分散到每一条都很弱的波上？本节让第 $r$ 层有 $p_r$ 个地址类。为检验多层共用筛孔的影响，还允许同时保留最近 $L$ 个素数，$L\ge1$ 固定。

保留[原调和速度、端部与计数](3-12-wind-return.md#read)，取 $0<\alpha<1/2,\ \nu>0,\ c=\nu/2,\ N=\sqrt R,\ m=p_{\lfloor\log_2 N\rfloor}$。物理块 $B=2^{a+1}$ 有组数层 $r=a-\lfloor\alpha a\rfloor$、组数 $X=2^r$、宽度 $h=B/X$。定义
$$
 M_r=\prod_{i=0}^{L-1}p_{r-i},\qquad
 X\le n<2X,\quad s=n\bmod M_r,\quad u=n/X .
\tag{1}
$$
初始有限块沿用旧规则。$L=1$ 时恰好按新筛孔分列。$L>1$ 时同一余数给出最近 $L$ 个筛孔上的全部读数。每个地址只分配一次。

每列的角度为
$$
 x_n=\{q_{B,s}U+f_{B,s}(u,V)+\theta_n^{\rm end}\},
 \qquad q_{B,s}\in\mathbb N_{>0}.
\tag{2}
$$
$q_{B,s}$ 不要求单调、有界或互异。$f$ 对 $V$ 可测，对 $u$ 光滑，各固定正阶导数一致有界。允许 $f=\eta_{B,s}-m_{B,s}V^2$，也允许[双谐波剪切](3-12-joint-rule.md#model)。标号在观测前由筛除记录确定，不读取高度窗。若使用随机记录，可先固定它，要求记录独立于均匀面积坐标 $U,V$ 和各余数列的端部翻转表。

由[分条变换与水平剪切](3-12-dual-rule.md#model)，给定记录与端部表后可用保面积双射实现 (2)。具体地，先把 $U$ 平移 $(f+\theta_n^{\rm end})/q_{B,s}$，再作 $q_{B,s}$ 条的面包师变换。相邻地址用前一变换的逆接下一变换。给定 $V$ 后，每行角度仍均匀。物理行的分配、自伴接合和紧预解式保持不变。

<a id="main"></a>

## 二　这一组结果回答什么

**定理 12.559（增长余数类的完整下界）。** 在 (1)–(2) 下，对每个固定 $L$ 和所有充分大的实数高度窗，
$$
 \boxed{\displaystyle
 \mathscr V_R=\int_1^2\mathbb E|Y(\nu Rt)-S_v(\nu Rt)|^2\,dt
 \gg_{\alpha,\nu,L}\sqrt R,\qquad
 \|Y-\mathcal M\|_2\gg R^{1/4}.}
\tag{3}
$$
充分大的起点还可依赖统一的光滑界。期望对公共面积和端部表取。下界允许预留记录之间任意相关，对该记录再平均也成立。

| 读数规则 | 完整方差除以 $N$ 的量级 |
|---|---|
| 每块各余数的绕数互不相同 | [定理 12.562](3-12-growing-flat.md#main)给出 $m^{L/2}$ |
| 按连续命中的小素数数目复用角度 | [定理 12.563](3-12-growing-depth.md#main)给出常数量级 |
| 按原标签数目均匀打乱，$L=1$，各块另有独立均匀平移 | [定理 12.567](3-12-growing-permutation.md#main)给出平均后的 $m^{1/2}$ |

[相邻层配对](3-12-growing-reuse.md#main)还能在常数量级内产生持续负交叉项。式 (3) 的关键是同一次 Fourier 变换的全部输出能否在完整谱中被检出。

<a id="formula"></a>

## 三　列数增长时的归一化

写 $e(x)=\exp(2\pi\mathrm i x)$，省略块下标时 $M=M_r$。令
$$
 D_{B,k,j}(u)=\frac1M\sum_{s=0}^{M-1}
 \cos\big(2\pi k(q_{B,s}U+f_{B,s}(u,V))\big)e(-js/M).
\tag{4}
$$
对同一 $u$，离散 Fourier 正交性和单列均匀性给出
$$
 \sum_{s=0}^{M-1}\mathbb E_{U,V}|D_{B,k,s}(u)|^2=\tfrac12.
\tag{5}
$$
保留[原来的截断](3-12-mobile-tail.md#main)。对正有理数 $\delta$，按 $kj/M_r=\delta$ 合并，
$$
 A_\delta(t)=\sum_{\substack{B,k,j\ {\rm retained}\\kj/M_r=\delta\\X\le w_k<2X}}
 e\big(-j/(2M_r)+\Delta_{B,k,\delta}\big)D_{B,k,j}(w_k/X),
 \qquad w_k=kN\sqrt{ct/\delta}.
\tag{6}
$$
这里 $k,j\ge1$，$\Delta$ 是[真实宽度修正](3-12-joint-poisson.md#main)。于是
$$
 \frac{\mathscr V_R}N=\frac{\sqrt c}{\pi^2}
 \sum_{\delta>0}\delta^{-3/2}\int_1^2\sqrt t\,\mathbb E|A_\delta(t)|^2dt+o(1).
\tag{7}
$$

说明 (7) 的适用范围。[统一截断](3-12-mobile-tail.md#main)中 $H=\exp(\sqrt{\log N})$，截断内 $M_r\sim m^L$，全部活跃块的最大周期为 $H^{o(1)}$。在每块逐余数使用相同估计，未选的地址系数可设为零。固定一列时，各正角阶对 $U$ 正交。再将各列的二范数相加，至多额外损失最大周期的固定次幂，仍为 $H^{o(1)}$，不影响截断所省的 $H$ 的固定幂。分列端部沿步长 $M$ 使用独立表。按[驻相与差频估计](3-12-mobile-rational.md#stationary)逐余数求和，列间不作独立假设。归一化振幅的 $1/M$ 已在 (4) 内，不能再除一次列数。

[§12.279　两列情形](3-12-joint-threshold.md#main) · [§12.281　同一位置](3-12-growing-position.md#main) · [§11.47　实验](3-11-growing-classes.md#figure)
