# 第十二章 §12.99　相邻位置共享下的实际谱与分层变号

[§12.98](3-12-adjacent-kernel.md#dual)证明了固定同向或反向时的核恒等式。本节先验证从有限表回到实际谱所需的矩界，再问按照层号轮流变号能否同时改善两种观测。

<a id="moments"></a>

## 一　两行最多提前一层共用方向

采用[§12.97 式 (1)](3-12-adjacent-rule.md#rule)的辅助公平模型，允许根据同一顶层块较早各层的历史指定相对符号。也允许按预定层号把整层改为各族独立。用 $Z_M,P_M$ 表示[中心化参考计数和原函数](3-12-sharing-law.md#fair)在块 $M$ 内的部分。$Z,P$ 表示全部块之和。

**引理 12.275（相邻复用的矩和分离）。** 对正的非降速度 $m_n=2n+O(1)$、$m_n\gg n$ 和固定的 $\nu>0$，在 $X\ge2$ 时有
$$
\begin{aligned}
\operatorname{Var}\Delta_{M,D}(X)&\ll\min(DX/M+1,M/D),\\
\mathbb E Z_M(X)^4&\ll\min(M,\sqrt X)^2,\qquad
\mathbb E P_M(X)^4\ll X^3 ,
\end{aligned}
\tag{1}
$$
其中 $\Delta_{M,D}$ 为该层计数增量。若 $X<Y\le CX$，$(Y-X)/\sqrt X\to\infty$，则
$$
\operatorname{Cov}(Z(X),Z(Y))=o(\sqrt X\log X),\qquad
\operatorname{Cov}(P(X),P(Y))=o(X^{3/2}\log X).
\tag{2}
$$
各界对以上规则和给定的速度界一致。

**证明。** 设两行第一次进入同一位置块的层号为 $h$。在第 $h-1$ 层以前，配对范围还不够大，两行不可能共用新位。第 $h-1$ 层可共用一次，第 $h$ 层在同一父格中又可共用一次。第 $h$ 层结束后，两行已有不同角前缀，以后不再共用。若 $h=1$ 则只可能有一次。沿给定前缀，每步条件概率至多 $1/4$，共用时至多 $1/2$。所以两行进入任意两个指定父格的联合概率至多 $4/d^2$。

给定过去，各对贡献为独立公平位乘以已知系数。合并后的系数平方和至多为原来的两倍。粗格用[冻结计数表的逐路径上界](3-12-anticorrelation-variance.md#moments)。细格上，当前仍可变的行数 $N$ 满足 $\mathbb E N\le M/d$、$\mathbb E N^2\le M/d+4(M/d)^2$。条件四阶矩至多为条件方差平方的三倍，照该引理对四范数求和即得计数两界。面积由[引理 12.242](3-12-interval-area.md#energy)在整个块上的逐路径平方和 $O(X^{3/2})$ 及 $\cosh t\le e^{t^2/2}$ 得到次高斯尾界，积分即得 (1)。

对 (2)，按[§12.98 式 (5)](3-12-adjacent-kernel.md#kernel)删层，面积用[§12.87 第一步](3-12-interval-long.md#ends)。在保留层中，把两个位置块看作一个长 $4d$ 的区间。阈值 $L_n(R)$ 在区间内的极差为 $O_{C,L}(1/d)$，$R=X,Y$。每个区间只触及 $O_{C,L}(1)$ 个父格。若同一父格在两端都触及，则整个区间的每一行均满足
$$
\operatorname{dist}\big(f_Y(n)\pm f_X(n),2\mathbb Z\big)\ll_{C,L}\sqrt X/M,
\qquad f_R(n)=\sqrt{(R/n)^2-4\nu^2}
$$
中的至少一个符号。由[§12.78 式 (10)–(11)](3-12-interval-decorrelation.md#separation)，这些行只有 $o(M)$ 个，故此类区间只有 $o(\sqrt X)$ 个。未触及的计数系数为零，面积系数为 $O(1)$。触及时二者分别为 $O(1),O(\sqrt X)$。每个保留层的计数乘积合计 $o(\sqrt X)$，面积乘积合计 $o(X^{3/2})+O(X)+O(M)$。求和及恢复尾层即得 (2)。$\square$

<a id="actual"></a>

## 二　只按层号变号，所得收益由均值决定

[实际模型](3-12-sharing-limits.md#actual)取同一张筛图产生的速度和角度，在第一阶符号奇分量上计正频率。沿用该节的势参数、$\nu,\kappa$ 和记号
$$
E_H(x)=\mathcal N_H(\kappa x)-x(\log x+\gamma+\log(2/\nu)-1),\quad
s_X=X^{1/4}\sqrt{\log_2 X},\quad b_X=\sqrt X\,s_X .
\tag{3}
$$

**定理 12.276（绝对层号规则）。** 令相对方向只由绝对层号 $\ell=\log_2 D$ 决定，$\rho_\ell\in\{-1,0,1\}$，零表示该层各族取独立新位。最高层始终自由。设
$$
\frac1J\sum_{\ell=1}^J\rho_\ell\longrightarrow\mu .
$$
定义
$$
K_\mu^{\rm pos}=K_0+\mu(K_W^S-K_{W/2}^S),\qquad
A_\mu^{\rm pos}=A_0+\mu\eta_1 .
\tag{4}
$$
取固定个数的确定性高度 $T_i/X\to1$。若 $|T_i-T_k|/\sqrt X\to c_{ik}\in[0,\infty]$，则
$$
(E_H(T_i)/s_X)_i\ \Longrightarrow\
\mathcal N\big(0,(K_\mu^{\rm pos}(c_{ik}))_{i,k}\big),
\qquad K_\mu^{\rm pos}(\infty)=0 .
\tag{5}
$$
若 $T_0<\cdots<T_r$，相邻间距除以 $\sqrt X$ 都趋于无穷，且 $T_r-T_0=o(X^{3/4}/\sqrt{\log X})$，则对独立标准正态变量 $N_0,\ldots,N_r$ 有
$$
\left(\frac1{b_X}\int_{T_{i-1}}^{T_i} E_H(x)\,dx\right)_{i=1}^r
\ \Longrightarrow\ \sqrt{A_\mu^{\rm pos}/2}\,(N_i-N_{i-1})_{i=1}^r .
\tag{6}
$$
两式均包括一阶及二阶混合矩收敛。给定 $p\le Q=\lceil C_1X\rceil$ 的所有孔位后，对给定孔位一致成立，$C_1$ 为充分大的固定常数。

**证明第一步，逐层求平均。** 在[定理 12.273](3-12-adjacent-kernel.md#kernel)的证明中，同块距离修正只带 $\rho_{\ell-1}$，跨块交叉项只带 $\rho_\ell$。这是因为跨块时两个单行边缘独立，之前的相对方向不进入这个乘积。自由层相应的修正为零。在保留层中固定 $a=d\sqrt X/M=\sqrt X\,2^{\ell-1-j}$，即固定 $j-\ell$。当 $j$ 遍历保留的顶层块时，$\ell$ 遍历一段长 $(1/2-2\epsilon)\log_2 X+O(1)$、端点为 $O(\log X)$ 的连续整数。将两个前缀和相减，$\rho_{\ell-1}$ 和 $\rho_\ell$ 的平均都趋于 $\mu$。紧范围内的 $a$ 只有 $O_L(1)$ 个值，相位平均误差一致。故先对 $j$ 平均，再拼接 $a$ 层，可把两个符号都换成 $\mu$。由[核恒等式](3-12-adjacent-kernel.md#dual)及其线性性得到 (4)。若改用剩余层数 $j-\ell$ 作规则，此处均值论证不再适用。

**第二步，从核到实际谱。** 说明转移所需的条件，以便下一节复用。若固定规则的公平临界核为 $K$，满足
$$
\int_{\mathbb R}(1+|c|)|K(c)|\,dc<\infty,\qquad
\int_{\mathbb R}K(c)\,dc=0,\qquad A=-\int_{\mathbb R}|c|K(c)\,dc ,
\tag{7}
$$
且临界核收敛对给定速度界一致，则由 (1)、(2) 可以在 (5)、(6) 中使用 $K,A$。事实上，将近距协方差在边长 $T\sqrt X$ 的方形上积分，除以 $b_X^2$ 后趋于 $\int_{-T}^T(T-|c|)K(c)\,dc$，再令 $T\to\infty$ 得 $A$。由 (2) 和[三个面积端点的恒等式](3-12-sharing-limits.md#actual)知单端方差除以 $b_X^2$ 趋于 $A/2$。不同顶层块在冻结小孔位后用独立新位，(1) 给出归一化后三阶绝对矩之和 $O_r((\log X)^{-1/2})$，故逐块正态替换成立。

选 $C_0$ 使所有参与块均在 $M\le C_0X$，取 $C_1>8C_0+2$。用截至 $Q$ 的速度并保留全部角度。令 $M_0$ 为不小于 $Q^{1/4}$ 的首个二的幂。所有大块新用的素数对均超过 $Q$，相对方向由已给孔位及路径确定。按[§12.94 式 (9) 的逐位比较](3-12-sharing-far.md#entropy)，整组大块事件的条件概率与公平概率之比在 $e^{\pm O(M_0^{-7}\log(2M_0))}$ 之间。删去小块对计数与面积的代价分别为 $O(M_0),O(M_0^2)$。单行仍均匀，固定长度上的计数增量条件期望为 $O(\log X)$，四阶矩为 $O(s_X^4)$，故其条件二范数为 $o(s_X)$。这控制了实际频率的有界位移。长窗按[§12.87 式 (9)](3-12-interval-long.md#long)夹逼，平移代价在条件二范数中为 $O((T_r-T_0)\log X+s_X+M_0^2)=o(b_X)$。于是两个极限和矩收敛传回实际谱。式 (4) 是两种固定符号核的凸组合，满足 (7)，证毕。$\square$

特别地，逐层正负交替时两项主常数都回到独立交换的数值。若均值非零，由 $K_\mu^{\rm pos}(0)=K_0(0)-\mu\delta_1$ 和 (4)，仍只有一项下降。为了同时降低两项，可以让同一层不同位置的相对方向有所区别。

[§12.98　核的恒等式](3-12-adjacent-kernel.md#dual) · [§12.100　读取四个位置位](3-12-adjacent-balanced.md#balance) · [§12.101　多块共享](3-12-adjacent-band.md#groups)
