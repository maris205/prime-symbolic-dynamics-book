# 第十二章 §12.404　两端都产生非零读数的返回表

<a id="main"></a>

## 一　让两个端点对同一地址作相反响应

大分母端即使每层只留一列，也能得到很大的频率图。现在要求每对端点实际产生常数量级的频段能量。固定 $h$，省略下标，写
$$
 G=G_h,\quad C=C_h,\quad a=G/C,\quad A=a^{-1/2}.
$$
用 $(B,\kappa,\sigma)$ 区分两端。大分母端为 $(C,a,+1)$，整数端为 $(1,G,-1)$，总有 $\kappa=G/B$。在各自的两个物理块上用同一列分类。设 $l$ 为当前层距，$u$ 为块内位置。取固定光滑函数 $0\le g\le1/2$，支撑紧含于 $(1,2)$，在 $[1.09,1.61]$ 上恒为 $1/2$。令
$$
 x_s=B(s+1/2)/G,\qquad v=2^l u/\kappa .
$$
本节 $s$ 用作列指标。按模 $G$ 的列分三类，两类活动概率为
$$
 p_1(s)=\tfrac A2(1+\sigma\cos(2\pi x_s)),\qquad
 p_0(s)=\tfrac A2(1-\sigma\cos(2\pi x_s)).
\tag{1}
$$
用[最大欠额舍入](3-12-offcenter-table.md#main)给每列选一类，剩余概率 $1-A$ 对应不活动列。活动类 $i=0,1$ 用绕数 $q=f/\kappa$，相位为
$$
 \phi_s(u,V)=
 \begin{cases}
 i g(v)/a,& B=C,\\
 U_t/C+i g(v)/G,& B=1 .
 \end{cases}
\tag{2}
$$
$U_t=\lfloor C Y_t\rfloor$ 为整数，$Y_t$ 取[分层序列](3-12-sync-table.md#strata)，$t$ 为本类连续编号，各块各类使用 $V$ 的独立二进位。$U_t$ 与单行均匀角 $U$ 无关。整数端的 $C$ 份复制使其在角阶为 $C$ 的倍数时精确读到相同的整数相位指数。

**引理 12.685（逐块原权重）。** 上述返回规则逐块原权重平均有界，位置的正阶导数一致有界，单行均匀、可逆保面积性、自伴接合与紧预解式均保持。

<a id="proof"></a>

## 二　角阶求和不能只算设计的频率

**证明。** $2^l/\kappa$ 在 $[1/2,2]$ 内，故位置光滑性成立。给定 $V$ 后，应用[可测水平剪切](3-12-dual-rule.md#model)和[原自伴接合](3-12-merge-return.md#operator)。以下控制全部角阶。短表重复到物理周期只改变空间指标的表示。

由[前缀舍入的短和估计](3-12-offcenter-energy.md#mean)，每类指示减去概率后的空间范数平方 $\mathcal H$ 为 $O(\sqrt A)$，也控制不活动列的非零模。对活动列，先用概率代替分类，取整数平移的均值。令
$$
 \beta_k=1\quad(B=C),\qquad
 \beta_k=\mathbf1_{C\mid k}\quad(B=1).
$$
第二式由 $U_t$ 单点均匀得到。两类的空间常数去掉以后，只有模 $G$ 的 $\pm B$，系数模 $\ll A|\beta_k|\min(1,k/\kappa)$。对应能量至多
$$
 \ll A^2\sum_{k\ge1}|\beta_k|^2
             (\kappa/k)^{3/2}\min(1,k/\kappa)^2
 \ll A^2a=1 .
\tag{3}
$$
大分母端以 $k=a$ 分段，整数端先令 $k=Ck'$，随即得到同一个和。负角阶同界。

整数端还须支付抽样波动。函数 $e(k\lfloor C y\rfloor/C)$ 的总变差 $\ll\min(k,C)$。由[实际段长的 Jensen 估计](3-12-shared-grid-budget.md#main)，两类中心化项在第 $k$ 阶的期望空间范数平方至多
$$
 O\big(\min\{A\sqrt G,\ \sqrt{A\min(k,C)}\}\big).
$$
位置相位只在每类前乘模一标量。乘 $k^{-3/2}$ 求和为 $O(\sqrt A\log(2C))=o(1)$，因为 $\log C\ll b^6$，$h\ge2b$。以上界均一致于位置，且未将不同块的能量预算相互挪用。$\square$

[§12.403　近似消零](3-12-actual-frequency-sieve.md#main) · [§12.405　整段反相](3-12-actual-frequency-waves.md#main)
