# 第十二章 §12.87　整段立方间隔的极限分布

[§12.84 式 (10)](3-12-interval-cancellation.md#order)先固定放大后的窗长 $T$，令高度 $X$ 趋于无穷，再令 $T$ 增长。一个完整立方间隔的 $T$ 约为 $3X^{1/6}$。直接把这个值代入迭代极限缺少依据。下面改用[§12.85 的面积系数](3-12-interval-area.md#energy)，证明这两个尺度确实可以一起增长。

本节只讨论[纯筛孔选角](3-12-anticorrelation-sieve.md#rule)。先在固定速度的公平交换模型上研究中心化面积，再对同一张筛图同时生成的速度和角度作条件比较。记
$$
\begin{aligned}
\sigma^2(X)&=K(0)\sqrt X\log_2 X,\qquad
B_X=\sqrt X\,\sigma(X),\\
K(0)&=\frac{16(5\sqrt2-6)}{225},\qquad
V_\infty=\frac{28+12\sqrt2}{49}.
\end{aligned}
\tag{1}
$$
$B_X$ 是将高度按 $\sqrt X$ 放大后，一次积分所用的归一化因子。$V_\infty$ 是[定理 12.241](3-12-interval-cancellation.md#window)得到的长窗积分方差极限。

<a id="ends"></a>

## 一　相隔足够远的两个面积端点

**引理 12.247（中心化原函数的协方差）。** 设 $P$ 如[§12.85 式 (1)](3-12-interval-area.md#energy)，用固定速度与独立公平交换。若 $Y/X\to1$，$(Y-X)/\sqrt X\to+\infty$，则
$$
\boxed{\quad
\frac{\operatorname{Cov}_0(P(X),P(Y))}{B_X^2}\longrightarrow0,\qquad
\frac{\operatorname{Var}_0 P(X)}{B_X^2}\longrightarrow\frac{V_\infty}{2}.
\quad}
\tag{2}
$$
结论对给定速度界和 $\nu$ 一致，允许速度列随 $X$ 改变，两个端点必须用同一列。

**证明第一步，只保留主要的块与层。** 对任意两张表逐层展开面积。每层给定过去时增量均值为零，不同层的乘积期望为零。同层各族符号独立，故协方差是各层 $\sum_F f_F(X)f_F(Y)$ 的期望之和，两张表中 $f_F$ 取同一个正方向。这里用的都是单族交换。

取 $0<\epsilon<1/4$、$L>1$，只保留
$$
X^{1/2+\epsilon}\le M\le X^{1-\epsilon},\qquad
L^{-1}\le d\sqrt X/M\le L,\qquad D=2d .
\tag{3}
$$
由[引理 12.242 式 (2)](3-12-interval-area.md#energy)，当 $M\le\sqrt X$ 时，对 $D$ 求和只取 $MR/D$ 那一项，连同 $M$ 项，再对所有这样的 $M$ 求和，总计 $O(X^{3/2})$，这里 $R=X$ 或 $Y$。其余 $M$ 中，(3) 范围以外至多 $O(1+\epsilon\log X)$ 个非零块，各花费 $O(X^{3/2})$。范围内但 $d$ 不合条件的层，每个 $M$ 合计 $O(X^{3/2}/L+M\log(2M))$，由两侧几何求和得到。用 $2|vw|\le v^2+w^2$，舍去部分对归一化协方差的贡献至多 $O(\epsilon+1/L)+o(1)$。

**第二步，一个父格能否同时碰到两处跳点。** 固定 (3) 中的 $M,D$。对每个位置块 $I$，在每个高度 $R=X,Y$ 都用[§12.85 式 (4)](3-12-interval-area.md#energy)的集合 $J_I(R)$。在此范围，
$$
\delta_I(R)\ll_L\sqrt X/M\ll_L1/d .
$$
因为 $J_I(R)$ 是把一段长度为 $\delta_I(R)$ 的区间按 $u=\operatorname{dist}(v,2\mathbb Z)$ 折回 $[0,1]$，它只触及 $O_L(1)$ 个父格。若某父格不触及，(4) 给出 $|f_F(R)|\ll1$。触及时仍有 $|f_F(R)|\ll\sqrt X$。

若同一父格触及两处集合，那么该块内**每个** $n$ 都满足
$$
\operatorname{dist}\big(f_Y(n)\pm f_X(n),2\mathbb Z\big)
\ll_L\sqrt X/M,\qquad f_R(s)=\sqrt{(R/s)^2-4\nu^2}
\tag{4}
$$
中的至少一种符号。确实，两个折回值相距至多 $1/d$。把各自的原值换成 $L_n(R)$ 的代价至多 $\delta_I(R)$，再把 $m_n/2$ 换成 $n$ 的代价是 $O(X/M^2)$。这正是[§12.78 式 (10)–(11)](3-12-interval-decorrelation.md#separation)的情形，满足 (4) 的行数为 $o(M)$。所以有这种父格的位置块只有 $o(M/D)=o(\sqrt X)$ 个。

两处都触及的乘积总和为 $o(\sqrt X)\,O_L(X)$。只触及一处的每块至多 $O_L(1)$ 项，每项 $O(\sqrt X)$，合计 $O_L(X)$。其余合计 $O(M)$。这些界对所有交换历史一致。本层贡献因而为 $o(X^{3/2})$，每个 $M$ 保留 $O_L(1)$ 层。先令 $X\to\infty$，再令 $\epsilon\downarrow0$、$L\to\infty$，证明 (2) 第一式。

**第三步，三个端点确定一个端点的方差。** 对固定 $A>0$，记 $P_i=P(X+iA\sqrt X)$，$i=0,1,2$，$C_{ik}=\operatorname{Cov}_0(P_i,P_k)$。对 $i<k$，
$$
\frac{\operatorname{Var}_0(P_k-P_i)}{B_X^2}
\longrightarrow
\int_{iA}^{kA}\int_{iA}^{kA}\rho(t-s)\,ds\,dt
=V((k-i)A).
\tag{5}
$$
事实上 $P_k-P_i$ 是中心化计数 $Z$ 在该段的积分。作 $x=X+t\sqrt X$ 的代换，积分中的协方差除以 $\sigma^2(X)$ 后由[§12.78 式 (13)](3-12-interval-decorrelation.md#separation)逐点趋于 $\rho(t-s)=K(t-s)/K(0)$。单点方差上界与 Cauchy–Schwarz 给出一致常数上界，故可在这个固定方形上取极限。

另一方面，(2) 第一式给出
$$
\lim_{A\to\infty}\limsup_{X\to\infty}
\max_{i<k}|C_{ik}|/B_X^2=0 .
\tag{6}
$$
若不成立，就能取 $A_l\to\infty$，再取任意大的 $X_l\ge l^2 A_l^2$，使某一对归一化协方差不趋零。沿该子列端点比趋一，间距除以 $\sqrt{X_l}$ 却趋无穷，与第一式矛盾。固定 $A$ 时无需假设协方差为零。

展开恒等式
$$
\begin{aligned}
2\operatorname{Var}_0 P_0
={}&\operatorname{Var}_0(P_1-P_0)+\operatorname{Var}_0(P_2-P_0)
 -\operatorname{Var}_0(P_2-P_1)\\
&+2(C_{01}+C_{02}-C_{12}).
\end{aligned}
$$
除以 $B_X^2$。固定 $A$ 时前三项合起来趋于 $V(2A)$，再用 (6) 和 $V(2A)\to V_\infty$ 即得 (2) 第二式。$\square$

<a id="long"></a>

## 二　当窗口随高度一起增长

**定理 12.248（纯筛孔实际谱的长窗极限）。** 取[§12.75 式 (1)](3-12-anticorrelation-limit.md#actual)的实际误差 $E_H$，孔位 $H$ 按直积 Haar 概率取一次。给定固定个数的确定性高度 $T_0<\cdots<T_r$，满足
$$
T_i/X\longrightarrow1,\qquad
\frac{T_i-T_{i-1}}{\sqrt X}\longrightarrow\infty,\qquad
T_r-T_0=o\big(X^{3/4}/\sqrt{\log X}\big).
\tag{7}
$$
若 $Z_0,\ldots,Z_r$ 是独立标准正态变量，则联合地
$$
\boxed{\quad
\left(\frac1{B_X}\int_{T_{i-1}}^{T_i} E_H(x)\,dx\right)_{i=1}^r
\ \Longrightarrow\
\sqrt{\frac{V_\infty}{2}}\,(Z_i-Z_{i-1})_{i=1}^r .
\quad}
\tag{8}
$$
一阶矩和二阶混合矩也收敛。给定 $p\le\lceil 2X\rceil$ 的所有孔位后，结论对已给出的孔位一致成立。

**证明第一步，独立顶层块的正态极限。** 在公平交换下，由引理 12.247，向量 $(P(T_i)/B_X)_{i=0}^r$ 的协方差矩阵趋于 $(V_\infty/2)$ 倍单位阵。各块独立且均值为零。对单个 $M$，将[§12.85 式 (12)](3-12-interval-area.md#haar)的证明限于这个块，平方和只需 $O(X^{3/2})$。对所得尾界积分，各坐标的未归一化四阶矩为 $O(X^3)$。因此向量各块贡献的三阶绝对矩之和，归一化后至多为
$$
O_r\big(X^{9/4}\log X/B_X^3\big)=o(1).
$$
按[定理 12.228 的逐块替换证明](3-12-interval-decorrelation.md#cubes)，用同协方差的独立中心高斯向量逐块替换，得到独立的极限端点 $\sqrt{V_\infty/2}\,Z_i$。全体块归一化后的四阶矩一致有界，直接用 §12.85 式 (12) 即可。取端点差得到公平模型下的结论。

**第二步，在同一张筛图上恢复速度和角度。** 取 $Q=\lceil2X\rceil$，按[§12.75 式 (9)–(10)](3-12-anticorrelation-limit.md#actual)只截断速度。用截层速度与原角度计算[§12.85 式 (1)](3-12-interval-area.md#energy)的中心化面积，记作 $P_Q$。令 $M_0$ 为不小于 $Q^{1/4}$ 的最小二次幂。对全部 $R\asymp X$，删去 $M<M_0$ 后的面积差为 $O(M_0^2)=o(B_X)$，对任意角度成立。给定前述小素数的孔位，大块的速度固定，可用[引理 12.214](3-12-anticorrelation-sieve.md#law)把公平概率乘以一致的 $1+o(1)$ 返回条件概率。这个比较对同一组角度的整个向量成立，也适用于各坐标四次幂的期望。因此 $(P_Q(T_i)/B_X)_i$ 有第一步的联合极限及一致有界的条件四阶矩。

**第三步，积分后的谱线位移。** 设 $[a,b]=[T_{i-1},T_i]$，$h=b-a$。由逐支比较，实际积分被两个截层参考积分夹住，其端点分别同时平移 $\pm C$，$C$ 是固定常数。减去实际区间的主部积分，得到
$$
\begin{aligned}
P_Q(b-C)-P_Q(a-C)-O(h\log X)
&\le\int_a^b E_H(x)\,dx\\
&\le P_Q(b+C)-P_Q(a+C)+O(h\log X).
\end{aligned}
\tag{9}
$$
这里用全表的中点平均与主部逐点相差 $O(\log X)$，主部在固定长度上的增量也是 $O(\log X)$。没有对小块逐点付费。设 $Z_Q(x)$ 为截层参考计数减全表中点平均。大块部分由[§12.78 式 (19)](3-12-interval-decorrelation.md#cubes)的条件四阶矩估计有条件二范数 $O(\sigma(X))$，小块逐行至多一，合计 $O(M_0)$。所以对 $t=a,b$，
$$
\|P_Q(t\pm C)-P_Q(t)\|_{2\mid\mathcal F_Q}
\le \int_{t-C}^{t+C}\|Z_Q(x)\|_{2\mid\mathcal F_Q}\,dx
\ll \sigma(X)+M_0=o(B_X).
$$
由 (7)，$h\log X=o(B_X)$。故 (9) 中的实际积分与未平移的 $P_Q(b)-P_Q(a)$ 之差，除以 $B_X$ 后在条件均方中趋零。第一、二步中的四阶矩界允许取二阶矩极限，再由均方逼近传到实际积分。这些估计均对已知孔位一致，对其取平均即得无条件结论。$\square$

<a id="cubes"></a>

## 三　立方区间上两种返回规则的区别

**推论 12.249（整段均值的波动）。** 取 $X=j^3$，$I_j=[j^3,(j+1)^3]$，$D_j=|I_j|$，记
$$
\overline E_{H,j}=D_j^{-1}\int_{I_j}E_H(x)\,dx .
$$
在纯筛孔规则下，
$$
\frac{\overline E_{H,j}}{X^{1/12}\sqrt{\log_2 X}}
\ \Longrightarrow\
\mathcal N\!\left(0,\frac{K(0)V_\infty}{9}\right).
\tag{10}
$$
相邻两个整段均值的相关系数趋于 $-1/2$。固定间距至少为二的两段，按 (10) 归一化后趋于独立。对每一条预定的整数子列 $j_l\to\infty$，几乎每张筛图上，(10) 左端沿该列的上极限为 $+\infty$，下极限为 $-\infty$。

**证明。** 取 $T_i=(j+i)^3$，固定 $r$。因 $D_j\sim3X^{2/3}$，(7) 成立，且 $B_X/D_j\sim X^{1/12}\sqrt{K(0)\log_2 X}/3$。用 (8) 并展开相邻端点差的协方差即可。对任意固定正整数 $m$，(10) 左端大于 $m$ 或小于 $-m$ 的两个事件，在给定 $p\le\lceil2X\rceil$ 的孔位后，条件概率分别有一致正下界。与[§12.78 的有限坐标逼近](3-12-interval-decorrelation.md#interior)相同，对任意只用有限多个孔位的事件 $C$，每个尾事件的上极限集合与 $C$ 的交集概率至少为常数乘 $\Pr(C)$。用这样的 $C$ 逼近上极限集合的补集，得补集为零。对 $m$ 取可数交即得。$\square$

| 同一张图给出的返回规则 | 每个完整立方间隔的有符号平均误差 |
|---|---|
| [只读四重命中](3-12-anticorrelation-sieve.md#rule)，Haar 几乎处处 | 上界 $O(X^{1/12}\log X)$，且 (10) 给出非退化波动 |
| [两族共用反馈位](3-12-interval-priority.md#priority)，任意预定孔位 | 上界 $O(\log X)$，角度选择还使用谱计数的面积表 |

这给出一个可以区分两种规则的观测量。纯筛孔下，负相关已足以让整窗的有符号平均远小于逐点波动。若要继续降到对数级，该规则对典型孔位做不到。对原点的纯筛孔规则，(10) 没有作出判定。对有反馈的固定算子，所有高度的逐点误差是否能统一小于四次根，仍待解决。

[§12.88](3-12-interval-selection.md#fraction)将用多段联合分布估计全部候选路径中小平均所占的比例，并给出新规则必须满足的方向信息量下界。

[§12.84　窗口积分方差](3-12-interval-cancellation.md#window) · [§12.85　面积的有限估计](3-12-interval-area.md#area) · [§12.86　指定端点的反馈](3-12-interval-priority.md#priority) · [§11.21　复算](3-11-interval.md#run)
