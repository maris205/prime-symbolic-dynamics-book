# 第十二章 §12.538　每一档角阶都要付出的代价

<a id="main"></a>

## 一　以物理列的偏差控制空间轴

沿用[整包定义](3-12-root-order-bundle.md#main)。令 $B\ge1$ 满足对任意循环区间 $I'$ 有
$$
 \left|\sum_{s\in I'}D(s)-p|I'|\right|\le B.
$$
下界容许排列看过全部相位和全部位置后再选。

**定理 12.818（非倍数阶的对数下界）。** 有绝对常数 $c,C>0$，使得逐样本
$$
 \boxed{\displaystyle\mathcal B_\perp\ge c\sqrt p\,\log_+\!\frac H{CB}.}
\tag{1}
$$
此处 $\log_+ x=\max(0,\log x)$。没有偏差假设时，对任意 $W_0\ge C$ 还有
$$
 \mathcal B_\perp+W_0^{-3/2}\mathcal H_L(D)
 \gg\sqrt p\,\log_+\!\frac H{2W_0}.
\tag{2}
$$

**证明。** 令 $\lambda$ 在每个活动列的 $(x,\phi)$ 处放质量 $1/L$。取[非负平滑核](3-12-root-strata-kernel.md#main) $L_W,L_J$，积分为一，频率系数在 $[0,1]$ 内且分别支撑于 $[-W,W],[-J,J]$，在原点的函数值分别 $\gg W,J$。固定充分大的常数 $K$。对二次幂 $4K\le W\le H/2$，令
$$
 J=\lceil KpL/W\rceil,\qquad KpL/W\le J\le2KpL/W\le L/2 .
$$
这里 $pL=nH\ge H$。用核乘积对 $\lambda$ 做二次积分，所有点对非负，单保留对角项即得
$$
 \sum_{k,j}\widehat L_W(k)\widehat L_J(j)|\widehat Z_k(j)|^2
 \gg WJ\,p/L\ge Kp^2 .
\tag{3}
$$
由整包恒等式，$j=0$ 轴除原点外为零。对 $k=0$ 轴，记 $\lambda_x$ 为空间边缘，有
$$
 \|L_J*\lambda_x\|_\infty\ll p+BJ/L .
$$
确实，以距中心 $1/J$ 为单位分环，第 $h$ 环质量至多 $O(p/J+B/L)$，核至多 $O(J(1+h)^{-4})$。故该轴连原点共至多 $O(p^2(1+KB/W))$。先选 $K$，再取 $W\ge C_1 B$，可留下 (3) 的固定比例。由两指标同时变号的对称性，
$$
 \sum_{1\le k\le W,\ 0<|j|\le J}|\widehat Z_k(j)|^2\gg Kp^2 .
\tag{4}
$$

## 二　相同频率不能按档重复收费

固定一对非零指标。若在 (4) 中出现，必有 $k\le W\le2KpL/|j|$。可选二次幂个数至多常数乘 $(KpL/(k|j|))^{3/2}$，这是把区间内的对数个数用幂函数控制。于是把 (4) 相加后左端至多 $O((Kp)^{3/2}\mathcal B_\perp)$。右端按档数累加，放大 (1) 中的 $C$ 即得所述结论。

若无偏差界，保留 $k=0$ 轴的非原点部分在左侧，只从 (3) 扣去原点的 $p^2$。这部分每档至多 $(J/L)^{3/2}\mathcal H_L(D)$。对 $W\ge W_0$ 求几何和，再除以 $(Kp)^{3/2}$，得到 (2)。$\square$

例如，若非活动列全用一个独立绕数、相位零，则其原权重控制 $\mathcal H_L(1-D)=\mathcal H_L(D)$。这时仅打乱空列，仍然要支付 (2) 的联合代价。多个绕数共同分列时，不能自动对单个子掩码使用这个推论。

[§12.537　整包恒等式](3-12-root-order-bundle.md#main) · [§12.539　筛除驱动的排列](3-12-root-order-tree.md#main)
