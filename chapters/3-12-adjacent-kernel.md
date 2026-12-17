# 第十二章 §12.98　相邻位置块与相邻角格有相同的临界核

[§12.97 的置换转置](3-12-adjacent-rule.md#transpose)交换了行与角秩。在有限高度，把置换转置却保留原来的计数表，一般会改变读数。本节证明，固定同一个相对符号时，配对相邻位置块与配对相邻角格给出相同的临界极限协方差。关键在于一个方向会影响连续两层。只计同一层的交叉项，会高估两种方差首项的改变量。

<a id="kernel"></a>

## 一　本层产生交叉项，下一层改变行间距

采用[相邻位置块规则](3-12-adjacent-rule.md#rule)。固定 $\rho\in\{+1,-1\}$，在所有顶层块 $[M,2M)$ 内使用同一个 $\rho$。长 $D=2d<M$ 的对齐位置块从左到右两两成对，同一父角格在两个位置块的实际方向分别为 $\omega,\rho\omega$。最高层 $D=M$ 各族单独取位。所有新位独立公平，不同高度共用同一条路径。固定正的非降速度 $m_n=2n+O(1)$，$m_n\ge c_* n$，$c_*>0$，取 $\nu>0$。令 $Z_\rho$ 为[参考计数减去逐行中点平均](3-12-sharing-law.md#fair)。

沿用[§12.91 式 (1)](3-12-sharing-kernel.md#kernel)的 $\mathcal C$ 和 $S$。为同时处理两个方向上的配对，对 $A=\mathcal C,S$ 和任意有界非负随机变量 $Z$ 定义
$$
\begin{aligned}
D_r^A(x)&=2A(x)-A(x+r)-A(x-r),\\
K_Z^A(c)&=\frac14\int_0^\infty\mathbb E D_{s^2 Z}^A(cs)\,\frac{ds}{s^2},\\
W&=1+V-U,\qquad B=(1+W)/2 ,
\end{aligned}
\tag{1}
$$
其中 $U,V$ 在 $[0,1]$ 上独立均匀。$Z$ 作下标时仅表示辅助距离。独立交换的核为 $K_0=K_W^{\mathcal C}$。

**定理 12.273（相邻位置块的临界协方差）。** 若 $Y\ge X\to\infty$ 且 $(Y-X)/\sqrt X\to c<\infty$，则
$$
\begin{aligned}
\frac{\operatorname{Cov}(Z_\rho(X),Z_\rho(Y))}
     {\sqrt X\log_2 X}
&\longrightarrow K_\rho^{\rm pos}(c),\\
K_\rho^{\rm pos}
&=K_0+\rho\big(K_B^{\mathcal C}-K_W^{\mathcal C}\big)
+\frac{\rho}{2}
 \big(K_W^{\mathcal C}+K_{W+2}^{\mathcal C}-2K_{W+1}^{\mathcal C}\big).
\end{aligned}
\tag{2}
$$
收敛对给定的速度界和 $\nu$ 一致。右边第一项修正来自上一层配对，第二项修正来自本层配对。

**证明第一步，四行的分布。** 在一对长 $D$ 的位置块中，固定同一个父角格。以整对的左端为零、$d$ 为一，将落入该父格的四行位置记作 $r_i\in[i,i+1)$，$0\le i\le3$。每个 $r_i$ 在自己的步长 $1/d$ 网格上均匀。两组 $(r_0,r_1)$ 和 $(r_2,r_3)$ 独立，因为此前的配对都在各自的长 $D$ 块内完成。

当 $d\ge2$ 时，考察 $r_0,r_1$ 分别位于所属单位区间的前半还是后半。上一层这两个长 $d$ 的位置块恰好配成一对。要进入现在指定的父格，它们在上一层须进入同一个祖格的同一个子格。因此 $\rho=+1$ 时两个前后位相同，$\rho=-1$ 时相反。第一个前后位公平。给定这两位，所选行在各自的半区间中独立均匀。事实上，上一层所用的新位独立于此前历史，而更早的配对没有跨越两个长 $d$ 块的边界。

因此当网格变细时，$r_1-r_0$ 和 $r_3-r_2$ 各自的极限分布如下。

| 相对方向 | 同一位置块内的距离 |
|---|---|
| $\rho=+1$ | $B$ |
| $\rho=-1$ | $W/2$ 与 $1+W/2$ 等概率混合 |

将 $U,V$ 所在区间各分为两半，得到分布恒等式
$$
\mathcal L(W)=\tfrac14\mathcal L(W/2)+\tfrac12\mathcal L(B)
                 +\tfrac14\mathcal L(1+W/2).
\tag{3}
$$
故同块距离的分布为 $\mathcal L(W)+\rho(\mathcal L(B)-\mathcal L(W))$。跨块的每一对只用两行各自的均匀边缘和两块间的独立性。因此 $r_2-r_0,r_3-r_1$ 均按 $W+1$ 分布，$r_3-r_0$ 按 $W+2$ 分布，$r_2-r_1$ 按 $W$ 分布。这里和下文的连续分布均指网格极限。

**第二步，计算同一对的贡献。** 记 $\mathbf h_i(T)$ 为位置 $r_i$ 那一行在高度 $T$ 的[半差向量](3-12-anticorrelation-variance.md#pair)，分量遍历 $d$ 个父格。给定历史，当前父格的随机增量是 $\omega$ 乘以下列向量的对应分量，
$$
\mathbf h_0(T)-\mathbf h_1(T)+\rho\big(\mathbf h_2(T)-\mathbf h_3(T)\big).
\tag{4}
$$
不同新位给出的增量正交，不同层的增量也正交。四行的联合分布对每个指定父格都相同，故求协方差时可先用同一组辅助位置将 (4) 在两个高度的向量作内积，再对位置取平均。此处只用期望的线性性。

取 $0<\epsilon<1/4$、$L>1$，保留
$$
X^{1/2+\epsilon}\le M\le X^{1-\epsilon},\qquad
L^{-1}\le a=d\sqrt X/M\le L .
\tag{5}
$$
删层代价仍为归一化后的 $O(\epsilon+1/L)+o(1)$。为看清这一点，合用方向后的系数平方至多为两个原系数平方和的两倍。同一长 $D$ 块所选两行在指定父格下的联合概率至多为 $2/d^2$，由第一步可知，这一界也适用于最高层。第一层 $d=1$ 的两行则是指定的。故每层方差至多为独立交换时的四倍，对两个高度用 Cauchy–Schwarz，再用[§12.78 式 (4) 的几何求和](3-12-interval-decorrelation.md#variance)即可。对固定的 $\epsilon,L$，第一层和最高层最终都不在 (5) 内。

写 $n_l=M+4dl$ 为第 $l$ 对的左端，$N=M/(4d)$ 为位置块对的总数，$x_l=n_l/M$，$s=a/x_l$，$z_l=d\sqrt{(X/n_l)^2-4\nu^2}$。由[§12.78 式 (5)–(6)](3-12-interval-decorrelation.md#variance)，在 $X,Y$ 两个高度，半差向量分别由下列折线向量给出，误差为 $o(1)$，
$$
P(z_l-s^2 r_i),\qquad P(z_l-s^2r_i+cs),\qquad
P(z)=\operatorname{dist}(z,\mathbb Z)e_{\lfloor z\rfloor}.
$$
这里略去了同一对行共用的格号平移、反射与符号，它们保持内积。确实，整对行和两个高度的未折回读数相差 $O_{c,L}(\sqrt X/M)$，而相邻起点的未折回读数间隔与 $\sqrt X/M$ 同阶。触及整数的例外对仅 $O_{c,L}(1+X/M)=o(N)$ 个，可直接用内积有界性。固定非零整数 $h$，$h z_l$ 对 $l$ 的二阶导数绝对值仍与 $X^{-1/2}$ 同阶。按该节第三步的二阶导数估计，$(x_l,z_l\bmod 1)$ 在 $[1,2]\times[0,1)$ 上趋于均匀。相位平均对四个坐标和 $a$ 的紧范围一致，因为折线有界且 Lipschitz。位置网格平均也可换成第一步的连续分布。

在一个周期上，$P(z),P(z+t)$ 的内积平均是 $\mathcal C(t)$。于是 (4) 中每个位置块自身的两高度乘积平均为 $\mathbb E D_{s^2(r_1-r_0)}^{\mathcal C}(cs)$。两个交叉乘积合计为
$$
\rho\,\mathbb E\left[
 D_{s^2 W}^{\mathcal C}(cs)+D_{s^2(W+2)}^{\mathcal C}(cs)
 -2D_{s^2(W+1)}^{\mathcal C}(cs)\right].
\tag{6}
$$
例如 $r_2-r_0$ 的两个时间次序产生 $\mathcal C(cs+s^2(r_2-r_0))+\mathcal C(cs-s^2(r_2-r_0))$，即 $2\mathcal C(cs)-D_{s^2(r_2-r_0)}^{\mathcal C}(cs)$。四组跨块乘积的常数项抵消，得到 (6)。

**第三步，拼接尺度。** 每个位置块只分到 (6) 的一半。将一个块自身的平均加上这半个交叉项，记为 $F(s,c)$。每层除以 $\sqrt X$ 后的贡献为
$$
\frac{2N}{\sqrt X}\int_1^2 F(a/x,c)\,dx+o(1)
=\frac12\int_{a/2}^{a}F(s,c)\frac{ds}{s^2}+o(1).
$$
各层的积分区间拼满正轴，尾部可由 $F(s,c)=O(\min(s^4,1))$ 控制。保留的 $M$ 共 $(1/2-2\epsilon)\log_2 X+O(1)$ 个。先令 $X\to\infty$，再令 $L\to\infty$、$\epsilon\downarrow0$，由 (1)、(3)、(6) 得 (2)。$\square$

<a id="dual"></a>

## 二　为什么交换位置与角格以后整条核不变

**命题 12.274（位置与角格的核恒等式）。** 对每个 $c\in\mathbb R$，
$$
\boxed{\quad
K_\rho^{\rm pos}(c)=K_0(c)+\rho\big(K_W^S(c)-K_{W/2}^S(c)\big) .
\quad}
\tag{7}
$$
右端正是[§12.91 式 (8)](3-12-sharing-kernel.md#history)中兄弟角格的固定符号核。因此以 $A_\rho^{\rm pos}=-\int_{\mathbb R}|c|K_\rho^{\rm pos}(c)\,dc$ 表示长窗常数，有
$$
K_\rho^{\rm pos}(0)=K_0(0)-\rho\,\delta_1,\qquad
A_\rho^{\rm pos}=A_0+\rho\,\eta_1 ,
\tag{8}
$$
其中 $\delta_1,\eta_1$ 为[§12.92](3-12-sharing-area.md#unique)的两个正数。

**证明。** 采用 $\widehat f(\xi)=\int_{\mathbb R}e^{-i\xi c}f(c)\,dc$，记 $\phi_Z(y)=\mathbb E\cos(yZ)$。由[§12.92 的绝对收敛估计](3-12-sharing-area.md#area)，(1) 中两个核均可在 $c$ 上作 Fourier 变换，且换序合法。该估计只需距离有界，这里上界改为四。令 $x=\xi/s,\ y=s\xi$，由平移公式，
$$
\widehat{K_Z^A}(\xi)
=\frac12\int_0^\infty \widehat A(x)\big(1-\phi_Z(y)\big)\,\frac{ds}{s^3}.
\tag{9}
$$
取 $\operatorname{sinc}(u)=\sin(u)/u$，连续延拓到零。由[四个指示函数的卷积](3-12-interval-decorrelation.md#variance)和 $W,B$ 的定义，
$$
\begin{aligned}
\widehat{\mathcal C}(y)&=\tfrac1{16}\operatorname{sinc}^4(y/4),
&\widehat S(y)&=\cos(y)\widehat{\mathcal C}(y),\\
\phi_W(y)&=\cos(y)\operatorname{sinc}^2(y/2),
&\phi_B(y)&=\cos(y)\operatorname{sinc}^2(y/4).
\end{aligned}
$$
两条要用的三角恒等式为
$$
\begin{aligned}
\phi_W(y)-\phi_B(y)&=-y^2\widehat S(y),\\
\phi_{W/2}(y)-\phi_W(y)
&=y^2\big(-\widehat{\mathcal C}(y)+8\widehat{\mathcal C}(2y)\big).
\end{aligned}
\tag{10}
$$
第一式用 $\operatorname{sinc}(y/2)=\operatorname{sinc}(y/4)\cos(y/4)$。第二式令 $t=\sin^2(y/4)$，两边均为 $\operatorname{sinc}^2(y/4)t(7-16t+8t^2)$。

把 (3) 中各距离乘二，得 $4 K_{2W}^{\mathcal C}=K_W^{\mathcal C}+2 K_{W+1}^{\mathcal C}+K_{W+2}^{\mathcal C}$，且 $W+1=2B$。故 (2) 中 $\rho$ 的系数为
$$
R=K_B^{\mathcal C}-K_W^{\mathcal C}
 -2\big(K_{2B}^{\mathcal C}-K_{2W}^{\mathcal C}\big).
$$
在 (9) 中应用 (10) 第一式，得
$$
\begin{aligned}
\widehat R(\xi)
&=\frac{\xi^2}{2}\int_0^\infty
  \widehat{\mathcal C}(x)\big(-\widehat S(y)+8\widehat S(2y)\big)\,\frac{ds}{s}\\
&=\frac{\xi^2}{2}\int_0^\infty
  \widehat S(x)\big(-\widehat{\mathcal C}(y)+8\widehat{\mathcal C}(2y)\big)\,\frac{ds}{s}\\
&=\widehat{K_W^S}(\xi)-\widehat{K_{W/2}^S}(\xi).
\end{aligned}
\tag{11}
$$
其中 $\xi\ne0$。两项分别作 $s\mapsto1/s$ 和 $s\mapsto1/(2s)$ 的代换，便从第一行得到第二行。拆项合法，因为两个 Fourier 变换均为 $O((1+|y|)^{-4})$。最后一行用 (10) 第二式。$\xi=0$ 时由 (9) 两边同为零。可积函数的 Fourier 变换唯一，且各核由 (1) 连续，故 (7) 逐点成立。(8) 由[定理 12.260](3-12-sharing-area.md#area)和[定理 12.261](3-12-sharing-area.md#unique)得到。$\square$

**直接核对两个常数。** 在 (1) 中对固定距离 $z>0$ 令 $s\sqrt z=v$，便有 $K_z^{\mathcal C}(c)=\sqrt z\, K_1^{\mathcal C}(c/\sqrt z)$。故单点值与带权面积分别正比于距离的 $1/2$ 次矩与 $3/2$ 次矩。由 (2) 或 (11) 前的 $R$，相对于独立交换，两项的相对改变量为
$$
\rho\,(1-2^{\gamma+1})
 \left(\frac{\mathbb E B^\gamma}{\mathbb E W^\gamma}-1\right),
\qquad \gamma=\tfrac12,\ \tfrac32 .
\tag{12}
$$
括号内为上一层配对单独带来的相对改变量除以 $\rho$。本层交叉项的符号恰好相反，绝对值是它的 $2^{\gamma+1}$ 倍。

| 位置块同向时的方差首项 | 上一层对角修正 | 本层交叉修正 | 两项合计 |
|---|---:|---:|---:|
| 单点计数 | $+1.9951\%$ | $-5.6429\%$ | $-3.6478\%$ |
| 长窗积分 | $-4.5750\%$ | $+25.8799\%$ | $+21.3050\%$ |

表中各项分别四舍五入。反向时三列同时变号。由此可见，固定同向和固定反向均只能改善其中一项。核恒等式针对固定相对方向和公平新位，并未涵盖随历史改变的方向。实际筛孔下的极限还要控制大间距协方差及从参考计数到实际谱的误差。

[§12.97　规则与转置](3-12-adjacent-rule.md#rule) · [§12.99　实际谱的极限](3-12-adjacent-limits.md#actual)
