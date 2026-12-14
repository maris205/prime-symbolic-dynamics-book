# 第十章 §10.9　当语言损失集中在少数时刻

[§10.8](3-10-entropy-recovery.md#critical-kernel) 在临界幂次下得到了连续周期函数 $a$。若日程长时间接近满支，偶尔才回落，少量时刻就可能承担整段时间内的语言损失。此时连续函数要换成测度。本节给出正反两个方向的判据，并说明旧反演公式在哪一步要改用单侧导数。

<a id="loss-measure"></a>

## 一　从端点权重到尺度极限

只要求 [§6.15 式 (1)](2-6-driven-language-phase.md#survival) 的偶映射条件以及 $M_i\to\infty$。仍用区间初值可以自由选择的严格符号词。记
$$
d_i^*=\frac12 D_i^{\rm end}
=\frac12\sum_{r\ge1}(1+s_{i,r})2^{-r},\qquad
\mu_n=\sum_{i\ge1}d_i^*\delta_{i/n}\quad\text{在 }(0,\infty)\text{ 上}.
\tag{1}
$$
这里 $\delta_x$ 是点质量。$d_i^*\to0$，但一群越来越密的小权重可能在尺度极限中形成一个原子。第零行不参与测度，仍保留在矩阵内。

设 $S_N=S_N(1/2)$，$B_N=S_N^{-1}$，$J_N=4\|B_N\|_{\rm HS}^2/N^2$。改变截断长度而保持同一日程，令
$$
F_n(R)=\frac{\lfloor nR\rfloor^2}{n^2}J_{\lfloor nR\rfloor}
      =\frac4{n^2}\sum_{0\le i\le j<\lfloor nR\rfloor}|(B_{\lfloor nR\rfloor})_{ij}|^2.
\tag{2}
$$
空和取零。注意分母一直用 $n^2$。对下文考察的尺度列 $n\to\infty$，假设
$$
\sup_n\mu_n([r,R])<\infty\qquad(0<r<R<\infty).
\tag{3}
$$
这只限制相对位置在紧区间内的损失总量，允许随时间累积的损失无界。

**定理 10.19（局部损失与谱和的等价收敛）。** 在 (3) 下，以下两件事等价。

1. $\mu_n$ 模糊收敛到局部有限的正测度 $\mu$，即对每个连续紧支集测试函数，积分都收敛。
2. 对每个 $R>0$，$F_n(R)$ 都有极限。

极限关系为
$$
\boxed{\quad F(R)=\int_0^R\int_0^y
                 \exp\{-2\mu((x,y])\}\,dx\,dy .\quad}
\tag{4}
$$
谱和的收敛在紧区间上一致。$\mu$ 由整条 $F$ 唯一确定。

**正向证明。** 固定 $0<x<y<R$，使 $x,y$ 都不是 $\mu$ 的原子。取 $i=\lfloor nx\rfloor$、$j=\lfloor ny\rfloor$。由区间端点略作内外逼近，
$$
\sum_{k=i}^{j-1}d_k^*\longrightarrow\mu((x,y]).
$$
[引理 10.12](3-10-entropy-recovery.md#window-loss) 对任意这样的晚期窗口一致成立。因 $M_k\to\infty$，引理的 $m$ 可趋于无穷，(3) 保证累计损失有界。所以
$$
(B_{\lfloor nR\rfloor})_{ij}\longrightarrow
\tfrac12\exp\{-\mu((x,y])\}.
$$
把每个矩阵元填入边长 $1/n$ 的小方格，末尾不足一格处补零。原子至多可数，故上述极限对开三角形内几乎处处的点成立。所有矩阵元的模至多为 $1$，由支配收敛得到 (4)。这同时给出阶梯核的 $L^2$ 收敛。$F_n$ 非减，$F$ 连续，在任一紧区间上用有限分点夹逼可得一致收敛。$\square$

<a id="recover"></a>

## 二　把跳跃也反演出来

**定理 10.20（测度反演）。** 记 $f(R)=F'_+(R)$ 为右导数。则 $f$ 处处为正、右连续、局部有界变差，在每个紧子区间上有正下界。以下是局部有限测度的等式，
$$
\boxed{\quad 2\,d\mu=\frac{dR}{f(R)}-d\log f(R).\quad}
\tag{5}
$$
其中 $d\log f$ 为右连续函数 $\log f$ 的 Lebesgue–Stieltjes 符号测度。特别地，
$$
2\mu((r,R])=\int_r^R\frac{dt}{f(t)}-\log\frac{f(R)}{f(r)},\qquad
\mu(\{R\})=\tfrac12\log\frac{F'_-(R)}{F'_+(R)} .
\tag{6}
$$

**证明。** 取右连续原函数 $A$，使 $A(1)=0$、$A(y)-A(x)=\mu((x,y])$。置
$$
L(y)=\int_0^y e^{2A(x)}dx .
$$
$A$ 非减，故下端积分有限且 $L(y)>0$。式 (4) 的内积分是 $e^{-2A(y)}L(y)$。它右连续，左极限存在，故正好等于 $f(y)$，左极限为 $F'_-(y)$。在任一紧子区间上 $A$ 有界、$L$ 绝对连续且有正下界。于是
$$
\log f=-2A+\log L,\qquad
d\log L=\frac{e^{2A(R)}}{L(R)}\,dR=\frac{dR}{f(R)} .
$$
相加得到 (5)。取半开区间及单点便得 (6)。这一写法保留了跳跃的对数比，直接把跃变量除以右端值通常会给出错误的原子质量。$\square$

**定理 10.19 的反向证明。** 由 (3)，任一子列都有模糊收敛的子子列。具体地，在 $[1/j,j]$ 上取连续紧支集函数的可数稠密集，依次取积分收敛的子列并对角化。局部质量界将极限延拓为正线性泛函，由测度表示定理得局部有限测度。正向结论使所有这样的极限都产生同一条 $F$。式 (6) 给出所有半开区间的质量，故极限唯一，原列收敛。$\square$

若 $d\mu=a(\log_2 R)\,dR/R$ 且 $a$ 连续，(5) 恰化为 $a(\log_2 R)=R(1-F''(R))/(2F'(R))$。若有原子，通常的二阶导数在相应位置不存在。若还有奇异连续部分，只看几乎处处的二阶导数也会漏掉它。

<a id="dyadic"></a>

## 三　一个尺度周期决定整个衰减指数

**定理 10.21（二倍尺度与临界指数）。** 若 (1) 沿 $n=2^k$ 的整列模糊收敛，或等价地在 (3) 下 (2) 沿该整列收敛，则
$$
\mu(2E)=\mu(E),\qquad F(2R)=4F(R),\qquad f(2R)=2f(R)
\tag{7}
$$
对所有 Borel 集 $E\subset(0,\infty)$ 及 $R>0$ 成立。长度 $N$ 的允许词比例满足
$$
p_N=N^{-\zeta+o(1)},\qquad
\boxed{\quad
\zeta=\frac{\mu((1,2])}{\log2}
=\frac12\left(\frac1{\log2}\int_1^2\frac{dR}{f(R)}-1\right).\quad}
\tag{8}
$$

**证明。** $\mu_{2n}(E)=\mu_n(2E)$。两边对连续紧支集函数取极限即得第一式，(4) 同比换元得第二式，右求导得第三式。式 (6) 在 $(1,2]$ 上给出两个指数表达式相等。

为处理边界原子，选 $1<r<2$ 使 $r,2r$ 无原子。由 (7)，$\mu((r,2r])=\mu((1,2])$。原时间块 $(2^jr,2^{j+1}r]$ 上的损失和趋于该值。完整块作 Cesàro 平均，末端不足一块的损失有界，得到 $\sum_{i<N} d_i^*=\zeta\log N+o(\log N)$。损失发散时用[定理 6.38](2-6-entropy-profile.md#loss-sum)，收敛时用[定理 6.34](2-6-driven-language-phase.md#phase-theorem)，两者均得 (8)。$\square$

任取某个稀疏子列得到的极限未必满足 (7)。即使整列收敛，$\zeta=0$ 也无法判断正比例存活。例如全满日程与 $d_i=c-u_{t_i-1}\asymp(i\log i)^{-1/\gamma}$ 的单调日程都给出 $\mu=0$、$F(R)=R^2/2$。后者的总损失发散，需用[迹类判据](3-10-language-schatten.md#trace-test)分辨。

<a id="sparse-bv"></a>

## 四　有原子时还可稀疏取样吗

**推论 10.22。** 保持定理 10.21 的假设。对 $[1,2]$ 的分割 $\mathcal P$，沿用 [§10.8 式 (14)](3-10-entropy-recovery.md#sparse) 的 $Z(\mathcal P,F)$。记 $h_*$ 为最大格长，$c_0=\inf_{[1,2]} f>0$。仍有嵌套细分单调不减的下界，且
$$
0\le\zeta-Z(\mathcal P,F)
\le\frac{h_*\,\operatorname{Var}_{[1,2]}(f)^2}{2c_0^3\log2}.
\tag{9}
$$
若 $n=2^k$，$\mathcal P_n$ 选自 $N/n$ 的整数格点且 $h_*\to0$，则 $Z(\mathcal P_n,F_n)\to\zeta$。

**证明。** 每格的割线斜率等于 $f$ 的格均值。倒数的凸性及 §10.8 中的方差恒等式仍然适用。长 $h$ 的一格 $I$ 上，平方偏差积分至多 $h\operatorname{Var}_I(f)^2$，求和即得 (9)。

对有限数据，以最细格 $((N-1)/n,N/n]$ 上的割线斜率定义阶梯函数 $s_n$。由[末列恒等式](3-10-entropy-recovery.md#adjacent)，
$$
s_n(R)=\frac4n\sum_{i<N}|(B_N)_{i,N-1}|^2=\frac Nn g_N.
$$
在 $R$ 非原子时，定理 10.19 的逐元论证取右端 $j=N-1$，再对左端积分，得到 $s_n(R)\to f(R)$。它们一致有界。对 $n/2\le i\le3n/4$，窗口损失由 (3) 一致控制，引理 10.12 保证这些末列元最终有统一正下界，故 $s_n$ 也有统一正下界。由支配收敛，$s_n\to f$ 于 $L^1[1,2]$。

在任一较粗分割上取格均值是 $L^1$ 压缩，且 $f$ 与其格均值的 $L^1$ 距离至多 $h_*\operatorname{Var}(f)$。所以粗格斜率也在 $L^1$ 中趋于 $f$。由统一正下界可取倒数再积分，即得结论。全程没有要求原子处的末列读数收敛到指定一侧。$\square$

**不必把起始尺寸固定在二的幂。** 对任意整数尺度子列，可再选子列使 $n/2^{\lfloor\log_2 n\rfloor}\to\lambda\in[1,2]$。在连续紧支集测试函数上换尺度，由一致连续性和 (3) 得到 $\mu_n\to\mu^\lambda$，其中 $\mu^\lambda(E)=\mu(\lambda E)$。此时 $f^\lambda(R)=f(\lambda R)/\lambda$。虽然曲线变了，$\mu^\lambda((1,2])=\mu((1,2])$。将上面的格均值证明用于这个子列，仍得到同一个 $\zeta$。因此只要分割覆盖 $[1,2]$ 且最大格长趋零，指数估计对任意整数起始尺寸 $n\to\infty$ 都收敛。

[下一节　哪些极限能由原二次映射实现](3-10-quadratic-realization.md) · [原子处的数值复算](3-11-atomic-profile.md)
