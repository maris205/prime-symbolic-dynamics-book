# 第十二章 §12.550　按整数谱权选取要补偿的标签

<a id="main"></a>

## 一　保留原来的层位和偏移递归

沿用[奇分母日程](3-12-odd-scale-plan.md#main)。取 $0<\alpha<1/3,\ c=\nu/2,\ r=4^n,\ b=\log_2 r,\ R=5\cdot4^r/(4c)$。以下增长量均由预定的 $r$ 确定，返回不读取当前计数高度。记
$$
 I=b^{40},\quad J=b^{42},\quad G_i=\prod_{v=1}^i p_{r-v+1},\quad
 H_i=\log_2G_i,\qquad f=2^rG_J .
$$
层号 $m_B$ 的物理周期仍用最近 $\min(m_B,\lceil64(\log_2(2m_B))^{45}\rceil)$ 个筛孔的积。距 $r$ 不超过 $b$ 的各块都取整块绕数 $f$ 和相位零。其余各块除指定接收块外用普通表，端部接合不变。

用全部 $I\le i\le J$，各配 $g\in[b/4,b/2]\cap8\mathbb Z$。不再为每个原件预留十一张长表。定义
$$
 S=\sum_{i,g}1/H_i\sim(\log b)/16,\qquad
 P=\lfloor\sqrt S\rfloor,\qquad \mathcal R_P=\{(a,d)\in\mathbb N_{>0}^2:ad\le P\}.
\tag{1}
$$
也允许先取任意非空正整数标签集 $\mathcal R\subset[1,S]^2$，记 $N$ 为其最大坐标，$D_{\mathcal R}=|\mathcal R|$，$\sigma=S/D_{\mathcal R}$。除特别说明外采用 $\mathcal R_P$。后文比较其他标签集时要求 $\sigma\ge S^{1/4}$。

将 $i$ 按序号循环分给标签，同一 $i$ 的全部 $g$ 归同一对。令
$$
 S_{ad}=\sum_{(i,g)\mapsto(a,d)}1/H_i,\qquad
 A_i=1/(S_{ad}H_i),\qquad M_i'=\lfloor H_i/S_{ad}\rfloor .
\tag{2}
$$
[等差子列上的调和和](3-12-odd-scale-plan.md#main)给出 $S_{ad}\sim\sigma$ 一致成立。每个标签下 $\sum A_i=1,\ \sum A_i^2 M_i'\sim S_{ad}^{-2}$，两式都按分到的 $(i,g)$ 求和。

每组采用 $s=\lceil48\log b\rceil$ 轮[奇分母偏移](3-12-odd-scale-crt.md#main)。该节局部记号 $P$ 为素数积，与这里的乘积截断参数 $P$ 不同。整数端 $C=1$ 和第 $l$ 轮两支 $C=C_{g,l}^{\pm}$ 的短周期都是 $G=G_i$，绕数 $q=fC/G$。以
$$
 m_*=r+\left\lfloor\log_2\big((G/C)\sqrt{5a/(4d)}\big)\right\rfloor
$$
为中心，在前后相邻层及该层各指定一块。共用物理块时联合分列。$\log N=O(\log S)$，原来的层间分离和周期整除仍成立。

## 二　同一精度需要多少标签

**引理 12.829（乘积截断）。** 记 $W_{ad}$ 为[完整整数谱公式](3-12-odd-scale-integer.md#main)中的基准能量，$W_{ad}\asymp(ad)^{-3/2}$。有
$$
 \begin{aligned}
 D_{\mathcal R_P}&\sim P\log P,\qquad
 \sum_{ad\le P}(ad)^{-1/2}\asymp \sqrt P\log P,\\
 \sum_{ad>P}W_{ad}&\asymp P^{-1/2}\log P .
 \end{aligned}
\tag{3}
$$
且若 $\sum_{ad\le P,\,(a,d)\notin\mathcal R}W_{ad}\le C_0P^{-1/2}\log P$，则 $\mathcal R$ 在某个 $\epsilon P/2<ad\le\epsilon P$ 的带内至少含 $c_0P\log P$ 对。这里 $\epsilon,c_0>0$ 只依赖 $C_0$ 和固定模型参数。

**证明。** 对 $a\le P$ 求和 $\lfloor P/a\rfloor$，得 $P\log P+O(P)$。第二项先对 $d\le P/a$ 求和。第三项将 $a>P$ 的部分单列，对 $a\le P$ 用 $\sum_{d>P/a}d^{-3/2}\asymp\sqrt{a/P}$。最后，固定小 $\epsilon$，指定带内有 $\sim(\epsilon/2)P\log P$ 对，每对至少重常数乘 $(\epsilon P)^{-3/2}$。若漏掉一半，遗漏能量至少为常数乘 $\epsilon^{-1/2}P^{-1/2}\log P$。选足够小的 $\epsilon$ 即得结论。$\square$

整数端继续使用[四类相位表](3-12-odd-scale-table.md#main)。奇分母端从第一轮开始更换物理位置和抽样方法。这样既可追踪整数补偿是否还在，也能估计改变标签集合本身带来的影响。

[§12.549　主结论](3-12-sector-joint-rule.md#main) · [§12.551　共同生成](3-12-sector-joint-table.md#main)
