# 第十二章 §12.182　所有速度组共用一个角仍有四次根下界

现在删去分层、分对和不同块正交的条件。只保留[§12.176 式 (1)–(2)](3-12-phase-tree.md#setup)的速度规则和给定 $\mathcal V$ 后每个 $w_i$ 均匀。下标 $i$ 在没有指定块时遍历全体组。以下在给定速度的条件 $L^2$ 空间中计算。

<a id="main"></a>

## 一　第一谐波还有多少成分不能由高阶表示

令
$$
c_{i,k}=\sqrt2\cos(k\pi w_i),\qquad
W=\overline{\operatorname{span}}\{c_{j,k}:j\ {\rm 任意},\ k\ge2\},
\qquad d_i=P_{W^\perp}c_{i,1}.
\tag{1}
$$
每个 $c_{i,k}$ 的范数为一。令 $\mathcal I_B$ 表示块中满足 $5N/4<v_i/h<7N/4$ 的各组。称 $h_{B/2}=h_B=h_{2B}$ 的块为等宽三块的中块。此时前一块组数为 $N/2$，后一块为 $2N$。

**定理 12.432（可分辨的第一谐波）。** 固定 $0<\alpha<1/2$。若所有充分大的中块均满足
$$
\sum_{i\in\mathcal I_B}\|d_i\|^2\ge\delta N
\tag{2}
$$
且 $\delta>0$ 固定，则
$$
\left\langle\operatorname{Var}(Y(\nu y)\mid\mathcal V)\right\rangle_R
 \gg_{\alpha,\nu,\delta}\sqrt R .
\tag{3}
$$
反过来，若左端为 $o(\sqrt R)$，则沿所有中块，(2) 左端除以 $N$ 必须趋于零。结论也适用于先对速度平均的版本，此时 (2) 和必要条件都对左端取速度期望。

这里的条件有一个直接例子。取任意一个公共均匀角 $U\in[0,1)$，指定任意依赖速度的平移 $\theta_i$，令
$$
w_i=\operatorname{dist}(2U+\theta_i,2\mathbb Z).
\tag{4}
$$
此时 $\cos(k\pi w_i)=\cos(2\pi kU+k\pi\theta_i)$，所有第一谐波都与所有高阶正交，故 $\|d_i\|=1$。允许把 $U$ 换成 $\langle a_i,U\rangle$，其中 $U$ 为积环面的 Haar 点，每个 $a_i$ 是有限支撑、分量最大公因数为一的非零整数向量。因为 $a_i\ne\pm k a_j$ 对 $k\ge2$ 成立，结论不变。各第一谐波彼此可以完全相关。

<a id="test"></a>

## 二　用早期中块检验全部速度

**证明第一步，投影和选块。** 对固定 $z$，将[取整函数](3-12-phase-energy.md#pair)按均匀角展开，
$$
F(z,w)=\frac2\pi\sum_{k\ge1}\frac{\sin(k\pi z)}{k}\cos(k\pi w)
\quad\text{在角度 }L^2\text{ 中}.
\tag{5}
$$
这由指示函数直接积分得到。每个有界高度只涉及有限组。令 $t=y/R$、$\phi_i(t)=\pi z_i(Rt)$，则中心计数投到 $W^\perp$ 后为 $\sqrt2/\pi$ 乘以 $\sum_i d_i\sin\phi_i$。

选大常数 $A_0$，取中块使 $A=\sqrt R/N$ 介于 $A_0$ 与 $C_\alpha A_0$ 之间。这样的中块间隔有界，因为每连续 $l$ 块中至多 $2\alpha l+O(1)$ 个位置邻接宽度跳跃，而组数每步至多翻倍。于是 $B\asymp_{\alpha,A_0} R^{1/(2-2\alpha)}=o(R)$。记 $\Lambda=R/N=A\sqrt R$。取非零实光滑函数 $\chi$ 紧支于 $(1,2)$，置
$$
S=\chi\sum_{i\in\mathcal I_B}d_i\sin\phi_i,\qquad
Z=\chi\sum_j d_j\sin\phi_j .
$$
下文内积同时在高度和条件相位上计算。

**第二步，同块与其他早期块。** 对 $v_i<R/2$，
$$
\phi'_i(t)=\frac{\pi\nu R h_i}{v_i}
  \left(1-\frac{v_i^2}{R^2t^2}\right)^{-1/2}.
\tag{6}
$$
在目标块内，两个不同下标的导数差绝对值 $\asymp A^2|i-j|$，更高阶导数差为 $O_k(A^2|i-j|)$，由 (6) 对速度求导及组间距得到。两相位之和的导数 $\asymp\Lambda$。应用两次分部积分，差频非对角项每行绝对和 $O(A^{-4})$，和频每行 $O(N/\Lambda^2)$。从而 $\|S\|^2\ll N$，并且目标整块与 $S$ 的内积为
$$
\frac{\|\chi\|_2^2}{2}\sum_{i\in\mathcal I_B}\|d_i\|^2
 +O(NA^{-4})+o(N).
\tag{7}
$$

目标块以外 $v_j<R/2$ 的组与目标中段有固定比例的频率间隔。具体说，$v_j/h_j$ 在更早块至多 $N+O(1)$，在更晚块至少 $2N-O(1)$，因为组数非降。式 (6) 的修正因子在目标段为 $1+o(1)$，在 $v_j\le R/4$ 时至多 $4/\sqrt{15}$，足以分离。对 $R/4<v_j<R/2$，有 $R h_j/v_j=O(R^\alpha)=o(\Lambda)$，也足以分离。相位差的一阶导数模遂至少为 $\Lambda$ 与 $Rh_j/v_j$ 中较大者的固定倍数，高阶导数由该量控制。反复分部积分，对 $O(R)$ 组求和后仍只给 $o(N)$。

<a id="late"></a>

## 三　加入所有晚期入口

**第三步。** 选取固定 $0<c<C$，使目标段的正、负相位导数落在 $c\Lambda<|\xi|<C\Lambda$ 内并离边界有固定比例距离。带外每个检验项的 Fourier 变换为 $O_l((\Lambda+|\xi|)^{-l})$，由分部积分得到。因此 $\widehat S$ 的带外二范数比任意给定的 $R$ 负幂还小。晚期和的全二范数至多 $O(R)$。

剩下 $R/2\le v_j\le2R$ 的组只占有界多个块。[入口频带引理](3-12-phase-band.md#band)给出这些项的带内能量 $O(R^\alpha/A^2+N/A^2)$。由 Plancherel 和 Cauchy–Schwarz，与 $S$ 的内积绝对值至多为 $O(N/A)+o(N)$。结合 (7) 得
$$
\operatorname{Re}\langle S,Z\rangle\ge
 \frac{\|\chi\|_2^2}{2}\sum_{i\in\mathcal I_B}\|d_i\|^2
 -O(N/A)-o(N).
\tag{8}
$$
先按 $\delta$ 取 $A_0$ 充分大，再增大 $R$。由 (2) 和 $\|S\|^2\ll N$ 得 $\|Z\|^2\gg N\asymp\sqrt R$，故有 (3)。若只在无穷多个中块有 (2)，沿 $R=A_0^2N^2$ 仍有相同下界，得到必要条件。所有误差一致，先对 (8) 取速度期望再作 Cauchy–Schwarz 就是平均版本。$\square$

<a id="siblings"></a>

## 四　把检验放回二进相位

[§12.179](3-12-phase-cross.md#rule)里，中块没有参与跨块反号。对中块内的首层同址组 $i,j$，记 $c_i=c_{i,1}$，$p_i$ 是给定本组首位后的 $c_i$ 均值，定义
$$
g=c_i-c_j-p_i .
$$
两组首位互补，后续两条路径条件独立，且 $p_j=-p_i$。故 $\mathbb E[g\mid w_i]=c_i$，$\mathbb E[g\mid w_j]=-c_j$。对其他任一组 $l$，$w_l$ 与两兄弟分别组成的两点分布相同。同块时它们的最短公共段相同，跨块时两两独立。故 $\mathbb E[c_i-c_j\mid w_l]=0$，又由 $p_i=-p_j$ 得 $\mathbb E[p_i\mid w_l]=0$。这说明 $g\perp W$。直接计算 $\|p_i\|^2=8/\pi^2$、$\|g\|^2=2-8/\pi^2$，因而
$$
\|d_i\|^2\ge \frac{|\langle c_i,g\rangle|^2}{\|g\|^2}
=\frac1{2-8/\pi^2}.
\tag{9}
$$
这给出早期中块本身的四次根检验。要得到更强的对数因子，仍需用[§12.180 的多块求和](3-12-phase-gain.md#limit)。

这个检验给出了明确的下一道条件。若要达到小于四次根的量级，早期中块的大部分第一谐波须能由其他组的高阶谐波在均方意义下逼近。即便做到这一点，相关谐波还得有相近的高度频率。[下一节](3-12-phase-winding.md#main)给出允许混阶的例子。

[§12.181　入口估计](3-12-phase-band.md#band) · [§12.183　有限绕数](3-12-phase-winding.md#main)
