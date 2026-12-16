# 第十二章 §12.85　从有限角格直接估计谱计数的面积

[上一节](3-12-interval-cancellation.md#order)先令高度趋于无穷，再增大窗口。如果要覆盖整个立方间隔，两者必须一起增大。本节从有限角格重新计算。关键是先对每行计数积分，再比较同一父格的两行。一个高度上相差一条谱线的两行，积分后的共同部分可能很大，但在交换的增量中会相消。

<a id="energy"></a>

## 一　交换两行使面积改变多少

沿用[§12.80 的记号](3-12-interval-feedback.md#setup)。先只设 $m_n$ 正、非降，$m_n=2n+O(1)$，$m_n\gg n$，$\nu>0$。对实数 $R\ge2$，记 $r(t)=\sqrt{t^2+\nu^2}$，置
$$
\begin{aligned}
Y_n(R,u)&=\int_0^R g_n(x,u)\,dx
 =\sum_{l\in\mathbb Z}\big(R-m_n r(l+u/2)\big)_+,\\
P(R)&=\sum_n\big(Y_n(R,\beta_n)-\langle Y_n(R,\cdot)\rangle_M\big).
\end{aligned}
\tag{1}
$$
$P(R)$ 先减去逐行中点平均。只有 $n\ll R$ 的行可能非零。下文以 $M\le n<2M$ 表示顶层块，$D=2d$ 表示本层的位置块长度。父格 $A$ 是把 $[0,1]$ 等分为 $d$ 份得到的角区间。$h_{n,A}$ 是该行在父格的左右两半内分别取最终中点平均后，左减右的一半。

[每族](3-12-anticorrelation-sieve.md#rule)的两行 $i,k$ 从同一位置块 $I$ 的两半各取一行。它们在同一父格中，分别去往不同子格。交换位的系数为 $h_{i,A}-h_{k,A}$ 或其相反数，记作 $f_F$。每个 $I$ 恰用每个父格一次，先前的选择只影响其中是哪两行。

**引理 12.242（面积的交换系数）。** 对所有历史和每个 $M,D$ 一致有
$$
\begin{aligned}
\operatorname{osc}_{0\le u\le1}Y_n(R,u)&\ll M,\qquad |f_F|\ll\sqrt R,\\
\sum_{F\text{ 属于 }M,D} f_F^2
&\ll M+\min\left(\frac{DR^2}{M},\frac{MR}{D}\right).
\end{aligned}
\tag{2}
$$
每个 $M$ 合计 $O(R^{3/2})$，全表合计 $O(R^{3/2}\log R)$。若把任意两族合用一个符号，其系数为带符号的和，最大模至多加倍，平方和也至多加倍。

**证明第一步，哪些导数会相消。** 对几乎所有 $0<u<1$，
$$
\partial_u Y_n(R,u)=
-\frac{m_n}{2}
\sum_{|2l+u|<L_n(R)} r'(l+u/2),\qquad
r'(t)=t/\sqrt{t^2+\nu^2}.
\tag{3}
$$
按 $l=0,-1,1,-2,2,\ldots$ 排列，求和取这一列的一个前缀。符号交替，绝对值递增且不超过一。倒序配对可知前缀和的绝对值至多为末项的绝对值。由此得到第一行的极差界。各行是有限个 Lipschitz 函数之和，积分导数即可恢复变化量。

在位置块 $I$ 中写
$$
L_+=\max_{n\in I}L_n(R),\quad L_-=\min_{n\in I}L_n(R),
\quad\delta_I=L_+-L_-,\quad b_I=\min(1,L_+).
$$
令 $J_I$ 为使至少一个 $|2l+u|$ 落入 $[L_-,L_+]$ 的角度集。各 $|2l+u|$ 在 $0<u<1$ 上的像恰好逐段铺满正半轴，忽略整数端点，故 $|J_I|\le\delta_I$。若 $u\notin J_I$，两行的前缀相同，只差前面的速度因子，$|m_i-m_k|\ll D$。即使前缀不同，(3) 中每个前缀和的模也至多为 $C_\nu b_I$。于是
$$
|\partial_u(Y_i-Y_k)|\ll D+M b_I\mathbf1_{J_I}(u),\qquad
|f_F|\ll D/d+M b_I |A\cap J_I|.
\tag{4}
$$
后式只用半差不超过父格上的振幅，对有限中点平均直接成立。

**第二步，截止位置附近保留小因子。** 非增性和 $m_n\asymp M$ 给出
$$
\sum_{I\subset[M,2M)}\delta_I\ll R/M,\qquad
b_I\delta_I\ll DR/M^2 .
\tag{5}
$$
第一式对互不相交的位置块求总变差。为证第二式，当 $M\le c_0 R$ 且 $c_0$ 足够小时，$L_n(R)\asymp R/M$，对速度求导得 $\delta_I\ll DR/M^2$。其余非零块满足 $M\asymp R$。此时改看平方，利用正部函数的 Lipschitz 界，
$$
b_I\delta_I\le L_+\delta_I\le L_+^2-L_-^2
\ll DR^2/M^3\ll DR/M^2 .
$$
这就是 (3) 中保留 $r'$ 的作用。若在接近截止时把它直接放大到一，平方根的导数会使最大系数估计变差。

由 (4)–(5) 及 $|A\cap J_I|\le1/d$，
$$
|f_F|\ll 1+\min(DR/M,M/D)\ll\sqrt R .
\tag{6}
$$
对一个 $I$ 的 $d$ 个父格，交集长度之和至多 $\delta_I$，每项至多 $\min(\delta_I,1/d)$。因此
$$
\sum_{F\text{ 属于 }I} f_F^2
\ll D+M^2 b_I^2\min(\delta_I^2,\delta_I/d).
\tag{7}
$$
分别用 $\sum_I (b_I\delta_I)^2\le\max_I(b_I\delta_I)\sum_I\delta_I$ 和 $\sum_I b_I^2\delta_I/d\le\sum_I\delta_I/d$ 即得 (2)。对二的幂 $D$ 在 $M/\sqrt R$ 两侧作几何求和，两项的较小者合计 $O(R^{3/2})$。另外 $M\log(2M)\ll R^{3/2}$。最后只有 $O(\log R)$ 个顶层块。合用符号的说法由 $(v\pm w)^2\le2(v^2+w^2)$ 得到。$\square$

<a id="area"></a>

## 二　每个移动窗口上的确定性估计

回到[实际谱的误差 $E$](3-12-interval-feedback.md#setup)。以下取 $X$ 充分大，$X\le a<b\le 3X$，$h=b-a$。

**定理 12.243（增加面积测试）。** 固定任意孔位，包括自然原点。可以在[定理 12.232](3-12-interval-feedback.md#uniform)的反馈选择中保留全部原有保证，同时使
$$
\boxed{\quad
\left|\int_a^b E(x)\,dx\right|
\ll (X^{3/4}+h)\log X .
\quad}
\tag{8}
$$
这是同一算子对所有实数端点的估计。特别地，长度 $h\asymp X^{2/3}$ 的任意移动窗口上，
$$
\left|\frac1h\int_a^b E(x)\,dx\right|\ll X^{1/12}\log X .
\tag{9}
$$
长度至少 $X^{3/4}$ 时右端可改为 $O(\log X)$。

**证明。** 在 §12.80 的区间表和原有优先表外，对每个整数 $R\ge2$ 增加一张普通表 (1)，第一次满足 $R\le 2^{U^2}$ 时加入。先取 $\lambda_R=c_1 R^{-3/4}$，$c_1>0$ 为足够小的常数。令 $D_R$ 为加入后各层总面积改变量的累计，$A_R$ 为各层合用符号后的系数平方和的累计。为每个方向 $\zeta=\pm1$ 加入
$$
R^{-2}\exp\big(\zeta\lambda_R D_R-4\lambda_R^2 A_R\big).
\tag{10}
$$
在一层内，把面积变化写为 $\sum_i f_i x_i$。由 (2)，$|\lambda_R f_i|\le1/16$。[引理 12.225 式 (4)](3-12-anticorrelation-feedback.md#rounding)的第一类权取 (10) 旧值乘以 $\exp(-4\lambda_R^2\sum_i f_i^2)$。这样每一步恰好支付了这一项的舍入代价。仍在每层使**合并后的总势**最小，新增的全部初值至多 $2\sum_{R\ge2} R^{-2}$。由 (2) 及 (10) 得
$$
|D_R|\ll\lambda_R^{-1}\log R+\lambda_R R^{3/2}\log R
\ll R^{3/4}\log R .
$$
加入前遗漏的行号为 $O(\log R)$，按 (2) 中的极差逐行计至多损失 $O(\log^2 R)$。从而
$$
|P(R)|\ll R^{3/4}\log R\qquad(R\ge2\text{ 为整数}).
\tag{11}
$$

当 $a,b$ 为整数时，先作差 $P(b)-P(a)$，它恰是该窗口内参考计数减中点平均的积分。再用[§12.80 式 (6)、(8)](3-12-interval-feedback.md#uniform)在窗口内逐点把中点均值换成主部、把参考计数换成实际计数，合计代价 $O(h\log X)$。这一步只在 $[a,b]$ 内积分。若端点非整数，向外扩到整数端点，由该节式 (7) 取左端为零可得 $|E(x)|\ll\sqrt X\log X$，故多出的两小段均可吸收。除以 $h$ 得 (9)。$\square$

<a id="haar"></a>

## 三　只从多重筛除读取角度时

**定理 12.244（纯筛孔的面积上界）。** 使用[§12.73 的四重命中规则](3-12-anticorrelation-sieve.md#rule)，不使用任何计数反馈。对 Haar 几乎每组孔位，(8)–(9) 也同时适用于同一个实际算子的所有充分大窗口。

**证明。** 在固定速度的公平交换下，容许只保留任意一部分完整顶层块。此时用 $P_{\mathcal B}(R)$ 表示 (1) 中保留部分的和。给定上一层，在本层有独立公平符号，$\cosh z\le e^{z^2/2}$。设 $S$ 为逐层累计的面积增量，$A$ 为累计的系数平方和，则 $\exp(\lambda S-\lambda^2 A/2)$ 的条件期望每步不增。由 (2)，对全部实数 $R\ge2$ 和 $v>0$，
$$
\Pr_0\big(|P_{\mathcal B}(R)|>v\big)
\le2\exp\left(-\frac{c_2 v^2}{R^{3/2}\log R}\right).
\tag{12}
$$
这里 $S$ 的终值就是 $P_{\mathcal B}(R)$，平方和的界对每条选择路径成立。

取二的幂 $T$，只考虑 $[T,8T]$ 附近的高度。置 $Q=16T$，按[§12.75 式 (9)–(10)](3-12-anticorrelation-limit.md#actual)把速度截到 $p\le Q$，保持各角不动。存在固定整数 $C>0$，使 $T-1\le x\le8T+1$ 时
$$
N_Q^0(x-C)\le\mathcal N_H(\kappa x)\le N_Q^0(x+C).
\tag{13}
$$
给定 $p\le Q$ 的孔位，速度已固定。在 $M\ge M_0$ 的块上，$M_0$ 为不小于 $Q^{1/4}$ 的最小二次幂，按[引理 12.214](3-12-anticorrelation-sieve.md#law)可对 (12) 乘上一致的 $1+o(1)$。取 $v=C_3T^{3/4}\log T$，$C_3$ 充分大，对 $T/2\le R\le 10T$ 内所有整数取并，失败概率为 $O(T^{-2})$。未用概率比较的小块，按 (2) 的行极差直接加总，只有 $O(M_0^2)=O(\sqrt T)$。对 $T$ 求和，故几乎处处对所有充分大的 $T$，截层参考谱的全部整数端点均满足上述面积界。

现在对整数端点的窗口积分 (13)，在上下界中分别平移两个端点。全体行的中点均值为 $\mathcal M(x)+O(\log T)$，此处对截层一致，见[§12.75 式 (11) 后的说明](3-12-anticorrelation-limit.md#actual)。主部平移 $\pm C$ 也只改动 $O(\log T)$。因此两边各自只需再付 $O(h\log T)$。对实际误差用[定理 12.219 式 (6)](3-12-anticorrelation-limit.md#actual)移回实端点，代价 $O(T^{1/4}\log T)$。最后取 $T\le X<2T$ 即得 (8)–(9)。$\square$

**这能说明什么？** 对几乎每张筛图，纯筛孔选角已能使长窗内正负波动抵消，逐点计数仍有[四次根量级的波动](3-12-anticorrelation-limit.md#fluctuations)。换成反馈规则，将 (8) 与增量界合并，对一点只能得到
$$
|E(x)|\ll\left(1+\sqrt h+X^{3/4}/h\right)\log X
$$
其中 $1\le h\le X$，$X\le x\le2X$。两项在 $h\asymp\sqrt X$ 平衡，正好又是四次根。两条路线接下来分别考察能否在指定端点上继续压低面积，以及纯筛孔的整段面积通常有多大。

[§12.84　负相关的零面积](3-12-interval-cancellation.md#zero) · [§12.86　优先控制立方端点的面积](3-12-interval-priority.md#priority) · [§12.87　增长窗口上的极限](3-12-interval-long.md#long)
