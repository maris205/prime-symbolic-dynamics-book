# 第十二章 §12.393　用两个角度平移筛掉一整类分母

<a id="main"></a>

## 一　分母不必小

[远层比较](3-12-shared-grid-compare.md#main)需要候选层距倒数和很小。如果后层密集，能否先在频率上剔除大量无法命中中心的顶点，再估计剩下的部分？直接删去顶点会拆开已经合并的读数。下面对合并后的函数施加范数一致有界的算子，因而保留下界的方向。

固定一个倍角 $n$，中心频率 $N=nf$，合成角记为 $x$。频率 $\omega$ 的项为 $e((\omega-N)x)$。令 $\tau_t F(x)=F(x+t)$。

**引理 12.674（两点平移）。** 对每个素数 $p$，存在恒等与一次平移的复线性组合 $\mathcal L_{p,N}$，使
$$
 \mathcal L_{p,N}1=1,\qquad
 \mathcal L_{p,N} e((\omega-N)x)=0
 \quad\text{若 } p^{v_p(N)+1}\mid\omega .
\tag{1}
$$
任意有限个不同素数的这些算子复合后，系数绝对值之和有统一上界，因而在 $L^1,L^2,L^\infty$ 上均一致有界。

**证明。** 令 $P=p^{v_p(N)+1}$，取 $j$ 使
$$
 j\,N/p^{v_p(N)}\equiv\lfloor p/2\rfloor\pmod p,\qquad
 t=j/P,\quad \zeta_p=e(-Nt).
$$
定义
$$
 \mathcal L_{p,N}=\frac{\tau_t-\zeta_p I}{1-\zeta_p}.
\tag{2}
$$
当 $P\mid\omega$ 时平移乘子恰为 $\zeta_p$。常数的平移乘子为一。两系数的绝对值和为 $2/|1-\zeta_p|$，在 $p=2$ 时为一，奇素数时为 $\sec(\pi/(2p))$。这些数的乘积有统一上界，因为 $\log\sec(\pi/(2p))\ll p^{-2}$ 且 $\sum_{m\ge2}m^{-2}<\infty$。逐次用三角不等式完成证明。$\square$

<a id="remove"></a>

## 二　它对绕数的作用

设 $f/q_i=T_i/C_i$ 既约。若 $v_p(C_i)>v_p(n)$，则 $p\nmid T_i$，且
$$
 v_p(q_i)=v_p(f)+v_p(C_i)>v_p(N).
$$
该顶点发出的每个 $\omega=kq_i$ 都满足 (1)。所以无需知道其相位、空间指标及与其他顶点的交点，整段都会消失。在共同频率上，其他顶点发出的同一条波也会一起消失。这个事实允许在已合并的完整谱上使用 (2)。

取一组素数 $\mathcal S$，记
$$
 C_{\mathcal S}=\prod_{p\in\mathcal S}p^{v_p(C)},\quad
 \mathcal L_n=\prod_{p\in\mathcal S}\mathcal L_{p,nf},\qquad
 B(\mathcal S)=2^{|\mathcal S|}.
$$
留下的顶点必须满足 $(C_i)_{\mathcal S}\mid n$。复合算子至多用 $B(\mathcal S)$ 个平移。这里说的留下只给出必要条件。平移的个数不随 $v_p(C_i)$ 增长。

例如 $f=2^r$ 乘奇数。当 $n$ 为奇数，对 $x$ 与 $x+2^{-r-1}$ 平均就会消掉所有偶分母。对 $n=2$ 则改用 $2^{-r-2}$，分母二仍可命中中心，所有四的倍数都会消失。

[§12.392　完整方差比较](3-12-shared-grid-compare.md#main) · [§12.394　稠密网络下界](3-12-shared-grid-cover.md#main)
