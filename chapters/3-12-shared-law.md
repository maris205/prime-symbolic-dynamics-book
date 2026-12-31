# 第十二章 §12.270　保留了多少负相关，离四次根还有多远

<a id="main"></a>

## 一　把收益放回完整计数

使用[§12.268 的三套分布](3-12-shared-control.md#main)。固定 $\alpha=1/(D+1)$，$D\ge3$ 为整数。记 $z=\log_2N,\ T=\log_2(Nm^2)$，以及 $n_r=1+\mathbf1_{D\mid r}$，$G_D$ 为[既有的移动能量积分](3-12-mobile-limit.md#main)。定义
$$
\begin{aligned}
 r(z,t,k,n)&=\left\lfloor z+\tfrac12\log_2(2ctk/n)\right\rfloor,\\
 A_D(z)&=\frac{\sqrt c}{\sqrt2\,\pi^2}
 \sum_{k,n\ge1}(kn)^{-3/2}\int_1^2\sqrt t\,n_{r(z,t,k,n)}\,dt.
\end{aligned}
$$

**定理 12.549（完整方差的比较）。** 在上述日程下，
$$
\begin{aligned}
 \mathscr V_R^{\rm ind}/N
   &= A_D(z)+\tfrac14G_D(T+1)+o(1),\\
 \mathscr V_R^1/N
   &= A_D(z)+\tfrac14G_D(T+1)-C_{\rm ang}-\mathcal H(T)+o(1).
\end{aligned}
\tag{1}
$$
对每个充分大的实数高度窗，
$$
 \boxed{\displaystyle
 .015<\frac{\mathscr V_R^{\rm ind}-\mathscr V_R^1}
               {\mathscr V_R^{\rm ind}}<.037 .}
\tag{2}
$$
式 (2) 是两种耦合合在一起相对独立平移的方差降幅。只开关空间耦合时，额外降幅的分子为 $N\mathcal H(T)+o(N)$。三种日程的均方根都是 $R^{1/4}$ 量级。

对同一套日程和所有充分大的窗，空间耦合在总降幅中的占比还满足
$$
 0<\frac{\mathscr V_R^0-\mathscr V_R^1}
          {\mathscr V_R^{\rm ind}-\mathscr V_R^1}<.001 .
\tag{3}
$$
这个比例把已由角度配对获得的收益扣除后再比较，分母是两种耦合带来的总收益。

<a id="diagonal"></a>

## 二　独立日程的两个主项

**证明。** 在独立日程下，不同列的交叉项对角平移平均后为零。同列不同角阶在 $U$ 上正交，给定 $\delta$、列与 $k$，$j$ 唯一。可直接按[§12.267 式 (2)](3-12-shared-parity.md#coeff)取每一项的模方。空间平移平均也使不同的折回阶正交。

先取 $j=bn$，其中 $b$ 为该列使用的素数。此时 $\delta=kn/2$。固定 $k,n$ 时，只有真实空间零阶在极限中留下，每列有两个角符号、每个系数模趋于 $1/4$，所以一列的合计是 $1/8$。每物理块有两列，地址为 $N\sqrt{2ctk/n}$。乘 $(kn/2)^{-3/2}$ 得到 $A_D(z)$ 中的因子 $1/\sqrt2$。高阶项由 $(kn)^{-3/2}$ 一致控制。

对 $b\nmid j$，用[移动部分的平方和界](3-12-shared-parity.md#floor)将 $x=k/m^3$ 限在固定正紧区间、$j$ 限于有限个值。令这两个截断逐次扩大即可恢复全部能量，尾界与[§12.258 式 (3)](3-12-mobile-split.md#moving)相同。此时若 $j$ 为奇数，$2v\equiv j\bmod b$ 要求 $|v|\ge(b-j)/2$，因为倍率有界，空间 Fourier 系数快速衰减。若 $j=2l$，只留下 $v=l$。每列合计给出 $W_{l_r,l}(x/4)/16$，两列给出 $W_{l_r,l}(x/4)/8$。两列所读素数之比趋于一，除去换层边界附近高度集后，层号都是
$$
 \left\lfloor T+\tfrac12\log_2(ctx/l)\right\rfloor .
$$
按[§12.261 的 Riemann 和](3-12-mobile-limit.md#proof)，先得到与 $G_D$ 相同的积分，前因子减半，$W$ 的自变量换成 $x/4$。再作 $y=x/4$，由 $x^{-3/2}dx=y^{-3/2}dy/2$，层号中的 $T$ 换成 $T+1$，于是移动部分为 $G_D(T+1)/4$。这证明第一行。第二行代入[角度收益](3-12-shared-control.md#ordinary)和[共享收益](3-12-shared-gain.md#main)。

<a id="bounds"></a>

## 三　不依赖有限网格的百分比界

令 $C_*=\sqrt c I_t/\pi^2,\ Z=\sum_{n\ge1}n^{-3/2}>5/2$，最后的不等式用前两项与从三到无穷的积分下界。由 $1\le n_r\le2$，
$$
 \frac{Z^2}{\sqrt2}\le A_D(z)/C_*\le\sqrt2 Z^2.
$$
对 $G_D(T+1)/4$，用 $W_{l,j}(y)\le\min(1,y^2)$ 和 $\int_0^\infty y^{-3/2}\min(1,y^2)\,dy=8/3$，得
$$
 0\le G_D(T+1)/(4C_*)\le 2 Z/3 .
$$
又因非零频率系数 $|C_{l,V,j}(y)|\le y\sqrt{.18625}$，有 $|J_r(x)|\le .18625 x^2/8$。用 $\int L(x)\,dx=1/4$，
$$
 0<\mathcal H(T)/C_*
 \le \frac{.18625\sqrt{5/4}}{8\cdot16\cdot 2^{3/2}\cdot4}<.00015 .
$$
写 $a_*=2^{-7/2}(1-2^{-1/2})$。式 (1) 的方差降幅在忽略 $o(1)$ 后夹在
$$
 \frac{a_*}{\sqrt2+2/(3Z)}
 \quad\text{与}\quad
 \sqrt2\left(a_*+\frac{.00015}{Z^2}\right)
$$
之间。左端严格大于 $.015$，右端严格小于 $.037$，均有固定余量，得到 (2)。又由 $\inf_T\mathcal H(T)>0$ 和上面的估计，(3) 的比值一致为正，且至多为
$$
 \frac{\mathcal H(T)}{C_{\rm ang}}+o(1)
 \le\frac{.00015}{a_*(5/2)^2}+o(1)<.001 .
$$
这证明了第三个不等式。$\square$

<a id="scope"></a>

## 四　下一步要放开什么

直接按乘积周期转动时，主要波动留在只有本层能读取的频带。按奇偶分读以后，新旧孔的共享波确实给出了持续负交叉项，且可以从普通角度配对中单独测出。但本组仍把不同相邻层对的额外平移取成独立输入。因此[§12.267 的右列第一角阶](3-12-shared-parity.md#floor)只有一个可能的伙伴，那个伙伴又位于更早的层，地址不允许它进入。

如果同层的奇、偶两列也复用同一份筛除记录，会怎样？[下一节](3-12-shared-memory.md#main)解除全部平移之间的独立性，单独检验固定绕数的影响。这里的结论都针对所定义的谱计数窗均方，不能直接推到黎曼零点上。

[§12.267　分读下界](3-12-shared-parity.md#floor) · [§12.269　共享项](3-12-shared-gain.md#main) · [§11.45　实验](3-11-shared.md#figure) · [§12.271　任意平移记忆](3-12-shared-memory.md#main)
