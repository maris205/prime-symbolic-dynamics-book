# 第十二章 §12.375　删去回路的一条支路后还能恢复多少

<a id="main"></a>

## 一　只在第一谐波做消融

对第一谐波，分母 $1,2,3,6$ 有两条包含路径 $1\to2\to6$ 与 $1\to3\to6$。它们组成一个菱形。取 Möbius 符号时，
$$
 1-\mathbf1_{2\mid m}-\mathbf1_{3\mid m}+\mathbf1_{6\mid m}
 =\mathbf1_{(m,6)=1}.
$$
这是[整数恒等式](../lean/MixedNetwork.lean)。本文的回路指频率交叠图中的闭路，没有假设物理时间可以倒流。最优表在有限 $D$ 上的系数一般不等于这些符号。

**命题 12.657（删项与重新优化）。** 其余 $n>1$ 的设计不变。令第一阶 $\lambda_{6,1}=0$，保留所有其他系数，记为 $\mathrm{del}$。若在这个约束下重新优化全部第一阶系数，记为 $\mathrm{fit}$。则
$$
 \begin{aligned}
 V_*^{\rm del}&\sim C_c X_0/6,\\
 V_*^{\rm fit}&\sim \frac{C_c X_0}{\log D}
                         \left(\zeta(4)+\frac1{11}\right).
 \end{aligned}
\tag{1}
$$
这里关掉的是分母六参与第一谐波的系数，物理表里它还能参与其他倍角。

<a id="projection"></a>

## 二　一个二维投影

**证明。** 在[反演坐标](3-12-mixed-network-weights.md#main)中写
$$
 u_e=\mu(e),\qquad v_e=6\mathbf1_{6\mid e}\mu(e/6)
$$
（未整除时 $v_e=0$），定义 $\langle u,v\rangle=\sum_{e\le D}u_e v_e/\varphi(e)$。记 $G=\langle u,u\rangle$，$J=\langle u,v\rangle$，$H=\langle v,v\rangle$。两条约束为 $\sum_e u_e x_e=1$ 及 $\sum_e v_e x_e=0$。全网最优权 $\lambda^*_{6,1}=J/G$。按[精确差值公式](3-12-mixed-network-weights.md#example)，删项后的第一阶代价为 $1/G+(J/G)^2/6$。重新优化时，将 $u$ 投影到 $v$ 的正交补，得到
$$
 Q_1^{\rm fit}=\frac1{G-J^2/H},\qquad
 x_e^{\rm fit}=\frac{u_e-(J/H)v_e}{\varphi(e)(G-J^2/H)} .
\tag{2}
$$
允许所有 $C\le D$，包括含平方因子的支路。因为 $v_1=0,u_1=1$，分母严格为正。

令 $T(X)=\sum_{k\le X,\,(k,6)=1}\mu^2(k)/\varphi(k)$。按[卷积证明](3-12-mixed-network-constant.md#main)，只需把素数二和三的局部因子各改为 $1-1/p$，故 $T(X)\sim(\log X)/3$。于是
$$
 J=3T(D/6)\sim\log D,\qquad
 H=18\sum_{a\mid6}\frac{T(D/(6a))}{a}\sim12\log D.
$$
第二式将平方自由的 $k=e/6$ 写成 $a$ 乘一个与六互素的数。连同 $G\sim\log D$ 可得 $Q_1^{\rm del}\to1/6$ 和 $Q_1^{\rm fit}\sim12/(11\log D)$。由 (2)，$|x_e^{\rm fit}|\ll1/\log D$，反演后各系数 $O(D/\log D)$，充分大时符合[返回规则](3-12-mixed-network-schedule.md#main)。加回其他谐波并用[完整谱公式](3-12-mixed-network-rule.md#main)，即得 (1)。$\square$

在冻结其余系数时，回路的一条支路足以改变主项量级。重新设计后，其他支路恢复了对数收益，但极限常数仍然上升。

[§12.374　完整求和](3-12-mixed-network-total.md#main) · [§12.376　改变相位宽度](3-12-mixed-network-width.md#main) · [§11.54　数值对照](3-11-mixed-network.md#figure)
