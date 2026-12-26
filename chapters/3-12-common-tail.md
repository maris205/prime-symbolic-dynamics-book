# 第十二章 §12.156　先控制所有深度与高次谐波

沿用[§12.155 的分解](3-12-common-cut.md#tower)。固定一个非负、积分为一、紧支于 $(1,2)$ 的光滑权 $\psi$。置
$$
\mathcal L_\lambda f=\int \psi(t)f(t)e(-\lambda t)\,dt,\qquad
 e(x)=\exp(2\pi i x),\qquad \lambda\asymp\sqrt T .
$$
目标是先令 $T$ 增大，再对有限个深度和阶数作精确计算。这里的尾界不必给出很小的显式常数，但必须与 $T$ 无关。

<a id="tails"></a>

## 一　两重截断

对每个角格，按[引理 12.382](3-12-grouped-local.md#local)展开
$$
V_{n,l}(y)=\sum_{h\ne0} v_{n,l,h}\,e\left(h\sqrt{(y^2-\nu^2)_+}\right),
\qquad
v_{n,l,h}=\frac{2^l}{\pi i h}\int_{I_{n,l}}\cos(\pi h v)\,dv .
\tag{1}
$$
这里 $i$ 出现在指数和分母时表示虚数单位。系数满足 $|v_{n,l,h}|\le 2^{l+1}/(\pi^2 h^2)$。令 $N=4\lfloor T^{4/5}/4\rfloor-1$。对[§12.155 式 (7)](3-12-common-cut.md#tower)的每个量，上标 $(H)$ 表示只取 $D\le n\le N$ 和正阶 $1\le h\le H$，$D=2^L$。

**引理 12.390（先取有限个深度和阶数）。** 对任意 $H\ge1$ 和偶数 $l_0\ge4$，
$$
\limsup_{T\to\infty}\left|
 \mathcal L_\lambda\left(P_i-(P_i^0)^{(H)}
                -\sum_{4\le l\le l_0,\ l\ {\rm even}}E_{i,l}^{(H)}\right)
\right|
\ll H^{-1}+\sum_{l>l_0,\ l\ {\rm even}}2^l\,2^{-4(l-1)} .
\tag{2}
$$
对规定范围内的全部 $\lambda$ 和三个字符一致。常数不依赖 $H,l_0$。只保留基准项或只估计速度变化部分时也成立。

**证明第一步，基准项。** 对齐的每四行在固定 $W$ 下使用四个角格各一次。因此相同速度时四行中心取整和恒为零。按[引理 12.383](3-12-grouped-local.md#tail)，基准项去掉大行与高阶的代价为 $O(1/H)+o(1)$。起始行 $D$ 和截止行 $N$ 都不切开四行组。负阶和远离目标的有限正阶贡献趋零，下文也给出所需的非驻相界。

**第二步，单行的速度区间。** 记 $d_4=1$，$d_l=2^{-4(l-1)}$ 对偶数 $l\ge6$。由[§12.155 式 (3)](3-12-common-cut.md#model)，在第 $l$ 次比较中，两个速度都落在 $[2n-C,2n+C]$，相差至多 $C d_l$。设 $b$ 在两者对应的 $T/m$ 之间变化，则 $\log b$ 的变化不超过 $C'd_l/n$。取 $K_F(b)=\mathcal L_\lambda(F(b\,\cdot))$。沿这个小区间用
$$
\partial_{\log b}K_F(b)=\int
[-\psi(t)-t\psi'(t)+2\pi i\lambda t\psi(t)]e(-\lambda t)F(bt)\,dt
\tag{3}
$$
估计。此式由 $y=bt$ 换元得到，允许 $F$ 有折点。下文总是先对这个区间的导数取一致上界，再对筛图取期望。

**第三步，大行 $n>N$。** 在 $b\ge b_0$ 时，$b_0$ 为充分大的固定常数，$V_{n,l}(bt)$ 是三角波形与 $A(bt)$ 的复合。作为 $A$ 的函数，在每个单位区间上斜率至多 $1+2^l$，折点个数一致有界。作为 $t$ 的函数，导数总变差为 $O(2^l b^2)$。由 (3) 分部积分两次得 $O(2^l b^2/\lambda)$。对 $n>N$ 求和，代价至多
$$
C\,2^l d_l\sum_{n>N}\frac{T^2}{n^3\lambda}
\ll 2^l d_l T^{2/5}/\lambda .
$$
在 $\nu/2\le b\le b_0$ 时，$n\asymp T$。由[§12.146 的紧尺度证明](3-12-full-first.md#tail)，固定 $l$ 后 (3) 是 $o_l(1)$，对有限个格与紧区间内的 $b$ 一致。具体地，阈值处的平方根导数局部可积，一次分部积分后的振幅导数组成 $L^1$ 紧集。用其 $L^1$ 范数也得到所有 $l$ 上的 $O(2^l)$ 界。乘 $d_l/n$、求和再用 $\sum_l 2^l d_l<\infty$，得总计 $o(1)$。更小的 $b$ 不贡献。

<a id="near"></a>

## 二　靠近驻频的行有多少

**第四步，$D\le n\le N$。** 此时 $b\gg T^{1/5}$。对 (1) 中的单个指数使用 (3)，暂时去掉角系数。对负阶或 $hb\notin[\lambda/2,2\lambda]$ 的正阶，相位一阶导数模至少为常数倍的 $\lambda+|h|b$，高阶导数为 $O_\nu(|h|/b)$。两次分部积分给出 $O(\lambda/(\lambda+|h|b)^2)$。乘 $d_l/n$ 后各行总计 $O(d_l\log T/\lambda)$。乘回角系数后可对所有 $h,l$ 求和。基准项只需不带速度导数的 $O((\lambda+|h|b)^{-2})$，前 $N$ 行合计为 $O(N/\lambda^2)$。

在正阶近区，$n\asymp hT/\lambda$，$h\ll\lambda T^{-1/5}$。记
$$
W_h=1+h^2/\lambda,\qquad n_*=\frac{hT}{2\lambda}.
$$
将 $h(\sqrt{b^2t^2-\nu^2}-bt)$ 放入振幅，指数因子的前两阶导数分别为 $O(W_h),O(W_h^2)$。按[§12.146 的估计](3-12-full-first.md#tail)，(3) 的模为
$$
O\left(\lambda(1+|hb-\lambda|/W_h)^{-2}\right).
$$
即使 $b$ 随孔位变化，由 $T/b=2n+O(1)$ 和 $\lambda^2\asymp T$，仍有
$$
|hb-\lambda|\gg (|n-n_*|-C)_+/h .
$$
因此衰减因子在所有候选行的上界之和为 $O(1+hW_h)$。若某行的速度区间跨越近区边界，可将导数积分按该边界拆开。用 $\lambda/n\ll1/h$，再乘角系数，得第 $l$ 层第 $h$ 阶近区总界
$$
C\,2^l d_l \left(h^{-2}+\lambda^{-1}\right),
\qquad h\ll\lambda T^{-1/5}.
\tag{4}
$$
第二项求和后只剩 $O(2^l d_l T^{-1/5})$。故高于 $H$ 的部分可由 $O(1/H)+o(1)$ 控制，所有 $l>l_0$ 的部分可由 (2) 右边的尾和控制。证明完成。$\square$

还可读出一个局部结论。固定 $h,l$，在近区只保留 $|n-n_*|\le K$ 的行。由同一衰减界，删去项的上极限是 $O_{h,l}(1/K)$。基准项对固定 $h$ 也成立，用不含 $\lambda$ 因子的积分估计即可。因此下面可以先在有限个行偏移上取极限，再令 $K\to\infty$。不需要让每个角格的编号沿高度窗收敛。

[§12.155　逐组恒等式](3-12-common-cut.md#tower) · [§12.157　算术速度的频率格](3-12-common-grid.md#grid) · [§12.158　同源位移](3-12-common-drift.md#drift)
