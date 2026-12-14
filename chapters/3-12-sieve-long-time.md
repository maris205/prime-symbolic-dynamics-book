# 第十二章 §12.30　长时方差多出一个对数，典型路径为何仍按平方根缩放

由[式 (7)](3-12-sieve-generator.md#measures)，锚定扩张差的相关函数在长时间下正比于 $1/t$。把信号累积到时间 $R$，其方差因而具有 $R\log R$ 量级。若据此除以 $\sqrt{R\log R}$，典型路径却会趋于零。这一差别可以从点对的位置直接解释。

全节先取 [§12.28](3-12-sieve-process.md#limit) 的临界窗过程极限，再令对数筛层时间 $R$ 增长。仍记 $b=e^\gamma$、$a_0=2/b$。令
$$
I_R(s)=\int_0^{Rs} Z(t)\,dt,\qquad 0\le s\le1,\qquad
\mathcal D(\mathcal C)=\frac2b\sum_i\frac{K_{d_i}^2}{x_i}.
\tag{1}
$$
$\mathcal C$ 包含所有点对的位置与距离。几乎处处没有位置等于零。下文 $\mathcal D(\mathcal C)$ 是一个随机扩散系数，与上一节的算子定义域记号分开使用。

<a id="variance"></a>

## 一　先固定位置与先平均位置

**定理 12.94（两种方差尺度）。** 几乎处处 $0<\mathcal D(\mathcal C)<\infty$，但 $\mathbb E\mathcal D=\infty$。有
$$
\begin{aligned}
\frac{\operatorname{Var}(I_R(1)\mid\mathcal C)}R
&\longrightarrow \mathcal D(\mathcal C),\\
\operatorname{Var} I_R(1)&=\frac{2V}{b}\,R\log R+O(R).
\end{aligned}
\tag{2}
$$

**证明。** 距离 $d$ 的边数均值为 $\tau\sigma(d)\le\tau d$。有边位于 $[0,d^{-4})$ 的概率至多为 $d^{-3}$，该距离的边数超过 $d^4$ 的概率至多为 $\tau d^{-3}$。由可求和性，几乎处处对充分大的 $d$，边数与逆位置均至多为 $d^4$。再用[跳幅的指数尾](3-12-kernel-tail.md#ratio)，甚至有 $\sum_i|K_{d_i}|/x_i<\infty$。无穷多个距离具有非零跳幅并出现边，给出严格正性。另一方面，仅距离一的贡献取期望就含正数乘 $\int_0^\tau dx/x$，所以均值发散。

给定 $\mathcal C$，仍对初始符号和后来的删除取平均。由[单点方向](3-12-sieve-generator.md#spectrum)的倍率，
$$
C_{\mathcal C}(t)=\mathbb E[Z(0)Z(t)\mid\mathcal C]
=\sum_i K_{d_i}^2 e^{-b x_i t}.
\tag{3}
$$
于是 $2\int_0^\infty C_{\mathcal C}(t)\,dt=\mathcal D(\mathcal C)$。条件方差除以 $R$ 等于 $2\int_0^R(1-t/R)C_{\mathcal C}(t)\,dt$，单调收敛给出第一行。若在 (3) 先对位置平均，得到 $V(1-e^{-b\tau t})/(bt)$。将其乘以 $2(R-t)$ 从零积分到 $R$，即得第二行。$\square$

<a id="diffusion"></a>

## 二　长时函数极限

**定理 12.95（给定构型的扩散极限）。** 对几乎每个无符号构型 $\mathcal C$，在其条件概率下有
$$
\left(\frac{I_R(s)}{\sqrt R}\right)_{0\le s\le1}
\Longrightarrow
\left(\sqrt{\mathcal D(\mathcal C)}\,W(s)\right)_{0\le s\le1}
\quad\text{于 }C[0,1].
\tag{4}
$$
去掉条件以后，仍有 (4)，取 $W$ 为与 $\mathcal C$ 独立的标准布朗运动。特别地
$$
\frac{\sup_{0\le s\le1}|I_R(s)|}{\sqrt{R\log R}}
\xrightarrow{\Pr}0,\qquad
\frac{\mathbb E I_R(1)^2}{R\log R}\longrightarrow 2e^{-\gamma}V>0.
\tag{5}
$$

**证明。** 固定满足上节可和性、位置互异且无零位置的构型。对其上所有符号向量，函数
$$
F(\omega)=\sum_i K_{d_i}s_i,\qquad
g(\omega)=\sum_i\frac{K_{d_i}}{b x_i}s_i
$$
均绝对一致收敛。由 §12.29 的单点公式 $\mathcal A g=F$，此式只在给定构型的符号空间上使用。记构型随时间的状态为 $\omega_t$。令
$$
M_t=g(\omega_t)-g(\omega_0)+\int_0^t F(\omega_u)\,du .
$$
这是一个平方可积鞅。事实上它是删除事件中 $g$ 的增量减去其条件强度积分，每单位时间的条件漂移为 $-\mathcal A g$。其可预测二次变差为
$$
\langle M\rangle_t=\int_0^t h(\omega_u)\,du,\qquad
h(\omega)=\frac1{a_0}\int_0^\tau
\big(g(\Theta_r\omega)-g(\omega)\big)^2\,dr .
\tag{6}
$$
这两式也可由短时间段内恰有一次删除的概率为 $\tau\,dt/a_0+O(dt^2)$、两次以上为 $O(dt^2)$ 推得。对均匀符号分布取平均，由 [§12.29 式 (2)](3-12-sieve-generator.md#operator)，
$\mathbb E(h\mid\mathcal C)=2\langle g,\mathcal A g\rangle_{\mathcal C}=\mathcal D(\mathcal C)$。

对该固定构型，$h$ 有界，去掉其均值以后每个 Walsh 方向的衰减率严格为正。由平方系数可和，中心化后的自相关趋于零。将自相关对时间三角形积分，得到每个固定 $s>0$ 下
$R^{-1}\langle M\rangle_{Rs}\to s\mathcal D(\mathcal C)$ 在条件二次均值下成立。再由变差过程单调和极限连续，对有限网格应用上述收敛即得一致依概率收敛。可预测变差过程的跳幅为零，且 $M_{Rs}/\sqrt R$ 的最大跳幅平方的条件期望至多为 $4\|g\|_\infty^2/R$。由 [Whitt 的鞅函数中心极限定理 2.1(ii)](https://arxiv.org/pdf/0712.1929#page=3)，归一化鞅收敛到 (4) 右侧。减去端点差除以 $\sqrt R$ 的一致误差趋零。积分路径连续，极限也连续，故得到一致拓扑下的收敛。

对有界连续路径泛函作条件期望并用受控收敛，即得无条件的混合分布极限。由 (4) 的紧性再除以 $\sqrt{\log R}$，得到 (5) 第一式。第二式是 (2) 的直接推论。$\square$

这里条件于构型的 $\|g\|_\infty$ 依赖最靠近窗首的点。没有使用一个对所有构型都相同的逆算子界。全空间中零属于连续谱端点，正是需要区分这两种估计的原因。

<a id="tail"></a>

## 三　混合方差为何具有幂律尾

**定理 12.96（极限尾常数）。** 令 $G$ 为独立的标准正态量，$c=2e^{-\gamma}V$。则
$$
\boxed{\quad
\Pr(\mathcal D>y)\sim\frac{c}{y},\qquad
\Pr\!\left(\left|\sqrt{\mathcal D}\,G\right|>y\right)\sim\frac{c}{y^2}.
\quad}
\tag{7}
$$

**证明。** 令 $a_d=2K_d^2/b$。把每个非零跳幅的点对位置 $x_i$ 换成 $u_i=a_{d_i}/x_i$。按 Poisson 过程在不交集合上的独立计数，变换后仍是 Poisson 过程，其强度测度 $\nu$ 满足
$$
\nu((h,\infty))=\sum_{d\ge1}\sigma(d)\min(\tau,a_d/h)
\le c/h .
\tag{8}
$$
当 $h>\sup_d a_d/\tau$ 时取等号。于是至少有一点超过 $y$ 的概率为 $1-e^{-c/y}$，给出所需下界。

为控制许多小项相加的影响，取 $h=y^{2/3}$，记 $S_h=\sum_{u_i\le h}u_i$。有
$$
\mathbb E S_h=O(1+\log h),\qquad
\operatorname{Var} S_h\le 2ch
\qquad(h\ge1).
$$
第一式在 $u\le1$ 的部分由 $\sum_{0<a_d<\tau}\sigma(d)a_d\log(\tau/a_d)<\infty$ 保证，这来自 $K_d$ 的指数衰减。其余部分用 (8) 积分。第二式由 Poisson 和的方差 $\int_{(0,h]}u^2\,d\nu$ 及 (8) 得到。两式都可以从有限距离与有界截断的简单函数逼近得到。

固定 $0<\delta<1$。超过 $h$ 的点至少有两个的概率为 $O(h^{-2})=o(y^{-1})$。若至多有一个，且没有点大于 $(1-\delta)y$，总和要超过 $y$ 就必须 $S_h>\delta y$，由切比雪夫其概率为 $O_\delta(h/y^2)=o(y^{-1})$。故 $\limsup y\Pr(\mathcal D>y)\le c/(1-\delta)$。令 $\delta\downarrow0$ 得第一式。再条件于 $G$，由 $\sup_{s>0}s\Pr(\mathcal D>s)<\infty$，可以用常数乘 $G^2$ 作控制，取期望得第二式。$\square$

窗首附近的边在单位筛层时间内很少翻号。它们稀少，却因 $1/x_i$ 在扩散系数中得到很大权重。式 (7) 的常数与 (2) 中 $R\log R$ 的系数相同。只看均方根会高估典型路径的尺度。

<a id="order"></a>

## 四　回到离散筛时，两个极限的顺序

对固定 $R$，将 [§12.28 的锚定读数](3-12-sieve-process.md#anchor) $Z_z(t)$ 从零积分到 $Rs$，就得到逐素数的加权和。每一层的权重是该层在 $t=\log(v/z)$ 上停留的长度，完整一段为 $\log(p_{\rm next}/p)$。固定时间段上的 $J_1$ 收敛蕴含积分路径一致收敛，因为路径一致有界且在极限路径的连续点逐点收敛。于是先取 $z\to\infty$、再取 $R\to\infty$ 得到 (4) 的分布结论。这一推理只适用于两次取极限。[下一节](3-12-sieve-clock.md#clock)另行证明 $R=R(z)\to\infty$、$R/\log z\to\theta<\infty$ 时的同时极限。

[§12.27](3-12-sieve-walk.md#brownian) 使用一小批相邻筛层的等权累加，保留随机幅度 $|Y_\tau|$。本节沿对数时间加权并先取过程极限，留下的随机幅度为 $\sqrt{\mathcal D}$。前者受初始带符号总和影响，后者取决于每个位置对删除的敏感度。

[§12.29　生成元的谱测度](3-12-sieve-generator.md#measures) · [§11.12　有限矩阵的精确核验](3-11-phase-joint.md#matrix)
