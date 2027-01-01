# 第十二章 §12.365　把中心分量的代价加到所有倍角尺度

<a id="main"></a>

## 一　一个更强的必要条件

[定理 12.644](3-12-offcenter-graph.md#main)在选定的正测度集合上采用统一的密箱门槛。门槛其实可以随表和位置改变。因为它只参与证明，改变门槛不改变谱，也不改变检测量。

**定理 12.646（跨倍角尺度的必要条件）。** 沿任一满足 $V_*(z)\to0$ 的窗列，按[中心分量](3-12-offcenter-graph.md#setup)定义 $\Xi_D$，则
$$
 \boxed{\displaystyle
 \sup_{J\ge1}\limsup_{z\to\infty}
 \sum_{j=1}^{J}
 \mathbb E_0\frac{\mu^{3/2}}{1+\sqrt j+\Xi_{2^j}}<\infty .}
\tag{1}
$$
上极限沿该窗列，$J$ 在这里是尺度数，检测所用的整数平移始终为一。各尺度使用同一目标块、同一 $f$ 和同一位置区间。

**证明。** 固定 $D=2^j$ 和记录、$u,V$。令 $\mathcal T_D^\circ$ 为只取中心分量的检测量，并写 $Y_D=\int_0^1|\mathcal T_D^\circ|\,dU_1$。取门槛 $L=C_1(1+\Xi_D)^2$，使移去密箱后剩余测度至少为一半。[条件积分估计](3-12-offcenter-graph.md#main)给出余集上的非目标负部积分
$$
 \ll 1+j+\sqrt L\,\Xi_D\ll 1+j+\Xi_D^2 .
$$
目标项独立于 $U_1$，用[目标的逐表下界](3-12-relay-guard.md#main)，当 $\mu>0$ 时得到
$$
 \frac{\mu^3}{(F^0_{2D})^2}\ll 1+j+\Xi_D^2+Y_D.
$$
因而在 $Y_D\le1$ 上，(1) 中的被积函数至多为 $C F^0_{2D}$。$\mu=0$ 时也成立。在 $Y_D>1$ 上用一作界。对每个固定 $j$，检测范数给出
$$
 \mathbb P_0(Y_D>1)\le\mathbb E_0 Y_D
 \ll D^2\big(V_*+O(z^{-2})\big)^{1/2}\longrightarrow0 .
$$
先对固定有限个 $j$ 相加，再取上极限，利用 $\sum_j\mathbb E_0 F^0_{2^{j+1}}\ll1$ 即证。这里没有把无穷和与趋零误差交换。$\square$

<a id="growth"></a>

## 二　层距调和和还可以增长多快

若对每个固定 $j$，在充分靠后的窗中，中心分量可能层距的调和和至多为 $H_j$，则 $\mathbb E_0\Xi_{2^j}\ll H_j$。用 $\mathbb E_0\mu\gg1$ 及 Markov 不等式，在概率有统一正下界的集合上有 $\mu\gg1$ 且 $\Xi_{2^j}\ll1+H_j$。因此若 $V_*\to0$，必有
$$
 \sum_{j\ge1}\frac1{1+\sqrt j+H_j}<\infty .
\tag{2}
$$
反过来，只要这一级数发散，就有统一四次根下界。否则可以抽取趋零子列，与 (2) 矛盾。尤其允许
$$
 H_j\ll j\log(2+j),
$$
即允许随倍角上限按 $\log D\log(2+\log D)$ 增长。比[原层距判据](3-12-relay-harmonic.md#main)放宽了一个对数因子，且只计算与中心相连的部分。

若完整谱真的沿稀疏子列改善，就需要许多倍角尺度同时出现足够大的连通分量。单个尺度上安排大量共振，不能抵偿其他尺度在 (1) 中的贡献。

<a id="cut"></a>

## 三　连接很弱的边也可以切开

**推论 12.647（按交叉振幅选取顶点）。** 在每个尺度，允许按记录、$u,V$ 任取含目标的顶点集 $I$，不依赖 $U_1$。记 $\Xi_D(I)$ 为仅计 $I$ 的[分箱量](3-12-offcenter-graph.md#main)，并令
$$
 S(I)=\bigcup_{i\in I}S_i .
$$
在[合成式](3-12-relay-packet.md#setup)中，只累加来自 $I$ 外顶点、且 $y\in S(I)$ 的读数，保留原来的目标因子和全部权重，得实检测量 $B_D(I)$。记
$$
 E_D(I)=\int_0^1 |B_D(I)|\,dU_1,\qquad
 \Gamma_D=\min_{I\ni\text{目标}}\{\Xi_D(I)+\sqrt{E_D(I)}\}.
$$
若 $V_*\to0$，则 (1) 将 $\Xi_{2^j}$ 换为 $\Gamma_{2^j}$ 后仍成立。$\Gamma_D\le\Xi_D$，因为整连通分量可选且没有外来项。

**证明。** 选取达到最小值的 $I$，并列时按预定次序取第一个。每窗只有有限个顶点，故可测。合成时将完整读数限制于 $S(I)$，所得 $\mathcal T^{S(I)}$ 仍有检测范数界。所有内侧顶点的核完整，故对内侧和重复第一节的条件积分证明。把内侧和写成 $\mathcal T^{S(I)}-B_D(I)$，得到
$$
 \frac{\mu^3}{(F^0_{2D})^2}
 \ll 1+j+\Xi_D(I)^2+E_D(I)+\int_0^1|\mathcal T^{S(I)}|\,dU_1 .
$$
中间两项的和至多 $\Gamma_D^2$。对最后一项照旧处理即可。$\square$

这允许大量的交点。只要外侧在交点上合并后的读数足够小，就不必为外侧整个分量支付分箱代价。若要用共同频率上的数据作上界，可以先在各个 $y$ 上把所有外侧系数相加，再用 $U_1$ 正交性。具体地，若 $Z^{\rm out}_{y,n}$ 是外侧的合并读数，则
$$
 E_D(I)\le 2\left(
 \sum_{\xi}\left|\sum_{\substack{1\le n<D\\ n+\xi\in S(I)}}
 (1-n/D)\overline{P_n}W(\xi) Z^{\rm out}_{n+\xi,n}\right|^2
 \right)^{1/2}.
$$
外和取所有出现的偏移 $\xi=y-n$。在固定 $n$ 内，各 $y$ 对应不同频率，但不同 $n$ 可以给出相同偏移，故须先在绝对值内求和。

[§12.362　分量与分箱](3-12-offcenter-graph.md#main) · [§12.364　移除集反例](3-12-offcenter-event.md#main) · [§12.366　研究结论](3-12-offcenter-limits.md#main)
