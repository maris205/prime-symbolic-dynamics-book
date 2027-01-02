# 第十二章 §12.455　沿整数斜率叠加正核

<a id="main"></a>

## 一　把对角贡献从对数提高到一次量

以下恢复[任意逐列响应](3-12-shared-denominator-mass.md#main)，新层可读取旧表及筛除记录。对每组的 $C_1^+$，在共同位置 $1.22\le w\le1.42$ 上记旧、新正测度为 $\mu,\nu$。记 $J=CX$，$W=aX/400$，$H_0=a/C$，此处 $J,W$ 允许为实数。取放大倍数 $2\le R_0\le b^{100}$，与观测高度 $R$ 区分。

选实偶光滑函数 $\rho$，由一个非零非负光滑偶函数与自身卷积得到，支撑在 $[-1,1]$，$\rho(0)=1$。取非零非负光滑 $\psi$，紧支撑在 $(1.02,1.04)$。对整数 $k,j$ 取
$$
 P(k,j)=\frac{\rho(j/(R_0J))}{J W H_0}
       \sum_{h\in\mathbb Z}\psi(h/H_0)\rho((k-hj)/W).
\tag{1}
$$
与[原多尺度测试](3-12-shared-denominator-cost.md#kernel)相比，长方向随 $R_0$ 增长，横向厚度 $W$ 不变。

**引理 12.734（斜率核）。** 令 $\chi$ 为取值在 $[0,1]$ 的光滑偶函数，$[-1,1]$ 上等于一，$[-2,2]$ 外为零，令 $P_1(k,j)=(1-\chi(j/J))P(k,j)$。则
$$
 \Re\sum_{j>0,k}P_1(k,j)\overline{\widehat\mu(k,j)}
                       \widehat{\mu+\nu}(k,j)
 \ge \frac{c R_0 A-C_0(A+\|\nu\|)}G .
\tag{2}
$$
在该和的支撑上，写 $Y=j/C$，有
$$
 X\le Y\le R_0X,\qquad
 1.01\le (k/a)/(j/C)\le1.05,\qquad
 P_1(k,j)\ll (G X Y)^{-1}.
\tag{3}
$$

**证明。** 固定 $h$，置 $l=k-hj$。对 (1) 作 Fourier 合成，得到两个一维核的乘积，变量分别为 $hu-x$ 和 $u$。对任意 $B>0$，$\sum_n\rho(n/B)e(nt)\ge0$，因为它是非负函数 $B\widehat\rho(Bt)$ 的周期化，且 $\widehat\rho$ 是实 Fourier 变换的平方。等价地可展开卷积的平移内积。故整核非负，原点值由三次 Riemann 求和得 $\asymp R_0$。保留每个旧原子与自己的配对，得到 $\gg R_0 A/G$。

所扣 $\chi P$ 的核，对每条斜率按两变量分别差分，除斜率平均权外，模至多为常数乘
$$
 (1+W\|u\|+J\|x-hu\|)^{-6}
 \ll (1+aX\|u\|+CX\|x\|)^{-6}.
$$
这里 $Jh\ll aX$，差分常数对 $R_0\ge2$ 一致。由[旧原子矩形计数](3-12-shared-denominator-mass.md#measure)，此界对任意平移的 $\mu$ 积分为 $O(1/G)$。再对 $\mu+\nu$ 积分，利用 $(k,j)\mapsto(-k,-j)$ 的共轭对称即得 (2)。

固定 $j\ge J$ 后，$|k-hj|\le W$ 强制 (3) 的斜率范围。固定 $k,j$ 的整数斜率数至多 $1+2W/j\ll W/j$，因为 $W\gg R_0J$。所以权重 $\ll1/(J H_0 j)=1/(G X Y)$。$\square$

还要删去 $C\mid j$，这些点可能混入其他旧分母的波。直接把 (2) 当作完整谱下界会漏掉这一步。

[§12.454　确定性构造](3-12-column-scales-deterministic.md#main) · [§12.456　整倍数的处理](3-12-column-scales-remove.md#main)
