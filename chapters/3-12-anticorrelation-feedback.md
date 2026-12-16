# 第十二章 §12.77　保留交汇方向，在指定高度突破四次根

[§12.75](3-12-anticorrelation-limit.md#fluctuations)中的纯筛孔规则对几乎所有孔位都留下四次根波动。[§12.76](3-12-anticorrelation-crt.md#result)给出另一种障碍，直接读取原点余类会留下模三共振。本节允许加入一次反馈。每两族共用一个选择位，保留它们由四重命中给出的相对方向。选择位读取本模型的参考计数表。我们将证明，同一个固定算子可以同时在所有二的幂和所有立方数上越过四次根尺度。

<a id="target"></a>

## 一　允许改动哪一位

完全保留[§12.73](3-12-anticorrelation-sieve.md#rule)的孔位、位置分块、按 $\eta_n$ 排序和每族的交汇位 $\sigma_F$。素数对仍按原先的 $(M,\ell,\text{位置块左端},\text{父格左端})$ 次序预先分配。下面只改变处理这些族的次序。按[§12.69](3-12-deterministic-balance.md#choose)的方法，把 $U\le M<U^2$ 的顶层块合为一批，$U=2^{2^a}$，$a\ge0$，这里 $M$ 仍取二的幂。每批按细分层号从小到大处理，同一层的所有族按 $M$、位置块左端、父格左端排序。把首尾两族配在一起，次首与次尾配在一起，依此类推。若余下一族则单列。

给每对一个符号 $x_i\in\{1,-1\}$。正号表示两族都照原交汇位执行，负号表示两族同时反转。单列的族允许独立反转。若 $F,F'$ 配在一起，最后的位 $\sigma_F',\sigma_{F'}'$ 恒满足
$$
\sigma_F'\oplus\sigma_{F'}'=\sigma_F\oplus\sigma_{F'} .
\tag{1}
$$
这里 $\oplus$ 是模二相加。只放开一个方向，不能把两族各自随意重排。

**定理 12.224（指定阈值与全部阈值的同时控制）。** 固定任意孔位，包括自然原点。沿用[§12.75 式 (1)](3-12-anticorrelation-limit.md)的速度、实际算子和主部，唯一的修改是按上述规则加入反馈位。预先排列一列整数阈值 $T_j\to\infty$，记 $L_j=\log(2+T_j)$，假定 $T_j\ge j$ 对充分大的 $j$ 成立。可以逐批、逐层确定所有符号，使同一算子满足
$$
\begin{aligned}
E_H(X)&=O(X^{1/4}\log(2+X)) &&\text{对全部实数 }X\to\infty,\\
E_H(T_j)&=O\!\left(L_j+\sqrt{j L_j\log(2+j)}\right)
&&\text{对全部充分大的 }j .
\end{aligned}
\tag{2}
$$
每批只读取有限张表。特别地，交错取 $T_{3j-2}=2^j$、$T_{3j-1}=j^3$、$T_{3j}=2^{j^2}$，就有
$$
\boxed{\quad
\begin{aligned}
E_H(2^j)&=O\big(j\sqrt{\log(2+j)}\big),\\
E_H(j^3)&=O\big(\sqrt j\log(2+j)\big),\\
E_H(2^{j^2})&=O(j^2).
\end{aligned}
\quad}
\tag{3}
$$
在第二列写 $X=j^3$，上界即 $O(X^{1/6}\log X)$。第三列在第一列中更稀疏，恰得到 $O(\log X)$。三项结论适用于同一列角度。相邻指定阈值之间仍用 (2) 的全高度界。

<a id="rounding"></a>

## 二　保留若干线性和，同时控制指数和

下面给出选择符号的有限维引理。迭代舍入与集中估计的结合可参阅 [Bansal 的一般方法](https://www.theoryofcomputing.org/articles/v020a006/)。这里直接用二阶导数证明所需版本。

**引理 12.225（带优先次序的指数和舍入）。** 给定 $m$ 个变量，有限个正权 $w_t$ 和实向量 $a_t$，$|a_{ti}|\le1/16$。另给有限个按次序排列的实向量 $f_r$，$r=1,\ldots,R$，$|f_{ri}|\le2$。取正权 $v_{r,\zeta}$，$\zeta=\pm1$，以及 $0<\mu_r\le1/32$。则存在同一组符号 $x_i=\pm1$ 满足
$$
\begin{aligned}
&\sum_t w_t\exp(a_t\cdot x)+
\sum_{r,\zeta}v_{r,\zeta}\exp\big(\zeta\mu_r f_r\cdot x-32r\mu_r^2\big)\\
&\hspace{10mm}\le
\sum_t w_t\exp\left(4\sum_i a_{ti}^2\right)+\sum_{r,\zeta}v_{r,\zeta}.
\end{aligned}
\tag{4}
$$
顺序越靠前，第二组指数里的补偿项 $32r\mu_r^2$ 越小。

**证明。** 从立方体中心出发，到达 $\pm1$ 的坐标永远固定。对暂时纳入计算的每个指数项 $w\exp(a\cdot x)$，把它改为
$$
w\exp\left(a\cdot x+4\sum_i a_i^2(1-x_i^2)\right).
$$
第一组项从开始就纳入。设还在内部的坐标数为 $b$。对满足 $2r\le b$ 的第二组项，暂时只计常数 $v_{r,\zeta}$，同时约束 $f_r\cdot x=0$。一旦 $b<2r$，解除该约束，纳入对应的两个指数项，取 $w=v_{r,\zeta}\exp(-32r\mu_r^2)$、$a=\zeta\mu_r f_r$。转换的瞬间线性和为零，额外指数至多为 $16b\mu_r^2\le32r\mu_r^2$，所以总和不增。这也适用于初始就没有被约束的项。

在总和中另减去 $4\epsilon\sum_i x_i^2$，$\epsilon>0$。在当前的面内保持尚未解除的所有等式，在所得紧集上极小化这个函数。当前点可行，故函数值不增加。每次只在到达极小点后更新约束和计入的项。

证明每次至少固定一个新坐标。若极小点的这 $b>0$ 个坐标仍全在内部，设 $V$ 是自由坐标上所保留等式的齐次解空间，$\dim V\ge b/2$。用 $t$ 统一编号已纳入的两组指数，记当前加权指数项为 $W_t$，在自由坐标上定义
$$
D_{ii}=\epsilon+\sum_t W_t a_{ti}^2,\qquad
u_{ti}=a_{ti}-8a_{ti}^2 x_i .
$$
Hessian 矩阵为 $\sum_t W_t u_t u_t^{\mathsf T}-8D$。以 $D^{-1/2}$ 从两侧相乘后，正半定部分的迹至多为
$$
\sum_i\frac{\sum_t W_t u_{ti}^2}{D_{ii}}
\le(1+8/16)^2 b=\tfrac94 b .
$$
负项在 $D^{1/2}V$ 上的压缩迹为 $-8\dim V\le-4b$。因此有一条可行方向的二阶导数严格为负，与内部极小矛盾。

至多 $m$ 步后全部变量固定，此时把所有尚未计入的指数也按前述办法纳入。比较最终点和原点，(4) 右端暂多出 $4\epsilon m$。令 $\epsilon\downarrow0$，有限多个符号向量中至少一个沿子列反复出现，便得 (4)。$\square$

<a id="construction"></a>

## 三　怎样同时选定所有角度

**证明定理 12.224。** 在每一批中设两组表。常规表取全部整数 $1\le X\le U^8$。优先表按下式编号，取前 $U^8$ 张，
$$
b=2^k(2j-1),\quad k\ge0,\quad j\ge1,\qquad
X_{2b-1}^*=\max(0,T_j-k),\quad X_{2b}^*=T_j+k .
\tag{5}
$$
每个正整数 $b$ 有唯一的这种分解。这样可给每个固定偏移 $k$ 留出位置，无需知道逐支比较中的常数。所有表均使用 $G(L_n(X),u)$。其中 $L_n(X)$ 是参考谱半径的两倍，与 (2) 中不带自变量的 $L_j$ 分开使用。本层开始前的网格平均和记为 $S_{\ell-1}(X)$，初始和为 $S_0(X)$。给定过去，每对的两种选择使各族增量同时反号。因此本层总增量为
$$
\Delta_\ell(X)=\sum_i f_i(X)x_i,\qquad |f_i(X)|\le2.
\tag{6}
$$
每族的贡献是[§12.74 式 (1)](3-12-anticorrelation-variance.md#pair)中两个半差的差，绝对值至多一。用 (5) 对应的 $f(X_r^*)$ 作引理 12.225 的优先向量。

**常规表的势。** 对每个 $X$ 令 $Y=\lceil\sqrt X\rceil$，仍以 $n=2^\ell Y$ 分开粗格和细格。沿用[引理 12.218](3-12-anticorrelation-limit.md#tails)的可变行数，选择前记作 $A_\ell$，选择后改记作 $R_\ell$。对于本层的符号选择，
$$
R_\ell=\sum_i(t_i+b_ix_i),\qquad
\sum_i t_i\le A_\ell/2,\quad |b_i|\le t_i\le2,\quad
\sum_i b_i^2\le A_\ell .
\tag{7}
$$
确实，每对至多四行，每个可变行在两个方向中至多一个还能存留，$t_i$ 为两种存留数的平均。由该引理的粗格估计和 $(a+b)^2\le2(a^2+b^2)$，
$$
\sum_i f_i(X)^2\le 2(CY+A_\ell),\qquad
A_{\ell+1}\le R_\ell+C'Y,\qquad A_1\le C'Y.
\tag{8}
$$
第一式先把两族当成各自选方向来计算平方和，再用两倍界。对后两式，位置块和跳点的计数没有使用独立性。上述估计限于本批时仍成立，因 $M\gg X$ 后整张表为零，参与的非零顶层块只有 $O(\log(2+X))$ 个。末层后设 $A_{\ell+1}=0$。

取 $K_*=64$，$\lambda_X=X^{-1/4}/128$，用正负两个符号 $\zeta=\pm1$ 定义层首的势
$$
\Phi_\ell=\sum_{X,\zeta}
\exp\left(\zeta\lambda_X(S_{\ell-1}(X)-S_0(X))+
K_*\lambda_X^2 A_\ell(X)\right).
\tag{9}
$$
对每个 $(X,\zeta)$，在引理 12.225 中取
$$
\begin{aligned}
a_i&=\zeta\lambda_X f_i(X)+K_*\lambda_X^2b_i,\\
w&=\exp\left(\zeta\lambda_X(S_{\ell-1}(X)-S_0(X))
+K_*\lambda_X^2\big(\sum_i t_i+C'Y\big)\right).
\end{aligned}
$$
于是 $\Phi_{\ell+1}\le\sum w\exp(a\cdot x)$。由 (6)–(8)，写 $\lambda=\lambda_X$，
$$
|a_i|\le2\lambda+2K_*\lambda^2\le3/128,\qquad
4\sum_i a_i^2\le16\lambda^2(CY+A_\ell)+8K_*^2\lambda^4 A_\ell .
$$
加上 $w$ 对 $A_\ell$ 的贡献后，$\lambda^2 A_\ell$ 的系数至多为 $32+16+2=50<64$。又 $\lambda^2Y$ 一致有界，故 (4) 右端的常规项 $H_\ell=\sum w\exp(4\sum_i a_i^2)$ 满足 $H_\ell\le C_0\Phi_\ell$，其中 $C_0\ge1$ 为固定常数。取
$$
\rho_1=1/\Phi_1,\qquad
\rho_{\ell+1}=\rho_\ell\min(1,\Phi_\ell/H_\ell).
$$
因为 $\Phi_1\ll U^8$，本批只有 $O(\log U)$ 层，所以始终有 $\rho_\ell\ge U^{-C_1}$，增大固定 $C_1$ 即可。只要 (8) 的 $C'Y$ 是下一层新进入者的上界，这个论证就成立。实际定义 $w$ 时也可把 $C'Y$ 换成所有本层选择下 $\max(0,A_{\ell+1}-R_\ell)$ 的最大值，避免输入隐含常数。

**优先表的势。** 令 $B_U=\log_2(2U)$，取
$$
\begin{aligned}
\mu_r&=\frac1{64}\sqrt{\frac{\log(2r)}{r B_U}},\\
\Psi_\ell&=\sum_{r,\zeta}r^{-2}
\exp\left(\zeta\mu_r(S_{\ell-1}(X_r^*)-S_0(X_r^*))
             -32(\ell-1)r\mu_r^2\right).
\end{aligned}
$$
取 (4) 中的 $v_{r,\zeta}$ 为这里对应的整个正项，将常规表的 $w$ 都乘上 $\rho_{\ell+1}$。由 (4)，存在一组符号使
$$
\rho_{\ell+1}\Phi_{\ell+1}+\Psi_{\ell+1}
\le \rho_{\ell+1}H_\ell+\Psi_\ell
\le \rho_\ell\Phi_\ell+\Psi_\ell .
\tag{10}
$$
实际规则取使左端最小的符号向量，按配对顺序以正号在前处理并列。这是有限实数表上的定义，允许穷举。它不要求数值求解引理证明中的连续极小化问题。

**从一批到全部阈值。** 初始总势至多为 $1+2\sum_{r\ge1}r^{-2}$，所以最终 $\Phi_{\rm end}\le U^{O(1)}$，$\Psi_{\rm end}=O(1)$。对每张表取两个符号中指数较大的一个，得
$$
\begin{aligned}
|S_{\rm end}(X)-S_0(X)|&\ll X^{1/4}\log U,\\
|S_{\rm end}(X_r^*)-S_0(X_r^*)|
&\ll\mu_r^{-1}\log(2r)+B_U r\mu_r
\ll\sqrt{r B_U\log(2r)} .
\end{aligned}
\tag{11}
$$
对固定整数 $X$，未列入常规表的批次满足 $U^8<X$，其行号都小于 $2X^{1/4}$，逐行误差至多一。其余有贡献批次满足 $U\ll X$，且 $\log U$ 逐批翻倍，合计 $O(\log(2+X))$。中点平均换回连续平均每个顶层块至多再付一。由[命题 12.198](3-12-deterministic-wheel.md#round)换回实际谱和实阈值，得到 (2) 第一式。

取大于[实际与参考频率的统一位移界](3-12-mixed-vanishing.md#uniform)的固定整数 $k$，考察 (5) 中的两张优先表 $r=2b-1,2b$。此时 $r\asymp_k j$。未列入的批次满足 $U^8<r$，共遗漏 $O_k(j^{1/4})$ 行。对其余有贡献的批次，$U\ll T_j$，而 $\sum_{U\ll T_j}\sqrt{B_U}\ll\sqrt{L_j}$，这是沿本节批次的几何和。所以两端的参考计数都与各自主部相差 $O(j^{1/4}+\sqrt{j L_j\log(2+j)}+L_j)$。两端计数夹住实际计数 $\mathcal N_H(\kappa T_j)$。因 $k$ 固定，移动主部至多另付 $O_k(L_j)$，证明 (2) 第二式。$\square$

**这项改进用了什么信息？** 每一对的相对方向由四层交汇固定，绝对方向读取参考计数和预先指定的阈值。选择一经完成，算子不随观测高度改变。这里没有输入黎曼零点。与[定理 12.219](3-12-anticorrelation-limit.md#actual)相比，新加入的反馈破坏了独立公平交换的比较，因此该节式 (7) 的随机下界不能套用。反过来，(3) 也不能移给完全由孔位决定的规则。指定高度之间仍有很大的空隙，尚未证明全高度上的 $o(X^{1/4})$。

接下来沿两条线进入相邻立方数之间。先看[纯筛孔下两个阈值的相关性](3-12-interval-decorrelation.md#separation)，再看[反馈对整个实数窗口的控制](3-12-interval-cubes.md#cubes)。[§12.86](3-12-interval-priority.md#cubes)和[§12.87](3-12-interval-long.md#cubes)在同一个整段平均量上比较两种规则。

[§12.72　跨段补偿的必要条件](3-12-anticorrelation-local.md#cancel) · [§12.73　原始交汇位](3-12-anticorrelation-sieve.md#rule) · [§12.76　直接编码的障碍](3-12-anticorrelation-crt.md#result)
