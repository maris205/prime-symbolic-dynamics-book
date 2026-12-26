# 第十二章 §12.155　同一张筛图怎样同时进入速度和角度

[§12.154 式 (5)](3-12-grouped-shift.md#open)问，当角度返回与速度扰动共用筛孔，能否通过二者的相关性消去首组方差？在[有限例子](3-11-common.md#holes)里，确实有高度区间出现抵消。本节起考察整个高度窗。我们先证明可以在不同的角格深度上，逐步揭开同一张筛图的速度。每一步都保留速度与已经读出的角位的相关性。

<a id="model"></a>

## 一　保留同源的条件分布

使用[§12.61 的逐层常权链](3-12-mixed-signal.md#labels)，$|a_p|\le p^{-2}$，$|g|\le1$。实权 $a_p$ 与 $g$ 预先固定，不依孔位变化。取[§12.75 的实际谱](3-12-anticorrelation-limit.md#actual)，固定 $c,\varepsilon>0$ 和非负位置势参数，只计第一阶符号奇分量的正频率，含重数。设 $\nu=\sqrt c/\pi$，$\kappa=2\pi\sqrt\varepsilon$，$Y(X)=\mathcal N_H(\kappa X)$。以下期望全都给定 $H_3,H_5$，其余孔按 Haar 直积测度取。两孔可以任意固定。

按[§12.137 式 (1)](3-12-full-rule.md#input)从所有预留族读出公共串 $U$。第一组 $W=(U_1,U_2)$ 有三个非平凡字符
$$
\chi_0=(-1)^{U_1},\qquad \chi_1=(-1)^{U_2},\qquad
\chi_2=(-1)^{U_1+U_2}.
$$
令
$$
 B_i(X)=\mathbb E[\chi_iY(X)],\qquad
 Q(T)=T^{-3/2}\int_T^{2T}\sum_{i=0}^2 |B_i(X)|^2\,dX .
\tag{1}
$$
因 $W$ 均匀，平方和就是 $\operatorname{Var}(\mathbb E[Y(X)\mid W])$，即四个条件均值的方差。

允许[§12.148 的两位分组](3-12-grouped-rule.md#bounded)在每个对齐位置段用任意两位置换。表可读行段位置、已给定的两孔和先前的完整公共字。每个完整组的表在相应位置段内固定，输出再与相应行位异或。因此包括[§12.154 的位置平移](3-12-grouped-shift.md#shift)。选表不读取额外未揭示的孔或观测高度。第一组各行的首个输出位都是某个非零线性形式加常数，称其对应的字符编号为 $i(n)$。这是因为四个字上的平衡二值函数恰有六个。固定两个孔后 $i(n)$ 已知。

对偶数 $l\ge4$ 置
$$
 P_l=2^{4(l+1)},\qquad
 \mathcal A_l=\sigma\big(H_p:p\le P_l,\ \text{以及前 }l\text{ 包全部候选素数的孔}\big).
\tag{2}
$$
此处 $P_l$ 是速度截断值，下文以 $U$ 直接表示公共串。用 $p\le P_l$ 的边计算组速度 $m_{n,l}$。后续包的所有候选素数严格大于 $P_l$，且与前面各包的候选族不交。故在 $\mathcal A_l$ 下，$m_{n,l},U_1,\ldots,U_l$ 已知，后续公共串由[公平取位](3-12-cross-fair.md#fair)和前缀异或仍为独立公平位。我们没有给定完整速度。

令 $s_n=2n-1/2$，仅作对照。由[§12.75 式 (9)](3-12-anticorrelation-limit.md#actual)，各截层速度均为 $2n+O(1)$、$\gg n$，且
$$
|m_n-m_{n,l}|\ll P_l^{-1},\qquad
|m_{n,l}-m_{n,l-2}|\ll 2^{-4(l-1)}\quad(l\ge6).
\tag{3}
$$
对固定 $l$，当 $n\to\infty$，还有更精确的界
$$
\begin{aligned}
m_{n,l}&=s_n+D_{n,l}+o_l(1),\qquad |D_{n,l}|\le\Delta=0.000324,\\
|D_{n,l}-D_{n,l-2}|&\le\delta_l=2\cdot 2^{-4(l-1)}\quad(l\ge6),
\qquad \delta_4=\Delta .
\end{aligned}
\tag{4}
$$
第一式来自[§12.61 引理 12.184–12.185](3-12-mixed-signal.md#shift)的双边位移。对嵌套截层，双边算子范数差至多 $2\sum_{p>P_{l-2}}p^{-2}\le2/P_{l-2}$，同一整数附近的本征值仍能匹配，故也控制两支位移的平均差。固定截层只涉及有限种孔位，因而 $o_l(1)$ 对孔位一致。式 (3) 用于求和，(4) 只在先固定深度后使用。

<a id="transfer"></a>

## 二　从实际谱回到条件角格

取 $T$ 充分大。令 $L$ 为不小于 $(\log_2 T)/5$ 的最小偶数，$D=2^L$，则 $T^{1/5}\le D<4T^{1/5}$。只对 $n\ge D$ 定义以下各量。令 $I_{n,l}$ 为该行前 $l$ 个角位指定的长 $2^{-l}$ 的角格，$l\le L$ 为偶数。沿用[单组取整函数](3-12-deterministic-wheel.md#round)，设
$$
A(y)=2\sqrt{(y^2-\nu^2)_+},\qquad
V_{n,l}(y)=2^l\int_{I_{n,l}}\big(G(A(y),v)-A(y)\big)\,dv.
\tag{5}
$$
记 $n$ 所在顶层块的长度为 $M$。当 $l\ge4$ 时，给定 $\mathcal A_l$ 后，$\beta_n$ 在格内的 $M/2^l$ 个中点上均匀。这条性质只在完整组末使用。当 $l=2$ 时直接给定 $W$ 即可。若 $m=\log_2 M$ 为奇数，末组仍读入两位，只保留置换输出的第一位。它在四个输入字上各取零、一两次，故最后半组也保持均匀。

**引理 12.388（实际计数的角格近似）。** 对 $1\le t\le2$ 和每个 $i$ 一致有
$$
B_i(Tt)=
\sum_{n\ge D}\mathbb E\big[\chi_i V_{n,L}(Tt/m_{n,L})\big]
+O(T^{1/5}\log T).
\tag{6}
$$
右边只有 $O(T)$ 行可能有贡献。

**证明。** 由[逐支夹逼](3-12-mixed-vanishing.md#uniform)，实际计数夹在原参考计数的两个固定平移之间。对 $n\ge D$，在所用高度附近把组速度换成 $m_{n,L}$，参考频率至多改变
$$
O(T/(nP_L))=O(T/D^5)=O(1).
$$
所以可把原参考计数按行夹在截层计数的固定平移之间。对 $n<D$ 保留原速度。每一小行在固定平移间的计数增量为 $O(1)$，因为 $T/m_n\to\infty$ 一致成立，$G(A,v)-A$ 的模至多一。

对 $n\ge D$，给定 $\mathcal A_L$，将中点平均换成 (5) 的积分，每行误差至多 $D/M$，总计 $O(D\log T)$。对于固定平移 $X\pm C$，一行的无符号增量非负，其格内积分平均不超过整个单位角区间上增量积分的 $D$ 倍。用[§12.75 的截层主部估计](3-12-anticorrelation-limit.md#actual)，全部行的连续角平均之和在任一截层均为
$$
\sum_n A(X/m_{n,L})=\mathcal M(X)+O(1),\qquad
\mathcal M(X)=X(\log X+\gamma+\log(2/\nu)-1).
$$
故大行的期望增量合计为 $O(D\log T)$。乘 $\chi_i$ 以前先控制绝对差，因而没有对带符号平均套用单调性。

还要处理小行保留原速度时的连续主部。对全部原速度同样有 $\sum_n A(X/m_n)=\mathcal M(X)+O(1)$。对大行，连续项从原速度改为截层速度的绝对差之和也被上述连续角的固定平移差控制，为 $O(\log T)$。混用两种速度的连续主部乘 $\chi_i$ 后期望因此为 $O(\log T)$。小行的中心取整余项合计 $O(D)$，由此得 (6)。$\square$

<a id="tower"></a>

## 三　把速度变化分配给各个深度

**命题 12.389（逐组恒等式）。** 记 $P_i(t)$ 为 (6) 的主和。则
$$
\begin{aligned}
P_i(t)&=P_i^0(t)+\sum_{l=4,6,\ldots,L} E_{i,l}(t),\\
P_i^0(t)&=\sum_{n\ge D}\mathbb E[\chi_i V_{n,2}(Tt/s_n)],\\
E_{i,l}(t)&=\sum_{n\ge D}\mathbb E\left[\chi_i
 \left(V_{n,l}(Tt/m_{n,l})-V_{n,l}(Tt/m_{n,l}^-)\right)\right],
\end{aligned}
\tag{7}
$$
其中 $m_{n,4}^-=s_n$，$m_{n,l}^-=m_{n,l-2}$ 当 $l\ge6$。

**证明。** 一次完整的两位输入将当前格均匀细分为四格。给定 $\mathcal A_{l-2}$ 后，上一速度已知，$V_{n,l}$ 在这个速度上的条件均值正是 $V_{n,l-2}$。对 $l=4$，只需给定首字并在确定的 $s_n$ 上平均。由于三个字符都已由首字决定，逐层相消得到 (7)。$\square$

(7) 分开了算术速度的响应与所有速度改动。每个 $E_{i,l}$ 内的角格和速度仍来自同一张图。单项包含速度本身的改变与相关性的影响。要单独测量相关性，须再用[独立重配的对照](3-11-common.md#holes)。

[§12.154　原问题](3-12-grouped-shift.md#open) · [§12.156　投影尾界](3-12-common-tail.md#tails) · [§11.32　局部对照](3-11-common.md#figure)
