# 第十二章 §12.517　同一组边缘分布下的完整谱比较

<a id="main"></a>

## 一　相消之前每一端有多少能量

**命题 12.797（同频交叉项）。** 在[指定日程](3-12-moving-receivers-grid.md#main)上，一对接收端的理想共同频带对 $V_*$ 的贡献为
$$
 2(1+\rho)E_0+O(M^{-1}),\qquad E_0=\frac{151}{140}\frac{C_c}{16}.
\tag{1}
$$

**证明。** 每端在整个高度窗内恰读一个物理块。由[条件读数](3-12-moving-receivers-table.md#main)，两个块相加后得到
$$
 \mathbb E|Z_A+Z_B|^2
 =\frac{p^2}{16}\widehat J_M(v)^2(2+2\rho).
$$
这里的 $2\rho$ 就是交叉项。先对两个符号分别平均振幅再平方会把这项和两个对角项一起丢掉。两角侧各付余弦的 $1/4$，再乘 $\sqrt c\,\pi^{-2}\int_1^2\sqrt t\,dt$ 得 $C_c$。因为每对内部 $(n,j)$ 由 $(y,z)$ 唯一确定，合计得到
$$
 \frac{(2+2\rho)C_c}{16}
 T p^2 X^{-3}\,(1+O(b^{-\infty}))\sum_v|\widehat J_M(v)|^2 .
$$
由[平方包络的卷积计算](3-12-recursive-lobes-product.md#constant)，
$$
 \sum_v|\widehat J_M(v)|^2=\int_0^1 J_M^2
 =\frac{151}{140}M+O(1).
$$
误差可从同一计算看出。三角函数 $a(x)=(1-|x|)_+$ 的平移与自身乘积在有界支撑上一致 Lipschitz，故离散卷积除以 $M$ 后的一致误差为 $O(1/M)$。归一化分母趋于 $2/3$，平方后再作一次 Riemann 求和仍有这一精度。用 $Tp^2M X^{-3}=1$ 即得 (1)。$\square$

## 二　恢复普通表和全部误差

**主定理的证明。** 各对的 $z$ 有不同的既约素分母 $C$，故彼此正交。基准表只有整块常数列，短周期一，绕数 $q\in\{1,f/8,f\}$。任一读数有 $z=jf/q\in\mathbb Z$，与各对理想频带不交。给定 $(|\omega|,\delta,t)$ 和 $q$，角阶、空间指标和组数层唯一，每层至多两块。所以
$$
 V_{\rm base}\ll 1+\sum_{k,j\ge1}(kj)^{-3/2}\ll1 .
$$
目标层 $r$ 上取 $|\omega|=f,\delta=1$。此时 $k=j=1$、$w_k/2^r=\sqrt{5t/4}\in(1,2)$。其余两种绕数要求 $k\ge8$，常数表不能给出正整数 $j=1/k$。故仅这一条就贡献 $C_c$，从而 $V_{\rm base}\asymp1$。

理想总范数为 $O(1+\sqrt L)$，[实际列的误差范数](3-12-moving-receivers-budget.md#main)为 $O(Lb^{-11/2})$。平方后差值为 $o(1)$，限制到分数模也成立。再用[完整截断](3-12-long-memory-rule.md#formula)及[去宽度估计](3-12-sync-test.md#setup)，误差小于 $b$ 的每个固定负幂。由 $L/M=o(1)$ 得到[式 (1)](3-12-moving-receivers-rule.md#main)。$\square$

特别地，在每对有概率 $\varepsilon$ 把应反向的符号改成同向时，$\rho=2\varepsilon-1$。分数能量为 $4\varepsilon L E_0+o(1)$。要让该项趋零，充要条件是 $\varepsilon=o(1/L)$。若只要求有界，则 $\varepsilon=O(1/L)$ 即可。

[§12.516　原权重](3-12-moving-receivers-budget.md#main) · [§12.518　既有涨落能进入多少](3-12-moving-receivers-thin.md#main)
