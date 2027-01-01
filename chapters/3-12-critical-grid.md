# 第十二章 §12.320　疏箱在重复网格上能命中多少次

<a id="main"></a>

## 一　保留核的空间位置

**引理 12.599（重复网格上的改进）。** 在[检测带](3-12-critical-test.md#setup)中固定记录、$u,V$ 和候选块，令 $g_s$ 为任意一份 $M'$ 周期的候选列值。记
$$
 a_k=\frac{k}{\gcd(k,M')},\qquad \bar g=M'^{-1}\sum_{s<M'}|g_s|.
$$
若 $G_\delta$ 为这些值在 $j'=\delta M'/k$ 的归一化 Fourier 读数，非整数指标取零，乘入原半格相位，则
$$
 \left|\sum_\delta w(\delta)\overline{F_\delta}G_\delta\right|
 \ll_Q (1+A_1/a_k)\bar g .
\tag{1}
$$
这里 $F_\delta$ 表示正角频率投影后的目标系数。

**证明。** 按[光滑核的延长周期公式](3-12-cross-chain-kernel.md#main)，令 $L=\operatorname{lcm}(M,M')$，把两份表分别延到 $L,kL$，以 $\delta=l/L$ 求和。互素指示函数经模 $P$ 的有限 Fourier 展开后，连同半格因子只给出有限个平移 $\xi$，系数绝对值和至多 $P$。每个平移的绝对贡献不超过常数乘
$$
 \frac1{kL}\sum_{s<kL}|g_s|\,
 \frac1L\sum_{n<L}
 \left|\sum_{l\in\mathbb Z} W(l/(LA))e(l(n+\xi-s/k)/L)\right|.
\tag{2}
$$
目标列模至多 $1/2$。支撑内所需空间指标不超过 $A_1 M'$，对固定 $A_1$ 都在截断内。层和角阶是否保留不依赖 $l$。

由[两次差分](3-12-cross-chain-kernel.md#kernel)，固定 $s$ 后 (2) 中的 $n$ 平均至多为
$$
 C A \sum_{n\in\mathbb Z}(1+A|n+\xi-s/k|)^{-2}
 \ll A(1+A\|\xi-s/k\|_{\mathbb R/\mathbb Z})^{-2}.
\tag{3}
$$
同一个原始列 $s_0$ 在长表中出现为 $s=s_0+iM'$。模一的 $s/k$ 每 $a_k$ 步遍历一份等距网格。总出现次数 $kL/M'$ 是 $a_k$ 的倍数。将网格点按离 $\xi$ 的距离排列，(3) 在该网格上的均值为
$$
 \ll\frac{A}{a_k}\sum_{l\ge0}(1+Al/a_k)^{-2}
 \ll 1+A/a_k .
$$
再按 $|g_{s_0}|$ 平均即得 (1)。[Lean 文件](../lean/CriticalFocus.lean)验证了网格周期与覆盖。$\square$

<a id="light"></a>

## 二　哪些层距需要单独估计

沿用[后层记号](3-12-critical-dense.md#setup)。若存在 $K/2<k<2K$ 使 $a_k<A_1$，称该远层距 $h$ 为例外层距，记为 $h\in\mathcal X_m$。不要求这个 $k$ 真的匹配，故例外集合与目标、位置、记录都无关。

对疏箱，列模为 $Q_q(s)(1-W_q(\phi_s))/2$，$q=f/k$。逐个 $k$ 使用 (1)，再把位置 $u$ 换成 $v=ku/K$。与[密箱的做法](3-12-critical-dense.md#main)相同，放大积分区间后对不同的商求和。由[疏箱质量](3-12-critical-band.md#split)，该块在层距 $h$ 的疏箱交叉代价至多为
$$
 C_Q\sqrt D\,\big(1+A_1\mathbf1_{h\in\mathcal X_m}\big)
               \langle F_{2^{h-2}}'\rangle .
\tag{4}
$$
第一部分对层距可和。若直接对每个 $h$ 都用后一项，便会多出 $A_1$ 倍。下一节用共同素因子确定这种损失的实际范围。

[§12.319　密箱](3-12-critical-dense.md#main) · [§12.321　例外层距](3-12-critical-sparse.md#main)
