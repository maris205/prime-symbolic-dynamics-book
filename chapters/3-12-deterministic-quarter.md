# 第十二章 §12.70　一个固定算子的四次根计数上界

现在给出[分批选角](3-12-deterministic-balance.md#split)所用的第一组表。每批的尺度为 $U$，令 $L=\log_2(2U)$。对全部整数 $1\le X\le U^8$ 取
$$
y_{n,X}(u)=G(L_n(X),u),\qquad
d_U(X)=X^{1/4}L^{5/4}+L^2 .
\tag{1}
$$
$G,L_n$ 见[§12.66 式 (4)–(6)](3-12-deterministic-wheel.md#round)。$L$ 只记录批次大小。各族在全部仿射置换中选择，极小化
$$
\max_{1\le X\le U^8,\ X\in\mathbb Z}
\frac{|S_{\rm end}(y_X)-S_0(y_X)|}{d_U(X)} .
\tag{2}
$$
采用[引理 12.207](3-12-deterministic-balance.md#choose)的字典序处理并列。每批只求解一次。这个选择只读入计数曲线和有限角格，不需要输入任何待匹配的零点。

<a id="variance"></a>

## 一　同一族中两行怎样相互影响

**引理 12.208（仿射置换的二阶矩）。** 在一族的 $q$ 行和 $q$ 个子格上，给定实矩阵 $(v_{ij})$。以各行自己的均值为中心，令 $u_{ij}=v_{ij}-q^{-1}\sum_k v_{ik}$。均匀抽取 $\rho(i)=ai+\sigma\bmod q$，$a\ne0$。则
$$
\operatorname{Var}\sum_i v_{i,\rho(i)}
=\frac{q}{q-1}\sum_i\frac1q\sum_j u_{ij}^2
-\frac1{q(q-1)}\sum_j\left(\sum_i u_{ij}\right)^2 .
\tag{3}
$$

**证明。** 因为 $q$ 是素数，指定两行 $i\ne i'$ 的不同像 $j\ne j'$，恰能解出一个 $a,\sigma$。因此两行的乘积均值为
$$
\frac1{q(q-1)}\sum_{j\ne j'}u_{ij}u_{i'j'}
=-\frac1{q(q-1)}\sum_j u_{ij}u_{i'j}.
$$
加上同一行的平方均值，整理得 (3)。$\square$

单纯平移时两行之差固定，不能这样计算。式 (3) 把整族方差控制在各行方差之和的 $3/2$ 倍以内。若每列都减去同一个只依赖列号的量，族内和仅改变一个常数。下面在不同位置块内分别选取这个量。

<a id="quarter"></a>

## 二　定理与证明

**定理 12.209（确定性分层选角）。** 设速度算子满足[§12.51 式 (7)](3-12-graph-operator.md#operator)，$c,\varepsilon>0$，$B\ge0$。采用[两段交换返回](3-12-mixed-boundary.md#pair)及 (1)–(2) 的角度。对于同一个自伴、紧预解式的算子，第一阶符号奇分量的正频率按重数计数，$\kappa=2\pi\sqrt\varepsilon$，则在全部实数 $X\to\infty$ 上有
$$
\boxed{\qquad
N(\kappa X)=X\left(\log X+\gamma+\log\frac{2\pi}{\sqrt c}-1\right)
+O\!\left(X^{1/4}\log^{5/4}(2+X)\right).
\qquad}
\tag{4}
$$
同一结论也适用于[下一节](3-12-deterministic-marked.md#phase)加入相位表后的联合选择。

**证明第一步，分出不同精细程度的角格。** 暂时在每一族独立均匀地抽取仿射置换。固定批次和整数 $X$。记
$$
Y=\sqrt X,\qquad Z=\left\lceil Y/\sqrt L\right\rceil,\qquad
H_0=Y\sqrt L+L^2.
\tag{5}
$$
由[定理 12.197](3-12-deterministic-wheel.md#digits)中的素数增长估计，一批至多有 $O(L^2)$ 个顶层块、$O(L)$ 层，每层 $q=q_\ell\ll L$。在第 $\ell$ 层，参与的顶层块满足 $M\ge D=P_\ell$。以 $n=DZ$ 为界，分成右边的粗格部分和左边的细格部分。这条界线恰是长 $D$ 的位置块的边界，因而不会拆开任何一族。

对一行，若 $G(L_n(X),u)$ 在当前角格的可选中点上不恒定，就称该行仍可变。以 $A_\ell$ 表示本层选择**之前**，细格部分 $n<DZ$ 中仍可变的行数，$T_\ell$ 表示同一部分在本层选择之后仍可变的行数。记 $\Delta_\ell=S_\ell(y_X)-S_{\ell-1}(y_X)$。以下条件期望和条件方差都给定了之前所有层的选择。

**第二步，粗格部分冻结移动端点。** 在一个长 $D$ 的位置块中，取 $L_n(X)$ 的最小值 $l_-$ 和最大值 $l_+$，令 $\delta=l_+-l_-$。对每一族，(3) 中的 $v_{ij}$ 是第 $i$ 行在第 $j$ 个子格内的网格平均。先减去该格内 $G(l_-,u)$ 的平均。每个子格恰被选一次，所以这不改变族内和的方差。

减后的值非负，且对每行极差至多为二，因为[取整公式 (6)](3-12-deterministic-wheel.md#round)中每个 $G$ 的极差至多为一。对非负且极差至多为二的变量 $V$，有 $\operatorname{Var}V\le\mathbb E(V-\min V)^2\le2\mathbb E V$。用 (3)，再用 $G(l_+,u)-G(l_-,u)$ 作上界，整个位置块内各族的方差和至多为
$$
3D\,\frac1M\sum_{u\in\mathcal G_M}
   \big(G(l_+,u)-G(l_-,u)\big)
\le 3D(\delta+1/M).
\tag{6}
$$
这里同一父格有 $q$ 行，各行对子格取均值后恰为父格均值，因而总因子是 $D$。最后的不等式来自一个精确计数，所有 $|2l+u|$，$l\in\mathbb Z,\ u\in\mathcal G_M$，不重不漏地列出正半轴上间距为 $1/M$ 的中点。

$m_n$ 非降且 $m_n\asymp n$，故 $L_n(X)$ 非增且 $\ll X/n$。在 $n\ge DZ$ 上，所有位置块的 $\delta$ 之和至多为 $O(X/(DZ))$。每个顶层块内的 $D/M$ 项相加至多为一。于是粗格部分的条件方差为 $O(X/Z+L^2)=O(H_0)$。细格部分直接对原表用 (3)，只有仍可变的行有贡献，每行极差至多为一。不同族条件独立，故存在定常数 $C_0$ 使
$$
\mathbb E_{\ell-1}\Delta_\ell=0,\qquad
\operatorname{Var}_{\ell-1}\Delta_\ell
\le C_0 H_0+\tfrac32 A_\ell .
\tag{7}
$$

<a id="active"></a>

**第三步，进入细格部分的行数与存留概率。** 固定 $l$ 时，$G(l,u)$ 在 $0<u<1$ 内至多跳一次，可能的跳点是 $\tau(l)=\operatorname{dist}(l,2\mathbb Z)$。若格内仍可变，跳点必在该格的闭包中。$\tau$ 是 $1$-Lipschitz 函数。

第 $\ell$ 层新进入细格部分的组号在 $[P_{\ell-1}Z,P_\ell Z)$。令 $d=P_{\ell-1}$，该段以及参与的顶层块都按 $d$ 对齐。每个长 $d$ 的块已在宽 $1/d$ 的父格中各占一行。该块的跳点落在长至多为 $\delta$ 的区间内，至多 $d\delta+2$ 行仍可变。对新进入的部分相加，得到
$$
O\big(dX/(dZ)+q_\ell Z\big)=O(H_0).
$$
第一层还需要计入 $n<Z$ 的至多 $Z$ 行。某些顶层块会在本层结束，下一层无需再计。因此
$$
A_1\le C_1 H_0,\qquad A_{\ell+1}\le T_\ell+C_1H_0 .
\tag{8}
$$
对旧的可变行，至多一个子格的中点集合能同时含有跳点两侧的两个取值。即使恰有中点等于跳点，§12.66 式 (6) 的包含端点约定也只会把它划给一个取值。因此每行继续可变的条件概率至多为 $1/q$。

令 $T_F$ 为一族中留下的可变行数。由 $0\le T_F\le q$，在 $0\le zq\le1$ 时用指数函数的弦估计，再用各族的条件独立性，得
$$
\mathbb E_{\ell-1}\exp(zT_\ell)
\le\exp\left((e-1)z\, A_\ell/q\right).
\tag{9}
$$
同族内的行可以相关。只需使用 $\sum_F\mathbb E_{\ell-1}T_F\le A_\ell/q$。

**第四步，把仍可变的行带到下一层。** 每个族对 $\Delta_\ell$ 的中心化贡献的模至多为 $q$。取 $|\lambda|\le c_0/L$，使 $2|\lambda|q\le1$ 且 $32\lambda^2 q\le1$。用 $e^v\le1+v+v^2$（$|v|\le1$）逐族相乘，由 (7) 得
$$
\mathbb E_{\ell-1}\exp(2\lambda\Delta_\ell)
\le\exp\big(4\lambda^2(C_0H_0+\tfrac32 A_\ell)\big).
$$
与 (9) 用 Cauchy–Schwarz 合并，得到
$$
\mathbb E_{\ell-1}\exp(\lambda\Delta_\ell+16\lambda^2 T_\ell)
\le\exp\big(\lambda^2(2C_0H_0+16 A_\ell)\big),
\tag{10}
$$
因为 $3+16(e-1)/q<16$。由 (8) 可在左端把 $T_\ell$ 换成 $A_{\ell+1}$，只需在右端指数中多付 $16C_1\lambda^2 H_0$。规定末层之后 $A_{\ell+1}=0$。逐层迭代 (10)，中间的 $A_\ell$ 全部消去，得到
$$
\mathbb E\exp\big(\lambda(S_{\rm end}-S_0)\big)
\le \exp(C_2\lambda^2 L H_0).
\tag{11}
$$

对正负两尾分别取 $|\lambda|=\min(u/(2C_2 L H_0),c_0/L)$，可知超过 $u$ 的概率至多为
$$
2\exp\big(-c_2\min(u^2/(L H_0),u/L)\big).
$$
由于 $L\sqrt{H_0}\le d_U(X)$ 且 $L^2\le d_U(X)$，取 $u=C_3 d_U(X)$，定常数充分大时，全部 $U^8$ 张表中有任一张越界的概率至多为 $1/4$。故 (2) 的确定性极小值不超过 $C_3$。这里保留了同时满足其他测试的余地。

**第五步，从批次回到单个算子。** 对每个顶层块，中点平均与 $\sum_{n\in I} L_n(X)$ 的差至多为一，因为逐行的误差至多为 $1/M$。故用 $S_0$ 代替连续平均每批至多产生 $O(L^2)$ 的误差。

对给定的大整数 $X$，未列入测试的批次满足 $U^8<X$，其全部块长 $M<X^{1/4}$，行号 $n<q_{J+1}M\ll X^{1/4}\log(2+X)$。逐行用 $|G-L_n|\le1$ 即可。其余有贡献的批次满足 $X^{1/8}\le U\ll X$，因为 $n\ge U$ 且 $n\gg X$ 后已无贡献。$\log U$ 每批翻倍，所以只剩有界多批。将 (1) 的界相加，由[命题 12.198](3-12-deterministic-wheel.md#round)换回实际谱并延伸到实阈值，得 (4)。自伴性和紧预解式直接来自[定理 12.177](3-12-mixed-boundary.md#operator)。$\square$

取 $\varepsilon=1,c=4\pi^2 e^{2\gamma}$，主部为 $(T/2\pi)(\log(T/2\pi)-1)$。判定这一构造的下一步是检查相位。即使 (4) 成立，仍然可能有[§12.68 式 (19)](3-12-deterministic-phase.md#omega)那样的四次根级波动。那条下界是对显式旋转证明的，不能移用到此处的仿射置换上。

[§11.19　第一批的有限复算](3-11-deterministic.md#run) · [§12.69　有限选择规则](3-12-deterministic-balance.md#choose) · [§12.71　同时保持标记信号](3-12-deterministic-marked.md#marked)
