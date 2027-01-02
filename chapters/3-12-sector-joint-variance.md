# 第十二章 §12.557　小角阶也不能把整段方差藏起来

<a id="main"></a>

## 一　先在一段连续角阶上平均

上一节的估计只用方差上界。若能把颜色能量集中到很小的 $j$，实际角阶也会变小。要排除这种做法，需要一个在小角阶仍然有效的下界。

**引理 12.836（连续角阶下的方差）。** 对第 $l$ 轮任一细类，采用[分位数随机树](3-12-sector-joint-table.md#main)。设
$$
 Q_l=\Lambda\sigma^2/2^l,\qquad \Lambda=ad .
$$
对任意预先给定的扇区分组和 $1\le j\le H$，有
$$
 \boxed{\displaystyle
 \mathcal E_l(\{j\})\gg\frac{A_i}{\sqrt\Lambda}\,
      w_j\min\{(H/j)^2,Q_l^2\}.}
\tag{1}
$$
在第一批 $1\le l\le\lfloor\log_2\sigma\rfloor$ 轮，可将 $Q_l$ 换成 $\Lambda\sigma$。

**证明。** 先看圆上一概率分布，密度至多为 $D\ge1$。若 $\eta,\eta'$ 是独立同分布的两点，令 $\rho=\|\eta-\eta'\|$。对任意连续 $T\ge 4$ 个整数角阶，
$$
 \frac1T\sum_k(1-|\mathbb E e(k\eta)|^2)
 \gg\mathbb E\min(1,T^2\rho^2)\gg \min(1,T^2/D^2).
\tag{2}
$$
第一步把左侧写成 $1-\cos(2\pi k(\eta-\eta'))$ 的平均。若 $\rho\ge1/T$，几何和的平均模至多 $1/(2T\rho)\le1/2$。若 $\rho<1/T$，用一减平均模方控制一减实部，具体为 $1-\Re z\ge(1-|z|^2)/2$。展开平均模方，取角阶差在 $[T/4,T/2]$ 的正比例点对，每项一减余弦至少为常数乘 $T^2\rho^2$。最后由密度界，$\rho\ge1/(4D)$ 的概率至少一半。故起始角阶即使正好落在载频上也无妨。

## 二　固定树的粗格，保留格内的独立波动

设细类在小表中有 $n\asymp A_i m$ 个位置，取 $n\le B_0<2n$ 的二次幂。先固定输入树的置换及长度 $B_0$ 的对齐编号块中决定分位小格的所有选择。由[输出树构造](3-12-recursive-lobes-sampling.md#haar)，所读的 $n$ 个点各自占不同小格，格内剩余尾位独立。每点的条件密度至多为
$$
 D\ll B_0\|\rho_\xi\|_\infty
 \ll A_i m\, 2^l M_i'\ll m\,2^l/\sigma^2 .
\tag{3}
$$
这里平方 Fejér 核至多为常数乘 $M_i'$，每个余弦因子至多二。

在[真实地址](3-12-sector-joint-address.md#main)中取 $1.1\le k/(m_0\Lambda x)\le1.2$，$x=j/H$。任意 $1\le t\le2$ 时地址比在 $[1,\sqrt{2.4}]$，指定三层总能读到一份。角阶段长 $T\asymp m\Lambda x$ 一致趋于无穷，所测指标都在原截断内。条件方差中，不同点的贡献可加，每个空间系数的模为一。由全方差公式及 (2)，$T_0(k,x)$ 在这一段上的平均模方至少为
$$
 \gg \frac n{m^2}\min\{1,(\Lambda x\sigma^2/2^l)^2\}.
$$
将[扇区因子](3-12-sector-joint-spectrum.md#main) $w_j$、角阶数和真实谱权乘回去，得到 (1)。高度、共同的平滑位置因子及正负角侧只影响比较常数。$\square$

这里要固定的树只到 $B_0$ 格。若连格内尾位也由其他颜色共用，颜色之间的正交分解就需要重新证明。这一限制将在[末节](3-12-sector-joint-limits.md#main)单列。

[§12.556　上界](3-12-sector-joint-address.md#main) · [§12.558　整数谱](3-12-sector-joint-integer.md#main)
