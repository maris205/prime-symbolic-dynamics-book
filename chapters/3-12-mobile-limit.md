# 第十二章 §12.261　按移动角阶重整化

<a id="main"></a>

## 一　选择一套可求极限的非自治日程

[上一节](3-12-mobile-threshold.md#main)允许所有绕数。这里固定一套简单日程，以便计算方差的首项。设
$$
 \alpha=1/(D+1),\quad D\ge3\ \text{为整数},\quad
 \epsilon_r=M_r^{-s},\quad s>0.
$$
每层的第一块取 $q_B=1$，重复层的第二块取 $q_B=2$，取 $m_B=\eta_B=0$。保留[原双谐波、探针和分余数端部表](3-12-mobile-rule.md#model)。这是一个利用两个公共角频率分开层内交叉项的例子。由 $r=b-\lfloor b/(D+1)\rfloor$，充分大时第 $r$ 层的物理块数为
$$
 n_r=1+\mathbf1_{D\mid r}.
$$
将 $n_r$ 与探针命中数 $l_r=(1,0,2,0)_{r\bmod4}$ 周期延拓到全部整数，令 $P=\operatorname{lcm}(D,4)$。取
$$
 K_0=m^s,\qquad T=\log_2(N\sqrt{mK_0}),\qquad
 W_{l,j}(x)=\int_0^1
 (|C_{l,V,j}(x)|^2+|C_{l,V,-j}(x)|^2)\,dV .
$$
这里 $x$ 是连续化的角阶 $k/K_0$，$C$ 见[§12.257](3-12-mobile-rational.md#main)。

**定理 12.540（对数周期的移动能量）。** 定义
$$
\begin{aligned}
 r(T,t,x,j)&=\left\lfloor T+\tfrac12\log_2(ct x/j)\right\rfloor,\\
 G_D(T)&=\frac{\sqrt c}{4\pi^2}
 \sum_{j\ge1}j^{-3/2}\int_0^\infty x^{-3/2}
 \int_1^2\sqrt t\, n_r W_{l_r,j}(x)\,dt\,dx .
\end{aligned}
\tag{1}
$$
第二行的 $r$ 取第一行的值。$G_D$ 连续、严格为正，$P$ 是它的一个周期。则
$$
 \boxed{\displaystyle
 \mathcal D_R=m^{(3-s)/2}\big(G_D(T)+o(1)\big).}
\tag{2}
$$
特别地，对 $0<s<3$，$\mathscr V_R/(N m^{(3-s)/2})=G_D(T)+o(1)$。在 $s=3$，完整计数还要加上[整数频带的主项](3-12-mobile-split.md#integer)。这是方差的极限公式，应先将各频带的方差相加，再对结果开平方。

<a id="proof"></a>

## 二　为什么可以逐角阶求和

**证明。** 非整数频带 $\delta$ 的分母锁定一层。相同 $\delta,t$ 上，各候选角阶 $k$ 满足
$$
 X\le kN\sqrt{ct/\delta}<2X .
$$
任意两个候选角阶的比严格小于二，故第一块的 $k$ 与第二块的 $2k'$ 不会相等。不同项在 $U$ 上全部正交。因而在[式 (5) 的非整数部分](3-12-mobile-rational.md#main)，每个 $(r,k,j)$ 贡献的系数平方平均恰为
$$
 \frac{n_r}4\int_0^1
 (|D_{B,k,j}(w_k/X)|^2+|D_{B,k,-j}(w_k/X)|^2)\,dV .
$$
相位修正与格点符号均在取模方时消失。权重为 $M_r^{3/2}(kj)^{-3/2}$。

先固定 $0<a<b<\infty$ 和 $J_0$，只留 $aK_0\le k\le bK_0$、$j\le J_0$。由[§12.258 式 (3)](3-12-mobile-split.md#moving)，在归一化后可把所删能量控制到任意小。现在 $x=k/K_0$，有
$$
 M_r/m\to1,\qquad k\epsilon_r=x+o(1),\qquad
 \log_2 w_k=T+\tfrac12\log_2(ct x/j)+o(1).
$$
误差在此截断内一致。候选 $r$ 与 $\lfloor T\rfloor$ 只差有界多个整数。若 $T+\tfrac12\log_2(ct x/j)$ 离整数超过上述误差，则只有 (1) 第一行给出的层活跃。对每个 $x,j$，其余高度的总长度一致为 $o(1)$，因为对 $t$ 的导数有正下界。

固定的 $j$ 最终小于每个候选素数。要保证 $\delta$ 非整数，只须删去候选 $M_r$ 的倍数 $k$，共 $O(K_0/m+1)=o(K_0)$ 个。按[余数展开](3-12-mobile-rational.md#main)，保留的双支平方平均一致趋于 $W_{l_r,j}(x)$，空间慢变相位只留下模一因子。再用
$$
 \frac{M_r^{3/2} k^{-3/2}}{m^{(3-s)/2}}
 =\frac{1+o(1)}{K_0}\,x^{-3/2}
$$
得到 (1) 在所选截断内的 Riemann 和。

对固定 $t,j$，紧区间 $[a,b]$ 内换层点数有统一上界，各段的一阶导数也一致有界，故 Riemann 和误差对变化中的 $T$ 一致趋零。最后用 $W_{l,j}(x)\ll\min(1,x^2)$ 同时控制积分两端与 $j$ 尾。由支配收敛，$G_D$ 对 $T$ 连续，层号平移 $P$ 给出周期。取 $j=1$、$1/2\le x\le1$，[第一频率的单支正下界](3-12-dual-escape.md#coefficient)给出严格正性。$\square$

<a id="interpret"></a>

## 三　重整化改变了哪两个变量

在 (1) 中，$k$ 除以 $m^s$ 变成连续变量 $x$，而高度尺度由 $N$ 改成 $N m^{(1+s)/2}$。旧探针的周期四和重复层的周期 $D$ 仍留在取整函数中。若把每层的命中数和重数都替换成平均数，就会提前删去这一依赖。下一节证明至少有一组日程确实保留非恒定的周期变化。

[§12.260　全窗下界](3-12-mobile-threshold.md#all) · [§12.262　非恒定性](3-12-mobile-orbit.md#main) · [§11.44　积分实算](3-11-mobile.md#limit)
