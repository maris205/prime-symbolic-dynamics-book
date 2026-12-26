# 第十二章 §12.163　从两种速度状态中选出第四谐波

[§12.162](3-12-twoway-mixed.md#wave)把混合投影化成了两个角格和之差。这两种状态之间的速度不同。要在目标谐波上比较它们，需要知道哪些频率可能重合。

<a id="four"></a>

## 一　第四阶的特殊性

令 $e(x)=\exp(2\pi\mathrm i x)$，取非负光滑权 $\psi$ 紧支于 $(1,2)$，积分为一。令 $\mathcal L_\lambda F=\int\psi(t)F(t)e(-\lambda t)\,dt$。由[角格积分](3-12-grouped-local.md#local)，$F_a(y)$ 在 $e(h\sqrt{(y^2-\nu^2)_+})$ 上的系数为
$$
v_{a,h}=\frac8{\pi^2\mathrm i h^2}
\left(\sin\frac{\pi h(a+1)}8-\sin\frac{\pi ha}8\right),\qquad h\ne0.
\tag{1}
$$
在八个格上同时有
$$
v_{a,4}=\frac{(-1)^{\lfloor a/2\rfloor+(a\bmod 2)}}{2\pi^2\mathrm i},
\qquad
|v_{a,4r}|=
\begin{cases}
v_*/r^2,&r\text{ 为奇数},\\
0,&r\text{ 为偶数},
\end{cases}
\qquad v_*=\frac1{2\pi^2}.
\tag{2}
$$
将[格号公式](3-12-twoway-mixed.md#wave)代入，槽 $s+d$ 上第四阶的符号恰是 $(-1)^{\lfloor d/4\rfloor+\sigma}$。同一状态下，前四槽同号，后四槽同号且相反。每个八行块等速时所有阶的中心响应和都为零。

<a id="tail"></a>

## 二　允许相邻速度趋于相同

**引理 12.403（分块尾界）。** 在[§12.162 式 (7)](3-12-twoway-mixed.md#wave) 的和 $P_i^\sigma$ 中，只假设 $m_k^\sigma=2k+O(1)$、$m_k^\sigma\gg k$ 和固定状态下每个入选块遍历全部八格。令 $N=8\lfloor T^{4/5}/8\rfloor-1$，上标 $(H)$ 表示只保留 $k\le N$ 和 $1\le h\le H$。若 $\lambda\asymp_A\sqrt T$，则
$$
\limsup_{T\to\infty}\left|\mathcal L_\lambda
 \big(P_i^\sigma-(P_i^\sigma)^{(H)}\big)\right|\le C/H
\tag{3}
$$
且 $C$ 不依赖 $A$。可以跳过任意完整的八行块。

**证明。** 只需说明[引理 12.383](3-12-grouped-local.md#tail)的证明如何去掉速度排序。每块把全部尺度 $b_k=T/m_k^\sigma$ 换为块首尺度时，八格相加为零，对单个谐波也如此。故原和在该块的投影可由尺度对数导数的积分控制，积分区间取全块的最小和最大尺度之间。给定 $b$ 落在这个区间内，就有 $T/b=2s+O(1)$，所以所有区间的重叠次数有统一上界。以此替换原证明的区间内部不交条件。

具体地，[引理 12.372 的尺度导数估计](3-12-full-first.md#tail)在紧尺度用八个函数的局部可积导数，在大尺度用斜率总变差 $O(b^2)$，故 $k>N$ 的总贡献为 $o(1)+O(T^{2/5}/\lambda)$。对 $k\le N$，负阶与远区的导数积分每阶在乘角系数前至多为 $O(\log T/\lambda)$。正阶近区只在 $h\ll\lambda T^{-1/5}$ 时出现，积分为 $O(1+h^2/\lambda)$。由 (1) 的 $O(h^{-2})$，对高于 $H$ 的阶求和至多为 $O(H^{-1}+T^{-1/5})$。近区积分的常数只用到 $\lambda/2\le hb\le2\lambda$，与 $A$ 无关。合并即得。$\square$

<a id="separation"></a>

## 三　同一重数内，非四倍阶离目标有正间隔

取 $0<\delta<1$ 的对角模型，或[定理 12.400](3-12-twoway-operator.md#edges)的含边模型。令 $m_k^{*,\sigma}$ 表示去掉 $O(1/k)$ 的首两项。固定重数 $i$ 后，两种状态的所有这些数构成有限条等差数列
$$
m_k^{*,\sigma}=\alpha+240b,\qquad b=0,1,\ldots .
\tag{4}
$$
这里按 $s\bmod120$、槽内位置和状态分类，取每类的首个正块为起点。每十五块中，三类的次数依次为 $8,6,1$，因为 $2s-1$ 的步长十六与十五互素。每类都非空。

**引理 12.404（选择目标槽）。** 在每一重数 $i$ 内，可选择固定状态 $\sigma_*$ 和占正比例的目标槽 $j$，令 $r_j=m_j^{*,\sigma_*}$。对任意固定 $H$，存在 $\eta_H>0$，使这类块的两种状态同时满足
$$
|4m_k^{*,\sigma}-hr_j|\ge\eta_H
\quad (1\le h\le H,\ 4\nmid h).
\tag{5}
$$
在第四阶，除 $(k,\sigma)=(j,\sigma_*)$ 外也有正间隔。

**证明。** 在所有起点及 $1$ 的有限维有理线性张成空间中，取到有理数的线性映射 $\Lambda$，令 $\Lambda(1)=1$。将 $1$ 补成一组基，其余基向量送到零即可。对有理数 $x$，记 $v_2(x)$ 为分子和分母中二的指数之差，$v_2(0)=+\infty$。与[定理 12.384](3-12-grouped-separate.md#power)相同，取
$$
r=\min_{k,\sigma:\,c_s=i}v_2\big(\Lambda(m_k^{*,\sigma})\big).
$$
分母有界，每条数列步长 $240$ 非零，故最小值有限。沿达到最小值的那一条，从该项起每隔 $2^{\max(0,r+1)}$ 项取一个目标，二的指数不变。这给出固定状态和正密度。

若 $4m_k^{*,\sigma}=hr_j$，施加 $\Lambda$ 并取二的指数得到 $2+r\le v_2(h)+r$。于是 $4\mid h$。固定 $H$ 后，差值属于 $240\mathbb Z$ 的有限多个平移，非零差与零有统一正距离。至于第四阶，对角模型的两类偏移给出最小间距 $2\min(\delta,1-\delta)>0$，含边模型由[式 (4)](3-12-twoway-operator.md#edges)的分离界保证。$\square$

这里允许不同重数分别选取目标槽。混合字符已在[式 (4)](3-12-twoway-mixed.md#zero)中去掉其他重数，因而不需要同时避开另外两类的频率。

[§12.162　联合观测](3-12-twoway-mixed.md#variance) · [§12.164　混合方差下界](3-12-twoway-bound.md#main) · [§11.33　数值对照](3-11-twoway.md#controls)
