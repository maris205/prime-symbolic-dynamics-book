# 第十二章 §12.547　同一分母的所有后层共同抵消以后

<a id="main"></a>

## 一　分数模的两个下界

**定理 12.827（保留原始列的共同锥下界）。** 采用[引理 12.824 的日程及保留条件](3-12-root-order-lift.md#main)，旧前缀步长 $B\ge1$ 固定。允许同一奇分母的各后层使用任意根编号、物理列位置和跨块关联。保留逐块原权重界。记 $\mathcal F$ 为全部分数空间模的贡献。则
$$
 \boxed{\begin{aligned}
 \mathcal F&\gg S
 &&\text{若每个所测 }C\text{ 均有 }\mathbb E\|\lambda_C\|\ll\kappa/\sigma,\\
 \mathcal F&\gg S^{5/6}
 &&\text{不再另限各层合计的活动质量。}
 \end{aligned}}
\tag{1}
$$
两行均保留指定的旧物理列。第一行只对所测 $C=C_{g,1}^+$ 要求统一的质量上界，质量按共同地址处所有实际读取的列比例合计。两种情形下 $V_*=\mathscr V_R/\sqrt R$ 也有相应下界。

例如，若每个原件只增加固定份数的整组根，每份新增列比例为 $O(A_i)$，即使复制后的根编号和位置重新排列，仍有
$$
 \mathbb E\|\lambda_C\|\ll \sum_{i\in\mathcal O} A_i\ll\kappa/\sigma .
$$
这里 $C$ 固定，各前缀只有一条该分母的原支路。若另有同一分母的列，仍须将它们计入。第一行适用于固定步长十二、每个原件连同副本共十二份的情形，只需满足前述保留条件和逐块界。

## 二　一个正核同时检验整张表

**证明。** 固定 $C$，用[引理 12.826](3-12-root-order-cover.md#main)的 $\lambda,\mu_0,\lambda_0,D,Y_0$，第一行取 $D=1$，第二行取 $D=\sigma$。选择固定 $K_1,K_2$，令
$$
 Y_0=K_1\sqrt D/\sigma,\qquad R_0=K_2D .
$$
当 $K_1\ge1,K_2\ge2$ 且 $b$ 充分大时，$b^{-1}\le Y_0\le b$、$2\le R_0\le b^2$。用[斜率正核](3-12-growth-exponent-kernel.md#main)的全权 $\Pi$、删去低角阶后的权 $\Pi_1$ 和对应核 $\mathcal K,\mathcal K_1$。其中 $Q\ge M^3$ 保证所需的斜率平均范围。回顾该核的三条性质，
$$
 \begin{aligned}
 &0\le\Pi_1\le\Pi,\qquad
 \mathcal K\ge0,\qquad \mathcal K(0)\gg R_0,\\
 &|\mathcal K-\mathcal K_1|\ll\exp(-c_1\sqrt\rho),\qquad
 |\mathcal K_1|\ll R_0\exp(-c_1\sqrt\rho),\\
 &\Pi_1(k,j)\ll (N_*Y_0 y)^{-1}
 \quad\text{在正侧支撑上},\qquad
 Y_0\le y\le R_0Y_0,\quad 1.01\le y/z\le1.05 .
 \end{aligned}
\tag{2}
$$
这里 $c_1>0$ 固定。最后一行的支撑条件指 $\Pi_1$ 的正角侧。再删去 $C\mid j$ 后，就落在[共同锥](3-12-root-order-lift.md#main)中。

以 $\mu_0$ 作左因子，右因子始终使用全表 $\lambda$。写
$$
 H=\sum_{k,j}\Pi(k,j)|\widehat\mu_0(k,j)|^2 .
$$
由 $\mu_0\le\lambda$ 和全核非负，
$$
 \Re\sum_{k,j}\Pi(k,j)\overline{\widehat\mu_0(k,j)}
                 \widehat\lambda(k,j)
 \ \ge H\ \ge c_2 R_0\|\mu_0\|/N_* .
\tag{3}
$$
下界只保留每个质量 $1/N_*$ 的旧原子与自身的配对。这一步需要实际空间根和角根的等质量性。

## 三　扣除两类不属于检验锥的读数

先固定右因子中的一个点，再数能靠近它的旧点。对 $\lambda_0$ 内的点，由[未平移计数](3-12-root-order-cover.md#main)式 (2) 第一行，按整数距离环带求和，旧点的 $\exp(-c_1\sqrt\rho)$ 之和为 $O(1)$。恢复旧原子的质量 $1/N_*$ 后，从 $\Pi$ 换成 $\Pi_1$ 的交叉项损失至多为 $O(\|\lambda_0\|/N_*)$。

在同时保留正负角侧时，$\Pi_1$ 中 $C\mid j$ 的核恰为 $\mathcal K_1$ 沿空间方向平移 $l/C$ 后的算术平均。用[平移计数](3-12-root-order-cover.md#main)式 (2) 第二行和 (2) 的衰减，这次损失至多为
$$
 O\left(\frac{R_0\|\lambda_0\|}{N_*}
          \left(\frac1{K_1^2D}+o(1/D)\right)\right).
$$
这些估计都只数左因子的旧点，不需要新根在矩形内分散。

对 $\lambda-\lambda_0$ 内的点，两次损失都可忽略。即使平移空间坐标，角距离仍使
$$
 \rho\ge Y_0 G_I^{.96}/C .
$$
其平方根增长快于 $b$ 的每个固定幂，而 $\log N_*=O(b^{46})$。两张测度的质量至多为候选物理块数，为 $b$ 的多项式量级。因此乘回 $N_*$ 后，这部分误差仍为 $O(b^{-\infty})$。

令 $P$ 为 $\Pi_1$ 限制到 $k>0,\ C\nmid j$ 的权，记
$$
 I_C=\Re\sum_{k,j}P(k,j)
       \overline{\widehat\mu_0(k,j)}\widehat\lambda(k,j).
$$
同时变号的共轭对称给出正侧实部为双侧的一半。由 (3) 和[质量估计](3-12-root-order-cover.md#main)式 (1)，
$$
 \begin{aligned}
 \mathbb E H&\gg \frac{R_0\kappa}{\sigma N_*},\\
 2\mathbb E I_C&\ge\mathbb E H-
 O\left(\frac{D\kappa}{\sigma N_*}
    \left[1+\frac{R_0}{K_1^2D}+o(R_0/D)\right]\right)
 -O(b^{-\infty})/N_* .
 \end{aligned}
\tag{4}
$$
相对于第一行，两笔主要损失分别为 $O(1/K_2)$ 和 $O(1/K_1^2)$。先取 $K_1,K_2$ 充分大，再取 $b$ 充分大，就有 $\mathbb E I_C\ge\mathbb E H/4$。这里只在期望中吸收误差，没有假设每份表都满足相同的质量上界。

## 四　按实际频率收费一次

由 $P\le\Pi$ 及 Cauchy 不等式，
$$
 (\mathbb E I_C)^2\le
 \mathbb E H\cdot\mathbb E\sum_{k,j}P(k,j)|\widehat\lambda(k,j)|^2 .
$$
支撑内 $\delta\asymp y^2$。利用 (2)，
$$
 \delta^{3/2}P(k,j)\ll \frac{y^2}{N_*Y_0}
                     \ll\frac{R_0^2Y_0}{N_*}.
$$
所以[该分母的完整锥能量](3-12-root-order-lift.md#main)满足
$$
 \mathcal E_C\gg \frac{N_*\,\mathbb E H}{R_0^2Y_0}
       \gg\frac{\kappa}{\sigma R_0Y_0}
       \gg\frac{\kappa}{D^{3/2}} .
\tag{5}
$$
每个投影只用了一次。没有把同一奇分母下不同前缀的能量分开平方，也没有丢掉长表中的非倍数角阶。最后用不同 $g$ 的分母互异和 $|\mathcal G|\kappa\asymp S$，得到 $\mathcal F\gg S/D^{3/2}$。因 $\sigma\asymp S^{1/9}$，第二行的幂次为 $1-3/(2\cdot9)=5/6$。[完整计数公式](3-12-long-memory-rule.md#formula)的余项可吸收，证明完成。$\square$

下界针对整个共同锥。旧矩形中的某段波仍可能被成功抵消。若把作为左因子的旧列也全部重做，或另有能进入该锥的复合分母，以上证明需要新的估计。

[§12.546　接近质量](3-12-root-order-cover.md#main) · [§12.548　适用范围](3-12-root-order-limits.md#main)
