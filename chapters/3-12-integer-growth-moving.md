# 第十二章 §12.492　目标各列相位都能变时怎样检测

<a id="main"></a>

## 一　用奇数指标读一个完整空间周期

目标层第 $s$ 列可能有零、一或两个物理块使用 $q=f$。记这些块的集合为 $\mathcal I_s$。假定 $\mathbb E M^{-1}\sum_s|\mathcal I_s|\ge c_*>0$。在[共同网格](3-12-integer-growth-lift.md#main)同时取两个窗，
$$
 n=2,4,\quad |y-n|\le .01,\quad
 1.26n<z<2.42n,\qquad 1.005\le w\le1.01 .
\tag{1}
$$
直接代入 $4zw^2/(5y)$ 得 $1<t<2$。每个 $z$ 区间的长度都大于二。取非负光滑函数 $\chi_n$ 紧支撑于该区间，满足 $\sum_{h\in\mathbb Z}\chi_n(x+2h)=1$。可用一个在长于二的子区间上为正的光滑函数除以其周期化。

记 $t_{n,s}=\sum_{B\in\mathcal I_s}e(n\phi_{B,s})$，
$$
 T_{n,j}=\frac1M\sum_{s=0}^{M-1}t_{n,s}e(-j(s+1/2)/M).
$$
对数组定义 $\|P\|_\chi^2=\sum_{n=2,4}\sum_{j\ {\rm 奇}}\chi_n(j/M)|P_{n,j}|^2$。$Z_v$ 表示两个窗的合并读数数组。

**引理 12.770（两阶空间测试）。** 一致有
$$
 A=\mathbb E\|T\|_\chi^2\gg c_*,\qquad
 \sup_x\left|\sum_{j\ {\rm 奇}}\chi_n(j/M)\overline{T_{n,j}}e(-jx)\right|\ll1 .
\tag{2}
$$

**证明。** 因 $M$ 奇，每个模 $M$ 的类有唯一的模 $2M$ 奇代表。平移 $2M$ 不改变半格相位。由周期化和离散 Parseval，
$$
 \|T\|_\chi^2=M^{-1}\sum_s(|t_{2,s}|^2+|t_{4,s}|^2).
$$
单个块给二。两个块时写 $z_1,z_2$ 为两列的二阶单位相位，$x_0=\Re(\overline z_1 z_2)$。两阶模方和为 $2+2x_0+4x_0^2\ge7/4$，所以第一式成立。

对第二式，核 $\sum_j\chi_n(j/M)e(ju)$ 经两次差分后为 $O(M(1+M\|u\|)^{-2})$。保留奇数只须减去平移半圈的核再除二。把 $T$ 展开，在间距 $1/M$ 的半格上对这两个核的绝对值求和均为 $O(M)$。除以 $M$，再用 $|t_{n,s}|\le2$ 即得。$\square$

## 二　完整方差下界

**推论 12.771（共同演化的目标）。** 记 $B_0=(\mathbb E\|Z_0\|_\chi^2)^{1/2}$，$E=\mathbb E\sum_{0<|v|\le .01K}\|Z_v\|_\chi^2$。有
$$
 (\sqrt A-B_0)_+\ll_{c_*}\kappa+\kappa^{2/3}E^{1/3}.
\tag{3}
$$
因此 $V_*\gg1$。若 $B_0=o(1)$，则 $V_*\gg\kappa^{-2}$。

**证明。** 逐个 $n,j$ 用[角窗恒等式](3-12-integer-growth-cost.md#main)，乘 $\chi_n(j/M)\overline{T_{n,j}}$ 并求和。目标主项期望为 $A-O(\kappa/\sqrt T_{\rm cut})$，其中 $T_{\rm cut}$ 是密度门槛，因 $\|T\|_\chi^2\le8$。中心项至多 $\sqrt A B_0$。由 (2) 第二式，漏掉的后层项只付 $O(\kappa\sqrt{T_{\rm cut}})$，与空间指标数无关。旁瓣项用加权 Cauchy，至多 $O((\kappa/\sqrt{T_{\rm cut}})^{1/2}\sqrt E)$。除以 $\sqrt A$，照[上节](3-12-integer-growth-cost.md#main)选择门槛得 (3)。

若 $B_0\ge\sqrt A/2$，中心已有正下界。否则 $E\gg\kappa^{-2}$。两个窗不交，权重有界，[完整投影公式](3-12-integer-growth-lift.md#main)给出结论。$\square$

这里检验的是两组空间模。目标若自行打散了某个空间均值，仅凭该均值变小无法判断 (3) 中的 $B_0$。

[§12.491　单中心](3-12-integer-growth-cost.md#main) · [§12.493　旧接收端](3-12-integer-growth-legacy.md#main)
