# 第十二章 §12.458　允许连续分配新增质量时怎样抵消旧波

<a id="main"></a>

## 一　先把逐列实现的要求放下

[上一节的下界](3-12-column-scales-bound.md#main)用到了新增测度非负。只保留这个条件，能否以同阶的质量接走旧波？在[稀疏日程](3-12-shared-denominator-grid.md#main)的每个 $(i,g)$ 组取 $C=C_1^+$，$G=G_i$，$a=G/C$。记 $A=A_i$，$m=m_i$，$Am\sim S^{-2}$。旧测度 $\mu$ 保留[两个符号细类的实际列](3-12-shared-denominator-mass.md#measure)，在 $\mathbb T^2$ 上按
$$
 \widehat\mu(k,j)=\int e(ku-jx)\,d\mu(x,u),\qquad
 \mathcal D_C=\left\{k,j\ge1:\ C\nmid j,\quad
                0.98\le\frac{k/a}{j/C}\le1.06\right\}
\tag{1}
$$
读取整数指标。允许在每组给出一个任意有限正测度 $\nu$，可依赖旧抽样，但不依赖共同位置 $w$。同一测度必须同时服务整个锥和两侧的角频率。新增质量按各组的 $\|\nu\|$ 相加。

**引理 12.737（锥内的非负补偿）。** 本节和下节用 $T$ 表示质量参数，与[角阶间距](3-12-column-scales-grid.md#law)分开。给定 $2\le T\le S^2$，可按旧角坐标分层 $\mu=\sum_l\mu_l$，取 $\nu=\sum_l\nu_l$，每个 $\nu_l$ 均有非负密度。若 $m_l=m2^{-4l}$，$X_l=\sqrt{A m_l}$，则
$$
 \begin{aligned}
 \|\nu_l\|&\ll TA\,2^{-3l},\\
 \widehat{\mu_l+\nu_l}(\pm k,j)
       &=(1-\gamma_l(k,j))\widehat\mu_l(\pm k,j)
                      \qquad ((k,j)\in\mathcal D_C).
 \end{aligned}
\tag{2}
$$
$\gamma_l$ 为确定的实数，$0\le\gamma_l\le1$，在 $j/C\le TX_l/2$ 时等于一。所有界对每次旧抽样成立。

## 二　按角度密度选择网格

**证明。** 设 $Q=P_{\rm aux}/C$，$P_{\rm aux}$ 是[原组的辅助素数积](3-12-recursive-lobes-grid.md#sizes)。由[原相位密度](3-12-recursive-lobes-table.md#main)和[平方 Fejér 核](3-12-recursive-lobes-product.md#main)，两细类均满足
$$
 \rho_\sigma(u)\le 2J_m(Qu)\ll m(1+m\|Qu\|)^{-4}.
$$
这里 $\|\cdot\|$ 表示到最近整数的距离。用 $m\|Qu\|<1$ 定义 $E_0$，用 $2^{l-1}\le m\|Qu\|<2^l$ 定义 $E_l$，$l\ge1$。只保留非空层，$\mu_l$ 是 $\mu$ 在 $u\in E_l$ 上的限制。各层至多有 $O(Q)$ 段，且
$$
 |E_l|\ll 2^l/m,\qquad
 \sup_{E_l}\rho_\sigma\ll m_l,\qquad
 p_{l,\sigma}:=\int_{E_l}\rho_\sigma\ll2^{-3l}.
\tag{3}
$$

令 $n=\lfloor CX_l\rfloor$，$h=\lfloor aX_l\rfloor$。因 $2^l\ll m$，$X_l^{-1}$ 至多是 $b$ 的固定次幂，而 $C\gg2^{b/4}$，$a=G^{1-o(1)}$，$Q=G^{o(1)}$。故 $n,h$ 一致趋于无穷，$h\gg Q$。

每个宽 $1/n$、高 $1/h$ 的矩形至多含常数个 $\mu_l$ 的原子，按重数计。确实，空间区间在每个细类里截出 $O(AG/n+b)$ 个连续编号，跨接缝拆开。角区间与 $E_l$ 相交后只有有界多段，分位数总长 $O(m_l/h)$。按[对齐段分层](3-12-shared-denominator-mass.md#measure)计数即可，因为 $(AG/n+b)m_l/h=O(1)$。每个原子质量为 $1/G$。

<a id="kernels"></a>

## 三　用两种宽度构造正密度

对正整数 $N$，取实偶核 $D_N$，其 Fourier 系数为 $\eta(v/N)$，其中 $0\le\eta\le1$ 光滑偶对称，在 $[-1,1]$ 等于一，在 $[-2,2]$ 外为零。另取
$$
 B_N(y)=\tfrac13\left[J_N(y)+J_N(y+1/(2N))+J_N(y-1/(2N))\right].
$$
两个核积分均为一。任给固定 $r\ge4$，有
$$
 |D_N(y)|\ll_r N(1+N\|y\|)^{-r},\qquad
 B_N(y)\asymp N(1+N\|y\|)^{-4},\qquad
 \widehat B_N(v)=0\ \ (|v|\ge2N).
\tag{4}
$$
第一式由反复差分得到。第二式的上界由 $J_N$ 的估计得到，下界用正弦商公式。三个分子的四次幂中有 $\sin^4(\pi Ny)$ 和 $\cos^4(\pi Ny)$，至少一个不小于 $1/4$，对应分母中的正弦模至多 $\pi(\|y\|+1/(2N))$。最后一式由次数得到。

取 $n'=\lfloor TCX_l\rfloor$，$h'=\lfloor TaX_l\rfloor$。在坐标 $(x,u)$ 上定义三个乘积核
$$
 P_0=B_n\otimes B_{h'},\qquad
 P_1=B_n\otimes(D_{4h}*B_{h'}),\qquad
 P_2=D_{n'}\otimes D_{h'}.
\tag{5}
$$
由 (4)，存在绝对常数 $K$ 使 $|P_2|\le KT P_0$，因空间方向的宽度比为 $n'/n\asymp T$，角方向使用同一尺度。又
$$
 |P_1(x,u)|\ll nh(1+n\|x\|)^{-4}(1+h\|u\|)^{-4}.
$$
角卷积在 $\|u\|\le1/h$ 时用 $D_{4h}$ 的上界和 $B_{h'}$ 的积分。在其余位置按两个卷积变量中哪一个距离零至少 $\|u\|/2$ 分开，用 (4) 和 $h'\ge h$ 即得。

按前述矩形计数，逐格加上这个衰减界，得到
$$
 |(\mu_l*P_1)(x,u)|\le H_l(u)
 :=K_1 X_l^2(1+h\,\operatorname{dist}(u,E_l))^{-3}.
\tag{6}
$$
确实，每格贡献的公因子为 $nh/G\asymp X_l^2$，空间方向求和有界，角方向从距 $E_l$ 最近的格起求四次幂尾。取 $K_1$ 充分大即可。由 (3) 和区间数，
$$
 \int H_l\ll X_l^2(|E_l|+Q/h)\ll A2^{-3l}.
\tag{7}
$$
最后一步用 $Q/h\ll1/m$。

## 四　把有符号的抵消写成正质量

以单位环面上的面积为底测度，取密度
$$
 \frac{d\nu_l}{dx\,du}
    =KT\left[H_l(u)-\mu_l*P_1\right]
          +\mu_l*(KT P_0-P_2).
\tag{8}
$$
两个加项逐点非负。三个乘积核的积分均为一，故 $\|\nu_l\|=KT\int H_l-\|\mu_l\|$，满足 (2) 的质量界。

$H_l$ 与空间位置无关，在 $j\ne0$ 时没有读数。若 $j\ge2n$，$P_0,P_1$ 同时没有读数。若 $j<2n$ 且在 (1) 的锥内，则 $k\le1.06aj/C<4h$，故两者的读数相同。于是只剩 $P_2$ 给出的减项，
$$
 \gamma_l(k,j)=\eta(j/n')\eta(k/h').
\tag{9}
$$
在 $j/C\le TX_l/2$ 时两个因子都是一。这证明了 (2)。$\square$

这里 $H_l$ 的作用是用空间常数补足负部。若少了 $P_1$，保证密度非负所加的 $P_0$ 就会在较低频率上再次出现。

[§12.457　质量下界](3-12-column-scales-bound.md#main) · [§12.459　高频尾](3-12-column-scales-tail.md#main)
