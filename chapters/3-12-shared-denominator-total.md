# 第十二章 §12.444　整段衰减以后在三倍位置出现窄峰

<a id="main"></a>

## 一　一个宽度随轮数缩小的区间

**定理 12.723（三叉返回的完整谱）。** 对[三叉平移](3-12-shared-denominator-recursion.md#main)有
$$
 \frac{9^L}{\sqrt L}\,S\ll V_*\ll9^L S .
\tag{1}
$$

**证明。** 令 $x_*=3/u\sim3.015X$。取充分小的固定 $\epsilon>0$，在每组的 $C_1^+$ 上考察
$$
 |j/C-x_*|\le\epsilon x_*/\sqrt L,\qquad
 1.02\le (k/a)/(j/C)\le1.04 .
\tag{2}
$$
这落在[方差下界的斜率范围](3-12-shared-denominator-cone.md#main)内。一步乘子模为 $|1+2\cos(2\pi(j/C)/x_*)|\ge3-O(\epsilon^2/L)$，故 $|F_j|\gg3^L$。满足 (2) 的整数 $j$ 有 $\asymp CX/\sqrt L$ 个，每个有 $\asymp aX$ 个角阶。由逐点下界，单组在这一带的贡献至少为常数乘
$$
 \frac A G\,\frac{GX^2}{\sqrt L}\, X^{-3}\,9^L
 =\frac{A\,9^L}{X\sqrt L}.
$$
跨组相加后，由反三角不等式，恢复实际列的微小谱范数误差不改变量级，得到 (1) 左端。选这里的峰可以直接计数，不需要任何整数恰好位于峰顶。

<a id="upper"></a>

## 二　上界还要计入没有共同地址的部分

先按[复制误差引理](3-12-shared-denominator-spectrum.md#main)还原为旧表系数。将旧表拆成理想均值、分类舍入误差和中心化抽样波动。

- 理想均值的低空间模只出现于 $j=C$ 和 $k/a=1+o(1)$，各份地址都有效，乘子为一。故[原递归](3-12-recursive-lobes-band.md#main)不受影响，连同目标及基准，确定部分的能量 $O(1)$。分类舍入误差仍可忽略，因每份都只用 $k\gg G/C^2$ 的尾，见[原误差估计](3-12-recursive-lobes-upper.md#other)。
- 对中心化部分，给定 $t,k,j$，即使只有一部分副本被读到，合并乘子的模也至多 $D$。只要有一份被读到，就有 $k/a\asymp j/C$，比较常数一致。故可在这个较大的范围套用[地址估计 (3)](3-12-recursive-lobes-energy.md#main)。同一原细类的复制先合并，不同原细类的中心化读数仍正交。每组所有接收支路合计至多
$$
 \ll D^2\sqrt{A/m}\sum_{l=1}^{s}(23/24)^{l-1}
      +O(b^{-\infty})\ll D^2 A S .
$$
未复制的整数端也满足这一上界。求和得 (1) 右端。$\square$

这与[第一阶和指定矩形的衰减](3-12-shared-denominator-recursion.md#main)、[任意平移下界](3-12-shared-denominator-fejer.md#main)一起完成了[定理 12.716](3-12-shared-denominator-rule.md#main)。三叉例子的完整均方根至少为常数乘 $R^{1/4}3^L\sqrt S/L^{1/4}$。即使所有旧矩形都受到压制，所需的 $o(R^{1/4})$ 仍未实现。

[§12.443　平移下界](3-12-shared-denominator-fejer.md#main) · [§12.445　逐列改变相位](3-12-shared-denominator-mass.md#main)
