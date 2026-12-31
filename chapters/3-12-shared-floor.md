# 第十二章 §12.265　乘积周期能否消掉整数频带

<a id="main"></a>

## 一　把角阶和空间指标各分到一个素数

**完成[定理 12.543](3-12-shared-rule.md#main)的证明。** 先看[§12.264 式 (3)](3-12-shared-bands.md#main)中固定的整数 $n$。若 $\epsilon_r=O(M_r^{-s})$ 且 $s>1$，则 $k\epsilon_r=o(1)$，因为 $k\le n M_r$。对 $P>1$，充分大时 $j=Ql$ 不是 $M_r$ 的倍数，余数系数趋零。对 $P=1$，系数趋于一，半格相位为 $(-1)^l$。由约数平方可和性与[整块公共角定理](3-12-joint-floor.md#main)，
$$
 \mathcal I_R=\mathcal B_R+o(1)\asymp1 ,
$$
其中 $\mathcal B_R$ 是去掉附加剪切的主和。结合[双素数下界和两类上界](3-12-shared-bands.md#private)即得定理的式 (3)，也得到任意 $\epsilon_r=O(M_r^{-3})$ 时的四次根上下界。

若 $M_r^3\epsilon_r$ 沿某列趋于无穷，按[反向选窗证明](3-12-mobile-threshold.md#main)在 $K_1/2\le k\le K_1$ 取角阶，$K_1=1/\epsilon_r$。当 $K_1<12$ 时只取一，否则删去三和 $a,b$ 的倍数。仍有 $\gg K_1$ 项。记最小者为 $k_-$，取 $R=X^2/(cM_r k_-)$。在 $1\le t\le3/2$ 上双素数分母锁定本层，且 $k\epsilon_r\in[1/12,1]$。由[两带配对](3-12-shared-bands.md#private)，
$$
 \mathscr V_R/N\gg\sqrt{M_r^3\epsilon_r}\longrightarrow\infty .
$$
这给出振幅判据的必要性。

<a id="all"></a>

## 二　逐窗排除偶然相消

仍需处理不满足振幅上界时的每一个大窗。只读整数 $n=1,2$，对 $kj=nM_r$ 按下列三种情况处理。

**通常项 $P=1$。** 此时 $k\le2$，$D_{B,k,M_r l}=C_{l_r,V,0}(k\epsilon_r)+o(1)$。主系数不含空间平移，重复块相同。完全沿用[§12.260 式 (5)–(6)](3-12-mobile-threshold.md#all)的两带比较。单角阶的系数模下界分别为 $.906875$ 和 $.6275$。当 $\alpha<1/3$，第一带接近反相会使第二带的两项不能相消。当 $\alpha\ge1/3$，第一带的宽度修正差在整段上保留正质量。因此只取通常项时，两带合计有统一正下界。

**分配到两个不同素数的项 $P=a$ 或 $b$。** 此时 $k=P h\asymp m,\ j=Q l\asymp m$，$hl=n$。记 $y=k\epsilon_r$，则 $0\le y\ll m$。空间折回指标 $\pm j+M_r z$ 的模至少为常数乘 $m$。若 $y\le c_0 m$，取足够小的 $c_0$ 后全属[周期分部积分的快速衰减区](3-12-mobile-threshold.md#alias)，总和为 $o(1)$。若 $c_0m<y\ll m$，仅有有界多个指标模不超过 $C_0 y$，其系数为 $O(y^{-1/5})$。其余仍可求和。故这些项对任意振幅都一致趋零。

**两素数都进入角阶的项 $P=M_r$。** 此时 $k=M_r h,\ j=l$。由[高阶项引理](3-12-mobile-threshold.md#alias)，以 $z=M_r\epsilon_r$ 记有效振幅，两个符号的系数均为 $O(\min(z,z^{-1/5}))$，$z=0$ 时取零。该证明只用了 $j\le2$ 及 $k\epsilon_r=O(M_r)$，无需周期为素数。由于两带项数有界，可选固定 $0<\eta<C$，使 $z\notin[\eta,C]$ 的项总共不足以消掉通常项。

若存在剩余的候选层，则 $X\asymp NM_r$ 且 $\eta\le M_r\epsilon_r\le C$。令 $K_2=X^2/(cRM_r)\asymp M_r$。在 $[1.1K_2,1.4K_2]$ 取不被三和两素数整除的 $k$，共 $\gg M_r$ 个。此时 $k\epsilon_r$ 在固定正紧区间，$1.1\le(w/X)^2\le2.8$ 整窗成立。每对双素数频带的权重与能量均有正下界，从而 $\mathcal P_R\gg M_r$。这就证明了所有大窗的下界。$\square$

<a id="scope"></a>

## 三　存在共享频带和发生负相关

[式 (5) 的共享上界](3-12-shared-rule.md#main)表明，在直接使用 $n/(ab)$ 的规则里，跨层共享频带在临界振幅下只剩 $O(1/m)$ 的归一化能量。它没有回答能否在允许的量级上得到持续的负号。下一节选取 $s=1/2$ 附近的振幅，使共享能量上界为 $O(m^{3/2})$，再构造同量级的方差下降。

[§12.264　三类频带](3-12-shared-bands.md#main) · [§12.266　负相关构造](3-12-shared-edge.md#main)
