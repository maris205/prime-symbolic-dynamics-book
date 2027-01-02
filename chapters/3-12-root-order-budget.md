# 第十二章 §12.540　非倍数角阶的原权重可以降到对数级

<a id="main"></a>

## 一　从活动编号回到物理区间

**定理 12.820（全部非倍数阶和高阶尾）。** 对[递归编号](3-12-root-order-tree.md#main)，掩码可任意预定，包相位可任意给定。对 $H\nmid k$ 和 $K\ge H$ 有
$$
 \boxed{\begin{aligned}
 \mathbb E\mathcal H_L(Z_k)&\ll\sqrt{p\min(k,H)},\\
 \mathbb E\mathcal B_\perp&\ll\sqrt p\log(2H),\\
 \mathbb E\sum_{k\ge K,\ H\nmid k} k^{-3/2}\mathcal H_L(Z_k)
 &\ll\sqrt{pH/K}.
 \end{aligned}}
\tag{1}
$$
后两式还可以同时用下文的确定规则实现，无须对根编号取平均。

**证明。** 长度 $Y$ 的循环物理区间含 $t$ 个活动位置。完整包之和为零，只剩至多两个包的连续片段。令 $F_k(s,Y)$ 为这至多两个片段各自的根指数和模方之和，忽略包相位。记 $m=\min(k,H)$，$\mathcal Y=\{2^a:a\in\mathbb Z_{\ge0},\ 2^a\le L\}$。由[短和引理](3-12-root-order-tree.md#main)和 $(1+\log x)^2\ll x^{1/4}$（$x\ge1$），有
$$
 |S_Y Z_k(s)|^2\le2F_k(s,Y),\qquad
 \mathbb E F_k(s,Y)\ll\min\{t,m^{3/4}t^{1/4}\}.
$$
当 $k\ge H$ 时每片长度还至多 $H$，直接使用 $O(\min(t,H))$ 即可。对区间起点平均，$\overline t=pY$，利用凹性和[空间短和估计](3-12-sync-budget.md#window)，得到
$$
 \begin{aligned}
 \mathcal H_L(Z_k)&\ll D_k:=\sum_{Y\in\mathcal Y}Y^{-1/2}\overline{F_k(s,Y)},\\
 \mathbb E D_k&\ll\sum_{Y\in\mathcal Y}Y^{-1/2}
       \min\{pY,m^{3/4}(pY)^{1/4}\}\ll\sqrt{pm}.
 \end{aligned}
\tag{2}
$$
最后在 $Y=m/p$ 分开两个几何和。乘 $k^{-3/2}$ 后，$k<H$ 部分按 $1/k$ 求和，$k\ge H$ 部分按 $k^{-3/2}$ 求和，即得 (1)。

<a id="choice"></a>

## 二　把随机选择换成物理列上的确定规则

$D_k$ 不含旧相位，对非零余数只依赖 $k\bmod H$。对一张完整排列定义有限量
$$
 \Phi=\frac{\sum_{v=1}^{H-1}v^{-3/2}D_v}{\log(2H)}
       +H^{-3/2}\sum_{v=1}^{H-1}D_v .
\tag{3}
$$
对全部配对方向等权平均，(2) 给出 $\overline\Phi\ll\sqrt p$。按固定次序遍历树，优先采用上一节真实筛除重数给出的方向。若这样选后所有剩余方向的平均费用不超过 $2\overline\Phi$，就保留它，否则取反向。每步两种条件均值的平均等于上一步的值，故一定有可选方向。有限步后 $\Phi\le2\overline\Phi$。下文给出不枚举的计算法。

此外，在包 $h$ 上可把最终编号统一换成
$$
 \ell_{h,v}\longmapsto
 (-1)^{\nu_H(s(h,0))}\ell_{h,v}
 +\sum_{v'=0}^{H-1}(v'+1)\nu_H(s(h,v'))\pmod H .
\tag{4}
$$
每个片段的根和只乘单位相位或再取共轭，(3) 完全不变。由此即使偏好方向有时受费用约束，整包的移位和方向也可直接交给实际筛除重数。没有新增独立输入。

第一项控制 $k<H$。对 $K\ge H$，任一非零余数在 $k\ge K$ 的权重和 $\ll K^{-1/2}/H$，所以第二项控制全部尾段。两者相加得到 (1) 的后两式，逐样本、对任意包相位同时成立。未要求每个单独的 $k$ 也有第一式的确定上界。$\square$

## 三　不枚举全部方向也能算条件均值

给每包建立一个 $H\times H$ 的实对称矩阵 $A$。每个区间片段给片段内每个有序位置对累加 $Y^{-1/2}/L$。把 (3) 中各阶权重按根差合并成
$$
 K(t)=\sum_{v=1}^{H-1}
 \left(\frac{v^{-3/2}}{\log(2H)}+H^{-3/2}\right)\cos(2\pi vt/H) .
$$
展开模方，单包对 $\Phi$ 的贡献即 $\sum_{a,b}A_{ab}K(\ell_a-\ell_b)$。这是按片段分别取模方的好处，包间没有交叉项。

在递归树中，决定左右分组后，每组继承的次序就是各对在父表中的次序。因而可把配对看成固定位置上的交换，把左右分流看成固定的坐标置换。先把叶端的固定置换并入矩阵。逆序跨过每个未决交换 $S_0$ 时，以
$$
 A\longleftarrow (A+S_0^{\mathsf T}A S_0)/2
$$
代替原矩阵，恰好平均该方向。反向时保存所涉及两行的差，正向选方向时便能由当前均值和两种费用的差恢复两个条件均值。对角项的核都是 $K(0)$，被交换的两点之间的核也不变。只需计算这两点与其余各点的交叉项。每步 $O(H)$ 次算术运算。矩阵建立后，每包 $O(H\log H)$ 个选择合计只需 $O(H^2\log H)$ 次运算。这里按实数算术计数，未估计数值比较所需的精度。见[条件均值实验](3-11-root-order.md#choice)。

## 四　哪些增长速度还容许原权重有界

在 $B\le H^{1-\epsilon}$、固定 $\epsilon>0$ 和充分大的 $H$ 下，[下界](3-12-root-order-lower.md#main)与 (1) 合并为
$$
 \inf_{\text{各包排列}}\mathcal B_\perp\asymp_\epsilon\sqrt p\log H .
\tag{5}
$$
对一个绕数，若 $p\asymp1/(\sigma H_i)$，其中 $H_i=\log_2 G_i$，则非倍数部分有界的临界量是 $\log H/\sqrt{\sigma H_i}$。这里的 $H$ 是扩张倍数，$H_i$ 才是旧周期的对数。例如 $\sigma=o(H_i)$ 时，若一跳取 $H\ge G_i^\epsilon$，这笔费用发散。只添固定个相邻筛孔时，下一节给出费用趋零的实例。还必须核对倍数阶和普通列。

[此前的单位步长排列](3-12-shared-denominator-budget.md#main)给出 $O(\sqrt p\log^3(2H))$ 的上界。式 (5) 允许任意包内置换，未断言所有线性步长都达不到这一阶。

[§12.539　递归分根](3-12-root-order-tree.md#main) · [§12.541　实际接收端](3-12-root-order-sieve.md#main)
