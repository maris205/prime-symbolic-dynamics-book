# 第十二章 §12.158　同一批孔位造成的相位差能有多大

[§12.157](3-12-common-grid.md#grid)已经算出算术速度下，其余行和谐波能抵消多少目标项。现在把速度恢复到同一张筛图。关键是先比较同一角格内的两个速度，然后才对这个格的位置作平均。

<a id="drift"></a>

## 一　一个深度的速度变化

使用[§12.155 式 (7)](3-12-common-cut.md#tower)的记号，$l=4,6,\ldots$。固定 $h\ge1$ 和目标 $j\in\mathcal J_T$，以 $n=hj+k$ 表示附近行，写
$$
x_k=-\frac{2\rho_j}{h}\left(k+\frac{h-1}{4}\right),
\qquad R_h=\Delta\rho_j/h,\quad \Delta=0.000324 .
$$
仍令 $F$ 为[高度权的 Fourier 变换](3-12-common-grid.md#weight)。取 $D^-_{n,4}=0$，$D^-_{n,l}=D_{n,l-2}$ 当 $l\ge6$。

**引理 12.393（单层单阶投影）。** 在 $E_{i,l}$ 的[角格展开](3-12-common-tail.md#tails)中，取 $D\le n\le N$ 及第 $h$ 个正阶，记其高度投影为 $Z_{i,l,h,j}$。有
$$
\limsup_{T\to\infty}\max_{j\in\mathcal J_T}
\frac{|Z_{i,l,h,j}|}{A_0}
\le
10\delta_l\min(1,2^l/h)
\left(\frac{32(1+\Delta)}{h^2}+\frac2h\right).
\tag{1}
$$
这对任一字符均成立，允许角格位置和两个速度相关。

**证明。** 先只保留有界的 $k$。由[§12.155 式 (4)](3-12-common-cut.md#model)和[频率格展开](3-12-common-grid.md#grid)，两项的频率差分别为
$$
hT/m_{n,l}-\lambda_j=x_k-\rho_j D_{n,l}/h+o_{l,h}(1),\qquad
hT/m^-_{n,l}-\lambda_j=x_k-\rho_j D^-_{n,l}/h+o_{l,h}(1).
\tag{2}
$$
这里的一阶因子为 $hT/s_n^2=\rho_j/h+o(1)$。将平方根恢复为线性相位的误差仍趋零。故该行的投影是
$$
\mathbb E\!\left[\chi_i v_{n,l,h}
  \left\{F(x_k-\rho_jD_{n,l}/h)
         -F(x_k-\rho_jD^-_{n,l}/h)\right\}\right]+o_{l,h}(1).
\tag{3}
$$
大括号逐图取模，用 (2) 的位移范围和导数积分估计，上界为
$$
\frac{\rho_j\delta_l}{h}\ \sup_{|u|\le R_h}|F'(x_k+u)|.
\tag{4}
$$
至此才使用角格的边缘分布。由[§12.156 式 (1)](3-12-common-tail.md#tails)，先对积分取绝对值或先对正弦端点作差，得到
$$
\mathbb E|v_{n,l,h}|
\le\frac{1}{\pi h}\min\left(\int_0^1|\cos(\pi h v)|\,dv,\frac{2^{l+1}}{\pi h}\right)
=\frac{A_0}{h}\min(1,2^l/h).
\tag{5}
$$
其中第一项用到了所有长 $l$ 的角前缀等概率。并未在给定速度后假定这种等概率。

格距为 $b=2\rho_j/h$。对非负偶函数 $f$，若它在正半轴递减，则任意平移格上 $\sum_k f(x_k)\le f(0)+b^{-1}\int f$。将函数按上水平集积分，每个长 $s$ 的区间至多有 $1+s/b$ 个点，即得此界。对 $f(x)=\min(1,(|x|-R_h)_+^{-2})$，在分母为零的区间上取一，其积分为 $4+2R_h$。故由[引理 12.391](3-12-common-grid.md#weight)，
$$
\sum_k\sup_{|u|\le R_h}|F'(x_k+u)|
\le 10\left(1+\frac{4+2R_h}{b}\right)
=10(1+\Delta+2h/\rho_j).
\tag{6}
$$
先用[§12.156 末的局部估计](3-12-common-tail.md#near)放开对 $k$ 的限制，再合并 (4)–(6)，用 $\rho_j\le32$ 得 (1)。$\square$

<a id="sum"></a>

## 二　先加所有谐波，再加所有深度

**定理 12.394（同源速度的累计影响）。** 对 $i=0,1,2$，
$$
\boxed{\quad
\limsup_{T\to\infty}\max_{j\in\mathcal J_T}
\frac{\big|\mathcal L_{\lambda_j}(P_i-P_i^0)\big|}{A_0}
<0.203 .
\quad}
\tag{7}
$$
这里 $P_i^0$ 使用算术速度 $s_n$。上界包括更换速度及其与角度的相关性，不能把它解释为两种实际计数方差之间的相对差。

**证明。** 利用
$$
\sum_{h\ge1}\frac{\min(1,2^l/h)}{h^2}\le\frac{\pi^2}{6},\qquad
\sum_{h\ge1}\frac{\min(1,2^l/h)}h\le2+l\log2 ,
$$
第二式在 $h=2^l$ 处分开估计。先固定有限层和有限阶，应用引理 12.393，再按[引理 12.390](3-12-common-tail.md#tails)放开两项截断。得到归一误差上界
$$
\mathcal D=10\sum_{l=4,6,\ldots}\delta_l
\left(32(1+\Delta)\frac{\pi^2}{6}+4+2l\log2\right).
\tag{8}
$$
首个 $\delta_4=\Delta$ 是一次从算术速度到 $p\le 2^{20}$ 的全部变化。此后用 $\delta_6=2/2^{20}$，每增加两位再乘 $q=1/256$。因此
$$
\sum_l\delta_l=\Delta+\frac{\delta_6}{1-q},\qquad
\sum_l l\delta_l=4\Delta+\delta_6\left(\frac6{1-q}+\frac{2q}{(1-q)^2}\right).
$$
用 $\pi^2/6<1.645,\log2<0.694$ 代入 (8)，得到 $\mathcal D<0.202802$，见[有理数证书](../examples/henon_common_bounds.py)。$\square$

为何从四位开始？若过早拆分，前两次截层差的粗界可能很大。直接把前四位看成一个条件角格，可以对全部小素数同时用双边位移的精细界。再往后，虽有 $2^l$ 个候选格，移动一次的速度代价已按 $2^{-4l}$ 的量级下降。这是预留素数下限与角格深度之间的定量联系。

[§12.157　其余谐波](3-12-common-grid.md#grid) · [§12.159　首组方差](3-12-common-window.md#main) · [§11.32　有限实验](3-11-common.md#holes)
