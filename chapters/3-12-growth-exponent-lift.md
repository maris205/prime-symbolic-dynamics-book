# 第十二章 §12.480　空间坐标也取根

<a id="main"></a>

## 一　先把所有物理列变成等质量原子

本节起只检验 $C=C_1^+$。允许其他接收素数也有后层，甚至可以先在谱中拿掉目标、整数端和普通背景。每组取[前缀](3-12-growth-exponent-grid.md#main)中实际预留的最大乘积 $P$，无后层时为一。记
$$
 M=PG,\quad a_*=M/C,\quad L_l=P/P_l,\quad
 M'=D_l M_l .
$$
$M'$ 是共同位置上所读物理块的周期。$D_l$ 是该块的周期比，与层数 $D$ 不同。旧表已重复可先合并，取 $D_0=1$。

预先取一个公共整数 $Q$，是两块所有候选 $D_l$ 的倍数，且与全部接收素数互素。可取所有候选物理周期的最小公倍数再乘以 $M^3$，必要时再乘一个 $M$。于是 $Q\ge M^3$，$\log Q=O(b^{46})$，后一个界由所有物理筛孔下标落在长 $O(b^{45})$ 的公共区间得到。置
$$
 U_*=QC,\quad N_*=MQ=a_*U_*,\qquad T_l=Q/D_l .
$$
这些记号只描述频率网格。没有改变物理块的周期或记忆。

**引理 12.758（两个坐标的整除条件）。** 物理列在 $x'=(s+1/2)/M'$、相位 $\eta$ 时，放入下列 $T_l L_l$ 个点
$$
 \left(\frac{x'+h}{T_l},\,\frac{\eta+v}{L_l}\right),
 \qquad 0\le h<T_l,\quad0\le v<L_l .
\tag{1}
$$
每点质量为 $1/N_*$，重合时按重数计。其 Fourier 和在 $(k,j)$ 处只保留 $L_l\mid k$、$T_l\mid j$ 的项，恰为真实角阶 $k'=k/L_l$ 和空间指标 $j'=j/T_l$ 的读数。两种频率满足
$$
 y=\omega/f=k/a_*,\qquad
 z=\delta/y=j/U_*,\qquad \delta=kj/N_* .
\tag{2}
$$

**证明。** $M'T_lL_l=N_*$，故单列总质量为 $1/M'$。对 (1) 求 $e(k\eta_{\rm new}-jx_{\rm new})$ 的几何和，得整除条件及剩下的半格相位。代入 $k'q_l/f=k'C/M_l$ 和 $k'j'/M'$ 得 (2)。反过来，先由角频率再由乘积频率唯一恢复两个指标。$\square$

旧表每点有 $P$ 个角根和 $Q$ 个空间根。若只取 $Q\mid j$，就回到[上一组的共同坐标](3-12-root-strata-lift.md#main)。允许物理表不按短周期重复后，$j/Q$ 可以不是整数。

<a id="cone"></a>

## 二　哪些读数是真实投影

在每组取
$$
 \mathcal T=\{(k,j):k,j\ge1,\ C\nmid j,\
       b^{-2}\le y\le b^4,\ 1.01\le y/z\le1.05\}.
\tag{3}
$$
用 $w=\sqrt{(5t/4)y/z}\in[1.22,1.42]$。每个后层在 $2^r a_l w$ 恰读一块，对所有指标使用同一位置。由[共同位置换元](3-12-root-strata-lift.md#main)，$t\in[1,2]$ 且雅可比有一致上下界。将旧表和同支新层按 (1) 展开并相加，记为 $\lambda$。定义
$$
 \mathcal E_C=\sum_{i,g}\sum_{(k,j)\in\mathcal T}
           (kj/N_*)^{-3/2}\mathbb E|\widehat\lambda(k,j)|^2 .
\tag{4}
$$
期望包括 $w$ 的均匀平均，省去余弦与高度权的常数因子。

因为 $C\nmid j$，$z$ 的既约分母含 $C$。别的接收素数、原整数端和目标不会进入，见[频率判别](3-12-growth-exponent-fixed.md#main)。不同组的这些投影也不重合。若引入其他绕数，须另外排除命中。$k,j$ 的对数为 $O(b^{46})$，所测物理指标均被[完整截断](3-12-long-memory-rule.md#formula)保留。由此 $V_*\ge c_0\mathcal E_C-O(b^{-\infty})$。

[§12.479　倍角射线](3-12-growth-exponent-target.md#main) · [§12.481　可接近质量](3-12-growth-exponent-near.md#main) · [§11.62　实验](3-11-growth-exponent.md#figure)
