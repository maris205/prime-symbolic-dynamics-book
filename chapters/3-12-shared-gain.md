# 第十二章 §12.269　共享的移动频带确实给出负交叉项

<a id="main"></a>

## 一　固定角平移的联合分布，只改变空间耦合

保留[§12.268 的三套规则](3-12-shared-control.md#main)。记 $T=\log_2(Nm^2)$，$J_r(x)$ 为[§12.266 式 (3)](3-12-shared-edge.md#main)中的实部。它只依赖 $r\bmod4$，按周期延拓到全体整数。

**定理 12.548（临界振幅下的共享收益）。** 有
$$
 \boxed{\displaystyle
 \frac{\mathscr V_R^0-\mathscr V_R^1}{N}=\mathcal H(T)+o(1),}
\tag{1}
$$
其中
$$
\begin{aligned}
 r_*&=\left\lfloor T+\tfrac12\log_2(ctx/2)\right\rfloor,\qquad
 L(x)=(1-4|x-1|)_+,\\
 \mathcal H(T)&=\frac{\sqrt c}{16\cdot2^{3/2}\pi^2}
 \int_{3/4}^{5/4} x^{-3/2}L(x)
 \int_1^2 \sqrt t\,J_{r_*}(x)\,dt\,dx .
\end{aligned}
\tag{2}
$$
$\mathcal H$ 连续，四是一个周期，并且 $\inf_T\mathcal H(T)>0$。首项可以全部归于分母为共享素数 $b$ 的非整数频带。这里相减的是两套完整计数的方差，单列分布和两列的角平移联合分布都保持不变。

<a id="selection"></a>

## 二　联合密度选出了哪些波

**证明。** 使用[角阶关系](3-12-shared-control.md#ordinary) $(k,j)=(h,2j')$ 和 $(k',j')=(2h,j')$。左列乘右列的共轭，公共角符号为 $\sigma$ 时，角平移因子为 $e(\sigma hT_0)$。把密度差写为
$$
 -\tfrac12 K_{D_b}(T_0)
 \left[\exp(\mathrm i\phi_r)e(h_0 T_0+W)
       +\exp(-\mathrm i\phi_r)e(-h_0 T_0-W)\right].
$$
因为 $h_0=b^3>D_b$，正角符号只留第二项，负角符号只留第一项，角阶权重同为
$$
 \widehat K_{D_b}(h-h_0)=(1-|h-h_0|/D_b)_+ .
$$
空间平移的积分进一步要求正角支的两个真实空间阶为 $2,1$，负角支为 $-2,-1$。由[分读公式](3-12-shared-parity.md#coeff)，右侧格点指标分别为
$$
 j'=2+bn\quad(n\ge0),\qquad j'=-2+bn\quad(n\ge1).
\tag{3}
$$
这里允许奇数 $n$。左列为奇地址，符号为 $(-1)^{(4\sigma-2j')/b}=1$；右列是偶地址，符号恒为一。

先去掉 $n\ge1$ 的全部项。它们有 $\delta=h j'/b\asymp hn$，且 $h\asymp m^3$。每个 $h,n,t$ 只可能有有界多个层，因为地址为 $\asymp N\sqrt{h/n}$。系数有界，故这些项的归一化贡献至多为
$$
 C\sum_{h\asymp m^3}h^{-3/2}\sum_{n\ge1}n^{-3/2}
 =O(m^{-3/2}).
$$

<a id="limit"></a>

## 三　保留下来的第一项没有反向同量误差

只余正角符号 $j'=2$。此时
$$
 \delta=2h/b,\quad w=N\sqrt{cthb/2},\quad w'=2w.
$$
左右两列在相同相对位置 $u$ 读取 $2P_r(u)$ 和 $2P_r(u)$。两条慢相位精确抵消，格点因子之比为 $e(-1/(2b))=1+o(1)$。$\alpha<1/3$ 保证[宽度修正](3-12-joint-poisson.md#width)为 $o(1)$，因为截断内各个额外因子均为 $N^{o(1)}$。

令 $x=h/m^3$。左、右两条波的实际振幅倍率分别为 $h/(4b^3)=x/4+o(1)$ 与 $2h/(4p_{r+1}^3)=x/2+o(1)$。乘积对 $V$ 平均再取指定实部，便给出 $J_r(x)+o(1)$。在 $\mathscr V_R^1-\mathscr V_R^0$ 中，模方交叉系数二、每列振幅的 $1/4$、密度差中的 $-1/2$ 合计为 $-1/16$。此处只有正角支留下首项，不能再乘二。

候选 $r$ 与 $T$ 相差有界。$w/(Nm^2)=\sqrt{ctx/2}(1+o(1))$。按[移动极限的换层估计](3-12-mobile-limit.md#proof)，对每个 $h$ 只需删去长度一致为 $o(1)$ 的高度集，其余高度唯一选出 $r_*$。在这个范围
$$
 \widehat K_{D_b}(h-h_0)=L(x)+o(1),\qquad
 (2h/b)^{-3/2}=2^{-3/2}m^{-3} x^{-3/2}(1+o(1)).
$$
$h$ 的步长一对应 $x$ 的步长 $m^{-3}$。换层点数和各段导数有统一上界，故 Riemann 和给出 (1)–(2)。如要删去落回整数频带的项，只需去掉 $b\mid h$ 的情形。候选层数有界，至多删 $O(m^2)$ 项，每项权重 $O(m^{-3})$，合计 $o(1)$。

层号增加四不改变 $J_r$。换层边界零测，支配收敛给出连续性。[式 (5) 的正下界](3-12-shared-edge.md#positive)给出 $J_r(x)>.006(x/4)^2$，因此每个相位都有同一严格正下界。$\square$

[§12.268　角度对照](3-12-shared-control.md#main) · [§12.270　完整收益的比例](3-12-shared-law.md#main) · [§11.45　极限积分](3-11-shared.md#gain)
