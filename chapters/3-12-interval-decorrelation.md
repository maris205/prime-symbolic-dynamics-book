# 第十二章 §12.78　立方端点之间的误差怎样变化

[§12.77](3-12-anticorrelation-feedback.md#target)用反馈同时控制了所有立方端点。为了看清端点之间还需要控制什么，先回到[§12.75](3-12-anticorrelation-limit.md#actual)的纯筛孔规则。我们算出两个尺度。同一个高度附近，决定一层方差的主要是组号相隔多远。比较不同高度时，决定它们是否共享波动的则是两个取整跳点还会不会落在同一父格中。

本节的独立性都是有限个观测量的极限结论。立方端点处的误差经归一化后趋于独立，两个相邻区间的计数增量却保留了负相关。

<a id="variance"></a>

## 一　相近高度的方差之比

先固定正的非降速度 $m_n=2n+O(1)$，$m_n\ge c_*n$，取 $\nu>0$。使用[§12.74](3-12-anticorrelation-variance.md#pair)的独立公平交换，写 $Z(X)$ 为参考计数减去逐行的中点平均，$s_X^2=\operatorname{Var}_0 Z(X)$。同一列交换位用于所有高度。以下估计对固定的速度界和 $\nu$ 一致。

为比较 $s_X^2$ 和 $s_{X+o(X)}^2$，先算一层的极限。记 $(e_i)_{i\in\mathbb Z}$ 为 $\ell^2(\mathbb Z)$ 的标准基，定义
$$
P(z)=\operatorname{dist}(z,\mathbb Z)e_{\lfloor z\rfloor},
\qquad J(z,z')=\|P(z)-P(z')\|^2 .
$$
$P$ 在每个单位区间内是斜率模为一的折线，整数处为零，故全局为 $1$-Lipschitz。$J$ 有界且在两变量同时平移一个整数时不变。令
$$
\begin{aligned}
I(a)&=\int_1^2\int_{[0,1]^3}
J\!\left(z-\frac{a^2u}{x^2},\,
         z-\frac{a^2(1+v)}{x^2}\right)\,du\,dv\,dz\,dx,\\
F(a)&=\frac{I(a)}{2a}\quad(a>0),\qquad
\sigma(X)^2=\frac{16(5\sqrt2-6)}{225}\sqrt X\,\log_2 X .
\end{aligned}
\tag{1}
$$

**定理 12.226（公平交换的方差主项）。** 对 $X\to\infty$，
$$
s_X^2=(1+o(1))\sigma(X)^2 .
\tag{2}
$$
特别地，当 $Y/X\to1$ 时，$s_Y/s_X\to1$。在对数取自然底的记号下，$\sqrt X\log X$ 前的系数约为 $0.109883$。

**证明第一步，确定要保留的层。** $J$ 的有界性与 $P$ 的 Lipschitz 界给出 $F(a)\ll\min(a^3,1/a)$，故对二的幂次分层求和时两端都可控。

记顶层块长为 $M$，位置块长为 $D=2d$，$M,D$ 都是二的幂。取
$$
a=\frac{d\sqrt X}{M},\qquad
X^{1/2+\epsilon}\le M\le X^{1-\epsilon},\qquad
L^{-1}\le a\le L ,
\tag{3}
$$
其中 $0<\epsilon<1/4$、$L>1$ 暂时固定。由[引理 12.216 式 (3)](3-12-anticorrelation-variance.md#moments)，$M<\sqrt X$ 的所有块方差总和为 $O(\sqrt X)$，$M\gg X$ 后全表为零。其余每块的各层方差满足
$$
V_{M,D}\ll\min(2a\sqrt X+1,\sqrt X/(2a)).
\tag{4}
$$
故一块总计 $O(\sqrt X)$，去掉 (3) 中的 $M$ 范围以外的块，代价为 $O(\epsilon\sqrt X\log X+\sqrt X)$。每个保留块内去掉 $a$ 范围以外的层，代价为 $O(\sqrt X/L+\log X)$。这些界只用二倍几何求和。

**第二步，位置块内的两行。** 写
$$
f_X(s)=\sqrt{(X/s)^2-4\nu^2},\quad
L_n(X)=f_X(m_n/2),\qquad
N=M/(2d).
$$
在 (3) 内，根号下为正。第 $b$ 个位置块的左端为 $n_b=M+2db$，$0\le b<N$。置 $x_b=n_b/M$ 和 $z_b=d f_X(n_b)$。取该块左半的一行 $i=n_b+du$ 和右半的一行 $k=n_b+d(1+v)$，其中 $u,v$ 各取 $0,1/d,\ldots,(d-1)/d$。一致有
$$
\begin{aligned}
dL_i(X)&=z_b-a^2u/x_b^2+o(1),\\
dL_k(X)&=z_b-a^2(1+v)/x_b^2+o(1).
\end{aligned}
\tag{5}
$$
事实上，换回整数速度参数的误差为 $O(dX/M^2)=o(1)$。在 $s\asymp M$ 上 $f_X'(s)=-(X/s^2)(1+O((M/X)^2))$，二阶导数为 $O(X/M^3)$。故展开的二次余项为 $O(d^3X/M^3)=O_L(X^{-1/2})$。

记 $\mathbf h_n(X)$ 为[§12.74 式 (1)](3-12-anticorrelation-variance.md#pair)全部 $d$ 个半差构成的向量。若整块的 $L_n$ 在同一个开单位区间内，先把中点平均换成积分平均。此时 $\mathbf h_n$ 至多一个分量非零，模为 $\operatorname{dist}(dL_n,\mathbb Z)$。格号由 $\lfloor d L_n\rfloor$ 在该单位区间内的相对次序给出，奇数段上次序翻转、符号同时翻转。因此
$$
\|\mathbf h_i(X)-\mathbf h_k(X)\|^2
=J(dL_i(X),dL_k(X))+O(d/M).
\tag{6}
$$
误差来自换回中点，单个非零分量只差 $O(d/M)$。格边界处半差为零。例外块只占 $o(1)$ 的比例。确实，单块内 $L_n$ 变化为 $O_L(\sqrt X/M)$，若触及或跨过整数，则某一整数离 $f_X(n_b)$ 至多这么远。相邻 $f_X(n_b)$ 的间隔与 $\sqrt X/M$ 同阶，故每个整数只影响 $O_L(1)$ 块。整数总数为 $O(1+X/M)=o(N)$。在这些块上用有界性即可。

**第三步，块起点的相位。** 当 $(M,d)$ 满足 (3) 时，$(x_b,z_b\bmod1)$ 在 $[1,2]\times[0,1]$ 上趋于均匀。为证此点，固定非零整数 $h$。作为实变量 $b$ 的函数，$h z_b$ 的二阶导数绝对值为
$$
4|h|d^3|f_X''(n_b)|\asymp_{h,L} X^{-1/2}.
$$
这里 $f_X''(s)=(2+o(1))X/s^3$。由[§12.42 式 (8) 的二阶导数估计](3-12-shared-full.md#survivors)，$\sum_b \exp(2\pi i h z_b)$ 在任意连续子段上为 $O_{h,L}(X^{1/4})=o(N)$。而 $x_b$ 等距。将 $x$ 分成小区间，在每个小区间上冻结 $x$，对连续的周期函数在 $z$ 上用三角多项式一致逼近，就得到声明的平均极限。所用逼近也可将函数与归一化核 $m^{-1}|\sum_{l=0}^{m-1}\exp(2\pi i lz)|^2$ 卷积，核积分为一，离开零的任意固定邻域后质量趋零。

由[命题 12.215](3-12-anticorrelation-variance.md#pair)，$V_{M,D}$ 恰是每个位置块中 (6) 对 $u,v$ 的平均再对 $b$ 求和。由 (5)、(6)，先取 $u,v$ 的 Riemann 和，再取块起点的平均，得到
$$
V_{M,D}=N(I(a)+o(1))=\sqrt X(F(a)+o(1)).
\tag{7}
$$
这里 $d\to\infty$，所有近似在 $L^{-1}\le a\le L$ 上一致。这也可先对有限个 $a$ 作近似，再用被积式关于 $a$ 的一致连续性。

**第四步，把二倍层拼成一个积分。** 令 $\tau(z)=\max(0,\min(z,1-z))$，定义
$$
\mathcal C(r)=\int_{\mathbb R}\tau(z)\tau(z+r)\,dz
=\frac{(1-|r|)_+^3-4(1/2-|r|)_+^3}{6},
\qquad g(r)=2\mathcal C(0)-2\mathcal C(r).
$$
事实上 $\tau$ 是 $[0,1/2]$ 的指示函数与自身的卷积，且关于 $1/2$ 对称。因而对 $r\ge0$，$\mathcal C(r)$ 为四个指示函数卷积在 $1-r$ 的取值。四个非负变量和不超过 $u$ 的体积为 $u_+^4/24$，用容斥去掉超过 $1/2$ 的情形再求导，在 $u=1-r\le1$ 时恰只剩上式两项。

在 $z$ 上取一个周期的平均，有 $\int_0^1\langle P(z),P(z+r)\rangle dz=\mathcal C(r)$，因为只有同一单位格内的乘积非零。故 $\int_0^1 J(z,z+r)dz=g(r)$。写
$$
\mathcal G(s,0)=\int_{[0,1]^2}g(s^2(1+v-u))\,du\,dv .
$$
在 (1) 中做 $s=a/x$ 的代换，得
$$
F(a)=\frac1{2a}\int_1^2\mathcal G(a/x,0)\,dx
=\frac12\int_{a/2}^a\mathcal G(s,0)\frac{ds}{s^2}.
$$
对每个保留的 $M$，$a=\sqrt X\,2^{-k}$。补齐 $k\in\mathbb Z$ 的尾部代价为 $O(1/L)$，因为 (3) 范围内所需的 $d$ 均在 $[1,M/2]$ 内。各积分区间恰好拼成正轴。令 $r=s^2(1+v-u)$，得到
$$
\sum_{k\in\mathbb Z}F(\sqrt X\,2^{-k})
=\frac14
\int_{[0,1]^2}\sqrt{1+v-u}\,du\,dv
\int_0^\infty g(r)\frac{dr}{r^{3/2}}
=\frac{32(5\sqrt2-6)}{225}.
$$
第一个积分为 $8(2\sqrt2-1)/15$。第二个积分分部一次，因 $g(r)=O(r^2)$ 在原点成立，得
$$
2\int_0^\infty\big((1-r)_+^2-4(1/2-r)_+^2\big)\frac{dr}{\sqrt r}
=\frac{32}{15}(1-1/\sqrt2).
$$
保留的 $M$ 共有 $(1/2-2\epsilon)\log_2 X+O(1)$ 个。由 (4) 及 (7)，先令 $X\to\infty$，再令 $L\to\infty,\epsilon\downarrow0$ 即得 (2)。$\square$

<a id="separation"></a>

## 二　两个阈值何时共用同一个角格

**命题 12.227（阈值分离）。** 设 $X<Y\le C X$，记 $W=Y-X$。若 $W/\sqrt X\to\infty$，则对同一组公平交换位，
$$
\operatorname{Cov}_0(Z(X),Z(Y))=o(\sqrt X\log X).
\tag{8}
$$
若 $W/\sqrt X\to c<\infty$，则协方差除以 $\sqrt X\log_2 X$ 后趋于下文 (12) 定义的 $K(c)$。

还有一个只用到同行的结论。取 $M$ 在 (3) 的区间内。若 $W\ge c_0\sqrt X$，$c_0>0$ 固定，并取 $A M/\sqrt X\le d<2A M/\sqrt X$，其中常数 $A$ 相对 $1/c_0$ 充分大，则在两个阈值下，同行的非零半差落入同一个父格的行数为 $o(M)$。

**证明。** 先假设 $W/\sqrt X\to\infty$。将[命题 12.215 式 (2)](3-12-anticorrelation-variance.md#pair)用于两张表之和与之差，得逐层协方差
$$
\frac1{d^2}\sum_I\sum_{i\in I_-,\,k\in I_+}
\langle\mathbf h_i(X)-\mathbf h_k(X),\mathbf h_i(Y)-\mathbf h_k(Y)\rangle .
\tag{9}
$$
保留 (3) 的范围。若某个内积项非零，块中某一行 $n$ 的 $X$ 跳点，与同块某一行的 $Y$ 跳点落在同一父格。这两行可以相同。由于折回角坐标是 $\operatorname{dist}(L,2\mathbb Z)$，同格要求两读数的和或差距偶整数至多 $1/d$。将两行都换回位置 $n$，由导数界可知
$$
\operatorname{dist}(f_Y(n)\pm f_X(n),2\mathbb Z)
\le 1/d+O_C((D+1)X/M^2)\ll_{C,L}\sqrt X/M .
\tag{10}
$$

分别对加号和减号，记 $B=X$ 和 $B=W$。对应函数单调且导数绝对值与 $B/M^2$ 同阶。减号的估计需在相减前求导，事实上
$$
\partial_T f_T'(s)
=-s^{-2}\frac{1-8\nu^2s^2/T^2}{(1-4\nu^2s^2/T^2)^{3/2}}
=-(1+o(1))s^{-2}
$$
在 $X\le T\le Y,\ s\asymp M$ 上一致成立。每种符号扫过 $O(1+B/M)$ 个偶整数，每个偶整数只影响 $O_{C,L}(1+\sqrt X M/B)$ 行。因此例外行比例至多为常数倍的
$$
1/M+B/M^2+\sqrt X/B+\sqrt X/M=o(1).
\tag{11}
$$
每行在 (9) 中至多与 $d$ 行配对，故保留层的协方差为 $o(M/d)=o(\sqrt X)$。其余块与层用 Cauchy–Schwarz 及 (4) 的尾部估计，$Y\asymp X$ 时只改变常数。再按定理 12.226 的次序取极限，得 (8)。

对于最后的同行结论，(10) 的误差可缩小为 $1/d+O_C(X/M^2)$。加号仍直接用 (11)。减号若 $W\ge M/4$ 也可直接用 (11)。若 $c_0\sqrt X\le W<M/4$，则
$$
f_Y(n)-f_X(n)=(1+o(1))W/n
$$
一致成立。这个差小于一，又至少为 $c_0\sqrt X/(3M)$。取 $A>6/c_0$ 后，它大于 $1/d+O_C(X/M^2)$，不可能落在零附近。

**临界间距的相关核。** 对 $c\in\mathbb R$，写 $r=s^2(1+v-u)$，令
$$
\begin{aligned}
\mathcal G(s,c)&=\int_{[0,1]^2}
\big[2\mathcal C(cs)-\mathcal C(cs+r)-\mathcal C(cs-r)\big]\,du\,dv,\\
K(c)&=\frac14\int_0^\infty\mathcal G(s,c)\frac{ds}{s^2}.
\end{aligned}
\tag{12}
$$
这与前面对 $\mathcal G(s,0)$ 的定义一致。设 $W/\sqrt X\to c<\infty$，再取 (3) 的块和层。位置块中的任一行 $n$ 都有
$$
d(L_n(Y)-L_n(X))=ca/x_b+o(1).
$$
这是因为 $\partial_T f_T(n)=(1+o(1))/n$。同一位置块中两个阈值的全部 $L_n$ 合起来仍只变化 $O_{c,L}(\sqrt X/M)$，故 (6) 中必须舍去的块仍为 $o(N)$。对其余块，在 (9) 的内积中，第一个向量如 (5)–(6) 由两个 $P$ 之差表示，第二个向量则是两个自变量同时平移 $ca/x_b$ 后的差。因为两张表在同一开单位区间内使用相同的符号和格号次序，这样替换的误差为 $o(1)$。

按定理 12.226 的第三步取平均，置 $s=a/x$。在 $z$ 上平均后，内积的两个同行项各为 $\mathcal C(cs)$，两个异行项分别为 $\mathcal C(cs\pm r)$。因此第四步的每一处 $\mathcal G(s,0)$ 换成 $\mathcal G(s,c)$ 即可。由 Cauchy–Schwarz 和一个周期内的平移不变性，$|\mathcal G(s,c)|\le\mathcal G(s,0)$，所以积分两端的控制仍成立。计入顶层块数中的因子 $1/2$，得到
$$
\frac{\operatorname{Cov}_0(Z(X),Z(Y))}{\sqrt X\log_2 X}\longrightarrow K(c),
\qquad K(0)=\frac{16(5\sqrt2-6)}{225}.
\tag{13}
$$
$\mathcal C$ 连续、偶且有紧支撑。因此由控制收敛，$K$ 连续、偶且在无穷远处趋零。

还可以算出原点处的单侧斜率，
$$
K(0)-K(c)\sim \tfrac14 |c|\log 2\qquad(c\to0).
\tag{14}
$$
确实，取 $c>0$，在差的积分中令 $z=cs$。除以 $c$ 后，被积式除常数 $1/4$ 和 $z^{-2}$ 外，变为
$$
g(z)+\mathcal C(r+z)+\mathcal C(r-z)-2\mathcal C(r),
\qquad r=(z/c)^2(1+v-u).
$$
$\mathcal C$ 有界且二阶导数有界，所以上式为 $O(\min(1,z^2))$，对 $u,v,c$ 一致。固定 $z>0$ 时，对几乎所有 $u,v$ 有 $r\to\infty$，余下 $g(z)$。由控制收敛及分部积分，
$$
\int_0^\infty g(z)\frac{dz}{z^2}
=\int_0^1\big((1-z)^2-4(1/2-z)_+^2\big)\frac{dz}{z}
=\log 2.
$$
这证明 (14)。$\square$

<a id="cubes"></a>

## 三　同一张筛图上的立方端点与内部观测

恢复[§12.75 式 (1)](3-12-anticorrelation-limit.md#actual)的全部设定。孔位 $H$ 按直积 Haar 概率抽取一次。速度和角度都使用这组孔位，角度按[§12.73 的交汇规则](3-12-anticorrelation-sieve.md#rule)选择。以下误差指实际算子的第一阶符号奇分量，
$$
E_H(T)=\mathcal N_H(\kappa T)-M(T),\quad
M(T)=T(\log T+\gamma+\log(2/\nu)-1),
\quad\kappa=2\pi\sqrt\varepsilon,\quad\nu=\sqrt{c_{\rm pot}}/\pi .
$$
这里 $c_{\rm pot}$ 是 §12.75 的正势参数，与 (12) 中的位移变量 $c$ 分开。本节用 $M$ 表示块长，带自变量的 $M(T)$ 表示计数主部。

**定理 12.228（相邻区间的联合极限）。** 取固定个数的确定性观测高度 $T_0,\ldots,T_r$，均满足 $T_i/X\to1$，且任意两者的间距除以 $\sqrt X$ 后都有极限 $c_{ik}\in[0,\infty]$。则
$$
\boxed{\quad
\frac{1}{\sigma(X)}(E_H(T_0),\ldots,E_H(T_r))
\ \Longrightarrow\ (G_0,\ldots,G_r),
\qquad \mathbb E G_iG_k=K(c_{ik})/K(0).
\quad}
\tag{15}
$$
这里 $G$ 是中心高斯向量，取 $K(\infty)=0$。当所有不同观测点的 $c_{ik}=\infty$ 时，极限分量是独立的标准正态变量。一阶和二阶混合矩也收敛。上述收敛在给定所有 $p\le\lceil 2X\rceil$ 的孔位后仍对这些孔位一致成立。

令 $X=j^3$，$W_j=(j+1)^3-j^3$。观测高度可取
$$
T_i=j^3+t_i W_j,\qquad 0=t_0<t_1<\cdots<t_r=1,
\tag{16}
$$
其中分点固定。也可取任意固定多个相邻立方端点 $(j+i)^3$。对这两种排列，令
$$
U_i=E_H(T_i)-E_H(T_{i-1}) .
$$
这是区间计数减去同区间的主部增量。则
$$
\frac{\operatorname{Cov}_H(U_i,U_k)}{\sigma(X)^2}
\longrightarrow
\begin{cases}
2,&i=k,\\
-1,&|i-k|=1,\\
0,&|i-k|\ge2 .
\end{cases}
\tag{17}
$$
所以相邻区间的相关系数趋于 $-1/2$。相隔至少一个完整区间的增量经归一化后趋于独立。

**证明第一步，公平交换下的向量。** 先在同一固定速度列上考察 $Z(T_i)$。由定理 12.226 和命题 12.227，除以 $\sigma(X)$ 后的协方差矩阵趋于 (15) 的矩阵。按顶层块写成独立向量之和。由[引理 12.216](3-12-anticorrelation-variance.md#moments)，未归一化的各块向量 $V_M=(Z_M(T_i))_{i=0}^r$ 满足
$$
\sum_M\mathbb E_0\|V_M\|^3
\ll_r X^{3/4}\log X=o(\sigma(X)^3).
\tag{18}
$$
确实每块的四阶矩为 $O_r(\min(M,\sqrt X)^2)$，且仅需计 $M\ll X$。把每个块向量换成独立的同协方差中心正态向量，这些正态向量也满足 (18)，因为其各坐标的四阶矩为对应方差平方的三倍。对有界且前三阶导数有界连续的测试函数，在其他块之和处展开到二阶，前两阶期望相抵。余项总计由 (18) 控制，归一化后趋零。正态和的协方差矩阵趋于 (15) 的矩阵。即使极限矩阵奇异，非负平方根仍收敛，因为在公共有界谱区间上可用多项式一致逼近平方根函数。将这些矩阵的平方根乘以同一标准正态向量即可取极限。每个极限边缘均为标准正态，故对矩形的指示函数再作上下光滑逼近便得所需联合极限。证明中的界对速度一致。删去所有 $M<M_0\asymp X^{1/4}$ 的小块也不改变结论，因为所删各坐标总方差仅 $O(M_0)$。

**第二步，从公平交换回到真实谱。** 置 $Q=\lceil2X\rceil$，$M_0$ 取首个不小于 $Q^{1/4}$ 的二次幂。给定 $\mathcal F_Q=\sigma(H_p:p\le Q)$，只把速度换成截至 $Q$ 的速度，用原角度。记 $Z_Q(T)$ 为 $M\ge M_0$ 的截层参考计数减去相应的中点平均。对整个有限向量使用[引理 12.214](3-12-anticorrelation-sieve.md#law)，其条件概率与公平交换的概率都夹在彼此的 $1+o(1)$ 倍之内。这里各高度共用同一批交换位，只作一次分布比较。这个比较对非负函数的期望也成立，可将函数分层积分。于是 $Z_Q(T_i)$ 的条件联合极限如第一步，且
$$
\mathbb E\big(|Z_Q(T)|^4\mid\mathcal F_Q\big)\ll\sigma(X)^4
\qquad(T\asymp X,\ T\le Q).
\tag{19}
$$
事实上公平交换下独立中心块之和的四阶矩至多为各块四阶矩之和加上总方差平方的三倍，再用 (4) 和引理 12.216 即得。

按[§12.75 式 (9)–(12)](3-12-anticorrelation-limit.md#actual)，存在统一常数 $C_2$，使得对 $T=T_i$ 有
$$
|E_H(T)-Z_Q(T)|\le J_T+O(M_0+\log X),
\qquad
\mathbb E(J_T\mid\mathcal F_Q)\ll\log X ,
\tag{20}
$$
其中 $J_T$ 是大块截层参考计数从 $T-C_2$ 到 $T+C_2$ 的非负增量。为传递二阶矩，还需控制平方误差。把 $J_T$ 写成两端 $Z_Q$ 的差加上中点平均的增量，后者由同一处的连续均值比较为 $O(\log X)$。由 (19)，$J_T$ 的条件四阶矩为 $O(\sigma(X)^4)$。所以
$$
\mathbb E(J_T^2\mid\mathcal F_Q)
\le \mathbb E(J_T\mid\mathcal F_Q)^{2/3}
    \mathbb E(J_T^4\mid\mathcal F_Q)^{1/3}
=o(\sigma(X)^2).
$$
又 $M_0+\log X=o(\sigma(X))$，故 (20) 除以 $\sigma(X)$ 后在条件均方中趋零。由 (19) 可截去二阶矩的远尾，因而 (15) 及矩收敛同时成立，且对已知孔位一致。最后再对 $\mathcal F_Q$ 平均即得无条件版本。

在 (16) 中，不同观测点相隔至少常数倍的 $j^2$，而 $\sqrt X=j^{3/2}$。若取固定多个相邻立方端点也是如此。因此均可应用 (15)。每个增量的极限为 $G_i-G_{i-1}$，相邻两个增量在公共端点上的系数分别为 $1$ 和 $-1$。展开即得 (17)。$\square$

取 $T_0=X,\ T_1=X+c\sqrt X$，由 (13)–(15) 的矩收敛还得到
$$
\lim_{c\downarrow0}\lim_{X\to\infty}
\frac{\operatorname{Var}_H(E_H(X+c\sqrt X)-E_H(X))}
     {c\sqrt X\,\log X}=\frac12 .
$$
这里分母取自然对数。此式先固定 $c$ 再令 $X$ 趋于无穷。对随 $X$ 变化的短间距，[下一节](3-12-interval-increments.md)另作估计。[§12.83](3-12-interval-process.md)再用 (12)–(14) 研究整段误差曲线和局部布朗运动极限。

<a id="interior"></a>

## 四　两端小而内部大的区间会反复出现

固定 (16) 的分点，其中至少有一个内点。对任意预先给定的整数子列 $j_l\to\infty$，几乎每张筛图都能在这列立方区间中找到一个子列，使
$$
\frac{|E_H(j^3)|+|E_H((j+1)^3)|}{\sigma(j^3)}
\longrightarrow0,\qquad
\frac{E_H(j^3+t_i W_j)}{\sigma(j^3)}
\longrightarrow+\infty\quad(0<i<r).
\tag{21}
$$
内部各点也可以预先分别指定趋向正无穷或负无穷。

事实上，固定任一有理端点的非空开长方体 $B\subset\mathbb R^{r+1}$。由 (15) 的条件版本，归一化向量落入 $B$ 的事件 $A_l$ 在给定 $\mathcal F_{\lceil 2j_l^3\rceil}$ 后的概率，对充分大的 $l$ 一致大于某个 $p_B>0$。对任一只依赖有限多个孔位的事件 $C$，便有 $\Pr(C\cap A_l)\ge p_B\Pr(C)$ 对所有充分大的 $l$ 成立。取尾并再取交，得 $\Pr(C\cap\limsup_l A_l)\ge p_B\Pr(C)$。如[定理 12.219 的最后一步](3-12-anticorrelation-limit.md#fluctuations)，用有限坐标事件逼近 $(\limsup_l A_l)^c$，得到该补集概率为零。对所有这样的长方体取可数交，每个都被访问无穷多次。依次缩小两个端点允许的范围并提高内点的门槛，即得 (21)。

这里的端点小是相对于 $\sigma(X)\asymp X^{1/4}\sqrt{\log X}$ 而言。式 (21) 没有把端点压到 [§12.77 的反馈上界](3-12-anticorrelation-feedback.md#target)，也没有对所有内部高度取上确界。纯筛孔规则对几乎每张图的结论，仍不能指定到原点或加入反馈的算子上。

[§12.74　公平交换的方差](3-12-anticorrelation-variance.md#scale) · [§12.75　实际谱上的概率比较](3-12-anticorrelation-limit.md#actual) · [§12.79　短区间增量](3-12-interval-increments.md)
