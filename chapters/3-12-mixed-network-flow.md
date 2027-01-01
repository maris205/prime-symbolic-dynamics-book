# 第十二章 §12.378　连续改变各层的检测权重

<a id="main"></a>

## 一　所有过渡方式都要付出的代价

保持[上节记号](3-12-mixed-network-cut.md#setup)。给每个顶点和每个频率分别取实权重 $0\le w_i,t_y\le1$，可依赖记录、$u,V$，不依赖辅助合成角 $U_1$。规定
$$
 w_i=1\quad(C_i\le D),\qquad w_i=0\quad(C_i>Q).
$$
定义
$$
 \mathcal K_Q=\min_{w,t}
       \sum_y\left|\sum_{i:\,y\in S_i}(w_i-t_y)Z_{i,y}\right|^2 .
\tag{1}
$$
这里 $S_i$ 为顶点的整段频率。每窗是有限维连续优化，取有理权重的下确界也给出同样的可测值。

**定理 12.660（混合网络的最小交叉误差）。** 在[定理 12.659](3-12-mixed-network-cut.md#main)的假设下，若 $V_*\to0$，则有与 $z,Q$ 无关的常数 $p_*,c_*>0$，使
$$
 \boxed{\displaystyle
 \mathbb P_0\{\mathcal K_Q\ge c_*\eta_z^{-2}\}\ge p_* .}
\tag{2}
$$
因而跨层抵消的需要在正概率的输入上已经出现。单靠极少数高能量输入无法满足此条件。

<a id="layers"></a>

## 二　小分母只占少数层距

**证明。** 写 $d_i=(T_i,M_i)$。空间整数条件使 $T_i/d_i\mid n$。$d_i=1$ 的顶点只用 $O(\log(2D))$ 个层距，因为 $1/D\ll a_i\le D$。以下称 $d_i>1,C_i\le Q$ 的顶点为远层顶点。若 $d_i$ 含 $l$ 个素因子，则由[乘积宽度](3-12-sync-scale.md#main)及位置条件，
$$
 h_i=l\log_2 p_{\lfloor z\rfloor}-\log_2 C_i+O(\log(2D)).
$$
由于 $\log Q=o(\log z)$，有 $h_i\gg l\log z$。对每个 $l\le\Lambda$，只有 $O(\log(2Q))$ 个可能层距。所以远层的层距倒数和为 $O(\eta_z)$。

将远层顶点的[分箱量](3-12-offcenter-graph.md#main)相加记为 $F$。逐绕数把位置换元到该块，再将非负积分扩到整块，用[跨尺度估计](3-12-critical-scale.md#main)得 $\mathbb E_0 F\ll\eta_z$。这个上界同时适用于所有允许的 $w$。

<a id="sign"></a>

## 三　大部分角度上为正，均值却接近零

记 $P_n$ 为[目标列读数](3-12-sync-moment.md#setup)，$W_0$ 为宽度 $1/64$ 的三角权。定义实线性检测
$$
 T(Z)=2\Re\sum_y(1-n/D)\overline{P_n}\,
       W_0(y-n) Z_y e((y-n)fU_1).
$$
固定记录、$u,V$ 后写 $|Z|_2^2=\sum_y|Z_y|^2$。按每个 $n$ 分别用 $U_1$ 正交性，再用三角不等式，有
$$
 \|T(Z)\|_{L^2(U_1)}\le C_D |Z|_2 .
\tag{3}
$$
这一步不要求不同 $n$ 的偏移互异。置 $Z^w_y=\sum_iw_iZ_{i,y}$。所有能命中 $y=n$ 的顶点均有 $w_i=1$，所以
$$
 \int T(Z^w)\,dU_1=\int T(Z)\,dU_1.
\tag{4}
$$

由[目标保留集](3-12-relay-guard.md#main)，有概率至少 $p_0$ 的输入使命中目标本身贡献至少 $c\log^2 D-2$。先把 $D$ 固定得足够大，使该量压过所有 $d_i=1$ 的其他顶点的总负部积分 $O(\log(2D))$，并留出至少十的余量。每块最多付常数是因为[补零非负核](3-12-relay-positive.md#main)完整保留，且 $0\le w_i\le1$。

在这些输入中再要求 $F\le C_0\eta_z$，并要求 $C_D|Z|_2\le1$。由 Markov 不等式和[完整范数趋零](3-12-mixed-network-cut.md#setup)，先取大 $C_0$ 再取大窗，仍有概率至少 $p_0/2$。以下固定这样的输入。

用[条件密箱估计](3-12-relay-guard.md#dense)，统一取门槛 $L=(\gamma/\eta_z)^2$，$\gamma>0$ 为充分小的固定常数。对全部远层一同移去坏集 $E$。逐绕数的硬软分箱比较给出
$$
 |E|\ll F/\sqrt L\ll_\gamma\eta_z^2,\qquad
 \int_{E^c}(\text{远层负部之和})\,dU_1
 \ll\sqrt L F+\sum_{h\gg\log z}2^{-h/2}\le1 .
$$
后一式先取小 $\gamma$ 再取大窗。目标为与 $U_1$ 无关的常数，且 $D$ 已固定，移去 $E$ 至多损失 $o(1)$。于是对每个允许的权重同时有
$$
 \int_{E^c}T(Z^w)\,dU_1\ge 4,\qquad
 \left|\int T(Z^w)\,dU_1\right|\le1 .
$$
第二式由 (3)、(4) 给出。因此 $|\int_E T(Z^w)|\ge3$。Cauchy 不等式和 (3) 推出 $|Z^w|_2\gg_D\eta_z^{-1}$。因 $|(t_y Z_y)_y|_2\le |Z|_2$，反三角不等式即得 (2)。$\square$

<a id="hard"></a>

## 四　取一次硬切分

**完成[定理 12.659](3-12-mixed-network-cut.md#main)的证明。** 取 $w_i=\mathbf1_{i\in I_Q}$，内侧独占频率取 $t_y=1$，外侧独占频率取零。在共同频率上全取零，(1) 中的被极小化量恰为 $|U|_2^2$。全取一时则为 $|W|_2^2$。由 (2) 平均得到两侧下界。最后 $U+W$ 是 $Z$ 在共同频率上的限制，故其范数趋零。展开平方即得夹角结论。$\square$

[§12.377　跨分母的代价](3-12-mixed-network-cut.md#main) · [§12.379　按图距离求和](3-12-mixed-network-resistance.md#main)
