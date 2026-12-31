# 第十二章 §12.226　变频以后怎样截取速度块

采用[§12.222 的一般相位](3-12-chirp-return.md#classes)。要把单波计算用于全部谱线，必须先控制远离 $X\asymp R^{2/3}$ 的块。以下只在同一块内对角谐波用正交，跨块用二范数三角不等式。

<a id="main"></a>

## 一　空间 Fourier 展开仍在相位变量上进行

固定 $V$，置
$$
\rho=R/X^2,\quad D=k\rho,\quad T=1/(\rho\sqrt X)=X^{3/2}/R,
\qquad A_k(s)=\exp(\mathrm i k\beta_B(V)\sin(2\pi s)).
$$
由[§12.217](3-12-shear-early.md#coeff)，$A_k(s)=\sum_r a_{k,r}e(rs)$ 的系数满足
$$
\sum_r|a_{k,r}|^2=1,\qquad
|a_{k,r}|\ll k^{-1/2}\ (|r|\le c_0k),\qquad
|a_{k,r}|\ll_j |r|^{-j}\ (|r|>C_0k).
\tag{1}
$$
组序号不必周期重复，(1) 是关于输入 $s$ 的展开。记
$$
S_k=\sum_i w_i A_k(s_i)\sin(\pi k z_i),\qquad
\|M_B\|_2^2=\frac2{\pi^2}\sum_{k\ge1}k^{-2}
\int_1^2\mathbb E_V|S_k|^2dt .
\tag{2}
$$
空间零频 $r=0$ 的部分对所有块的二范数之和仍为 $O(R^{1/4})$，因为它只给[端部平滑的正弦和](3-12-near-floor.md#main)乘以模不超过一的系数。

**引理 12.496（早期截断）。** 在 $B\le R/4$ 的块中，仅保留
$$
R^{2/3}/H\le X\le H R^{2/3},\qquad k\le K.
\tag{3}
$$
删去部分的二范数除以 $\sqrt R$ 后至多为
$$
O(H^{-3/4})+O_H(1/K)+o_{H,K}(1).
\tag{4}
$$
结论对[§12.222 式 (6)](3-12-chirp-return.md#classes) 允许的曲线一致，不要求 $\Phi_B''$ 同号。

**证明。** [高度模方矩阵](3-12-shear-zero.md#main)对任意不随 $t$ 变化的系数成立，故单块方差至多 $O(X+X/\rho)$，只留 $k>K$ 时至多 $O(X/K+X/(\rho K^2))$。这处理了小于 (3) 的块和截断内的高阶。

当 $X>HR^{2/3}$ 时 $T>H^{3/2}$。固定充分小的 $\delta$，$k>\delta\sqrt X$ 用以上尾界得 $O(\sqrt X+1/\rho)$ 方差。对较小的 $k$ 先除去 $r=0$，再用 (1) 忽略 $|r|>\sqrt X/8$ 的部分，取 $\delta C_0<1/8$。

若 $|r|>C_1 k/T$，$C_1$ 充分大，两个正弦支的相位
$$
\pm k z(s)/2+r\sqrt X\,\Phi_B(1+s/X)
$$
对实组序号 $s$ 的导数距整数 $\gg |r|/\sqrt X$，导数总变差 $O(|r|/\sqrt X)$。这是因为门槛部分的一阶导数及其变差为 $O(D)$，而空间斜率在 $[1,19/16]$ 内且总变差有界。由[相邻相位增量分部求和](3-12-shear-entry.md#low)，该和为 $O(\sqrt X/|r|)$。用系数平方和合并，方差为 $O(X)$。

余下 $0<|r|\le C_1 k/T$ 必须有 $k\ge T/C_1$。增大 $H$ 后，由 (1) 这部分系数绝对和为 $O(\sqrt k/T)$。因此在每个组上，这部分的系数模也有同一上界。直接对整段使用高度模方矩阵，因 $D\le\delta/T$，有
$$
\sum_{k\ge T/C_1}^{\delta\sqrt X}\frac1{k^2}
 O\left(\frac X{k\rho}\frac{k}{T^2}\right)
 \ll X/(\rho T^3)=R/T .
\tag{5}
$$
这一步对空间曲率没有要求。最后对 $O(X+1/\rho+R/T)$ 的平方根沿二进块求和，前两项为 $o(\sqrt R)$，末项为 $O(\sqrt R H^{-3/4})$。[小块的几何和](3-12-shear-early.md#main)为 $O(\sqrt R H^{-3/2})+o(\sqrt R)$，得 (4)。$\square$

<a id="edge"></a>

## 二　入口附近仍可按空间频率分开

对晚块 $B>R/4$ 只需考虑 $B\asymp R$ 的有界多个块，此时 $\rho\asymp h/X,\ T\asymp\sqrt X/h$。记 $l=Rt/v(s)$，先看 $1<l\le4/3$，$k\le\delta\sqrt X$，并除去 $r=0$。这些部分的总方差为 $o(R)$。

事实上对 $0<|r|\le\sqrt X/8$ 取 $b_r=\min(1,C_2(k/(T|r|))^2)$。当 $l^2-1>b_r$，$C_2$ 足够大时导数距整数仍 $\gg |r|/\sqrt X$，总变差 $O(|r|/\sqrt X)$。门槛导数的变差见[§12.218 第二部分](3-12-shear-entry.md#low)，附加的空间导数变差由 $\|\Phi_B''\|_\infty$ 控制。于是这部分方差为 $O(X)$。在 $l^2-1\le b_r$ 内，[窄带模方估计](3-12-near-late.md#entrance)与空间相位无关，系数也未改变，故[§12.218 式 (3)–(4)](3-12-shear-entry.md#low)原样给出
$$
O\left(\frac{X\log^3(2X)}{T^2}
+\frac{R\log(2X)\log(2T)}T\right)=o(R).
$$
这里使用 $T\asymp R^{(1-3\alpha)/2}$。剩下的部分取决于所求的是整个信号的上界，还是仅在某一高度频带内的下界。

[§12.225　相位](3-12-chirp-saddle.md#phase) · [§12.227　晚期块](3-12-chirp-entry.md#main)
