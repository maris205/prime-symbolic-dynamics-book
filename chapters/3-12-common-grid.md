# 第十二章 §12.157　给每一行选择自己的检验频率

[§12.154 的一致消去](3-12-grouped-shift.md#uniform)允许每个高度窗选一个平方根相位。现在同时检验约 $\sqrt T$ 个不同的行频率。为了判断小的速度位移会不会破坏分离，需要算出主项还剩多少余量。

<a id="weight"></a>

## 一　一个有显式 Fourier 界的高度权

取 $a=49/100$，$p_a(t)=a^{-1}(1-|t|/a)_+$。将 $p_a$ 与任一非负、偶、积分为一、紧支于 $(-1/100,1/100)$ 的光滑核 $\varphi$ 卷积，再将中心移到 $3/2$，得到 $\psi$。它满足[引理 12.390](3-12-common-tail.md#tails)的假设，且 $\|\psi\|_\infty\le1/a$。写
$$
F(x)=\int\psi(t)e(xt)\,dt
=e(3x/2)\left(\frac{\sin(\pi a x)}{\pi a x}\right)^2
     \int\varphi(t)e(xt)\,dt .
\tag{1}
$$

**引理 12.391（权函数的两个界）。** 有 $F(0)=1$，
$$
|F(x)|\le \operatorname{sinc}^2(a x),\qquad
 |F'(x)|\le10\min(1,|x|^{-2}),\qquad
 \int_{\mathbb R}|F'(x)|\,dx\le40 ,
\tag{2}
$$
其中 $\operatorname{sinc}(z)=\sin(\pi z)/(\pi z)$，零点取一。若 $a b\le1$ 且 $b>0$，则任意实 $\theta$ 满足
$$
\sum_{k\in\mathbb Z}\operatorname{sinc}^2(a b(k+\theta))=\frac1{ab}.
\tag{3}
$$

**证明。** 第一界由 (1) 直接得到。对 $|x|\le1$，用 $\int 2\pi t\psi(t)\,dt=3\pi$。对 $|x|\ge1$，将 (1) 逐因子求导，乘 $x^2$ 后的上界为
$$
\frac{3.02\pi}{(\pi a)^2}+\frac{2}{\pi a}+\frac2{(\pi a)^2}<10.
$$
积分得到第三界。(3) 左边为连续周期函数，其第 $k$ 个 Fourier 系数为 $(ab)^{-1}(1-|k|/(ab))_+$，由两个区间指示函数卷积即可计算。只有常数项非零。$\square$

<a id="grid"></a>

## 二　目标行的第一谐波

沿用[§12.155](3-12-common-cut.md#model)的 $s_j=2j-1/2$。定义
$$
\lambda_j=T/s_j,\qquad \rho_j=\lambda_j^2/T,\qquad
\mathcal J_T=\{j:28\le\rho_j\le32\},\qquad A_0=2/\pi^2 .
\tag{4}
$$
取目标行 $j$ 的首位字符 $i=i(j)$。写 $c_{n,i,h}=\mathbb E[\chi_i v_{n,2,h}]$。令 $\ell_{n,i}$ 为将角区间分成四段后，标记每段对应输入字的 $\chi_i$ 值所得的函数。由[§12.156 式 (1)](3-12-common-tail.md#tails)，
$$
c_{n,i,h}=\frac1{\pi\mathrm i h}\int_0^1\ell_{n,i}(v)\cos(\pi h v)\,dv .
\tag{5}
$$
$\mathrm i$ 表示虚数单位。三种符号排列在忽略总变号后为 <code>++--</code>、<code>+-+-</code> 与 <code>+--+</code>。第一种在目标行出现，所以 $|c_{j,i,1}|=A_0$。对任意行、任一字符及 $h\ge1$，
$$
 |c_{n,i,h}|/A_0\le\eta_h/h^2,\qquad
(\eta_0,\ldots,\eta_7)=(0,1,2,1+\sqrt2,0,1+\sqrt2,2,1),
\quad\eta_{h+8}=\eta_h .
\tag{6}
$$
这是因为将 (5) 分段积分后，分子依次为 $\sin(\pi h/2)$、$\sin(\pi h/4)-\sin(\pi h/2)+\sin(3\pi h/4)$ 及 $\sin(\pi h/4)-\sin(3\pi h/4)$，取最大绝对值即得。每四个对齐行的 $c_{n,i,h}$ 之和为零，见[§12.152 式 (2)](3-12-grouped-local.md#local)。

**定理 12.392（算术速度的其余响应）。** 对所有允许的逐位置表，
$$
\limsup_{T\to\infty}\ \max_{j\in\mathcal J_T}
\frac{|\mathcal L_{\lambda_j}(P^0_{i(j)})-c_{j,i(j),1}|}{A_0}
<0.505 .
\tag{7}
$$

**证明第一步，化成等距频率。** 由引理 12.390，可先只取有限多个正阶。对固定 $h$，令 $n=hj+k$。对有界的整数 $k$，
$$
hT/s_n-\lambda_j=-\frac{2\rho_j}{h}\left(k+\frac{h-1}{4}\right)+o_h(1).
\tag{8}
$$
在 $t\in[1,2]$ 上 $\sqrt{(Tt/s_n)^2-\nu^2}-Tt/s_n=o_h(1)$，因此高度积分由 (1) 在 (8) 右端的值给出，误差趋零。按[§12.156 末的局部估计](3-12-common-tail.md#near)，可以将 $k$ 放至整条整数轴，误差先随 $T$ 再随偏移截断趋零。行系数可以随 $T$ 变化。以下只用它们的模界和四行和为零的性质。第 $h=1,k=0$ 项就是 (7) 中减去的项。

**第二步，低阶和中阶。** 记 $y_h=h/(2a\cdot28)$。对 $1\le h\le31$，去掉目标项后的权绝对值和至多为
$$
C_h=
\begin{cases}
\mathbf1_{h>1}+y_h^2/3,&h\equiv1\bmod4,\\
2y_h^2,&h\equiv2\bmod4,\\
y_h^2,&h\equiv3\bmod4,\\
0,&4\mid h\quad\text{（此时系数为零）}.
\end{cases}
\tag{9}
$$
这里最后一行只约定不计无贡献的阶。其余三行分别用整数点去掉零、四分之一平移格、半整数格上的倒平方和 $\pi^2/3,2\pi^2,\pi^2$，再用 $|\sin|\le1$。整格保留的单个零频率至多贡献一。

对 $32\le h\le2048$，$a(2\rho_j/h)\le1$，由 (3) 直接取上界 $y_h$。因此两段除以 $A_0$ 后的总贡献分别至多
$$
\sum_{h=1}^{31}\frac{\eta_h C_h}{h^2}<0.204,\qquad
\sum_{h=32}^{2048}\frac{\eta_h y_h}{h^2}<0.206 .
\tag{10}
$$

**第三步，用四行相消估计显式尾项。** 对固定 $h>2048$，在每四行末系数的部分和归零，段内部分和的模至多 $2 A_0\eta_h/h^2$。将有限块以外系数延拓为零，沿 (8) 的等距点分部求和。由于 $F$ 总变差不超过四十，归一后此阶至多 $80\eta_h/h^2$。从 $2049$ 到任意固定 $H$ 的总损失小于
$$
80\cdot 2.415/2048<0.095 .
\tag{11}
$$
最后让 $H\to\infty$，引理 12.390 留下的 $O(1/H)$ 消失。此处没有将该引理的未知常数代入 $H=2048$。合并 (10)–(11) 即得 (7)。[有理数复算程序](../examples/henon_common_bounds.py)用 $1+\sqrt2<2.415$ 核对上述三个界。$\square$

[§12.156　两重截断](3-12-common-tail.md#tails) · [§12.158　速度与角度的相关](3-12-common-drift.md#drift) · [§11.32　分项读数](3-11-common.md#budget)
