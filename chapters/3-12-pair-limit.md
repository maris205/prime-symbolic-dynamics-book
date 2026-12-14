# 第十二章 §12.19　临界窗的跳跃分布与长窗中心极限

本节证明[上一节表格](3-12-pair-scale.md#observable)中的后两种极限。所有随机变量都从有限筛轮的均匀平移取得。先计算不带符号的点对，再证明由整条轨道的过去决定的符号在何种意义下可以用独立符号代替。

<a id="law"></a>

## 一　极限的具体形式

沿用 $M=M_z,\rho=\rho_z,\tau_z=H\rho^2$。以奇数格为单位，距离 $d$ 对应实际间距 $2d$。记
$$
C_2=\prod_{q>2,\ q\ {\rm prime}}\left(1-\frac1{(q-1)^2}\right),
\quad \sigma(d)=C_2\prod_{\substack{q\mid d\\q>2,\ q\ {\rm prime}}}\frac{q-1}{q-2},
\quad V=\sum_{d\ge1}\sigma(d)K_d^2 .
\tag{1}
$$
$\sigma(d)$ 是 [§10.13 式 (5)](3-10-thinning-fixed-points.md#pairs) 的固定距离极限。这里已先排除偶数，故用 $C_2$。取 $K_d=K_d(u)$，有 $\sigma(d)\le d$ 及 $\sum_d\sigma(d)|K_d|<\infty$。

**定理 12.52（两个窗口极限）。** 固定 $0<\varepsilon<1$，取 $H=H(z)\le z^{1-\varepsilon}$，观测量如 [§12.18 式 (1)–(2)](3-12-pair-scale.md#observable)。

1. 若 $\tau_z\to\tau\in(0,\infty)$，则
$$
X_{z,H}\ \Longrightarrow\
Y_\tau=\sum_{d\ge1} K_d(N_d^+-N_d^-),\qquad
N_d^\pm\ \text{相互独立且服从 Poisson}\big(\tau\sigma(d)/2\big).
\tag{2}
$$
该和几乎处处绝对收敛，且
$$
\mathbb E e^{itY_\tau}=\exp\left(\tau\sum_{d\ge1}\sigma(d)(\cos(tK_d)-1)\right).
\tag{3}
$$
2. 若 $\tau_z\to\infty$，则
$$
\frac{\sqrt H}{\rho}D_{z,H}=\frac{X_{z,H}}{\sqrt{\tau_z}}
\ \Longrightarrow\ \mathcal N(0,V).
\tag{4}
$$

在两种情形都有 $\mathbb E X_{z,H}^2/\tau_z\to V$。[参数带证书](3-11-pair-scaling.md#band)给出两种日程全带均有 $K_1<0$，故 $V>0$，且 (2) 的第四累积量严格为正，所以该分布非高斯。对 $u=1$ 的邻对日程，$V\approx0.04251809348$。每个有限距离截断都只有有限种跳幅。对于无限和，只使用绝对可和性，不要求总跳跃次数有限。

<a id="counts"></a>

## 二　先不带符号数点对

记 $N_d(v)$ 为同一 $H$ 格窗口筛到 $v$ 后，相距 $d$ 且两端都在窗内的幸存对数。无须中间为空。以下距离上限 $D$ 固定。取 $\lambda=\tau_z$，始终假定 $\lambda$ 有固定正下界。

**引理 12.53（点对数的方差）。** 对任意 $3\le v\le z$ 及任意正距离 $d$，有 $\operatorname{Var}N_d(v)\le5H/3$。进一步，令 $w=\min(z,H^3)$、$\theta=\rho_z/\rho_w$，则
$$
\operatorname{Var}N_d(z)\le C_d\lambda+\tfrac53 H\theta^4 .
\tag{5}
$$

**证明。** 固定奇素数 $q$，令 $S_q=\{0,d\}\bmod q$，$\nu_q=|S_q|$。两对起点为 $i,j$，四个端点通过本层的概率是
$$
1-\frac{2\nu_q}{q}+\frac1q\sum_{a,b\in S_q}\mathbf1_{j-i\equiv a-b\bmod q}.
\tag{6}
$$
右边作为常数与同余指示函数之和，系数绝对值之和在 $q\ge5$ 时至多一，在 $q=3$ 时至多 $5/3$。乘开后，每项由 CRT 给出一个差值余类。若可选起点个数为 $L=(H-d)_+$，该余类模 $m$ 的点对数与 $L^2/m$ 相差至多 $L$。周期平均将 (6) 变成 $(1-\nu_q/q)^2$，总主项即 $\mathbb E[N_d(v)]^2$，证得第一界。

若 $w<z$，给定前 $w$ 层，后段每个素数大于窗口长度。每条旧边存活概率为 $\prod_{w<q\le z}(1-2/q)\le\theta^2$。不共享端点的两条边条件协方差非正，因 $1-4/q\le(1-2/q)^2$。每条边至多与另外两条同距边共享端点。故条件方差的期望至多为 $3\mathbb E N_d(z)\ll_d\lambda$，再以第一界控制条件均值的方差。$w=z$ 时直接用第一界。$\square$

**引理 12.54（无符号极限）。** 若 $\lambda\to\tau\in(0,\infty)$，则 $(N_d(z))_{d\le D}$ 联合趋于独立 Poisson 变量，均值为 $\tau\sigma(d)$。若 $\lambda\to\infty$，则 $N_d(z)/\lambda\to\sigma(d)$ 在二次均值下成立。

**证明。** 由 CRT，$\mathbb E N_d(z)=(H-d)_+\rho^2\sigma_z(d)$。又 $H\theta^4/\lambda^2=1/(H\rho_w^4)\ll (\log H)^4/H$。故 (5) 直接证明长窗结论。

临界窗中 $H\asymp(\log z)^2$，最终 $w=H^3<z$。按[引理 10.29](3-10-primorial-spectrum.md#thin)，只需在旧候选上独立以概率 $\theta$ 保留，总变差误差 $O(1/H)$。由第一方差界及期望公式，$\theta^2 N_d(w)\to\tau\sigma(d)$ 在二次均值下成立。

给定旧候选，展开任一固定混合下降阶乘矩。每项挑出不同的边，边长至多 $D$。若挑出 $s$ 条不交边，保留概率为 $\theta^{2s}$。允许共享端点时，将边按公共顶点分成 $c$ 个连通分量，共有 $v$ 个顶点。因距离固定，给出每个分量的一个根位置后只有有界多种排法，贡献至多 $C_{s,D}H^c\theta^v$。有重叠时 $v\ge2c+1$，且 $\theta\ll(\log H)/\sqrt H$，该界趋零。因此不交项可换成各 $\theta^2 N_d(w)$ 的相应次幂之积，重复选边的误差亦为 $o(1)$。全部条件阶乘矩依概率趋于所述 Poisson 乘积的阶乘矩。任一子列可抽出所有这些矩同时几乎处处收敛的子列。由 Poisson 律有有限指数矩，矩决定分布，故条件分布依概率收敛。再对有界连续测试函数取平均即可。$\square$

<a id="isolate"></a>

## 三　两条短边在候选序列中也会分开

重新使用 [§12.18 式 (4)](3-12-pair-scale.md#mix) 的 $y=z^\beta$。这里选较深的前筛是为了控制真实相位，和引理 12.54 中计算无符号极限时用的 $w$ 用途不同。称 $y$ 层中长度 $1$ 至 $D$ 的每个幸存点对为候选边。记边数为 $N$，按所有候选点从左到右编号，以边左端的候选序号作其秩。若某边与另一条不同边的秩差绝对值不超过 $R$，称它为近邻边，记其总数为 $B_R$。

**引理 12.55（边的稀疏性）。** 对固定 $D,R$ 及每个正整数 $s$，
$$
\mathbb E N^s\ll_{s,D,\varepsilon}\lambda^s,\qquad
\mathbb E B_R=o(\lambda).
\tag{7}
$$
常数可依赖 $\lambda$ 的固定正下界。

**证明第一式。** 展开 $N^s$，允许重复。将所选边按共享端点分成 $c$ 个分量，共有 $v\ge2c$ 个不同顶点。每个分量的直径至多 $sD$。有 $O_{s,D}(1)$ 种相对形状。合并同一分量中的重复位置，只对不同分量顶点互异的放置求和。对任一这样的放置，CRT 给共同通过率上界
$$
C_{s,D}\rho_y^v\prod W(|x_i-x_j|),\qquad
W(n)=\prod_{q\mid n}(1+C_s/q),
$$
乘积只取不同分量之间的顶点对。分量内差值有界，可吸收进常数。这个估计来自无碰撞时 $1-v/q\le(1-1/q)^v$，以及大素数有碰撞时至多增加因子 $1+C_s/q$。对任意固定 $b$，有 $\sum_{1\le n\le 2H}W(n)^b\ll_{s,b}H$，证明同[引理 12.40](3-12-primorial-cancellation.md#sparse)的平方自由因数展开。每个跨分量差是两个根位置之差加常数。对所有不同的合法放置作 Hölder 估计，乘积之和为 $O_{s,D}(H^c)$。因此贡献为 $O(H^c\rho_y^v)\ll\lambda^c$，得第一式。

**证明第二式。** 写 $\ell=\log z$，$L=\lceil\ell^{3/2}\rceil$。先计两个左端物理距离不超过 $L$ 的不同边。共端点时有三点，贡献 $O_D(H\rho_y^3)$。四点时至多 $O_D(HL)$ 种位置，所有非零差均小于 $2L$，由上式和 Mertens 乘积，贡献至多 $O_D(HL\rho_y^4(\log L)^{C_D})$。两界都是 $o(\lambda)$。

若物理距离大于 $L$ 而秩差不超过 $R$，在较左一条边的左端起读 $L$ 格，其中候选点至多 $R+1$ 个。给定该边两端幸存，记这段内的候选点数为 $Q$。有
$$
\mathbb E(Q\mid\text{该边幸存})\asymp L/\ell,\qquad
\operatorname{Var}(Q\mid\text{该边幸存})\ll L/\ell .
$$
为核对尺度，先按引理 12.40 式 (8) 后的余类展开筛到 $2L$，均值为 $L\rho_{2L}+O((\log L)^C)$，方差为 $O(L(\log L)^C)$。再筛到 $y$，除两个固定点外保留率 $\asymp(\log L)/\ell$ 且两两负相关。全方差公式中第二项 $O(L(\log L)^{C+2}/\ell^2)=o(L/\ell)$。因此切比雪夫不等式给 $\Pr(Q\le R+1\mid\text{该边幸存})=o(1)$。每条左边至多与 $O_D(R+1)$ 条这样的右边配对，乘以 $\mathbb E N=O_D(\lambda)$ 即可。$\square$

<a id="signs"></a>

## 四　为什么独立符号只在极限中出现

**引理 12.56（入口相位）。** 对长度 $H\le z^{1-\varepsilon}$ 的整个最终掩码，入口相位与该掩码的联合分布，和一个独立公平符号配同一掩码分布之间的总变差为
$$
O\!\left(\sqrt{(H+\log^2 z)/z}\right).
\tag{8}
$$

**证明。** 对任意模至多一的 $H$ 位函数 $F$，使用 [§12.15 式 (5)](3-12-primorial-cancellation.md#switch)，取 $\lfloor z/5\rfloor$ 个词首。两词首距离 $d\le H$ 直接界为一。$d>H$ 时中间有 $d-H$ 格，先筛到 $z/2$，候选数均值 $\asymp(d-H)/\ell$，方差至多均值。由引理 12.39 与切比雪夫，相关绝对值至多
$C(\ell/(d-H)+\exp(-c(d-H)/\ell^2))$。对所有滞后求和得 $O(H+\ell^2)$。开方即得 $\mathbb E[e_T F]$ 的一致界。取 $F$ 为条件均值符号，得到总变差界。这里比较的是最终掩码和入口相位，并没有对固定前段孔位另行假设公平性。$\square$

**命题 12.57（带符号点对的矩比较）。** 固定实数 $a_1,\ldots,a_D$。记 $S=\sum_{d\le D}a_d P_{z,H}(d)$。先按引理 12.56 将入口换成一个与所有孔位独立的公平符号，得到 $\widetilde S$，后续相位仍按每个真实幸存点翻转。另定义 $S^*$，给最终每条成功边分别赋独立公平符号，权重仍为 $a_d$。则每个固定整数 $j\ge1$ 都有
$$
\mathbb E(\widetilde S/\sqrt\lambda)^j-
\mathbb E(S^*/\sqrt\lambda)^j\longrightarrow0 .
\tag{9}
$$
对偶数 $j$，$\widetilde S$ 可直接换回 $S$。

**证明。** 奇数阶两边都是零。偶数阶 $j=2m$，先固定到 $y$ 的候选。将选出的 $2m$ 条候选边按左端秩 $r_1\le\cdots\le r_{2m}$ 排列。重复边允许出现。真正的换号由引理 12.49 控制。去掉至多 $4m$ 个端点后，交替区间至少还含 $\sum_i(r_{2i}-r_{2i-1})-4m$ 个候选。故乘积条件期望的模至多为
$$
C_{m,D,a,\varepsilon}\prod_{i=1}^m
\exp\big(-c_\varepsilon(r_{2i}-r_{2i-1})\big).
$$
若每个相邻配对内都是同一条边，两个模型的符号乘积均为一，成功条件完全相同。若每条边出现偶数次也自动相同。只需控制其余项，此时独立符号的期望为零，且至少有一个配对由不同的边组成。

每秩至多有 $D$ 条候选边。对普通配对先选前边，再按秩距求等比和，总代价 $O(N)$。对一对不同边，秩距不超过 $R$ 时前边必须在 $B_R$ 中，其余情况从 $R$ 以后求尾和。忽略不同配对之间的排序限制并吸收排列数，条件矩差至多为
$$
C_{m,D,a,\varepsilon}\big(B_R+Ne^{-c_\varepsilon R}\big)N^{m-1}.
$$
由 (7) 和 $B_R\le N$，$\mathbb E[B_R N^{m-1}]=o(\lambda^m)$。例如先限 $N\le K\lambda$，补集用第 $m+1$ 阶矩，再放大 $K$。除以 $\lambda^m$，先令 $z\to\infty$ 再令 $R\to\infty$，得到 (9)。换入口只会把整项和变成自身或相反数，偶次幂始终相同。$\square$

<a id="conclude"></a>

## 五　从有限种间距到真实乘子

**证明定理 12.52。** 给定最终掩码，$S^*/\sqrt\lambda$ 的特征函数为
$$
\prod_{d\le D}\cos(ta_d/\sqrt\lambda)^{N_d(z)} .
$$
有限 $\tau$ 时用引理 12.54 得独立带符号 Poisson 和除以 $\sqrt\tau$ 的特征函数。$\lambda\to\infty$ 时对 $\log\cos$ 作二阶展开，极限为方差 $\sum_{d\le D}\sigma(d)a_d^2$ 的中心正态特征函数。

独立符号的 $2m$ 阶矩只保留每条边出现偶数次的项，故条件上界为 $C_{m,D,a}N^m$。由 (7)，标准化后所有固定阶矩一致有界。故分布收敛也给出各固定阶矩收敛。两种有限距离极限均有有限指数矩，矩决定分布。由 (9) 及引理 12.56，真实 $S/\sqrt\lambda$ 有相同分布极限，二阶矩也收敛。此处偶数阶的精确不变性很重要，仅有总变差趋零不足以传递无界二阶矩。

取 $a_d=K_d$。由 (1)，(2) 中各项绝对值的期望之和有限，且尾和二阶矩为 $\tau\sum_{d>D}\sigma(d)K_d^2\to0$。最后用 [定理 12.51](3-12-pair-scale.md#reduce) 的二范数误差，先放大 $z$ 再放大 $D$，既得到所述分布，也得到二阶矩的极限。由 (3) 的四阶导数，第四累积量为 $\tau\sum_d\sigma(d)K_d^4$。在指定参数下 $K_1\ne0$，故严格为正。$\square$

<a id="increments"></a>

## 六　同一条轨道上的相邻子窗

**推论 12.58（有限维增量）。** 在同一个均匀起点之后，取有限个互不相交的区间 $[T+\lfloor a_jH\rfloor,T+\lfloor b_jH\rfloor)$，其中 $a_j<b_j$ 固定。在 (2) 的情形，各段的 $X$ 联合收敛到相互独立、分别服从 $Y_{\tau(b_j-a_j)}$ 的变量。在 (4) 的情形，各段的 $X/\sqrt{\tau_z}$ 联合收敛到独立中心正态量，方差分别为 $(b_j-a_j)V$。

**证明。** 在长度 $O(H)$ 的包含窗上统一使用引理 12.56，必要时将 $\varepsilon$ 缩小一半。固定距离上限 $D$ 后，每处切口跨越的端点对至多 $O_D(1)$ 个，二范数代价为 $O_D(\rho)$，除以 $\sqrt{\tau_z}$ 后趋零。按子窗与距离给每条边指定一个固定权重。引理 12.54 的混合阶乘矩证明同样适用于子窗标签，长窗则对各子窗同时用二次均值收敛。命题 12.57 中只是边权多了有限个取值，估计不变。故所有线性组合都收敛到所述独立变量的相应组合。最后按定理 12.51 去掉 $D$ 截断。$\square$

这里的独立性属于极限中的增量。有限层相邻窗口仍共享一条轨道。没有证明路径空间的紧性，或将均匀整轮平移换成真实素数的自然起点。

[§12.20　高斯固定点与扰动谱](3-12-fluctuation-spectrum.md) · [§12.21　低频观测](3-12-low-frequency.md#low) · [§11.11　方差证书和有限筛层实验](3-11-pair-scaling.md)
