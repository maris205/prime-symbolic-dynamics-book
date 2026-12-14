# 第十章 §10.8　从原矩阵的奇异值恢复重整化轮廓

[§10.7](3-10-language-schatten.md) 先减去了极限矩阵。现在把问题收紧。每次只给出 $S_N(1/2)$ 的奇异值，不给矩阵元和奇异向量。能否看见参数趋近速度的分界？能否恢复[第六章的周期函数](2-6-entropy-profile.md#renormalization)？

记 $S_N=S_N(1/2)$，$\sigma_1\ge\cdots\ge\sigma_N>0$ 是其奇异值。只使用两个实数
$$
m_N=N\sigma_N,\qquad
J_N=\frac4{N^2}\sum_{j=1}^N\sigma_j^{-2}.
\tag{1}
$$
前者描述最容易被压缩的方向，后者把所有方向在求逆时的放大倍数平方后相加。二者的归一化来自同一个积分算子。

<a id="window-loss"></a>

## 一　任意晚期窗口上的一致估计

从 $A_i$ 重新开始，记 $p_{i,n}=2^{-n}N_{i,n}$。令
$$
D_i^{\rm end}=\sum_{r\ge1}(1+s_{i,r})2^{-r},\qquad
B_N=S_N^{-1}.
$$
对 $j=i+n<N$，由 [§10.6 式 (3)](3-10-endpoint-spectrum.md#weighted-endpoints) 有
$$
(B_N)_{i,i+n}=
\begin{cases}
1,&n=0,\\
p_{i,n}(1-N_{i,n-1}/N_{i,n}),&n\ge1 .
\end{cases}
\tag{2}
$$
特别地，非对角元都在 $[0,1/2]$ 中。

**引理 10.12（窗口损失）。** 若 $M_k\ge m\ge4$ 对所有 $k\ge i$ 成立，则对所有 $n\ge1$ 一致有
$$
\begin{aligned}
1-N_{i,n-1}/N_{i,n}&=\tfrac12+O((2/3)^m),\\
-\log p_{i,n}&=\left(\tfrac12+O((2/3)^m)\right)
          \sum_{k=i}^{i+n-1}D_k^{\rm end}+O(m2^{-m}).
\end{aligned}
\tag{3}
$$
这在窗口损失只有常数量级时仍有效。

**证明。** 将 [§6.16 式 (6)–(8)](2-6-entropy-profile.md#loss-sum) 的起点平移到 $i$。为说明误差的一致性，记 $R_j=N_{i,j}/N_{i,j-1}$，$\lambda_j=1-R_j/2$，$V_n=\sum_{j=1}^n\lambda_j$。由 $M_i\ge m$，前 $m$ 个增长比为 $2$。以后每一步
$$
\lambda_j\le(R_{j-m}\cdots R_{j-1})^{-1}\quad(j>m).
$$
故归纳得到 $R_j\ge3/2$ 且 $\lambda_j\le(2/3)^m$，从而得第一式。

把 $\lambda_j$ 按端点所在行展开，得到
$$
\lambda_j=\sum_{k=0}^{j-1}
\frac{b_{i,k}}{N_{i,k}}\frac{p_{i,k}}{p_{i,j-1}}\,
e_{i+k,j-k},\qquad
e_{l,r}=2^{-r}(1+s_{l,r}).
$$
每行前 $m$ 项为零。把 $p_{i,k}/p_{i,j-1}$ 换成 $1$ 时，利用
$$
0\le p_{i,k}/p_{i,j-1}-1
\le\sum_{t=k+1}^{j-1}(4/3)^{t-k}\lambda_t
$$
并先对 $j$ 求和，误差不超过
$V_n\sum_{l\ge1}(4/3)^l 2^{1-\max(m,l)}=O((2/3)^m)V_n$。
把各行补全的误差不超过
$\sum_{l\ge1}2^{1-\max(m,l)}=O(m2^{-m})$。
$k=0$ 的因子 $b_{i,0}/N_{i,0}=1$，它整行只贡献 $O(2^{-m})$，其余行用第一式。最后 $-\log p_{i,n}=V_n(1+O((2/3)^m))$。对充分大的 $m$ 吸收相对误差即得结论。其余有限个 $m$ 的粗界由[定理 6.34](2-6-driven-language-phase.md#phase-theorem)和 $2^{-M_k}\le D_k^{\rm end}\le2^{1-M_k}$ 给出，增大统一常数即可。$\square$

<a id="section-scale"></a>

## 二　最小奇异值测量多长的窗口

**定理 10.13（有限截断的尺度）。** 若 $M_i\to\infty$，令 $w_i=2^{-M_i}$，定义
$$
L_N=\max\left\{l:\exists\,i\ge0,\ i+l\le N,\quad
                \sum_{k=i}^{i+l-1}w_k\le1\right\}.
$$
则
$$
\|B_N\|\asymp L_N,\qquad \sigma_N(S_N)\asymp L_N^{-1}.
\tag{4}
$$
常数可依赖日程的固定前段。也就是说，控制最小奇异值的是累计禁止权重尚小的最长区间。

**证明。** 定理 6.34 逐窗口应用，结合 (2)，给出
$$
(B_N)_{i,j}\le C\exp\!\left(-\tfrac12\sum_{k=i}^{j-1}w_k\right)
\qquad (i\le j).
$$
从行的对角元向右，或从列的对角元向上，每走过一整块 $L_N+1$ 个位置，累计权重都增加超过 $1$。两种和分别不超过 $C'(L_N+1)$，所以 $\|B_N\|\le C'(L_N+1)$。

取达到最大长度的区间。由于 $w_i\to0$，有 $L_N\to\infty$。去掉开头至多固定多个位置，使此后 $M_k\ge4$，剩余长度仍至少为 $L_N/2$。其中任意子段的累计权重不超过 $1$，故 $p_{i,j-i}\ge e^{-4\log2}=1/16$。引理证明中的 $R_j\ge3/2$ 保证该三角块的每个严格上三角元至少为 $1/48$。在它上面取归一化全一向量测试二次型，即得反向界。$\square$

对 $c-u_t\asymp t^{-\alpha}$，由[定理 6.35](2-6-driven-language-phase.md#quadratic-drift)，$w_i\asymp i^{-\alpha\gamma}$。后半段给出满足权重限制的窗口，而所有晚期项都至少为常数乘 $N^{-\alpha\gamma}$。故 $\sigma_N\asymp N^{-\min(\alpha\gamma,1)}$。同理，原对数漂移有 $\sigma_N\asymp(\log N)^{-2\gamma}$。在 $\alpha\gamma=1$ 和 $\alpha\gamma>1$ 两侧，单凭 $1/N$ 这个阶还不能判断相变。

<a id="slow"></a>

## 三　慢漂移下，最小奇异值直接给出冻结熵缺口

以下仍要求 $1.5\le u_{t_0-1}\le u_{t_0}\le\cdots\uparrow c$。记 $d_i=c-u_{t_0+2i-1}$，并沿用 §6.16 的尺度函数 $Q$ 和常数 $B$，令 $q_i=Q(Bd_i)$，只在充分晚的位置使用。这里 $B$ 为标量，$B_N$ 仍是逆矩阵。

**定理 10.14（慢漂移的首项）。** 设 $c-u_t\sim\kappa t^{-\alpha}$ 且 $0<\alpha\gamma<1$，或 $c-u_t\sim\kappa/(\log t)^2$，$\kappa>0$。则
$$
\boxed{\quad \sigma_N(S_N)\sim q_N\sim2\bigl(\log2-h(c-d_N)\bigr).\quad}
\tag{5}
$$
特别地，对原对数漂移，$\sigma_N\sim 2(-\log p_N)/N$。因此最小奇异值的首项包含[第六章的对数周期起伏](2-6-entropy-profile.md#log-drift)。

**证明。** 两种日程都有 $d_{i+j}/d_i\to1$（固定 $j$），故由 §6.16 式 (15) 得 $D_i^{\rm end}\sim q_i$。同节式 (10) 给出 $q_i\asymp d_i^\gamma$，从而 $q_N\to0$ 且 $Nq_N\to\infty$。

还需要 $q_i$ 非增。回看 §6.16 中的 $H$，对于不撞零的 $x<y$，在符号首次不同时，此前复合的方向就是此前符号的乘积。因此在这一位，累计方向乘积从 $-1$ 变为 $+1$。该位的增量足以抵消以后所有二进权重可能的反向差。若没有不同位则两值相等。由连续性，$H$ 在全区间非减。$\psi^{-1}$ 递减，故 $Q(z)=2-H(\psi^{-1}(z))$ 非减，结论随 $d_i$ 非增而得。

给定小的 $\varepsilon>0$，先选足够晚的固定起点 $I$。由 (2)、(3)，对 $I\le i<j<N$，
$$
(B_N)_{i,j}\le \tfrac12 e^\varepsilon
       \exp\bigl(-(1-\varepsilon)q_N(j-i)/2\bigr).
$$
故这些行组成的尾块，其最大行和、列和都至多为 $1+e^\varepsilon/((1-\varepsilon)q_N)$。固定的早期行由定理 10.13 证明中的逐项上界及 $w_k\asymp q_k$ 可得，每行的平方和为 $O_I(1/q_N)$，这些行合起来的算子范数为 $o(1/q_N)$。令 $\varepsilon\downarrow0$ 得 $\limsup q_N\|B_N\|\le1$。

反过来取末尾 $l=\lfloor\sqrt{N/q_N}\rfloor$ 行列。此时 $l=o(N)$ 而 $lq_N\to\infty$。两种参数律在该段内都有 $d_i/d_N\to1$ 一致。由 $Q$ 的正连续周期因子，$D_i^{\rm end}/q_N\to1$ 也一致。用 (3) 的另一侧，在末块上取归一化全一向量，得到
$$
\|B_N\|\ge(\tfrac12-o(1))\sum_{r=1}^{l-1}
 (1-r/l)\exp\bigl(-(1+o(1))q_N r/2\bigr).
$$
这个和渐近于 $2/q_N$，因几何尾可忽略，而 $r/l$ 带来的相对误差为 $O(1/(lq_N))$。这证明 $\sigma_N\sim q_N$。其余结论由[定理 6.40 和推论 6.41](2-6-entropy-profile.md#same-profile)得到。$\square$

<a id="critical-kernel"></a>

## 四　临界速度下出现的积分算子

设 $c-u_t\sim\kappa t^{-1/\gamma}$。由 [§6.16 式 (10)、(15)](2-6-entropy-profile.md#renormalization)，记
$$
a(\theta)=\frac{(B\kappa)^\gamma}{4}
 \Phi\!\left(\log_\Lambda(K/\kappa)+\theta\right).
\tag{6}
$$
这是严格为正、连续而非常数的周期一函数。由于 $d_i\sim\kappa(2i)^{-1/\gamma}$ 且 $\gamma\log\Lambda=\log2$，有
$$
\tfrac12 D_i^{\rm end}=\frac{a(\log_2 i)+o(1)}{i}.
\tag{7}
$$
原时钟中的因子 $2$ 已进入 (6) 的系数，所带来的额外相移为一个整周期。

**定理 10.15（相位极限）。** 若 $N\to\infty$ 且 $\log_2 N\bmod 1\to\theta$（在圆周上取极限），则 $B_N/N$ 按下述等距嵌入在 Hilbert–Schmidt 范数下收敛到
$$
(\mathcal V_\theta f)(x)=\frac12\int_x^1
  \exp\!\left[-\int_x^y a(\theta+\log_2 t)\frac{dt}{t}\right]f(y)\,dy .
\tag{8}
$$
从小到大数 $S_N$ 的奇异值，则对每个固定的 $j\ge1$，
$$
N\sigma_{N+1-j}(S_N)\longrightarrow \frac1{\sigma_j(\mathcal V_\theta)},\qquad
J_N\longrightarrow J(\theta)=4\|\mathcal V_\theta\|_{\rm HS}^2 .
\tag{9}
$$

**证明。** 把第 $i$ 个标准基向量送到 $\sqrt N\,\mathbf1_{[i/N,(i+1)/N)}$，在阶梯函数子空间的正交补上置零。于是 $B_N/N$ 的积分核在第 $(i,j)$ 个方格上恒为 $(B_N)_{ij}$。固定 $0<x<y<1$，令 $i=\lfloor Nx\rfloor,\ j=\lfloor Ny\rfloor$。由 (7) 和黎曼和收敛，
$$
\frac12\sum_{k=i}^{j-1} D_k^{\rm end}
\longrightarrow\int_x^y a(\theta+\log_2 t)\frac{dt}{t}.
$$
在 (3) 中可令 $m\to\infty$，因为 $i\to\infty$，且该段的累计损失有界。代入 (2) 就得到 (8) 的核。下三角处极限为零。全核被 $1$ 控制，故由支配收敛得到平方可积核的范数收敛。

奇异值逐项收敛由算子范数收敛得出。式 (8) 的核在 $x<y$ 上可分解为一个正函数之比，对任意远离零的子区间，积分后求导可见算子为无限秩，故固定阶奇异值都为正。最后，逆矩阵的奇异值与原矩阵奇异值互为倒数且次序相反，得到 (9)。$\square$

**与另外两种速度比较。** 若 $\sum_i2^{-M_i}<\infty$，任意晚期窗口的损失一致趋零，(8) 中的核退化为 $\frac12\mathbf1_{\{x<y\}}$。这个半倍积分算子的第 $j$ 个奇异值为 $1/((2j-1)\pi)$。事实上，伴随乘自身的核为 $\min(x,y)/4$。特征方程求两次导数得到 $4\lambda f''=-f$，边界条件为 $f(0)=f'(1)=0$，解出即得。因此 $m_N\to\pi,\ J_N\to1/2$。

临界时，$a$ 有正下界，故 (8) 的核在整个开三角形上严格小于上述半倍积分核。对达到算子范数的单位向量取绝对值再比较积分，得到 $\|\mathcal V_\theta\|<1/\pi$。其 Hilbert–Schmidt 范数也严格较小。由相位的紧性和核对相位的连续性，这些严格不等式对所有相位有统一余量。

慢漂移的两种情形中，任何固定 $0<x<y<1$ 对应窗口的累计权重都趋于无穷，由 (2) 和 §6.15 的损失下界，阶梯核几乎处处趋零。相同的支配收敛给出 $J_N\to0$，又由 (5) 有 $m_N\to\infty$。

| 参数缺口 | $N\sigma_N(S_N)$ | $J_N$ |
|:---|:---|:---|
| 原对数漂移，或 $\kappa t^{-\alpha}$ 且 $\alpha\gamma<1$ | 趋于无穷 | 趋于 $0$ |
| $\sim\kappa t^{-1/\gamma}$ | 各相位极限都严格大于 $\pi$，且一致有界 | 非常数相位曲线，严格介于 $0$ 与 $1/2$ |
| $\asymp t^{-\alpha}$ 且 $\alpha\gamma>1$ | 趋于 $\pi$ | 趋于 $1/2$ |

不能将最后一行倒过来作为正比例的充要判据。例如 $d_i\asymp(i\log i)^{-1/\gamma}$ 时，$\sum_i2^{-M_i}$ 发散，但在 $[Nx,Ny]$ 上的权重和趋于零，仍得到 $m_N\to\pi,\ J_N\to1/2$。这个例子中，逐个固定比例的时间窗都接近满支，累积到无限时间仍足以使 $p_\infty=0$。[§10.7 的迹类判据](3-10-language-schatten.md#trace-test) 则覆盖这种边界情况。

<a id="profile-inverse"></a>

## 五　从一条谱曲线反算熵轮廓

临界幂次下，第六章的结论是 $p_L=L^{-\zeta+o(1)}$，其中 $\zeta=\int_0^1a(\theta)\,d\theta$。首项只留下了平均值。下面说明如何从 (1) 中第二个读数恢复 $a$ 的逐点值。

**定理 10.16（逆平方谱和的反演）。** 对 $R>0$，令
$$
F(R)=R^2 J(\log_2 R).
$$
则 $F\in C^2(0,\infty)$，$F'(R)>0$，且
$$
\boxed{\qquad a(\log_2 R)=\frac{R(1-F''(R))}{2F'(R)} .\qquad}
\tag{10}
$$
因此 $J$ 非常数。若参数律的系数 $\kappa$ 与模型常数已知，则由 (6) 可唯一恢复一整周期的 $\Phi$。

**证明。** 由 (8)、(9)，变量替换 $x\mapsto Rx,\ y\mapsto Ry$ 给出
$$
F(R)=\int_0^R\int_0^y
   \exp\!\left[-2\int_x^y a(\log_2 t)\frac{dt}{t}\right]dx\,dy .
$$
外层求导后，$F'(R)$ 是上端为 $R$ 的内层正积分。再求导，下边 $x=0$ 不引起问题，因为被积函数不超过 $1$，在任何远离 $R=0$ 的紧邻域内其关于 $R$ 的偏导有统一上界。故
$$
F''(R)=1-\frac{2a(\log_2 R)}{R}F'(R).
$$
移项即得 (10)。若 $J$ 恒定，$F$ 就是常数乘 $R^2$，(10) 迫使 $a$ 恒定，与[定理 6.39](2-6-entropy-profile.md#renormalization)矛盾。$\square$

**还可少求一次导数。** 置 $g(\theta)=F'(2^\theta)/2^\theta$。由 $F(R)=R^2J(\log_2 R)$ 及 (10)，
$$
g=2J+\frac{J'}{\log2},\qquad
\frac{g'}{\log2}=1-(1+2a)g .
$$
除以正函数 $g$，在一个周期上积分，$\log g$ 的导数积分为零，因而仅为求临界衰减指数时有
$$
\zeta=\frac12\left(\int_0^1\frac{d\theta}{g(\theta)}-1\right).
\tag{11}
$$
这些公式要求整条相位极限曲线。只沿 $N=2^k$ 取截断始终停在相位零。应取 $N_k=\lfloor 2^{k+\theta}\rfloor$ 改变 $\theta$，对各相位分别取极限。有限数据上的二次求导还会放大噪声，唯一性不保证数值稳定性。

<a id="adjacent"></a>

## 六　由相邻尺寸直接计算临界指数

若手头只有有限矩阵的奇异值，如何计算 (11)？直接对 $J_N$ 的极限式作差有一个问题，(9) 中的误差未必小于相邻两项之差。上三角结构允许先把差分精确算完，再取极限。

**推论 10.17（相邻谱和）。** 在定理 10.15 的临界日程下，对 $N\ge2$ 置
$$
g_N=\frac{N^2J_N-(N-1)^2J_{N-1}}{N}
    =\frac4N\sum_{i=0}^{N-1}|(B_N)_{i,N-1}|^2 .
\tag{12}
$$
则 $g_N-g(\log_2 N)\to0$。只用一段从 $n-1$ 到 $2n-1$ 的逆平方谱和，就有
$$
\boxed{\qquad
\zeta=\lim_{n\to\infty}\frac12
\left(\frac1{\log2}\sum_{N=n}^{2n-1}\frac1{Ng_N}-1\right).
\qquad}
\tag{13}
$$

**证明。** $N^2J_N=4\|B_N\|_{\rm HS}^2$。因 $B_N$ 的左上角主块正是 $B_{N-1}$，前 $N-1$ 列的平方范数全部相消，得到 (12)。沿任一相位收敛到 $\theta$ 的子列，在定理 10.15 的证明中取 $i=\lfloor Nx\rfloor$、$j=N-1$。对每个 $0<x<1$ 仍有相同的黎曼和极限，上端换成 $1$。各项有界，故
$$
g_N\longrightarrow
\int_0^1\exp\!\left[-2\int_x^1 a(\theta+\log_2 t)\frac{dt}{t}\right]dx
=\frac{F'(2^\theta)}{2^\theta}=g(\theta).
$$
末个积分等式由 $F'$ 中的变量同比缩放得到。由相位圆的紧性和 $g$ 的连续性，这就推出全序列的差趋于零。将 $a$ 换成其上、下界还得到
$$
\frac1{1+2\max a}\le g(\theta)\le\frac1{1+2\min a}.
$$
所以 (13) 中可将 $g_N$ 换为 $g(\log_2 N)$，总误差为 $o(1)$。以 $x=N/n$ 作黎曼和，被积函数 $1/(xg(\log_2 n+\log_2 x))$ 在 $[1,2]$ 上关于相位一致连续。再令 $v=\log_2 x$，恰好积满一个周期，(11) 给出结论。$\square$

**指数与逐点轮廓的精度要求不同。** 式 (13) 得到 $g_N$ 后只需取平均。若还想逐点恢复 $a$，则用
$$
a(\theta)=\tfrac12\left(\frac{1-g'(\theta)/\log2}{g(\theta)}-1\right).
$$
设相位相隔 $h$ 的两个 $g$ 样值各有至多 $\delta$ 的误差，一阶差商相对真导数的绝对误差至多为 $\omega_{g'}(h)+2\delta/h$，其中 $\omega_{g'}$ 是 $g'$ 的连续模。可先固定相位间距让维数增大，再令间距趋零。若只给带噪声的 $J_N$，还要计入 (12) 中两大数相减造成的误差。可以访问矩阵元时，直接计算末列平方范数能避开这一步相减。

<a id="sparse"></a>

## 七　只取部分尺寸也能读出指数

**推论 10.18（稀疏取样）。** 取分割 $\mathcal P=\{1=R_0<R_1<\cdots<R_m=2\}$。记 $h_j=R_j-R_{j-1}$、$\Delta_j F=F(R_j)-F(R_{j-1})$、$h_*=\max_j h_j$。置
$$
Z(\mathcal P,F)=\frac12\left(
\frac1{\log2}\sum_{j=1}^m\frac{h_j^2}{\Delta_j F}-1\right).
\tag{14}
$$
它是 $\zeta$ 的下界，增加分点后单调不减。若 $c_0=\min_{[1,2]} F'>0$、$L=\max_{[1,2]}|F''|$，则
$$
0\le \zeta-Z(\mathcal P,F)\le
\frac{L^2}{24 c_0^3\log 2}\,h_*^2 .
\tag{15}
$$
对有限截断，取 $n=2^k$，在格点 $R=N/n$ 上令 $F_n(R)=N^2J_N/n^2$。任取由这些格点组成的分割 $\mathcal P_n$，只要最大间距趋于零，就有 $Z(\mathcal P_n,F_n)\to\zeta$。例如在 $[n,2n]$ 内只取 $k+1$ 个近似等距的整数尺寸已经足够。

**证明。** 令 $f=F'$。把 (11) 中的变量换成 $R=2^\theta$，则
$$
(2\zeta+1)\log2=\int_1^2\frac{dR}{f(R)} .
$$
将每小段上的 $f$ 换成段均值 $\mu=\Delta_j F/h_j$ 就得到 (14)。函数 $x\mapsto1/x$ 的凸性给出下界和细分单调性。在任一长度为 $h$ 的小段 $I$ 上有
$$
\int_I\frac{dR}{f(R)}-\frac{h}{\mu}
=\int_I\frac{(f(R)-\mu)^2}{f(R)\mu^2}\,dR
\le\frac{L^2 h^3}{12c_0^3}.
$$
最后一步利用 $\int_I(f-\mu)^2=(2h)^{-1}\int_I\int_I(f(x)-f(y))^2\,dx\,dy$。求和并用 $\sum h_j^3\le h_*^2$，得到 (15)。

对有限数据，在最小格 $[(N-1)/n,N/n]$ 上由 (12) 得 $F_n$ 的割线斜率为 $(N/n)g_N$。因 $n=2^k$，有 $f(N/n)=(N/n)g(\log_2 N)$。故在最小格及其任意连续并集上，
$$
\left|\frac{\Delta_j F_n}{h_j}-\frac{\Delta_j F}{h_j}\right|
\le 2\sup_{N\ge n}|g_N-g(\log_2 N)|+L/n=o(1).
$$
所有斜率最终至少为 $c_0/2$，取倒数并按格长求和的误差仍为 $o(1)$。结合 (15) 即证。$\square$

**有限尺寸的解释。** 对固定 $n$，精确的 $F_n$ 也有正增量，故嵌套细分仍给出不减的估计。最细分割对应 (13) 中把求和范围平移一位到 $n+1,\ldots,2n$。有限估计与 $\zeta$ 的差还包括 $F_n$ 的偏差，(15) 只控制极限曲线上的分割误差。若每个 $F_n$ 样值另有至多 $\delta$ 的测量误差，割线斜率最多再改变 $2\delta/\min_j h_j$。因此尺寸稀疏一些，反而可以降低测量误差的影响。

[第十一章 §11.7　有限截断与相位反演的复算](3-11-endpoint-experiment.md)

若损失集中在少数时刻，$F$ 可能出现折角。[§10.9　测度反演](3-10-loss-measure.md) · [§10.10　原二次映射中的实现](3-10-quadratic-realization.md)
