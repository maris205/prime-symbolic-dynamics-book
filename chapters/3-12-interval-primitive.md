# 第十二章 §12.82　每个立方间隔内的累计误差

[上一节](3-12-interval-cubes.md#cubes)在预先选定的完整间隔上给出逐点界。现在不挑间隔，把每个立方间隔都保留。能否在整段上证明四次根以下的估计？我们先研究有符号面积。下面的上界既适用于整个立方间隔，也适用于从其中任一点出发、在任一点停止的累计误差。

<a id="mean"></a>

## 一　全部立方间隔上的积分界

记 $I_j=[j^3,(j+1)^3]$，$D_j=3j^2+3j+1$，沿用[§12.80 式 (1)](3-12-interval-feedback.md#setup)的实际谱误差 $E$。所有对数取自然底。

**定理 12.236（任意子段的累计误差）。** 对固定任意孔位，可在选择返回角之前把下述要求与[定理 12.234](3-12-interval-cubes.md#cubes)及其中预先指定的窗口要求合并。对同一个算子、每个 $j\ge2$ 和全部 $[a,b]\subset I_j$，令 $h=b-a$。若 $1\le h\le D_j$，则
$$
\boxed{\quad
\left|\int_a^b E(x)\,dx\right|
\ll \sqrt{jD_j h}\,\log(2+j)
      \left(1+\log\frac{D_j}{h}\right).
\quad}
\tag{1}
$$
特别地，
$$
\begin{aligned}
\sup_{j^3\le a\le b\le(j+1)^3}
\left|\int_a^b E(x)\,dx\right|&\ll j^{5/2}\log(2+j),\\
\left|\frac1{D_j}\int_{I_j}E(x)\,dx\right|
&\ll \sqrt j\log(2+j).
\end{aligned}
\tag{2}
$$
后一式是归一化高度 $X=j^3$ 下的 $O(X^{1/6}\log X)$。绝对值在积分外，正负误差允许抵消。

**证明第一步，一张表表示一段积分。** 对任意区间 $I=[s,t]\subset I_j$，$s<t$，把
$$
y_{I,n}(u)=\frac1{t-s}\int_s^t g_n(x,u)\,dx
\tag{3}
$$
作为优先表。逐行极差至多为一，因为每个高度的极差至多为一。支撑满足 $n\ll (j+1)^3$。每项都有有限和公式。记 $x^0_{n,l}(u)=m_n\sqrt{(l+u/2)^2+\nu^2}$，则
$$
y_{I,n}(u)=\frac1{t-s}\sum_{l\in\mathbb Z}
\left[(t-x^0_{n,l}(u))_+-(s-x^0_{n,l}(u))_+\right] .
\tag{4}
$$
只须使用 $x^0_{n,l}(u)\le t$ 的项。这一步允许直接从谱线算平均，不需要对高度再作数值积分。

若此表在优先序列中排第 $r$，由[§12.80 式 (6)、(8)](3-12-interval-feedback.md#uniform)，
$$
\left|\frac1{|I|}\int_I E(x)\,dx\right|
\ll \log(2+j)+\sqrt{r\log(2r)\log(2+j)} .
\tag{5}
$$
其中第一个误差同时包括从中点均值换回主部、从参考谱换回实际谱的代价。两者都是逐点估计，除以区间长度后不放大。

**第二步，如何排列所有子段。** 第 $i$ 层把 $I_j$ 等分为 $2^i$ 段，$i=0,\ldots,\lfloor\log_2 D_j\rfloor$。对每段采用 (3)。把所有 $j,i$ 的这些表按
$$
j\,2^i(i+1)^2
$$
从小到大排列，并列时先按 $j$，再按 $i$ 和子段位置排列。分值不超过 $R$ 的表数至多为
$$
\sum_{i\ge0}2^i\left\lfloor\frac{R}{2^i(i+1)^2}\right\rfloor\ll R .
$$
所以即使与上一节的其他优先表交错，仍有 $r\ll j\,2^i(i+1)^2$。又 $2^i\le D_j$，所以 $\log(2r)\ll\log(2+j)$。对第 $i$ 层任一段 $I$，(5) 给出
$$
\left|\int_I E(x)\,dx\right|
\ll D_j\sqrt j\,\log(2+j)(i+1)2^{-i/2}.
\tag{6}
$$

**第三步，将实数端点拼回去。** 在 $[a,b]$ 内取上述分割中按包含关系极大的完整子段。每层至多两个，因为同一父段的两个子段若都在内部，就应当取整个父段；未能合并的只能邻接左右边界。遗漏的两端各短于二。令 $i_0=\lceil\log_2(D_j/h)\rceil$。比 $i_0$ 更粗的层没有完整子段可取，且
$$
\sum_{i\ge i_0}(i+1)2^{-i/2}\ll(i_0+1)2^{-i_0/2}.
$$
代入 (6) 得 (1)。遗漏部分由[命题 12.233](3-12-interval-cubes.md#cover)的全高度上界贡献 $O(j^{3/4}\log(2+j))$，可被 (1) 吸收。若 $h<1$ 也可直接用这一界。最后 $\sqrt z(1+\log(1/z))$ 在 $0<z\le1$ 上有界，得到 (2)。$\square$

<a id="motion"></a>

## 二　移动平均和可观测的振荡

**推论 12.237（整段上的平移与平滑）。** 对上述同一算子，取 $X$ 充分大，固定常数 $0<c_1<c_2$，对每个 $c_1 X^{2/3}\le h\le c_2 X^{2/3}$，有
$$
\sup_{X\le a\le 2X}
\left|\frac1h\int_a^{a+h} E(x)\,dx\right|
\ll_{c_1,c_2} X^{1/6}\log X .
\tag{7}
$$
更一般地，对 $I_j$ 上任意实值有界变差函数 $\varphi$，有
$$
\left|\frac1{D_j}\int_{I_j}\varphi(x)E(x)\,dx\right|
\ll\big(\|\varphi\|_\infty+\operatorname{Var}_{I_j}(\varphi)\big)
\sqrt j\log(2+j).
\tag{8}
$$
这里 $\operatorname{Var}_{I_j}$ 表示总变差。

**证明。** (7) 的积分只经过有界多个立方间隔，每个间隔用 (2) 第一式，除以 $h$ 即得。对 (8)，置 $F_j(t)=\int_{j^3}^t E(x)\,dx$，由 (2) 控制 $\sup |F_j|$。对 $\int\varphi\,dF_j$ 分部积分，端点项由无穷范数控制，积分项由总变差控制。$\square$

举例说，若一整段 $I_j$ 内的 $E$ 都为同一符号，那么 (2) 也控制平均绝对误差。若两个符号频繁交换，则有符号面积小与绝对面积小是不同要求。

## 三　还差多少才能控制每一点

在 $I_j$ 中取任意 $x$，再取包含它的长 $h$ 子段，$1\le h\le D_j$。由[定理 12.232 的增量界](3-12-interval-feedback.md#uniform)，$E(x)$ 与该子段平均误差相差至多 $O(\sqrt h\log(2+j))$。与 (1) 合并，
$$
|E(x)|\ll \log(2+j)\left[
\sqrt h+
\sqrt{\frac{jD_j}{h}}\left(1+\log\frac{D_j}{h}\right)
\right].
\tag{9}
$$
右端中两个幂次在 $h\asymp\sqrt{jD_j}\asymp X^{1/2}$ 时相等。即使先去掉对数，平衡所得仍是 $X^{1/4}$。这是当前两种估计相加时的限制，并非对一切反馈规则的下界。

这个计算也给出可检验的下一步。若能直接将长度约为 $\sqrt X$ 的移动平均和窗内增量放在同一项中估计，证明它们之间存在系统性的抵消，就有可能避开 (9) 逐项取绝对值的损失。[§12.83](3-12-interval-process.md)将先在不加反馈的筛孔规则中描述这个尺度的整段波动，作为对照。

本节的估计仅用行极差和优先表的名次。[§12.85](3-12-interval-area.md#area)再利用两行导数的抵消，将长度约 $X^{2/3}$ 的任意移动窗平均界改为 $O(X^{1/12}\log X)$。[§12.86](3-12-interval-priority.md#cubes)在选角时加入优先面积表，进一步把每个完整立方间隔的平均界改为 $O(\log X)$。

[§12.80　短距增量](3-12-interval-feedback.md#uniform) · [§12.81　窗口覆盖](3-12-interval-cubes.md#cover) · [§11.21　整数复算](3-11-interval.md#run)
