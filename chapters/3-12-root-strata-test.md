# 第十二章 §12.472　同时避开各后层的密集角带

<a id="main"></a>

## 一　旧角的计数在提升后如何变化

回到[最大前缀](3-12-root-strata-lift.md#main)的 $M=PG$，$a_*=M/C$，$\mu$ 为提升后的旧表。取 $\bar d=\max(1,d)$。本节选
$$
 \sqrt\tau=K_1\bar d/S ,
\tag{1}
$$
$K_1$ 为充分大的固定数。因 $d=O(\sqrt S)$，充分大的组满足 $S^{-2}\le\tau\le1$。

**引理 12.750（联合删带）。** 在共同角坐标中，存在旧原子的子表 $\mu_0\le\mu$ 和新原子的子表 $\nu_0\le\nu=\sum_{l>0}\lambda_l$，满足
$$
 \mathbb E\|\mu_0\|\gg A,\qquad
 \mathbb E\|\nu_0\|\ll \bar d^2 A .
\tag{2}
$$
只要 $\mu_0$ 非空，它到 $\nu-\nu_0$ 的角距离至少为 $G^{-.82}$。选择子表只改变测试向量，实际计数中不删除任何列。

**证明。** 旧表每个点提升为 $P$ 个根。在任意角区间 $I$ 上，由[旧分层计数](3-12-shared-denominator-mass.md#measure)，
$$
 \mu(\mathbb T\times I)\ll S^{-2}|I|+1/M .
\tag{3}
$$
对 $|I|\le1/P$，至多跨两个根区间。还原后分位数长度 $\ll mP|I|$，各细类有 $AG+O(b)$ 个连续编号，分层后点数 $\ll1+AGmP|I|$。用 $Am\asymp S^{-2}$ 即得。较长区间按根区间切开，完整根区间的总质量用 $O(A|I|)$ 控制。同一理由，任意宽 $1/(CX)$ 高 $1/(a_*X)$ 的矩形都只含 $O(1)$ 个旧原子，因为在每个根内还原到旧表的角高为 $1/(aX)$。

令 $E_*=\{\eta:m\|Q_{\rm aux}P\eta\|\le S^2\}$。由[原角密度的四次幂尾](3-12-column-scales-relax.md#main)，$E_*$ 外旧质量为 $O(AS^{-6})+G^{-1+o(1)}$。这里先在原表上对 $O(Q_{\rm aux})$ 个区间计数，每个细类前缀拆成 $O(\log G)$ 个对齐段，随后的取根不改变质量。

## 二　把每层的例外带提升到共同坐标

若有任一后层的[粗事件](3-12-root-strata-cover.md#main)失败，令两个子表均空。由该处 (5)，概率为 $o(1)$，旧质量的期望损失为 $o(A)$。否则把各层 [选中部分](3-12-root-strata-split.md#main) $\sigma^{\rm near}$ 按共同变换提升并合计为 $\nu_0$。选中质量的期望至多 $O(d SA\sqrt\tau)=O(K_1\bar d^2 A)$。

在 $E_*$ 中，删去对某层满足 $L_l\eta\bmod1\in Z_l$ 的旧原子，$L_l=P/P_l$。其余为 $\mu_0$。取逆像不改变带长，只把区间数放大至 $G^{.80+o(1)}$。各层的远原子到保留角的距离至少为 $1/(W L_l)\ge G^{-.82}$，因为对保留角 $\eta$ 有 $L_l\eta\bmod1\in E_l\setminus Z_l$。由 (3) 及[例外长度界](3-12-root-strata-split.md#main)，删带造成的旧质量期望损失至多
$$
 O\!\left(S^{-2}d\,SA/\sqrt\tau\right)+G^{-.2+o(1)}
 = O(A/K_1)+o(A).
\tag{4}
$$
取 $K_1$ 足够大，原有 $2A+O(b/G)$ 质量仍保留固定比例。得到 (2)。$\square$

在这一步中，$d$ 出现了两次。要同时避开 $d$ 层的例外角带，$\sqrt\tau$ 中有一个 $\bar d$。再将各层能接近的质量相加，出现第二个 $d$。这还不能断言两次损失都能达到。

[§12.471　单层估计](3-12-root-strata-split.md#main) · [§12.473　完整谱下界](3-12-root-strata-bound.md#main)
