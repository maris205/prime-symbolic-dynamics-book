# 第十二章 §12.91　相邻父格的交叉项怎样改变方差

独立交换时，相邻父格的两个方向互不影响。现在把它们绑定。若只看一行，角度的分布没有改变。若同时看两行，就要分清它们来自同一半块的两个四分之一块，还是来自位置块的左右两半。这两种距离在方差主项中有不同的权重。

<a id="kernel"></a>

## 一　十六种方向规则共用两个修正项

采用[§12.89 的方向约定](3-12-sharing-rule.md#rule)和[§12.90 的公平模型](3-12-sharing-law.md#fair)。本节固定一列正的非降速度 $m_n=2n+O(1)$，$m_n\ge c_* n$，以及 $\nu>0$。记 $Z_\lambda(X)$ 为参考计数减去逐行中点平均，协方差在同一条公平路径上计算。下标 $0$ 专指原来的独立交换，$K_0=K$ 是[§12.78 式 (12)](3-12-interval-decorrelation.md#separation)的核。

沿用该节的折线 $P(z)=\operatorname{dist}(z,\mathbb Z)e_{\lfloor z\rfloor}$，令
$$
\begin{aligned}
\mathcal C(r)&=\frac{(1-|r|)_+^3-4(1/2-|r|)_+^3}{6},\\
S(r)&=\tfrac12\big(\mathcal C(r-1)+\mathcal C(r+1)\big),\\
K_Z^S(c)&=\frac14\int_0^\infty
\mathbb E\left[2S(cs)-S(cs+s^2Z)-S(cs-s^2Z)\right]\frac{ds}{s^2}.
\end{aligned}
\tag{1}
$$
这里 $Z$ 是取值在 $[0,2]$ 的辅助距离变量。因 $S$ 及二阶导数都有界，方括号为 $O(\min(1,s^4))$。所以积分绝对收敛，且定义了连续偶函数。单个 $K_Z^S$ 只在计算修正时使用。

令 $U,V$ 在 $[0,1]$ 上独立均匀。写
$$
\begin{aligned}
W&=1+V-U,\qquad B=(1+W)/2,\\
a&=\tfrac12\big(\lambda(+,+)+\lambda(-,-)\big),\qquad
b=\tfrac12\big(\lambda(+,-)+\lambda(-,+)\big),\\
u&=(a+b)/2,\qquad v=(b-a)/2 .
\end{aligned}
\tag{2}
$$
$W$ 表示跨左右两半的距离，单位是半块长。$B$ 只取 $[1/2,3/2]$ 内的值。

**定理 12.258（共享方向的临界协方差）。** 设相对符号为任意固定的 $\lambda:\{+1,-1\}^2\to\{+1,-1\}$。当 $Y\ge X\to\infty$ 且 $(Y-X)/\sqrt X\to c<\infty$ 时，
$$
\frac{\operatorname{Cov}(Z_\lambda(X),Z_\lambda(Y))}
     {\sqrt X\log_2 X}\longrightarrow K_\lambda(c).
\tag{3}
$$
极限由下文 (8) 给出，只用到 (2) 的 $u,v$。特别地，同向规则 $\lambda_+=1$、反向规则 $\lambda_-=-1$ 和历史规则 $\lambda_*=-\xi_L\xi_R$ 分别对应 $(u,v)=(1,0),(-1,0),(0,1)$。收敛对上述固定速度界和 $\nu$ 一致。

<a id="history"></a>

## 二　先固定四行的位置和两个历史方向

**证明第一步，写出一对父格的交叉项。** 设顶层块长 $M$，位置块长 $D=2d$，这一层有 $d$ 个父格。以 $h_{n,j}(T)$ 记第 $n$ 行在第 $j$ 个父格中的[左右平均半差](3-12-anticorrelation-variance.md#pair)，$\mathbf h_n(T)$ 表示它们组成的向量。条件于先前各层，一族的增量是该族的方向乘上左行半差减右行半差。将两个增量的系数记为 $f_{2k},f_{2k+1}$，两个方向为 $\omega,\lambda\omega$。对高度 $X,Y$，相乘取条件平均就产生两个对角项和一个交叉项。各对之间条件独立，不同层的增量正交。单独一个父格在左右两半各取到一行，位置独立均匀。因此对角项求和仍是原来的协方差。这也处理了只有一个父格的第一层。

取 $d\ge2$。以位置块左端为零、半块长 $d$ 为一，设四行位置为
$$
p_0\in[0,1/2),\quad p_1\in[1/2,1),\qquad
q_0\in[1,3/2),\quad q_1\in[3/2,2).
$$
对给定的一对格，这四个位置在各自步长 $1/d$ 的网格上独立均匀。事实上，它们是上一层进入同一个祖格的四行，各自只用到四个分离子块内更早的选择。在给定这些位置后，上一层左右两半的实际方向 $\xi_L,\xi_R$ 独立公平。即使其中某个方向是当时共用符号的第二个使用者，给定更早的全部选择后它仍然公平。这一步用的是前一层的两个位置块各自拥有新的公平位。

沿用[§12.89 式 (5)](3-12-sharing-rule.md#parents)，令 $i=(1-\xi_L)/2,\ j'=(1-\xi_R)/2$。第 $2k$ 格取得 $p_i,q_{j'}$，第 $2k+1$ 格取得另两行。对位置 $r$ 用 $\mathbf h_r$ 简记该位置原行号的半差向量，置
$$
A_T=\mathbf h_{p_i}(T)-\mathbf h_{q_{j'}}(T),\qquad
B_T=\mathbf h_{p_{1-i}}(T)-\mathbf h_{q_{1-j'}}(T).
$$
于是每个位置块对该层协方差的新增量是下式的期望，
$$
\lambda(\xi_L,\xi_R)\sum_{k=0}^{d/2-1}
\left[(A_X)_{2k}(B_Y)_{2k+1}+(A_Y)_{2k}(B_X)_{2k+1}\right].
\tag{4}
$$
在 (4) 中用同一组辅助位置和方向计算全部 $k$。这是因为每对的这六个变量具有相同的边缘联合分布，期望可逐项相加。真实配对之间无须使用相同的四行。

**第二步，固定四行再平均相位。** 对给定 $s>0$、$c\ge0$ 写
$$
H_s(t)=S(cs+s^2t)+S(cs-s^2t).
$$
在下面的临界层计算中，固定 $p_0,p_1,q_0,q_1,\xi_L,\xi_R$，仅对块起点的相位和折返方向作均匀平均，(4) 的对应表达式为
$$
\boxed{\begin{aligned}
\mathcal L_\lambda(s,c;p,q,\xi)
=\tfrac12\lambda(\xi_L,\xi_R)\big[&
 H_s(p_1-p_0)+H_s(q_1-q_0)\\
 &-H_s(q_{1-j'}-p_i)-H_s(q_{j'}-p_{1-i})\big].
\end{aligned}}
\tag{5}
$$
特别地，式 (5) 尚未对四行的距离取平均。下面给出相位平均及其适用范围。

取 $0<\epsilon<1/4$、$L>1$ 固定，保留
$$
X^{1/2+\epsilon}\le M\le X^{1-\epsilon},
\qquad L^{-1}\le A:=d\sqrt X/M\le L .
$$
其余块和层可按[§12.78 式 (4)](3-12-interval-decorrelation.md#variance)的估计舍去。具体地，每对系数平方 $(f_{2k}+\lambda f_{2k+1})^2\le2(f_{2k}^2+f_{2k+1}^2)$，取期望后右端等于独立模型相应两族方差和的两倍。因此对两个高度的协方差用 Cauchy–Schwarz，所舍部分除以 $\sqrt X\log_2 X$ 后至多为 $O(\epsilon+1/L)+o(1)$。

在一个保留的顶层块内，长 $2d$ 的位置块左端为 $n_l=M+2dl$，$0\le l<N=M/(2d)$。令
$$
x_l=n_l/M,\quad f_X(n)=\sqrt{(X/n)^2-4\nu^2},\quad
z_l=d f_X(n_l),\quad s=A/x_l .
$$
按[§12.78 式 (5)–(6) 及临界间距的展开](3-12-interval-decorrelation.md#separation)，位置 $r$ 在两个阈值下的 $dL_n$ 分别为
$$
z_l-s^2r+o(1),\qquad z_l-s^2r+cs+o(1).
$$
除去 $o(N)$ 个位置块，两个高度的全部读数 $L_n$ 与 $f_X(n_l)$ 落在同一个开单位区间。因为它们相差至多 $O_{c,L}(\sqrt X/M)$，而相邻 $f_X(n_l)$ 相距与 $\sqrt X/M$ 同阶，触及整数的块数为 $O_{c,L}(1+X/M)=o(N)$。每个例外块的 (4) 仍一致有界，每个 $\mathbf h$ 只有至多一个非零分量，且模至多为 $1/2$。

在其余块中，先看 $\lfloor f_X(n_l)\rfloor$ 为偶数的情形。在 $d$ 倍坐标上，每行用 $P(z_l-s^2 r)$、$P(z_l-s^2r+cs)$ 近似，扣掉整段所用的格号平移。误差在向量范数中为 $o(1)$，因为 $P$ 是 Lipschitz 的，网格换成积分的误差是 $O(d/M)$。若为奇数段，格号顺序反转，向量还要整体变号。两向量的乘积不受这个负号影响。因 $d$ 是偶数，格号平移保留偶奇次序，反转则把每对中的两个格互换。计算 (4) 时可先将向量在整段外补零，再在所有整数格对上求和。这样靠近格边缘的 $o(1)$ 近似也保持有效。

现在需要的均匀分布比独立交换多一个变量，
$$
\big(x_l,\ f_X(n_l)\bmod2,\ z_l\bmod2\big)
\quad\text{在 }[1,2]\times[0,2)^2\text{ 上趋于均匀}.
\tag{6}
$$
确实，固定不全为零的整数 $m,h$，相位为 $(m+hd) f_X(M+2dl)/2$。因 $d\to\infty$，当 $h\ne0$ 时二阶导数绝对值与 $X^{-1/2}$ 同阶。当 $h=0$ 时与 $1/(d\sqrt X)$ 同阶。由[§12.42 式 (8) 的二阶导数估计](3-12-shared-full.md#survivors)，前一种指数和在任意连续子段上为 $O_{m,h,L}(X^{1/4})$，后一种为
$$
O_{m,L}\left(\frac{N}{\sqrt{d\sqrt X}}+\sqrt{d\sqrt X}\right)=o(N),
$$
这里 $d\sqrt X\asymp M\le X^{1-\epsilon}$。对两个周期变量分别用三角多项式逼近，再将 $x_l$ 分成小段，得到 (6)。只依赖第二变量整段奇偶的指示函数也可用连续的上下界逼近，因为分界线的测度为零。关于 $A$ 和四行坐标的连续部分可以在紧集上用有限网格一致逼近，故相位平均与四行的网格平均可以依次进行。

记 $\mathcal T e_{2k}=e_{2k+1},\ \mathcal T e_{2k+1}=e_{2k}$。由 (6)，两种折返方向各占一半。故在 (4) 的每个有序格对乘积之和中，折返平均把 $\sum_k a_{2k}b_{2k+1}$ 换成 $\langle a,\mathcal T b\rangle/2$。剩余的相位平均为
$$
\frac12\int_0^2\langle P(z),\mathcal T P(z+w)\rangle\,dz
=\tfrac12\big(\mathcal C(w-1)+\mathcal C(w+1)\big)=S(w).
\tag{7}
$$
这是因为 $z$ 在前一格时只与后一格相乘，在后一格时只与前一格相乘。将 (4) 中的两个乘积分别展开，每种距离 $t$ 的两种时间次序各给出 $S(cs+s^2t)$ 与 $S(cs-s^2t)$ 中的一项。计入折返平均的 $1/2$，即得 (5)。

**第三步，平均四行的距离。** 由 (5) 的连续性，可以把四个位置的网格平均换成各自在四分之一块上的均匀积分。两个同半距离 $p_1-p_0,q_1-q_0$ 的分布均为 $W/2$。当 $\xi_L=\xi_R$ 时，两个跨半距离是 $q_1-p_0,q_0-p_1$，分别服从 $1+W/2,W/2$ 的分布。方向相反时，两个跨半距离是 $q_0-p_0,q_1-p_1$，均服从 $B$ 的分布。把同向和反向情况各取一半，再从各自的两个跨半距离中等可能选一个，正好得到 $W$ 的分布，因为这等价于在左右两半中各自均匀取一行。

因此 (5) 的平均是
$$
u\,\mathbb E[H_s(W/2)-H_s(W)]
+v\,\mathbb E[H_s(W)-H_s(B)] .
$$
这里只用到各距离的边缘分布。仿照[定理 12.226 式 (7) 后的积分拼接](3-12-interval-decorrelation.md#variance)，每层除以 $\sqrt X$ 后，先对 $x\in[1,2]$ 取平均，再乘 $1/(2A)$。代换 $s=A/x$ 后得到在 $[A/2,A]$ 上对 $ds/(2s^2)$ 的积分。各层拼满正轴。顶层块数再贡献 $\log_2 X$ 前的因子 $1/2$。先让 $X\to\infty$，再令 $L\to\infty$、$\epsilon\downarrow0$，由 (1) 得
$$
\boxed{\quad
K_\lambda(c)=K_0(c)
+u\big(K_W^S(c)-K_{W/2}^S(c)\big)
+v\big(K_B^S(c)-K_W^S(c)\big).
\quad}
\tag{8}
$$
这证明了 (3)。$\square$

<a id="constants"></a>

## 三　同一个高度的三个方差常数

在 $c=0$ 处，$S(0)=0$ 且 $2S(r)=\mathcal C(r-1)$ 对 $r\ge0$ 成立。由 (1) 令 $r=s^2 Z$，得
$$
K_Z^S(0)=-\frac{J_1}{8}\,\mathbb E\sqrt Z,\qquad
J_1=\int_0^\infty\mathcal C(r-1)\frac{dr}{r^{3/2}}
=\frac8{15}(9\sqrt6-7\sqrt2-12)>0 .
\tag{9}
$$
$Z=0$ 的贡献直接取零。为核算末式，按[§12.78 的四个指示函数卷积](3-12-interval-decorrelation.md#variance)，
$$
\mathcal C(r-1)=\tfrac16\sum_{k=0}^4(-1)^k\binom4k(k/2-r)_+^3 .
$$
先对完整的 $\mathcal C(r-1)$ 分部积分一次，因其在原点为 $O(r^3)$，边界项为零。再逐项积分，得 $J_1=-(16/15)\sum_{k=0}^4(-1)^k\binom4k(k/2)^{5/2}$，即 (9)。若在分部积分前拆项，单项在原点可能发散。

由 $\mathbb E\sqrt W=8(2\sqrt2-1)/15$ 和
$$
\mathbb E\sqrt B-\mathbb E\sqrt W=J_1/4 ,
$$
得到
$$
\boxed{\begin{aligned}
K_\lambda(0)&=K_0(0)-u\,\delta_1-v\,\delta_2,\qquad
K_0(0)=16(5\sqrt2-6)/225,\\
\delta_1&=\frac{(2\sqrt2-1)(1-1/\sqrt2)}{15}\,J_1,\qquad
\delta_2=J_1^2/32 .
\end{aligned}}
\tag{10}
$$
两个期望可直接在单位正方形上积分。一般地，若 $x\ge0,\ \gamma>0$，则
$$
\mathbb E(x+W)^\gamma
=\frac{(x+2)^{\gamma+2}-2(x+1)^{\gamma+2}+x^{\gamma+2}}
       {(\gamma+1)(\gamma+2)} .
$$
令 $\gamma=1/2$，分别代入 $x=0,1$ 即可。$B$ 与 $W$ 均值相同，而平方根是严格凹函数。将 $W$ 向均值收缩一半，平方根均值严格增加。这解释了历史规则对计数方差的改进。

| 相对方向 | $K_\lambda(0)$ 近似值 | 对独立交换的改变量 |
|---|---:|---:|
| 独立交换 | $0.07616482$ | $0$ |
| 同向 $+$ | $0.07338647$ | $-\delta_1$ |
| 反向 $-$ | $0.07894318$ | $+\delta_1$ |
| 历史规则 $*$ | $0.07597557$ | $-\delta_2$ |

十六种规则均有 $|u|+|v|\le1$，故方差主项始终严格为正。同向规则将首项系数降低约 $3.65\%$。计数误差的标准差仍是 $X^{1/4}\sqrt{\log X}$ 量级。窗口面积还取决于不同高度的协方差，单凭本表不能判断。

<a id="separation"></a>

## 四　远距的计数和面积端点

记 $P_\lambda(R)$ 为[§12.85 式 (1)](3-12-interval-area.md#energy)的中心化面积，交换路径和 $Z_\lambda$ 相同。这里 $P_\lambda$ 是标量，与前面的向量折线 $P(z)$ 分开使用。

**命题 12.259（共享方向下的远距分离）。** 固定 $C>1$，设 $X<Y\le CX$，$(Y-X)/\sqrt X\to\infty$。在上述公平模型中，
$$
\begin{aligned}
\operatorname{Cov}(Z_\lambda(X),Z_\lambda(Y))&=o(\sqrt X\log X),\\
\operatorname{Cov}(P_\lambda(X),P_\lambda(Y))&=o(X^{3/2}\log X).
\end{aligned}
\tag{11}
$$
两个端点均用同一速度列，结论对给定速度界和 $\nu$ 一致。

**证明。** 对计数表，沿用定理 12.258 第二步的删层估计。对面积表，按[引理 12.247 第一步](3-12-interval-long.md#ends)删层，因 $Y\asymp X$ 而常数可依赖 $C$。具体地，[引理 12.242](3-12-interval-area.md#energy)对每层的面积系数给出一致的平方和上界，合用符号后至多乘二。因此两种协方差各按 (11) 的尺度归一化后，删层代价至多为 $O_C(\epsilon+1/L)+o(1)$。

对保留层的每个位置块 $I$，令 $J_I(R)$ 为 $L_n(R)$ 在块内的最小值到最大值这段区间按 $v\mapsto\operatorname{dist}(v,2\mathbb Z)$ 折回 $[0,1]$ 后的像，$R=X,Y$。该区间长度为 $O_{C,L}(\sqrt X/M)=O_{C,L}(1/d)$。一对父格只要任一格闭包与 $J_I(R)$ 相交，就称这对格在 $R$ 处触及。每块只有 $O_{C,L}(1)$ 对触及。未触及时，计数表合用后的系数为零，面积表合用后的系数为 $O(1)$，后者用[§12.85 式 (4)](3-12-interval-area.md#energy)。触及时，两种系数分别为 $O(1)$ 和 $O_C(\sqrt X)$。

若同一对格在两端都触及，则两个折回值的距离至多为 $2/d$。所以该块里每一行 $n$ 都满足
$$
\operatorname{dist}\big(f_Y(n)\pm f_X(n),2\mathbb Z\big)
\ll_{C,L}\sqrt X/M
$$
中的至少一个符号。这里已将折回前的值分别换成 $L_n(X),L_n(Y)$，再把速度参数 $m_n/2$ 换成 $n$。由[§12.78 式 (10)–(11)](3-12-interval-decorrelation.md#separation)，满足此条件的行数为 $o(M)$，故两端同时触及的位置块数为 $o(M/D)=o(\sqrt X)$。

逐层的协方差是合用系数乘积之和的期望。于是计数表每个保留层的贡献为 $o(\sqrt X)$。面积表中两端均触及的贡献为 $o(X^{3/2})$，只触及一端的贡献为 $O_{C,L}(X)$，均不触及的贡献为 $O(M)$。每个 $M$ 只保留 $O_L(1)$ 层。相加后再让 $\epsilon\downarrow0,\ L\to\infty$，即得 (11)。$\square$

[§12.90　公平路径](3-12-sharing-law.md#fair) · [§12.92　窗口面积的常数](3-12-sharing-area.md#area) · [§12.93　实际谱上的极限](3-12-sharing-limits.md#actual)
