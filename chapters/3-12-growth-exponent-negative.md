# 第十二章 §12.477　超过三分之一后的实际负相关

<a id="main"></a>

## 一　用满所有预留层

把每个接收分母的 $D$ 个编号与三进字一一对应，原件用全零字。令 $s_l$ 为字的数字和，取最接近 $1/(1.005 X)$ 的正数 $u\in\{3(2n+1)/2:n\ge0\}$。按[三叉平移](3-12-shared-denominator-recursion.md#main)，第 $l$ 份作空间平移 $\tau_l=s_lu/(3C)$，角平移为零。各份读取同一个旧样本。

**命题 12.755（负交叉项和回升峰）。** 若 $1/3<\beta<1$，该返回满足
$$
 \mathcal B_X\ll S\,10^{-2L}=o(1),\qquad
 \mathcal P_1=(151/140+o(1))S^{-2},\qquad
 \frac{D^2 S}{\sqrt L}\ll V_*\ll D^2 S .
\tag{1}
$$
$\mathcal B_X$ 测量[指定矩形](3-12-shared-denominator-rule.md#main)内合并后的波。若将各份分别平方再加，记成 $\mathcal D_X$，则 $\mathcal D_X\asymp DS$，交叉项合计为 $-(1-o(1))\mathcal D_X$。

**证明。** 由[真实列合并公式](3-12-shared-denominator-spectrum.md#main)，因 $\log P_l=O(bD)=o(\log G)$，全部替换的谱范数误差仍为 $O(b^{-\infty})$，表示小于 $b$ 的任意固定负幂。在公共位置上合并乘子为
$$
 F_j=(1+z_j+z_j^2)^L,\qquad z_j=e(-ju/(3C)).
\tag{2}
$$
$X\le j/C\le1.01X$ 时一步因子模至多 $1/10$。旧矩形能量 $\asymp S$，各份独自不改变其模，故得 $\mathcal D_X$ 及交叉项。又
$$
 S\,10^{-2L}\asymp
     (\log b)^{1-\beta-2\beta\log_3 10}=o(1).
$$
$1/3$ 对这一局部衰减只是充分条件。在 $j=C$ 时有 $z_C=-1$，因而 (2) 为一，第一阶保持不变。

## 二　只在真正需要的短区间使用旧估计

当 $\beta\ge1/2$ 时不能再假设 $DX\to0$。原先[扩展到 $7DX$ 的证明](3-12-shared-denominator-cone.md#main)不能原样照搬。改取
$$
 X\le j/C\le5X,\qquad 1.02\le(k/a_0)/(j/C)\le1.04.
$$
在这里 $j<C/2$，$k=o(a_0)$。原证明的 Haar 段长取不超过 $\epsilon AG/j$ 的最大二次幂，仍有 $Tm/k\ll4096\epsilon$，其中 $T$ 为段长。因此方差逐项 $\gg A/G$。$x_*=3/u\sim3.015X$ 位于此范围，在 $|j/C-x_*|\le\epsilon x_*/\sqrt L$ 上有 $|F_j|\gg D$。按[回升峰计数](3-12-shared-denominator-total.md#main)，每组至少支付常数倍的 $A D^2/(X\sqrt L)$。其上界只用乘子模不超过 $D$ 和旧表的地址估计，无须 $DX$ 小。求和得 (1)。$\square$

这给出了一个满足几何与逐块预算要求的实际例子。在所选矩形里，各份之间的负交叉项几乎抵掉各自的全部能量。完整方差仍然增长。

[§12.476　预算](3-12-growth-exponent-grid.md#main) · [§12.478　未接入的波](3-12-growth-exponent-fixed.md#main)
