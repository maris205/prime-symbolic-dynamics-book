# 第十二章 §12.426　每一步同时接走正负两支

<a id="main"></a>

## 一　用同余选择偏移

固定[一组](3-12-recursive-lobes-grid.md#sizes)，$e(x)=\exp(2\pi i x)$。由中国剩余定理取 $|d_l|\le P/2$，满足
$$
 d_l\equiv-G\pmod{C_l^+},\qquad
 d_l\equiv G\pmod{C_l^-},\qquad
 d_l\equiv0\pmod{C_j^\pm}\quad(j\ne l).
\tag{1}
$$
用 Fejér 核的平方作非负包络，在单位圆上积分。令
$$
 \Phi_m(x)=m^{-1}\left|\sum_{j=0}^{m-1} e(jx)\right|^2,\quad
 J_m=\frac{\Phi_m^2}{\int\Phi_m^2},\quad W(x)=J_m(Px),\quad
 R_l(x)=\prod_{j=1}^l(1-\cos(2\pi d_jx)),\quad U_l=W R_l .
$$
$R_0=1$。频率 $n$ 表示物理投影 $y=1+n/G$。所有次数至多 $D_0=(2m+s)P=G^{o(1)}$。

**引理 12.705（递归消去与集中）。** 有
$$
 U_s+\sum_{l=1}^s\sum_{\varepsilon=\pm1}
        \tfrac12 e(\varepsilon d_l x)U_{l-1}=W.
\tag{2}
$$
第 $l$ 层第 $\varepsilon$ 支的全部频率满足 $C_l^\varepsilon\mid G+n$。按 $s,s-1,\ldots,1$ 合并，每步使本组包含中心的理想能量乘 $2/3$。同时
$$
 \int U_l=1,\quad \int U_l^2=(3/2)^l\int J_m^2,\quad
 \int\sqrt{U_l}\ll m^{-1/2}\beta^l,\qquad \beta=23/24 .
\tag{3}
$$

**证明。** $U_{l-1}$ 的每个频率都被 $C_l^\pm$ 整除。平移其频谱 $\pm d_l$ 后得到所需同余，这恰好让角阶 $(G+n)/C_l^\pm$ 成为整数。两支相加给 $\cos(2\pi d_lx)U_{l-1}$，与 $U_l$ 合并得到 $U_{l-1}$。

若 $vP+\sum_j a_j d_j=0$，其中 $|a_j|\le2$，则模 $C_j^+$ 约化给 $a_j=0$，最后 $v=0$。因此在与任一以 $P$ 为频率步长的三角多项式相乘后，次数至多二的各单因子求常数项时仍能分别取均值。这给出 (3) 前两式。对 $|x|\le1$，有
$$
 \sqrt{1-x}\le1-x/2-x^2/12.
$$
右端非负，平方后减 $1-x$ 为 $x^2(1+x)/12+x^4/144$。代入每个余弦，右端均值为 $\beta$。又 $\sqrt W$ 正比于 $\Phi_m(Px)$，积分为 $(\int\Phi_m^2)^{-1/2}\asymp m^{-1/2}$，故同样取常数项即证。$\square$

<a id="constant"></a>

## 二　最后一层的常数

写 $v(x)=(1-|x|)_+$。$\Phi_m$ 的第 $j$ 个系数为 $v(j/m)$。卷积的 Riemann 和一致收敛，Parseval 给出
$$
 \lim_{m\to\infty}\frac1m\int J_m^2
 =\frac{\int_{\mathbb R}(v*v)^2}{(\int_{\mathbb R} v^2)^2}
 =\frac{151/315}{(2/3)^2}=\frac{151}{140}.
\tag{4}
$$
直接验算时，$v*v$ 为偶函数，在 $[0,1]$ 等于 $2/3-x^2+x^3/2$，在 $[1,2]$ 等于 $(2-x)^3/6$，以外为零。极限常数只属于所选包络。逐层的 $2/3$ 比例则来自每个乘积因子。

[§12.425　层距](3-12-recursive-lobes-grid.md#main) · [§12.427　列角](3-12-recursive-lobes-table.md#main) · [整数引理](../lean/RecursiveLobes.lean)
