# 第十二章 §12.452　同时在多个尺度产生负相关

<a id="main"></a>

## 一　先固定所有旧相位

在[公共地址](3-12-shared-denominator-grid.md#main)上，记 $Z=\sum_l Z_l$ 为旧正侧系数，$Z_{\rm add}=\sum_l Q_l(k)Z_l$ 为[匹配后的新增系数](3-12-column-scales-budget.md#main)。先不乘余弦展开的 $1/2$。用 $\mathbb E_\beta$ 表示只平均新增平移，令 $\Lambda(v)=(1-|v|)_+$。

**定理 12.731（交叉项的两种排布）。** 设 $k\ge1$。则
$$
 \mathbb E_\beta Z_{\rm add}=H(k) Z,\qquad
 H(k)=2\cos\frac{\pi k}{2a}\left[
 N\Lambda(k/T)-\frac12\sum_{d=1}^N\Lambda((k-K_d)/T)
 \right].
\tag{1}
$$
因而条件交叉内积实部为 $H(k)|Z|^2$。对所有旧输入再取中心化协方差，也有 $\Re\operatorname{Cov}(Z_{\rm add},Z)=H(k)\operatorname{Var}(Z)$，协方差第二项取共轭。

**证明。** [平移密度](3-12-column-scales-grid.md#law)的 Fourier 系数为原三角权减去平移到 $\pm K_d$ 的两份半权。由于 $K_d\ge2T$，正 $k$ 不读取负中心。每一格的尺度编号均为同一个全集的置换，故[成对合并](3-12-column-scales-first.md#main)给出同一个条件乘子。在原波上求和即得 (1)，再由条件期望的定义得到交叉项。$\square$

## 二　连续覆盖和跨倍频覆盖

- 取 $K_d=(d+1)T$。在 $2T\le k\le(N+1)T$，相邻两个三角权之和为一，端点由单项取一。因此 $H(k)=-\cos(\pi k/(2a))=-1+O(N^2X^2)$。这段中条件均值的剩余振幅相对原波至多 $O(N^2X^2)$。
- 取 $K_d=2^dT$。各三角权的正支撑互不相交，在 $|k-2^dT|\le T/10$ 上，$H(k)\le-0.89$，因为 $2^NT/a\le1/64$。这里有 $N$ 个窗口，绝对宽度相同，相对宽度随 $d$ 缩小。
- 两种排法在 $0<k<T$ 都有 $H(k)=2N(1-k/T)\cos(\pi k/(2a))$。$k/T$ 接近 $1/2$ 时，新增波与旧波同向，增幅约为 $N$。

在以上负区间内再取 $1.01\le(k/a)/(j/C)\le1.04$。这些指标均有公共地址，且 $0<j<C$。按[旧表方差证明](3-12-shared-denominator-cone.md#main)，每项旧方差 $\gg A/G$。这里可把该证明的范围扩到 $0.48X\le j/C\le1/32$、斜率介于 $0.97$ 与 $1.06$，因 $k$ 仍小于 $a/2$，Haar 段长取不超过 $\epsilon AG/j$ 的最大二次幂，再把 $\epsilon$ 缩小固定倍数即可。因此各负区间的协方差确实为负。还原实际表时，[误差界](3-12-column-scales-budget.md#main)保证各窗口加权求和的交叉项只改变 $O(b^{-\infty})$。例如二进第 $d$ 窗有 $\asymp T\,CX\,2^d$ 个指标，合权 $\asymp(2^dX)^{-3}$，按组求和后负内积模至少为常数乘 $S4^{-d}$。这里使用了 $T\sim aX$。

<a id="residual"></a>

## 三　仍须算入平移本身的随机性

恒有
$$
 \mathbb E_\beta|Z+Z_{\rm add}|^2
 =|1+H(k)|^2|Z|^2+\operatorname{Var}_\beta Z_{\rm add}.
\tag{2}
$$
因此条件均值的降低本身不保证该窗口内的实际能量降低。[下一节](3-12-column-scales-variance.md#main)分别估计这两项。

[§12.451　保护第一阶](3-12-column-scales-first.md#main) · [§11.60　数值图](3-11-column-scales.md#figure) · [三角权恒等式](../lean/ColumnScales.lean)
