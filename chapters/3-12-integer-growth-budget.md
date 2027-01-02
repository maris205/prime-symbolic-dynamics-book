# 第十二章 §12.495　相位随列号倾斜以后，逐块原权重仍然有界

<a id="main"></a>

## 一　先分出确定项

固定[第 $N$ 组](3-12-integer-growth-packet.md#main)的一块，略去下标，记 $a=G_i$，$p=p_i$，$m=m_i$。有
$$
 p\ll b^{-38},\quad m\ll b^{46},\quad
 \sqrt{p/m}\log a\ll1,\quad p^2m\ll b^{-30}.
\tag{1}
$$
这些宽松界直接由 $\kappa_N\asymp\kappa N^{-1/3}$、$N\le b$、$b^{41}\ll H_i\ll b^{43}$ 得到。

**命题 12.774（逐块预算）。** 构造 12.773 满足[原权重](3-12-sync-rule.md#model)，上界与 $r$ 无关。

**证明。** 以短周期 $a$ 计算[非零空间模的加权和](3-12-sync-budget.md#main) $\mathcal H$，它同时控制两侧。给定 $V_0$ 后，式 (4) 中的目标平移对各列相同，只是模一因子。在一个角侧 $\tau=\pm1$ 和一类 $\sigma$ 中，多出的空间因子为
$$
 R_s=e(\tau\sigma kx_s/a).
$$
先以列概率和角期望代替实际读数。由 (3) 的频谱，只有以下两个范围可能非零。

- $1\le k\le 2m$。将 $R_s$ 减一不改变非零空间模。因 $|R_s-1|\ll k/a$，Parseval 和最大空间权 $a^{3/2}$ 给出总贡献 $\ll p^2m^{3/2}/\sqrt a$。
- $k=na+v$，$N\le n<2N$，$|v|\le 2m-2$。角期望的模至多 $1/(2N)$。把 $R_s$ 换成 $e(\tau\sigma n x_s)$，每列误差 $O(m/a)$。对误差再用最大空间权，乘 $k^{-3/2}$ 后合计 $O(b^{-\infty})$。主项只有空间模 $\pm n$，总贡献
$$
 \ll (p/N)^2 m\sum_{n=N}^{2N-1} n^{-3}\ll1 .
$$

舍入部分用[循环短和界](3-12-sync-budget.md#window)。在 $k\le3Na$ 时，分部求和使掩码偏差乘 $R_s$ 以后的任意循环短和为 $O(N)$。长度 $Y$ 的绝对值起点平均又至多 $O(pY)$。短和均方因此 $\ll\min(N^2,NpY)$，每阶 $\mathcal H\ll N^2\sqrt p$。乘 $k^{-3/2}$ 求和即可。更高阶的角期望为零。对未活动列，掩码没有倾斜，全部角阶都直接用相同的短和界。

## 二　中心化项的全部角阶

对 $k\le a$，令 $Z_s$ 为类内中心化读数，类外补零。任意长度 $Y$ 的不跨界区间上，$R_s$ 的总变差 $O(kY/a^2)\ll1$。将短和分部求和后，末端项和各前缀项的系数模之和有界。为说明起点平均仍有效，可把短窗在周期端点处分成两段。在每段内，[连续编号界](3-12-recursive-lobes-sampling.md#short)的右端随类内点数单调增加，可统一用全窗类内点数。加权 Cauchy 后再对起点用凹性，便保留[短和估计 (4)](3-12-recursive-lobes-energy.md#proof)的常数倍。

取等分数 $P=\lceil(4m)^8\rceil$。以 $u_j$ 为每段的 $\rho_i$ 质量。因 $\rho_i\le2J_m$，$\|J_m'\|_\infty\ll m^2$，有
$$
 B_\rho=\sum_j\sqrt{u_j/P}
 \ll\int\sqrt{J_m}+m/\sqrt P\ll m^{-1/2}.
$$
末步用 $\int F_m=1$ 及 $\int F_m^2\asymp m$。这里只估平滑包络的导数。代入[整块求和](3-12-recursive-lobes-energy.md#proof)，得到
$$
 \sum_{1\le k\le a} k^{-3/2}\mathbb E\mathcal H(RZ)
 \ll\sqrt p\log(2P)+\sqrt{p/m}\log(2a)\ll1 .
$$
对 $k>a$，由[任意权重方差界](3-12-recursive-lobes-sampling.md#main)，每个归一化 Fourier 系数的期望模方 $\ll p/a$，已经允许 $R_s$ 任意振荡。乘空间权求和得 $O(p\sqrt a)$，乘角阶尾和 $O(a^{-1/2})$ 后只付 $O(p)$。两类和两侧均可用此界。目标及普通块没有低空间非零模。$\square$

[§12.494　列角](3-12-integer-growth-packet.md#main) · [§12.496　递归抵消](3-12-integer-growth-ray.md#main)
