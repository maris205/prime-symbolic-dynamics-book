# 第十二章 §12.164　首组方差归零以后，四次根波动去了哪里

<a id="main"></a>

## 一　三种重数分别留下波动

使用[§12.161 的实际计数](3-12-twoway-operator.md#count)，仍给定 $H_3,H_5$。取[§12.162 的三个符号](3-12-twoway-mixed.md#zero)及 $B_i^\times(X)=\mathbb E[\xi_iY(X)]$。

**定理 12.405（八行反馈的混合方差下界）。** 对角反馈取任意固定 $0<\delta\le1$。保留模三、模五的块内边时，取[定理 12.400](3-12-twoway-operator.md#edges)的参数。两种模型都满足
$$
\boxed{\quad
\operatorname{Var}(\mathbb E[Y(X)\mid W])=
\operatorname{Var}(\mathbb E[Y(X)\mid Z])=0,\qquad
\liminf_{T\to\infty}T^{-3/2}\int_T^{2T}|B_i^\times(X)|^2\,dX>0
\quad(i=0,1,2).
\quad}
\tag{1}
$$
同样适用于参考计数。正下界可以依赖反馈参数。

**证明第一步，单个目标频率。** 两个零方差已由[定理 12.401](3-12-twoway-mixed.md#zero)给出。先处理 $\delta<1$。固定 $i$。在[引理 12.404](3-12-twoway-frequency.md#separation)的等差子列中，取
$$
J_T=\{j:\sqrt T/A\le j<2\sqrt T/A,\ j\text{ 属于该子列}\},
\qquad \lambda_j=4T/m_j^{\sigma_*}.
$$
$A$ 是稍后选定的大常数。对每个 $j$ 检验[式 (7) 的 $P_i^\times$](3-12-twoway-mixed.md#wave)。由[引理 12.403](3-12-twoway-frequency.md#tail)，只取 $h\le H$ 的正阶，代价为 $C/H+o_A(1)$。

固定 $h\le H$。在 $hT/m_k^\sigma$ 位于 $[\lambda_j/2,2\lambda_j]$ 时，$k\asymp h\sqrt T/A$。写 $b=T/m_k^\sigma$，则
$$
\left|hb-\lambda_j\right|
=\frac{T|hm_j^{\sigma_*}-4m_k^\sigma|}{m_k^\sigma m_j^{\sigma_*}}.
\tag{2}
$$
因此[引理 12.404](3-12-twoway-frequency.md#separation)的非四倍阶间隔在恢复 $O(1/k)$ 后仍给出至少常数倍的 $A^2$ 的频差，常数可依赖 $H$。同一状态的相邻频率也至少相距常数倍的 $A^2$。由[§12.147 的分部积分](3-12-full-energy.md#main)，对固定 $h$ 单项积分模为 $O_H((1+|hb-\lambda_j|)^{-2})$。从最近项起按距离排序并求和，每个非四倍阶合计 $O_H(A^{-4})$。对每个四倍阶，每个状态只需保留最近的一项，余项合计也为 $O_H(A^{-4})$。第四阶由引理 12.404 只须保留目标本身。远区贡献为 $o_{A,H}(1)$。

对目标项，$4\sqrt{b^2t^2-\nu^2}-\lambda_j t=O(1/b)$，积分趋于一。利用[第四阶系数](3-12-twoway-frequency.md#four)，以及两个状态相减时的因子 $1/2$，得到
$$
|\mathcal L_{\lambda_j}P_i^\times|
\ge\frac{v_*}2
\left(1-2\sum_{r\ge3,\ r\ {\rm odd}}r^{-2}\right)
-\frac CH-O_H(A^{-4})-o_{A,H}(1).
\tag{3}
$$
括号等于 $3-\pi^2/4>1/2$，其中的二来自两种速度状态。先选充分大的 $H$，再选充分大的 $A$，最后取充分大的 $T$。对所有目标一致有 $|\mathcal L_{\lambda_j}P_i^\times|\ge v_*/4$。

**第二步，合并读数。** 在同一子列上 $|\lambda_j-\lambda_{j'}|\gg A^2|j-j'|$。因此权 $\psi(t)\,dt$ 下这些指数函数的 Gram 矩阵行绝对值和为 $1+O(A^{-4})$。用[同一对偶估计](3-12-full-energy.md#main)，
$$
(1+O(A^{-4}))\|P_i^\times\|_\psi^2
 \ge (v_*/4)^2 |J_T| \gg_A \sqrt T.
\tag{4}
$$
至此才使用[引理 12.402](3-12-twoway-mixed.md#wave)。在二范数上 $O(\log T)$ 小于 $T^{1/4}$ 主尺度。去掉有界权，换回 $X=Tt$，得到 (1) 在 $\delta<1$ 的结论。

<a id="collision"></a>

## 二　刚好同频时两项相加

**第三步，对角规则的端点 $\delta=1$。** 此时不能再用相邻速度的正间距。取 $k$ 为入选块中的偶槽，令 $m^*$ 为[§12.160 式 (5)](3-12-twoway-rule.md#speed)的首两项。由 $b_k=\sigma\oplus(k\bmod 2)$，
$$
m_k^{*,1}=m_{k+1}^{*,1}=2k+\tfrac12,\qquad
m_k^{*,0}=2k-\tfrac32,\quad m_{k+1}^{*,0}=2k+\tfrac52 .
\tag{5}
$$
状态一的两槽同频，状态零的频率落在另一条平移格上。所有 $2m^{*,\sigma}$ 都是奇数，所以 $4m^{*,\sigma}=hm_k^{*,1}$ 必有 $4\mid h$，其余差至少为 $1/2$。取每个入选块的首槽为目标，$\lambda_k=4T/m_k^1$。

在状态一中，同频两槽的 $\lfloor(k-s)/4\rfloor$ 一样，故[式 (2) 的第四阶符号](3-12-twoway-frequency.md#four)相同。恢复速度余项后两频之差为 $O(T/k^3)=o_A(1)$，目标振幅变成原来的两倍。对其余固定四倍阶，按相同的极限速度分组，每个状态至多保留两项，其他组之间仍有固定间隔。[分块尾界](3-12-twoway-frequency.md#tail)不要求组内速度分离。因此 (3) 的括号换为
$$
2-4\sum_{r\ge3,\ r\ {\rm odd}}r^{-2}=6-\pi^2/2>1 .
$$
合并读数时目标取自不同八行块，(4) 仍成立。这证明了端点情形。$\square$

<a id="scope"></a>

## 三　对总误差的含义

**推论 12.406（联合均方根）。** 令 $M_*(X)$ 为给定两孔后确定的任意主部，包括 $\mathcal M(X)$ 和 $\mathbb EY(X)$。则
$$
\left(\frac1T\int_T^{2T}\mathbb E|Y(X)-M_*(X)|^2\,dX\right)^{1/2}
\gg T^{1/4}.
\tag{6}
$$
事实上由[式 (5)](3-12-twoway-mixed.md#variance)，被积函数至少为三个混合系数的平方和。即便先从计数中减去任意形如 $f(X,W,V)+g(X,Z,V)$ 的平方可积预测，三个混合系数也逐点不变。这由 (1) 中各符号分别对 $(W,V)$ 与 $(Z,V)$ 条件均值为零得到。

本节排除了这两套反馈律在联合均方根上的指数改进，仍允许降低某些窗口的常数。下界不意味着每张固定图都满足相同结论，也未涉及原常权链的任意非局部反馈。端点例子给出一个进一步的设计条件。若希望利用同频抵消，至少要在同一速度上同时安排**相反的谐波系数**，并检验其他阶及平均计数。仅让两槽速度靠拢在 (5) 中起了相反作用。

[§12.163　频率分离](3-12-twoway-frequency.md#separation) · [§11.33　有限窗的变化](3-11-twoway.md#figure) · [§12.165　更一般的速度反馈](3-12-twoway-four.md#main)
