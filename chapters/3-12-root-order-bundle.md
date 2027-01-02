# 第十二章 §12.537　给根编号，也给根一个物理位置

<a id="main"></a>

## 一　沿活动列计数

固定短表周期 $G$ 和整数 $H\ge2$，长表周期 $L=HG$。在长表选 $nH$ 个活动位置，掩码为 $D$，比例 $p=n/G\in(0,1]$。从指定起点沿圆周排列这些位置，每连续 $H$ 个活动位置组成一包。记第 $h$ 包第 $v$ 个位置为 $s(h,v)$，$0\le h<n,\ 0\le v<H$。相邻两个活动位置之间允许有空列或其他绕数的列。

一包共用一个实相位 $\eta_h$，可以随块内位置 $u$ 和共同记录改变。为每一包选一个排列 $\ell_{h,v}$，令
$$
 x_{h,v}=\frac{s(h,v)+1/2}{L},\qquad
 \phi_{h,v}=\frac{\eta_h+\ell_{h,v}}H,\qquad
 Z_k(s(h,v))=e(k\phi_{h,v}),\quad e(t)=\exp(2\pi\mathrm i t).
\tag{1}
$$
其他位置置 $Z_k=0$。实际角还要加上 $q'U$。取 $U$ 侧的 Fourier 系数后，正侧空间读数为
$$
 \widehat Z_k(j)=L^{-1}\sum_{h,v} e(k\phi_{h,v}-jx_{h,v}).
\tag{2}
$$
负侧用 $-k$。以下先固定位置与记录，研究单个绕数的全部活动列。

**引理 12.817（编号与位置的分工）。** 若 $k=Hm$，则
$$
 \widehat Z_{Hm}(j)=L^{-1}\sum_h e(m\eta_h)\sum_v e(-jx_{h,v}) .
\tag{3}
$$
若 $H\nmid k$，则每包的无权和为零，且
$$
 \widehat Z_k(j)=L^{-1}\sum_h e(k\eta_h/H)
 \sum_v e(k\ell_{h,v}/H)\big[e(-jx_{h,v})-e(-jx_{h,0})\big].
\tag{4}
$$
此时 $\widehat Z_k(0)=0$，但 $\sum_{j\bmod L}|\widehat Z_k(j)|^2=p$。

**证明。** 倍数阶上 $e(m\ell)=1$。其余角阶上，根指数之和是公比不为一的完整几何和，故可减去每包首列的空间因子。最后用 Parseval 和 $|Z_k|^2=D$。$\square$

最小例子可取 $G=n=1,H=2,\eta_0=0$。此时 $k=1$ 读到 $(1,-1)$。零空间模完全消失，$j=1$ 的模却等于一。式 (4) 说明要研究的是这份能量落在哪些空间频率上。

## 二　两种求和次序

用模 $L$ 的最小绝对值代表元，偶数周期的端点只计一次。定义
$$
 \mathcal H_L(Z)=\sum_{0<|j|\le L/2}
       (|j|/L)^{-3/2}|\widehat Z(j)|^2,\qquad
 \mathcal B_\perp=\sum_{k\ge1,\ H\nmid k}k^{-3/2}\mathcal H_L(Z_k).
\tag{5}
$$
在一个绕数内，负角侧由空间反射得到。各绕数先对 $U$ 正交，再对位置和模型记录平均，便得到与[逐块原权重](3-12-sync-rule.md#model)等价的量。若一块的同一绕数另有列，须把这些列也计入后才能用整块上界。

在[完整谱](3-12-long-memory-rule.md#formula)中，物理层会选择地址，不同绕数也可在不同角阶上同频。式 (5) 的下界不能直接用作完整谱下界。后面先解 (5) 的排序问题，再把长表放回真实层位。

[§12.536　主结论](3-12-root-order-rule.md#main) · [§12.538　非倍数代价](3-12-root-order-lower.md#main) · [根编号核验](../lean/RootOrder.lean)
