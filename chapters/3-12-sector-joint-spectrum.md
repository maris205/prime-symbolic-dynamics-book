# 第十二章 §12.554　把扇区的共用关系变成空间频谱

<a id="main"></a>

## 一　同一项先合并再取方差

固定一条支路的一个细类，省略角侧共同的位置相位。设 $E$ 为一张小表内该细类的活动位置，$Z_{c,v}(k)$ 为颜色 $c$ 在位置 $v$ 的基础角指数减去均值，取正侧或负侧均可。记
$$
 W_c(j)=\frac1H\sum_{h:c(h)=c}e(-jh/H),\quad
 w_j=\sum_c|W_c(j)|^2,\qquad p_c=W_c(0).
\tag{1}
$$
此处不要求各色轮流出现。$p_c$ 是该色的扇区比例。$w_j$ 是分组本身的 Fourier 权重。

**引理 12.833（共享扇区的方差）。** 对任意预先分组，在不同颜色的随机树相互独立且同分布时，归一化的虚表中心化读数 $Z(k,j)$ 满足
$$
 \begin{aligned}
 Z(k,j)&=\theta\sum_c W_c(j) T_c(k,j/H),\\
 T_c(k,x)&=\frac1m\sum_{v\in E} Z_{c,v}(k)e(-x x_v),\\
 \mathbb E|Z(k,j)|^2&=\theta^2 w_j\mathbb E|T_0(k,j/H)|^2
 \ll w_j A_i/m .
 \end{aligned}
\tag{2}
$$
取任一非空颜色为零色。条件期望先固定分组和位置。权重满足
$$
 w_{j+H}=w_{-j}=w_j,\qquad
 \sum_{j=0}^{H-1}w_j=1,\qquad
 w_0=\sum_c p_c^2 .
\tag{3}
$$

**证明。** 把[虚坐标](3-12-sector-joint-table.md#main)代入空间指数，先对同色扇区求和。每一色内相同位置读到完全相同的复数。不同颜色的交叉项期望为零。$j/H$ 即使不是整数，所乘空间系数仍为模一数，故由[任意权重的分层估计](3-12-recursive-lobes-sampling.md#main)及 $|E|\asymp A_i m$ 得 (2)。对颜色指示分别用 Parseval 得 (3)。$\square$

## 二　哪些波被算进了整数行

令 $\Lambda=ad$。真实频率满足
$$
 y=kC/G,\qquad z=j/C,\qquad \delta=kj/G .
$$
整数空间比要求 $C\mid j$。其中 $H\mid j$ 的子集总读到 $w_0$，包括理想补偿的 $j=H$。理想项用到的是 $\sum_c W_c(H)=1$，抽样误差用到的是 $\sum_c|W_c(H)|^2=w_0$。保持前者和压低后者可以同时做到。

引入只依赖配色的三个数，作为下一步的估计工具，
$$
 B=H^2\sum_{j\ge1}\frac{w_j}{j^2},\qquad
 B_{\rm I}=H^2\sum_{j\ge1,\ C\mid j}\frac{w_j}{j^2},\qquad
 B_{\rm F}=B-B_{\rm I}.
\tag{4}
$$
上式按所有正指标求和。它还没有用到物理层、角阶范围和角密度，故不能用作完整谱的等式。

[§12.553　逐块原权重](3-12-sector-joint-budget.md#main) · [§12.555　弧段恒等式](3-12-sector-joint-arc.md#main) · [§11.68　有限复算](3-11-sector-joint.md#figure)
