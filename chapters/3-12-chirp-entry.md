# 第十二章 §12.227　入口的高阶项与第二个面积坐标

<a id="main"></a>

## 一　凸曲线的全谱上界

沿用[§12.226](3-12-chirp-early.md#edge)的 $B\asymp R,\ l=Rt/v(s)$。本节的 $\beta_B(V)$ 取[原来的筛孔公式](3-12-chirp-return.md#rule)。特别是 $\beta_B(V)=\beta_0+\beta_2 V^2$，$\beta_2\ge1/20$。这里将用到这个非零系数。

**引理 12.497（晚期块）。** 若 $\Phi_B$ 满足[§12.222 式 (6)](3-12-chirp-return.md#classes)且 $\Phi_B''\ge0$，则每个可能活跃的晚期块均有 $\|M_B\|_2^2=o(R)$。结合[早期截断](3-12-chirp-early.md#main)得 $\mathscr V_R\ll R$。

**证明第一步。** 对 $k\le\delta\sqrt X$ 只剩 $l\ge4/3$ 且 $r\ne0$ 的部分。设 $g=kz(s)/2$，则 $-g'\asymp D$，$g''\asymp D/X$，见[§12.203](3-12-near-late.md#high)。当 $|r|>C_1 k/T$，仍按[上一节](3-12-chirp-early.md#main)用一阶导数。否则只看正指数支，负支把 $r$ 取反再共轭处理。

若 $r>0$，总二阶导数为 $g''+rX^{-3/2}\Phi_B''$，上下同阶于 $D/X$。若 $r<0$，一阶导数模 $\gg D$，总变差 $O(D)$。因 $D=o(1)$ 且 $DX\gg kh$，两种情形各自给出 $O(\sqrt{X/D})$ 的和，后一种只需 $O(1/D)$。乘上空间系数绝对和 $O(\sqrt k/T)$ 后，[§12.226 式 (5)](3-12-chirp-early.md#main)给出 $O(R/T)$ 方差。

<a id="area"></a>

## 二　用高度和面积两次振荡处理高阶

**第二步。** $k>\delta\sqrt X$ 时用完整的空间因子 $A_k(s_i)$。取 $\delta\sqrt X<k\le X$，将正弦两支分别估计。对相距 $d=|i-j|\ge1$ 的两组，高度积分只在两组都活跃的区间进行。写 $A=R/v_i$，则
$$
z_{tt}=-\nu h A^2((At)^2-1)^{-3/2},\qquad
\partial_A z_{tt}=\nu h A((At)^2+2)((At)^2-1)^{-5/2}\gg h .
$$
相应的 $A$ 相距 $\asymp d/X$。故相位差的高度二阶导数模 $\gg khd/X$。高度积分至多为
$$
C\min(1,(khd/X)^{-1/2}).
\tag{1}
$$
可先截开入口，在一阶导数模小于 $\sqrt{khd/X}$ 的区间用长度界，两侧用单调一阶导数分部积分，再恢复入口。

令 $w_i^*=\sin(2\pi s_i)$。块内对 $U$ 积分后共同角消失，空间因子的交叉积分还给出
$$
\left|\int_0^1 \exp(\mathrm i k\beta_B(V)(w_i^*-w_j^*))\,dV\right|
\ll\min(1,(k|w_i^*-w_j^*|)^{-1/2}).
\tag{2}
$$
由 $\beta_2$ 的正下界分开零点邻域再分部即可。(1) 与 (2) 可以相乘，因为位置曲线 $\Phi_B$ 不依赖 $V$。

固定 $i$，在 $D_0\le d<2D_0$，$D_0\ge\sqrt X$ 上，$s_j$ 的间距 $\asymp X^{-1/2}$，经过 $O(D_0/\sqrt X)$ 个单位区间。在每个周期，正弦取值距指定值至多 $\epsilon$ 的集合由有界个区间组成，总长 $O(\sqrt\epsilon)$，最差情形在极值点。因此
$$
\#\{j:D_0\le d<2D_0,\ |w_i^*-w_j^*|\le\epsilon\}
 \ll D_0(\sqrt\epsilon+X^{-1/2}).
$$
从 $\epsilon=1/k$ 起按倍数分层，(2) 在这段上的和为 $O(D_0\log(2k)/\sqrt k)$。再乘 (1) 并对 $D_0$ 作几何求和，每一行远处项的总量为 $O(X\log(2k)/(k\sqrt h))$。近处连同对角直接用 $O(\sqrt X)$。由[块内平方和](3-12-chirp-early.md#main)，高阶方差至多
$$
C\sum_{\delta\sqrt X<k\le X}
 \frac{X}{k^2}\left(\sqrt X+\frac{X\log(2k)}{k\sqrt h}\right)
 +C\sum_{k>X}X^2/k^2
\ll X+X\log(2X)/\sqrt h=o(R).
$$
最后用了 $R\asymp Xh$ 且 $h$ 是固定正幂。$\square$

<a id="project"></a>

## 三　允许曲线折返时，只保留目标高度频带

**引理 12.498（局部频带的入口误差）。** 对一般的[相位类 (6)](3-12-chirp-return.md#classes)，取固定 $\chi\in C_c^\infty(1,2)$。在实高度变量 $t$ 上用 $P_A$ 表示 Fourier 投影 $|\xi|\le A R^{1/3}$，频率以整圈计。每个固定 $A>0$ 都有
$$
\|P_A(\chi M_B)\|_2=o(\sqrt R)
\tag{3}
$$
对所有晚期块成立。这里不再要求凸性。

**证明。** 取足够小的固定 $\eta>0$。$k<\eta T$ 时，去掉空间零频以后，每个剩余 $|r|\ge1$ 都大于 $C_1 k/T$。入口窄带已由[§12.226](3-12-chirp-early.md#edge)处理，其余只有一阶导数估计，不涉及凸性。这部分在投影前已经足够小。

$k\ge\eta T$ 时，每一组在活跃区间内的两支高度相位导数模都 $\gg kh\gg\sqrt X$。又 $R^{1/3}=o(\sqrt X)$，故减去 $\xi t$ 后，导数仍单调且模 $\gg kh$。一次分部给每组带内 Fourier 变换 $O_\chi(1/(kh))$。在同阶内用长度 $X$，各阶对 $U$ 正交。由 Plancherel，这部分投影方差为
$$
O_{A,\chi}\left(R^{1/3}\frac{X^2}{h^2}\sum_{k\ge\eta T} k^{-4}\right)
\ll R^{1/3}\frac{X^2}{h^2T^3}
\asymp R\,\frac{R^{1/3}}{\sqrt X}=o(R).
$$
此处只需 $1/5\le\beta_B\le1/2$，无需 (2)。$\square$

[§12.226　早期块](3-12-chirp-early.md#main) · [§12.228　相遇条件](3-12-chirp-overlap.md#main) · [§12.230　允许折返](3-12-chirp-fold.md#main)
