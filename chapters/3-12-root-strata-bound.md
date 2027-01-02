# 第十二章 §12.473　同分母联合返回的完整方差下界

<a id="main"></a>

## 一　只改变测试向量

**定理 12.751（共同锥中的剩余能量）。** 在[共同周期模型](3-12-root-strata-lift.md#main)下，设 $R_0=K_2\bar d^2$，$\bar d=\max(1,d)$，$K_2$ 为充分大的固定常数。对每组取
$$
 \mathcal T=\{(k,j):k,j>0,\ C\nmid j,\ X\le j/C\le R_0X,\
                 1.01\le (k/a_*)/(j/C)\le1.05\}.
$$
令 $\mathcal E$ 为所有组在 $\mathcal T$ 上按 $(kj/M)^{-3/2}$ 加权的 $\mathbb E|\widehat\lambda(k,j)|^2$ 之和，期望含共同位置平均。则
$$
 \mathcal E\gg S/(1+d^2).
\tag{1}
$$

**证明。** 用[整数斜率正核](3-12-column-scales-kernel.md#main)，将该处 $G,a$ 换成 $M,a_*$，取 $J=CX$，$W=a_*X/400$，$H_0=a_*/C$。记未扣低频的权为 $\Pi$，扣低频并只留 $j>0,C\nmid j$ 的权为 $\Pi_*$。令 $Y=j/C$。则
$$
 \operatorname{supp}\Pi_*\subset\mathcal T,\qquad
 0\le\Pi_*\ll1/(MXY).
\tag{2}
$$
取[联合删带](3-12-root-strata-test.md#main)给出的 $\mu_0,\nu_0$。需要估计的是
$$
 I=\Re\sum_{k,j}\Pi_*(k,j)
             \overline{\widehat{\mu_0}(k,j)}\,\widehat{\mu+\nu}(k,j).
\tag{3}
$$
右因子仍含全部旧列和新列。

未扣频率时，物理核非负，$\mu_0$ 的每个原子在右因子有自己的原件。因此对角至少给出 $cR_0\|\mu_0\|/M$。扣低频的核由
$$
 O\big((1+a_*X\|\eta\|+CX\|x\|)^{-6}\big)
$$
控制。旧子表的局部矩形计数不超过旧表，因此对任意平移的 $\mu_0$ 积分为 $O(1/M)$。与 $\mu+\nu_0$ 配对只损失 $O((A+\|\nu_0\|)/M)$。对 $\nu-\nu_0$，距离至少 $G^{-.82}$，故 $a_*X\|\eta\|\ge G^{.18-o(1)}$。核的衰减阶可以任意提高，取三十阶后，乘 $M$ 及全部 $d$ 层的质量仍为 $o(A)$。同时变号的共轭对称允许只留 $j>0$。

## 二　去掉可能与其他分母重合的行

在 $j=nC$，$1\le n\le R_0X$ 上，[整倍数行核](3-12-column-scales-remove.md#main)的模至多
$$
 O_m\big(J^{-1}(1+a_*n\|\eta\|)^{-m}\big)
$$
对任意固定 $m$ 成立。这是该处式 (2) 同样的反复差分，因 $W/(nC)=G^{1-o(1)}$。对远原子仍取三十阶。其余部分用[旧角计数](3-12-root-strata-test.md#main)式 (3)，逐行对旧子表积分再相加，得
$$
 \ll M^{-1}\big[R_0/C+(S^{-2}/X)\log(2+R_0X)\big]\ll M^{-1}.
$$
这里 $R_0=O(S)$。因此
$$
 M I\ge cR_0\|\mu_0\|-C_0(A+\|\nu_0\|)-o(A).
\tag{4}
$$
全部估计对每一张选出来的子表成立。无须把事后挑选的旧子表当成独立样本。

## 三　把所有组放回完整方差

在每段 $Y\le j/C<2Y$，由旧子表局部计数和[光滑矩形上界](3-12-column-scales-bound.md#main)有 $\sum_{k\asymp a_*Y,\,j\asymp CY}|\widehat{\mu_0}|^2\ll AY^2$。用 (2) 和 $\delta\asymp Y^2$，按二进段相加得
$$
 M^2\sum_{k,j}\Pi_*^2\delta^{3/2}|\widehat{\mu_0}|^2
 \ll A R_0^3 X .
\tag{5}
$$
对 (4) 取平均并按组求和，由[引理 12.750](3-12-root-strata-test.md#main)、$\sum A_i=1$、(5) 及 Cauchy，
$$
 c_1 R_0-C_1(1+\bar d^2)-o(1)
 \le \sum_{i,g}\mathbb E(M I)
 \ll\sqrt{\mathcal E R_0^3/S}.
\tag{6}
$$
取大 $K_2$ 使左边至少为 $c_1 R_0/2$，得 (1)。$\square$

由[共同角阶的合并公式](3-12-root-strata-lift.md#main)，每组每个指标给出不同的 $(fy,\delta)$，跨组由 $j/C$ 的既约分母区分。换回 $t$ 的雅可比上下有界，所测指标的对数为 $O(b^{46})$，全部位于[完整展开](3-12-long-memory-rule.md#formula)内。按[去宽度误差](3-12-sync-test.md#setup)，正侧投影给出 $V_*\ge c_2\mathcal E-o(1)$。因 $d^2=O(S)$，这证明了[定理 12.741](3-12-root-strata-rule.md#main)。均方根的结论按原模型的[主部估计](3-12-long-memory-rule.md#main)恢复。

<a id="new"></a>

## 四　剩余能量在哪些角阶

在每组各自的最大前缀上，按 $P\mid k$ 或 $P\nmid k$ 把 $\mathcal E$ 无交叠地拆成 $\mathcal E_{\rm old}+\mathcal E_{\rm new}$。前者包括一切命中旧波的新增读数，后者允许各新层先彼此抵消。若 $\mathcal E_{\rm old}=o(S/(1+d^2))$，则
$$
 \mathcal E_{\rm new}\gg S/(1+d^2).
\tag{7}
$$
例如，单后层若在逐块原权重有界时达到[旧锥补偿](3-12-column-scales-tail.md#main)的 $O(1/S)$，就必在该次检测的非倍数角阶上留下 $\gg S$。定理没有断言这笔费用一定落在 $j=1$。

[§12.472　联合删带](3-12-root-strata-test.md#main) · [§12.474　密度与下一步](3-12-root-strata-limits.md#main) · [有限代数的 Lean 核验](../lean/RootStrata.lean)
