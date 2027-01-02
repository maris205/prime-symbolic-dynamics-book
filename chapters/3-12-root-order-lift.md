# 第十二章 §12.544　同一奇分母的全部前缀只用一张网格

<a id="main"></a>

## 一　保留哪些旧列，允许哪些列改变

[原来的分数模证明](3-12-odd-scale-fraction.md#main)在每个长前缀上扣去了能被更短前缀命中的角阶。重新安排根编号以后，恰好可以把较大振幅集中在那些角阶上。以下保留一部分旧物理列，把所有前缀、所有实际根编号在同一频率上的振幅加起来，再检验合并结果。

沿用[奇分母日程](3-12-odd-scale-plan.md#main)的 $0<\alpha<1/3$、$r=4^\ell$、$b=\log_2 r$、$R=5\cdot4^r/(4c)$、$I=b^{40}$、$J=b^{42}$、$G_i$、$H_i=\log_2 G_i$、$f=2^rG_J$ 和物理周期 $M_m$。令 $\mathcal G=[b/4,b/2]\cap8\mathbb Z$。取任意固定整数 $B\ge1$，旧前缀集合为 $\mathcal O=\{I,I+B,\ldots\}\cap[I,J-B+1]$。写
$$
 S=\sum_{i\in\mathcal O,\ g\in\mathcal G}H_i^{-1},\quad
 \kappa=\sum_{i=I}^J H_i^{-1},\quad
 N=\lfloor S^{4/9}\rfloor,\quad \sigma=S/N^2 .
\tag{1}
$$
将 $\mathcal O$ 按从小到大的**序号**循环分给 $1\le a,d\le N$ 的 $N^2$ 对标签。同一旧前缀的全部 $g$ 都用同一标签。令 $S_{ad}$ 为 (1) 中分给 $(a,d)$ 的倒对数和，对该标签下的 $i$ 取 $A_i=(S_{ad}H_i)^{-1}$、$M_i'=\lfloor H_i/S_{ad}\rfloor$。由 $H_i\sim ib$ 和等差子列上的调和和，
$$
 \kappa\asymp\frac{\log b}{b},\qquad
 |\mathcal G|\kappa\asymp S\asymp\log b,\qquad
 S_{ad}\sim\sigma\asymp S^{1/9},\qquad
 A_iM_i'\asymp\sigma^{-2}.
\tag{2}
$$
确实，对单调数列 $H_i^{-1}$，每个循环余类的和与平均值相差至多 $O(1/H_I)$，乘 $|\mathcal G|$ 后仍可忽略。步长 $B$ 使旧和 $S$ 降为原来的 $(1+o(1))/B$，$\kappa$ 仍计入**每个**可用前缀。以下隐常数可依赖 $B$。

按[原分母选择](3-12-odd-scale-plan.md#main)为每个 $g$ 取 $s=\lceil48\log b\rceil$ 对接收素数，所有旧前缀重复使用这一组。每个 $g$ 只测第一轮正支 $C=C_{g,1}^+$，不同 $g$ 的测量素数互异。取
$$
 \mathcal O_0=\{i\in\mathcal O:1\le a/d\le1.01\},\qquad
 \mathcal W=[1.22,1.42].
$$
符合条件的标签数 $\asymp N^2$，故对每个 $g$ 都有 $\sum_{i\in\mathcal O_0}A_i\asymp\kappa/\sigma$。采用以下条件。

- 每个 $i\in\mathcal O_0$ 在[原层位](3-12-odd-scale-plan.md#main)保留 $C$ 支的一个指定细类。可固定取[四类表](3-12-odd-scale-table.md#main)中两个符号均为正的类。保留该类在实际读取的每个指定块上的原定舍入掩码、全部周期重复列、原相位的分层抽样律和位置平移。只需各指定块内该类的联合律，允许它与所有其他列和块任意相关。下文用 $\sigma$ 表示 (1) 的尺度。
- 同一 $C$ 的其他读数允许来自全部绕数 $q_i=fC/G_i$，$I\le i\le J$。每个旧前缀都可使用从该处直到 $J$ 的任意后层，多个来源可在同块共同选列。实际列只计一次。允许在真实物理周期内任意选择根编号与列位置，不要求按短周期重复。所有块仍满足[原模型和逐块原权重](3-12-sync-rule.md#model)。
- 除这些绕数外，没有别的支路进入下文测量的投影。原整数端、普通背景和使用其他单个接收素数的支路自动满足这一点。若再引入含 $C$ 的复合分母，则需单独核对。

保留的是实际列。只保留单点相位密度不足以给出下一节的局部计数。

## 二　两种根和一个共同位置

以下固定 $g,C$。记 $M=G_J$，对 $q_i$ 在共同位置 $w\in\mathcal W$ 读取地址 $2^r(G_i/C)w$。若该地址属于层 $m$，则 $m-r=H_i-\log_2 C+O(1)$。每个 $i$ 只遇到有界个物理块，且 $M\mid M_m$。对 $i\in\mathcal O_0$，$w_0=\sqrt{5a/(4d)}$ 满足 $1<w/w_0<2$，故[指定的三个层](3-12-odd-scale-plan.md#main)中恰有一层被读到。若同层另有一块也用该绕数，须同时计入。

取公共整数 $Q\ge M^3$ 为全部候选 $M_m/G_i$ 的倍数，且与所有接收素数互素。可取 $M^3$ 乘全部候选周期的最小公倍数。物理筛孔下标落在长 $O(b^{45})$ 的公共区间，故 $\log Q=O(b^{46})$。令
$$
 a_*=M/C,\qquad U_*=QC,\qquad N_*=MQ=a_*U_* .
$$
这些量只用于计算。对地址有效的每个 $q_i$ 列，令 $L_i=M/G_i$（本组表示角根数）、$T_{i,m}=Q/(M_m/G_i)$。原列的空间坐标 $x'=(v+1/2)/M_m$，相位 $\eta'$ 在该地址计算。将它的质量 $1/M_m$ 均分到
$$
 (x,\eta)=\left(\frac{x'+u}{T_{i,m}},\frac{\eta'+l}{L_i}\right),
 \qquad 0\le u<T_{i,m},\quad 0\le l<L_i ,
\tag{3}
$$
其中 $u,l$ 为整数。记所有这些点的测度为 $\lambda_C$，每点质量 $1/N_*$，重合按重数计。对完整重复的旧细类可先合并成短表 $G_i$，在 (3) 中用 $T_{i,m}=Q$。这是把重复列的空间平移和 (3) 的平移合并成一组等距点，仍保留半格。

**引理 12.824（所有前缀的共同网格）。** 写 $e(x)=\exp(2\pi\mathrm i x)$，$\widehat\lambda_C(k,j)=\int e(k\eta-jx)\,d\lambda_C$。取
$$
 \begin{gathered}
 y=k/a_*,\qquad z=j/U_*,\qquad
 \delta=yz=kj/N_*,\qquad \omega=fy,\\
 \mathcal T_C=\{(k,j)\in\mathbb N_{>0}^2:
 C\nmid j,\ b^{-2}\le y\le b^4,\ 1.01\le y/z\le1.05\},\\
 \mathcal E_C=\mathbb E\sum_{(k,j)\in\mathcal T_C}
                 \delta^{-3/2}|\widehat\lambda_C(k,j)|^2 .
 \end{gathered}
\tag{4}
$$
期望含 $w$ 在 $\mathcal W$ 上的均匀平均、记录和模型中除 $U$ 外的输入。记 $\mathcal F$ 为[完整去宽度展开中分数空间模的贡献](3-12-odd-scale-rule.md#main)。则
$$
 \mathcal F\gg\sum_{g\in\mathcal G}\mathcal E_{C_{g,1}^+}.
\tag{5}
$$

**证明。** 对 (3) 作几何求和，要求 $L_i\mid k$、$T_{i,m}\mid j$，得到物理指标 $k'=k/L_i,\ j'=j/T_{i,m}$。直接代入有 $k'q_i/f=y$ 和 $k'j'/M_m=\delta$。反过来，同一 $(\omega,\delta)$ 在该块的该绕数内也只可能对应这两个指标。正角侧振幅去掉余弦系数 $1/2$ 后就是 (4) 的整个 Fourier 和。未对任何前缀强行要求其角阶是另一个前缀的倍数。

作[共同位置换元](3-12-growth-exponent-lift.md#cone) $w=\sqrt{(5t/4)y/z}$，则 $t=4w^2z/(5y)\in(1,2)$，雅可比及其逆一致有界。实际地址恰为 $2^r(G_i/C)w$。所测指标的对数为 $O(b^{46})$，均落在[完整截断](3-12-long-memory-rule.md#formula)内。因为 $C\nmid j$ 且 $(Q,C)=1$，$z$ 的既约分母含 $C$。同一支路中 $z=j'G_i/(CM_m)$，而 $M_m$ 不含任何接收素数，故其既约分母不含其他接收素数。不同 $g$ 中实际有读数的投影两两不交。一个 $C$ 内 $(\omega,\delta)$ 又唯一恢复 $(k,j)$，所以 (5) 直接来自正侧投影和高度权。$\square$

[§12.543　返回规则](3-12-root-order-return.md#main) · [§12.545　旧角带](3-12-root-order-trim.md#main)
