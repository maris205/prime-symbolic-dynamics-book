# 第十二章 §12.279　移去独立性以后的立方阈值

<a id="main"></a>

## 一　移动频带保留多少能量

**定理 12.558（原分读规则的完整量级）。** 在[相邻新旧素数分读](3-12-joint-partners.md#main)下，保留任意逐块逐列的正整数绕数和任意相关平移。固定 $0<\kappa\le1,\ s\ge0$。若 $\epsilon_r=\kappa p_r^{-s}$，则所有充分大的实数高度窗满足
$$
 \boxed{\displaystyle
 \mathscr V_R\asymp N(1+m^{(3-s)/2}),\qquad
 \|Y-\mathcal M\|_2\asymp R^{1/4}(1+m^{(3-s)/4}).}
\tag{1}
$$
对任意预定的 $0\le\epsilon_r\le1$，又有
$$
 \boxed{\displaystyle
 \mathscr V_R=O(\sqrt R)
 \quad\Longleftrightarrow\quad
 \sup_r p_r^3\epsilon_r<\infty .}
\tag{2}
$$
这里的振幅序列是固定的，(2) 左侧要求对所有充分大窗有统一上界。

**证明。** [定理 12.551](3-12-joint-rule.md#main)已经给出每窗的四次根下界和 (2) 的充分性。[命题 12.556](3-12-joint-bound.md#upper)给出 (1) 的上界。还须证明移动能量的下界和 (2) 的必要性。

令 $K_0=m^s$。当 $s>0$，在 $[.4K_0,.6K_0]$ 中取与 $30030$ 互素的整数 $k$。当 $s=0$，只取 $k=1$。对每个 $t,k$，取最小的充分大层号 $r$，使
$$
 4^{r+1}/p_{r-1}>N^2ctk .
$$
由上一层未满足严格不等式及 $p_{r-2}<p_{r-1}$，有 $X\le N\sqrt{ctk p_{r-1}}<2X$。所选层都在截断内。事实上用 $p_j\asymp j\log j$ 先将 $r$ 定在 $\log_2 N+O_s(\log\log N)$，再得 $p_{r-1},p_r\sim m$。因此所有 $t,k$ 只对应 $X\asymp N\sqrt{mK_0}$ 的有界多个层。

在 $s>0$ 时删去这些层的 $p_{r-1}$ 的倍数，总共损失 $O(1+K_0/m)$ 项，仍有 $\gg K_0$ 个角阶。$s=0$ 时保留 $k=1$。对每个保留项，$k\epsilon_r$ 落在 $(0,1]$ 的固定紧子区间，$\epsilon_{r-1}/\epsilon_r\to1$。应用[引理 12.557](3-12-joint-partners.md#main)，每对频带贡献至少为常数乘 $(m/K_0)^{3/2}$。不同层由既约分母区分，同层分子为 $k,4k$，因 $k$ 奇而各对互不重合。逐 $t$ 加总后积分，得归一化移动能量
$$
 \gg K_0(m/K_0)^{3/2}=m^{(3-s)/2}.
$$
当这一量趋零时，完整下界由[两批检测频带](3-12-joint-bound.md#main)提供。全谱公式的 $o(1)$ 误差只在最后加入。再用主部估计，得到 (1)。

<a id="record"></a>

## 二　不规则的振幅序列

假设 $p_r^3\epsilon_r$ 无界。取使它严格超过此前所有值的层，沿这些层有
$$
 p_r^3\epsilon_r\to\infty,\qquad
 \epsilon_{r-1}\le(p_r/p_{r-1})^3\epsilon_r\le1.01\epsilon_r
$$
对充分大的 $r$ 成立。选择这些层的好处在于，不必假设振幅本身随层缓慢变化。

令 $K_1=1/\epsilon_r=o(p_r^3)$，$b=p_{r-1}$。当 $K_1<120120$ 时只取 $k=1$。其余情形在 $[K_1/2,K_1]$ 取与 $30030$ 互素且不被 $b$ 整除的整数。区间可容纳 $\gg K_1/30030$ 个完整周期，每周期保留固定正比例，去掉 $b$ 的倍数只损失 $O(1+K_1/b)$ 项。两种情形均保留 $\gg K_1$ 项，且
$$
 1/120120\le k\epsilon_r\le1,\qquad k_{\max}/k_{\min}\le2 .
$$
取检验窗 $R=X^2/(cb k_{\min})$。因 $K_1=o(p_r^3)$，有 $R\to\infty$，所用层和角阶均在截断内。整段 $1\le t\le3/2$ 上，
$$
 1\le w^2/X^2=tk/k_{\min}\le3 .
$$
故每一对频带都满足引理 12.557 的条件。用同样的互不重合性，
$$
 \mathscr V_R/N\gg K_1(b/K_1)^{3/2}
 =\sqrt{b^3\epsilon_r}\longrightarrow\infty .
$$
这排除了统一上界，完成 (2) 的证明。$\square$

<a id="scope"></a>

## 三　下一步该改哪一个假设

[四层构造](3-12-joint-chain.md#main)让两条指定频带的普通波同时跨层相消。[两批素数的证明](3-12-joint-projection.md#sum)说明，只要每块仍分为两列，每列用一个绕数，另一些频带就会重复读到同一对角波的和与差。不同筛层共用任意长的平移记录也不改变这条恒等式。

可以进一步让一个物理块内的地址类数随筛层增长。一个具体选择是让新素数 $p_r$ 决定余数类，再按同一次多重筛除记录为各类分配绕数。先把两列的和差恒等式换成有限 Fourier 变换的能量恒等式，估计哪些余数频率仍能通过 $U$ 投影单独检出。关键问题是类数增加时，能够检出的能量占比有没有统一正下界。[下一节](3-12-growing-rule.md#main)允许地址类数增长，并把所有余数频率带回同一位置来解决这个问题。

[§12.272　联合模型](3-12-joint-rule.md#model) · [§12.278　早层伙伴](3-12-joint-partners.md#list) · [§11.46　复算](3-11-joint-winding.md#run) · [§12.280　余数类增长](3-12-growing-rule.md#model)
