# 第十二章 §12.80　怎样同时控制短区间计数和指定高度

[§12.77](3-12-anticorrelation-feedback.md#target)在预先指定的高度上压低了计数误差。现在固定一列返回角，要同时控制每个短区间内新进入的谱线。只对两端各用一次全谱上界，会把长度为一和长度为一万的区间同等看待。下面的估计保留长度信息。

<a id="setup"></a>

## 一　两类需要同时控制的量

沿用[§12.77 的两族反馈](3-12-anticorrelation-feedback.md#target)。固定任意孔位 $H$，包括自然原点。取 $c,\varepsilon>0$、$B\ge0$，令 $\kappa=2\pi\sqrt\varepsilon$，$\nu=\sqrt c/\pi$。对[逐层常权链](3-12-mixed-signal.md#labels)的速度 $s_j$，令 $m_n$ 为 $s_{2n-1},s_{2n}$ 的调和平均。第一阶符号奇分量的实际正频率按重数计数。写
$$
\begin{aligned}
\mathcal M(x)&=x\big(\log x+\gamma+\log(2/\nu)-1\big),\qquad \mathcal M(0)=0,\\
E(x)&=\mathcal N_H(\kappa x)-\mathcal M(x),\qquad
E^0(x)=N_H^0(x)-\mathcal M(x).
\end{aligned}
\tag{1}
$$
参考计数 $N_H^0$ 在归一化高度 $x$ 处取值，第 $n$ 行为[§12.66 的单组计数](3-12-deterministic-wheel.md#round)
$$
g_n(x,u)=G(L_n(x),u),\qquad L_n(x)=2\sqrt{\big((x/m_n)^2-\nu^2\big)_+}.
$$
$\mathcal N_H(\kappa b)-\mathcal N_H(\kappa a)$ 正好数 $(\kappa a,\kappa b]$ 内的频率。端点重合时也按这一约定。

顶层块为 $M\le n<2M$，$M=2,4,8,\ldots$，其中的最终中点网格为 $\mathcal G_M$。另取 $n=1$ 时 $M=1,\beta_1=1/2$。令 $\langle y_n\rangle_M$ 表示 $y_n$ 在该网格上的均值。我们希望同一个选择兼顾两类表。

* 对全部整数 $0\le a<b$，用区间表 $g_n(b,u)-g_n(a,u)$。
* 预先按 $r=1,2,\ldots$ 排列优先表 $y_{r,n}(u)$。每行在网格上的极差至多为一，且 $n>C B_r$ 后该行恒为零，$B_r\ge2$，常数 $C$ 与 $r$ 无关。可取指定高度的计数，也可取一段整数高度上的平均计数。

写优先表相对中点均值的误差为
$$
P_r=\sum_n\big(y_{r,n}(\beta_n)-\langle y_{r,n}\rangle_M\big).
\tag{2}
$$
允许把一张表的每行都减去各自的常数。(2) 以及每一层的增量均保持不变。

<a id="drop"></a>

## 二　半格平均与一个能逐层抵扣的二次式

取一个整数区间 $(a,b]$，长度 $h=b-a$。令
$$
y_n(u)=g_n(b,u)-g_n(a,u)-\min_{v\in\mathcal G_M}\big(g_n(b,v)-g_n(a,v)\big).
$$
每端的计数在一行上至多变化一，所以 $0\le y_n\le2$。减去的常数非负。若这一行当前的格内均值为 $m$，令
$$
V(m)=m(2-m).
$$
在父格的两个子格内，均值为 $m+u$ 与 $m-u$。这里 $u$ 表示半差，暂不表示角度。于是
$$
V(m\pm u)=V(m)-u^2\pm (2-2m)u .
\tag{3}
$$
因此一行的均值每变化一次，总能从二次式里扣去半差的平方。这个扣除量将在每一层支付选择符号的代价。

**引理 12.231（区间表的初值与一步变化）。** 令 $V_{\rm start}$ 为所有行在尚未细分时的 $V$ 之和。则
$$
0\le V_{\rm start}\ll h\log(2+b).
\tag{4}
$$
在同一批的某一层，用 $S$ 记当前各行平均的总和，$V$ 也表示当前二次式的总和。每两族只许同时照原方向或同时翻转，符号记为 $x_i=\pm1$。若 $u_n$ 是正号选择下第 $n$ 行均值的改变量，令 $A=\sum_n u_n^2$，则
$$
\begin{aligned}
\Delta S&=\sum_i f_i x_i,\qquad
\Delta V=-A+\sum_i d_i x_i,\\
|f_i|&\le4,\quad |d_i|\le8,\qquad
\sum_i f_i^2\le4A,\qquad \sum_i d_i^2\le16A .
\end{aligned}
\tag{5}
$$

**证明。** 每个顶层块的中点平均与连续平均的计数差至多为一，因为每行只有一个取整跳点。对 $x\ge0$ 只须计 $n\ll1+x$ 的行。由[§12.66 式 (7)](3-12-deterministic-wheel.md#round)的连续平均计算，
$$
\sum_n\langle g_n(x,\cdot)\rangle_M=\mathcal M(x)+O(\log(2+x)).
\tag{6}
$$
$V(m)\le2m$，把 (6) 在两个端点相减，再用 $\mathcal M(b)-\mathcal M(a)\ll h\log(2+b)$ 和 $h\ge1$ 即得 (4)。一对至多四行，$|u_n|\le1$。分别求和 $u_n$ 与 $(2-2m)u_n$ 得到 $f_i,d_i$，由 (3) 和 Cauchy–Schwarz 得 (5)。$\square$

[独立 Lean 文件](../lean/WindowIncrements.lean)核验有限区间的计数约定、中点计数和二次式的整数代数。以下指数估计及谱比较采用书面证明。

<a id="uniform"></a>

## 三　所有实数端点上的增量界

**定理 12.232（区间与优先表的联合选择）。** 对任意上述优先表列，存在同一列固定返回角，保留[四重交汇给出的族间相对方向](3-12-anticorrelation-feedback.md#target)，并且
$$
\boxed{\quad
|E(y)-E(x)|\ll \sqrt{1+y-x}\,\log(2+y)
\qquad(0\le x\le y).
\quad}
\tag{7}
$$
同时对每个 $r$ 有
$$
|P_r|\ll \sqrt{r\log(2r)\log(2+B_r)},\qquad
|E(x)-E^0(x)|\ll\log(2+x).
\tag{8}
$$
特别地，若优先表 $r$ 是单点 $x_r\ge2$ 的计数表，则可取 $B_r=x_r$，由 (6)、(8) 得
$$
|E(x_r)|\ll \log(2+x_r)+\sqrt{r\log(2r)\log(2+x_r)} .
\tag{9}
$$

**证明第一步，同时记账。** 仍取 $U=2^{2^a}$，$a=0,1,\ldots$，把 $U\le M<U^2$ 的顶层块归为一批。依次处理各批，在一批内按层号递增处理。每个符号按[§12.77](3-12-anticorrelation-feedback.md#target)控制两族，若只剩一族则单独控制。每批只有 $O(\log U)$ 层，处理到尺度 $U$ 为止，总层数也是 $O(\log U)$。

每张区间表在第一次满足 $b\le 2^{U^2}$ 时加入，以后保留。每张优先表在第一次满足 $r\le U^8$ 时加入，以后同样保留。每次只涉及有限张表。各表只追踪加入后的变化，已经处理完的批次不回头改变。

对一张区间表，令 $D$ 表示从加入时起各层 $\Delta S$ 的累计值，$W$ 表示同样累计的 $\Delta V$。每批开始时，各行从全格平均出发，**只累计改变量**，所以进入新批次不改变 $D,W$。置
$$
K=64,\qquad \lambda_h=(256\sqrt h)^{-1}.
$$
该表在总势中给出两项，$\zeta=\pm1$，
$$
(2+b)^{-4}\exp\big(\zeta\lambda_h D+K\lambda_h^2 W\big).
\tag{10}
$$
初次加入时 $D=W=0$。由 (5)，一步更新时指数增加
$$
-K\lambda_h^2 A+\sum_i a_i x_i,\qquad
a_i=\zeta\lambda_h f_i+K\lambda_h^2d_i .
$$
写 $\lambda=\lambda_h$。系数满足 $|a_i|\le4\lambda+8K\lambda^2<1/16$，且
$$
4\sum_i a_i^2\le(32+128 K^2\lambda^2)\lambda^2 A
\le40\lambda^2 A\le K\lambda^2 A .
\tag{11}
$$
这说明 (3) 扣除的平方项已足够覆盖[引理 12.225 式 (4)](3-12-anticorrelation-feedback.md#rounding)中第一类指数的全部代价。

**第二步，同时保留优先表。** 记 $D_r$ 为该表加入后各层的均值和增量之和，$s_r$ 为已参与的层数，取
$$
\mu_r=\frac1{64}\sqrt{\frac{\log(2r)}{r\log(2+B_r)}}.
$$
该表给出两项
$$
r^{-2}\exp\big(\zeta\mu_r D_r-32r\mu_r^2 s_r\big),\qquad \zeta=\pm1 .
\tag{12}
$$
每行的极差至多为一，所以每行的半差至多为 $1/2$，每个符号在 $D_r$ 中的系数绝对值至多为二。并且 $\mu_r\le1/32$。将 (10) 的旧值乘 $\exp(-K\lambda_h^2 A)$ 作为引理 12.225 的第一类权，把 (12) 的旧值作为第二类权。由该引理及 (11)，本层总能选择一组符号，使 (10)、(12) 的**合计**不增加。确定性规则取使新总势最小的符号向量，并列按配对次序取正号优先。

所有加入操作的累计初值至多为
$$
2\sum_{b\ge1} b(2+b)^{-4}+2\sum_{r\ge1}r^{-2}<\infty .
$$
故总势有统一上界。只在证明中使用连续舍入引理，实际定义每层仅需有限个实数的比较。表数可以极大，这不是一个效率估计。

**第三步，读出每张表。** 一张区间表处理完所有可能有贡献的批次后，$-W\le V_{\rm start}$，因为每批内二次式的变化望远镜相消，终值非负。由 (4)、(10)，
$$
|D|\ll\lambda_h^{-1}\log(2+b)+\lambda_h h\log(2+b)
\ll \sqrt h\log(2+b).
$$
没有加入时的批次满足 $2^{U^2}<b$，故其行号都小于 $2\log_2 b$。逐行损失至多二。再减去 (6) 在两个端点的平均误差，得到整数端点的参考谱增量界。

对优先表 $r$，只需读到最后一个有贡献的批次，此时 $s_r\ll\log(2+B_r)$。若所有有贡献的批次都在加入之前，直接令 $D_r=s_r=0$。从 (12) 得
$$
|D_r|\ll\mu_r^{-1}\log(2r)+r\mu_r\log(2+B_r)
\ll\sqrt{r\log(2r)\log(2+B_r)} .
$$
漏掉的块满足 $U^8<r$，其行号小于 $2r^{1/4}$。加上这部分得到 (8) 第一式。

**第四步，回到实数端点与实际算子。** 参考谱每个单位区间的计数为 $O(\log(2+x))$，这由整数端点的增量界取 $h=1$ 得到。单调性允许把任意实端点移动到相邻整数，代价至多同阶。主部在单位区间内的改变量也满足这一界，包括零附近。故参考谱满足 (7)。由[引理 12.194](3-12-mixed-vanishing.md#uniform)，实际计数夹在相距有界的两个参考计数之间，差只涉及有界多个单位区间。这证明 (8) 第二式，也把 (7) 传递到实际谱。$\square$

**适用范围。** 角度一经确定，测量任一高度都用同一个算子。角度的选取读取模型计数表、指定表的顺序和筛孔相对方向，未读入黎曼零点。改变优先表列时，得到的算子可以改变。把新的区间表并入选择过程后，所得角度也无需与 §12.77 的旧角度逐项相同。

[§12.79　公平交换的增量方差](3-12-interval-increments.md#increment) · [§12.81　从点到整窗](3-12-interval-cubes.md#cover) · [§12.82　每个立方间隔的平均](3-12-interval-primitive.md#mean)
