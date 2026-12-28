# 第十二章 §12.218　移动入口会不会盖住零阶波

<a id="main"></a>

## 一　入口的两个区域

只剩 $B>R/4$ 且可能进入计数的有界多个块。此时 $B\asymp R$。沿用[§12.217 的记号](3-12-shear-early.md#coeff)，特别是 $r$ 表示空间频率。用 $v(s)$ 表示调和速度的实序号延拓，令 $l=Rt/v(s)$。只有 $l>1$ 参与正弦和。此处
$$
\rho\asymp h/X,\qquad T\asymp\sqrt X/h\asymp R^{(1-3\alpha)/2}\to\infty .
$$

**引理 12.486（晚期块）。** 对每个这样的块，$\|M_B\|_2^2=o(R)$。估计对块绕数、踢动标号和平移一致。

**证明。** 由[§12.217](3-12-shear-early.md#coeff)可先去掉零空间频率。我们使用以下两条估计。

- 在 $1<l\le4/3,\ l^2-1\le b\le1$，任意有界、与 $t$ 无关的系数乘上单个正弦支后求和，窗均方至多
$$
 C X\left(b+b^{3/2}\log(2X)/D\right).
\tag{1}
$$
这是[窄入口带引理](3-12-near-late.md#entrance)，对任意系数只需在展开模方后逐对取上界。
- 在 $l\ge4/3$，相位 $g=kz(s)/2$ 满足 $|g'|\ll D$，$g''\asymp D/X$。对任意线性空间相位，若 $0<D\le X$，[二阶导数估计](3-12-near-late.md#high)给出
$$
 \left|\sum w_i e(\pm g(i)+ri/\sqrt X)\right|
 \ll\sqrt{XD}+\sqrt{X/D}.
\tag{2}
$$
各段都可再取子区间，端部权重的总变差有统一上界。

<a id="low"></a>

## 二　小于空间周期的角谐波

先取 $k\le\delta\sqrt X$，用[空间系数界](3-12-shear-early.md#coeff)删去 $|r|>\sqrt X/4$，仍令 $\delta C_0<1/8$。在 $l\ge4/3$ 上，直接重复[§12.217 式 (6)](3-12-shear-early.md#main)及其前面的非驻相估计，方差为 $O(X+R/T)$。

在 $1<l\le4/3$ 上对每个 $r\ne0$ 令
$$
b_r=\min(1,C(k/(T|r|))^2)
$$
其中 $C$ 足够大。在 $l^2-1>b_r$ 的剩余部分，$|g'|\ll D/\sqrt{l^2-1}\le |r|/(2\sqrt X)$。且 $g'$ 的总变差为 $O(|r|/\sqrt X)$，因为[二阶导数的符号](3-12-near-early.md#sum)在 $l^2-1\le1/4$ 固定，其余部分用 $|g''|\ll D/X$。于是差分分部求和给出 $O(\sqrt X/|r|)$。具体地，相邻相位增量与整数相距 $\gg |r|/\sqrt X$，其总变差为 $O(|r|/\sqrt X)$，故相邻增量的指数减一再取倒数，模和总变差均为 $O(\sqrt X/|r|)$。合计仍为 $O(X)$ 方差。

对靠近入口的部分，在 (1) 中取 $b=b_r$。记 $A_\gamma=\sum_{r\ne0}|a_{k,r}|b_r^\gamma$。有
$$
A_{1/2}\ll\frac{\sqrt k}{T}\log(2T),\qquad
A_{3/4}\ll\frac{\sqrt k}{T}\min(1,\sqrt{k/T}).
\tag{3}
$$
事实上 $1\le |r|\le c_0k$ 时用 $|a_{k,r}|\ll k^{-1/2}$，在 $|r|=k/T$ 前后分开，分别求常数与 $|r|^{-2\gamma}$ 之和。若 $k<T$，直接从一开始求倒幂和。其余 $|r|>c_0k$ 用 Cauchy–Schwarz 得 $O(\sqrt k/T^{2\gamma})$，也满足 (3)。

由二范数三角不等式及 (1)，将各阶乘 $k^{-2}$ 后，总方差至多为常数乘
$$
\begin{aligned}
\sum_{k\le\delta\sqrt X}\frac X{k^2}
 \left(A_{1/2}^2+\frac{\log(2X)}{k\rho}A_{3/4}^2\right)
&\ll \frac{X\log^3(2X)}{T^2}
 +\frac{R\log(2X)\log(2T)}T=o(R).
\end{aligned}
\tag{4}
$$
第二项用了 $X/(\rho T^2)=R$ 及 $\sum k^{-2}\min(1,k/T)\ll\log(2T)/T$。

<a id="high"></a>

## 三　高阶空间频率折回整数附近

取 $k>\delta\sqrt X$。在 $1<l\le4/3$ 上，直接把 $A_k(n/\sqrt X)-a_{k,0}$ 作为有界系数，由 (1) 取 $b=1$ 给出总方差 $O(\sqrt X+\log(2X)/\rho)=o(R)$。

以下在 $l\ge4/3$ 上。$k>X/\sqrt h$ 的尾项直接用长度 $X$，方差 $O(X\sqrt h)$。其余阶只需考虑 $|r|\le C_0 k$，因为 $k>\delta\sqrt X$ 且更远的系数一致快速衰减。

若 $D\ge c_1$，其中 $c_1>0$ 为固定小数，由 (2) 以及 $\sum|a_{k,r}|\ll\sqrt k$，总方差至多
$$
 C\sum_{c_1/\rho\le k\le X/\sqrt h}
 \left(X\rho+\frac X{k^2\rho}\right)\ll X\sqrt h+X .
\tag{5}
$$

若 $D<c_1$，记 $d_r=\operatorname{dist}(r/\sqrt X,\mathbb Z)$。取 $C_1$ 大于 $2\sup |g'|/D$，并令 $C_1c_1<1/4$。满足 $d_r\le C_1D$ 的整数 $r$ 至多为
$$
 O((1+k/\sqrt X)(1+D\sqrt X))=O(kD),
$$
因为 $D\sqrt X\gg h$。这部分用 Cauchy–Schwarz 和 (2) 得模方 $O(kD\cdot X/D)=O(kX)$。其余各项的相位导数单调且离整数至少 $d_r/2$，单项的模为 $O(1/d_r)$。每段长 $\sqrt X$ 的空间指标内，距整数的间距计数给出
$$
 \sum_{\substack{|r|\le C_0k\\d_r>C_1D}}d_r^{-2}
 \ll(1+k/\sqrt X)\sqrt X/D\ll k/D .
$$
再用系数平方和为一。两部分乘 $k^{-2}$ 求和，得 $O(X\log(2X)+1/(\rho\sqrt X))$。因 $R\asymp Xh$ 且 $h$ 是 $X$ 的固定正幂，以上各界均为 $o(R)$。$\square$

[§12.217　早期块](3-12-shear-early.md#main) · [§12.219　全谱结论](3-12-shear-floor.md#main)
