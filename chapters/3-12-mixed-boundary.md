# 第十二章 §12.58　让不同速度在窗端交换

[§12.55](3-12-graph-sparse.md#sparse)的计数障碍用到了一个分离性质。距离矩阵尽管很复杂，一次酉变换就能把它化为速度列。此后每种速度走完窗口，仍回到同一条通道。现在让它从另一条通道回来。我们先在任意酉返回下解决自伴性，再选择一个可以算到底的例子。

<a id="boundary"></a>

## 一　端点应当接合哪个量

在[§12.51](3-12-graph-operator.md#operator)的归一化距离空间中，令 $S$ 是严格正、有紧预解式的自伴速度算子，$W=S^{-1}$。以下用 $S$ 的标准正交本征基，$S e_j=s_j e_j$，按重数非降排列。距离与符号合成的纤维记为 $\mathcal K=\ell^2(\mathbb N_{\ge1})\otimes\mathbb C^2$，位置空间为 $\mathcal H=L^2((0,1);\mathcal K)$。$S,W$ 自然延伸到位置和符号空间，在这些坐标上不改变分量。令 $U$ 是 $\mathcal K$ 上任意酉算子。

先只看两条速度 $a\ne b$，记 $S_2=\operatorname{diag}(a,b)$。如果令 $f(1)=U f(0)$、$f'(1)=U f'(0)$，对 $-S_2^2 f''$ 积分分部，会留下含 $U^* S_2^2 U-S_2^2$ 的边界项。给定端值与端导可取三次多项式实现，因此这项对所有试验函数消失的充要条件是 $U$ 与 $S_2^2$ 对易。

**命题 12.176（加权端值）。** 令 $w=S_2 f$，要求
$$
w(1)=U w(0),\qquad w'(1)=U w'(0).
\tag{1}
$$
则任意酉 $U$ 都使 Green 边界项消失。在原变量上，两次接合都用 $S_2^{-1} U S_2$，它保持端点的加权范数 $\|S_2 f\|$。

**证明。** 对另一试验函数 $g$ 记 $z=S_2 g$。边界型为
$$
\big[\langle w,z'\rangle-\langle w',z\rangle\big]_0^1 .
$$
代入 (1) 并用酉性即得零。最后一句由直接相乘得到。$\square$

这里的变量选择保留了[跨层均方差](3-12-return-form.md#increment)作用在加权观测 $Sf$ 上的含义。筛法还没有指定端点如何接合。(1) 是一类可检验的返回假设。它也不要求 $S^{-1}US$ 在无穷维原坐标中有界。

<a id="operator"></a>

## 二　任意酉返回下的定义域和紧性

令 $D_p$ 为[§12.32 式 (2)](3-12-return-form.md#increment)的跨层差算子，$0<p<1$，$c>0$。写
$$
\begin{aligned}
\mathcal V_U&=\{w\in H^1((0,1);\mathcal K):w(1)=Uw(0)\},\\
Q_U(f)&=4\big(\|w'\|^2+c\langle w,D_p w\rangle\big),\quad
w=S f,\qquad \mathcal D(Q_U)=W\mathcal V_U .
\end{aligned}
\tag{2}
$$
在型域中只要求端值接合。端导条件将从算子域推出。

**定理 12.177（任意酉接合）。** 型 (2) 稠定、闭且严格正。设
$$
\begin{aligned}
A_U w&=-w''+c D_p w,\\
\mathcal D(A_U)&=\{w\in H^2((0,1);\mathcal K):w(1)=Uw(0),\
                                      w'(1)=Uw'(0)\}.
\end{aligned}
$$
则 (2) 所对应的自伴算子满足
$$
\boxed{\begin{aligned}
L_U f&=4S A_U w,\quad w=S f,\\
\mathcal D(L_U)&=\{Ww:w\in\mathcal D(A_U),\ A_U w\in\mathcal D(S)\},\\
L_U^{-1}&=\tfrac14 W A_U^{-1} W .
\end{aligned}}
\tag{3}
$$
$L_U$ 及 $\mathscr H_{\varepsilon,U}=\mathcal A+\varepsilon\,d\Gamma(L_U)$ 都有紧预解式，后者取 $d\Gamma(L_U)$ 的域，$\varepsilon>0$。常数仍是提升后唯一的零方向。

**证明。** 由 $(1-\sqrt p)I\le D_p\le(1+\sqrt p)I$，型范数与 $w$ 的 $H^1$ 范数等价。端点迹连续，$\mathcal V_U$ 闭。$W$ 有界单射，故用 $w\mapsto Ww$ 把这个完备空间送到型域即得闭性。有限多速度、支撑在开窗内的光滑函数属于型域并且稠密。下界为 $4c(1-\sqrt p)s_1^2\|f\|^2$。

先在 $w$ 变量中考虑除去因子 $4$ 的型。由紧支撑测试得分布二阶导数在 $L^2$ 内，故 $w\in H^2$。积分分部后，试验函数在左端可任取 $v\in\mathcal K$，右端取 $Uv$，例如用线性插值连接。这给出 $U^*w'(1)=w'(0)$。反向代入验证充分性，故相应算子正是 $A_U$，且它有有界逆。再令 $f=Ww$，用 $Wz$ 测试。右端 $\langle F,Wz\rangle=\langle WF,z\rangle$，所以 $L_U f=F$ 等价于 $4A_U w=WF$。因为 $\operatorname{Ran} W=\mathcal D(S)$，得到 (3)。这也说明无穷维中为什么要在两个端点条件之外保留最后一个域条件。

设 $P_N$ 投影到前 $N$ 个速度，两种符号都保留。在型单位球内，
$$
\|(I-P_N)f\|\le s_{N+1}^{-1}\|w\|\longrightarrow0
$$
一致成立。$P_N f$ 在有限维值的 $H^1$ 中有界，因而在 $L^2$ 中预紧。合起来得到型域嵌入的紧性，故 $L_U^{-1}$ 紧。这里并未把只作用于距离的 $W$ 当成整个位置空间上的紧算子，也不需要 $P_N$ 保持端点条件。最后按[定理 12.104 的占据数证明](3-12-return-form.md#fock)提升，$\mathcal A$ 是有界非负自伴扰动，结论成立。$\square$

<a id="pair"></a>

## 三　一个每次都换通道的返回

以下保留符号偶、奇两个子空间。偶分量继续取恒等返回。在奇分量中，把**排好序的速度本征向量**第 $2n-1,2n$ 个配成一组。取固定 $0<\theta<\pi$，
$$
a=s_{2n-1},\qquad b=s_{2n},\qquad
U_\theta=\begin{pmatrix}0&1\\ e^{i\theta}&0\end{pmatrix},
\qquad U_\theta^2=e^{i\theta}I .
\tag{4}
$$
此后 $U$ 在奇分量上为这些矩阵的直和。若速度有重数，就先固定重数空间中的基。这个决定可以改变返回对原始距离观测的作用。筛层所在的整数距离基与这里的速度基通常不同。

**命题 12.178（两段通道）。** 在 $a\ne b$ 的每一组中，$U_\theta$ 与速度矩阵不对易，没有非零本征函数可以只占一条通道。对第一阶符号奇分量，先取 $B=0$。令 $\kappa=2\pi\sqrt\varepsilon$，$x=\omega/\kappa$，其中 $\omega$ 是能量的平方根。该组的谱方程等价于
$$
\begin{gathered}
-u''+cu=\pi^2 x^2\,r(y)^{-2}u,\qquad
r(y)=\begin{cases}a,&0<y<1,\\ b,&1<y<2,\end{cases}\\
u(2)=e^{i\theta}u(0),\qquad u'(2)=e^{i\theta}u'(0).
\end{gathered}
\tag{5}
$$
在 $1$ 处 $u,u'$ 均连续，范数平方为 $\int_0^2 |u|^2 r^{-2}\,dy$。

**证明。** 直接比较矩阵乘积。若一条通道恒零，由 (1)、(4)，另一条的端值及端导均为零，常微分方程的解也恒零。由 $D_p=I$ 在奇分量成立，将 $w_1(y)$ 放在第一段、$w_2(y-1)$ 放在第二段，(1) 正好给出接缝连续性和 (5) 的总相位。用 (3) 的特征方程和 $f=S^{-1}w$ 即得微分方程及范数。反向切开两段可恢复全部条件。$\square$

下面依次检验两个层次。在[§12.59](3-12-mixed-transfer.md#equation)精确求每组的特征方程，在[§12.60](3-12-mixed-trace.md#test)考察高频平均。即使每条本征函数都跨越两段，仍可能有一个简单的乘积公式控制其平均。[Lean 文件](../lean/MixedReturn.lean)验证 (1) 的边界抵消、(4) 的交换代数以及两段消元，解析域及紧性由本节证明。

[§11.18　返回图和复算](3-11-mixed.md#figure) · [§12.59　两段传递矩阵](3-12-mixed-transfer.md#equation)
