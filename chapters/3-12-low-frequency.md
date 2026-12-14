# 第十二章 §12.21　窗端项与两相位扩张差的低频功率谱

[§12.19](3-12-pair-limit.md#law) 的常数 $V$ 是长窗波动的极限方差。本节给出它的第二种读法。对整轮每一格的对数扩张差作离散 Fourier 变换，放大零频附近的频带，得到密度为 $V/(2\pi)$ 的平坦谱。先把一个可精确写出的差分项分离出来，就能看清哪一种放大仍会留下曲率。

以下仍用 [§12.18 式 (1)](3-12-pair-scale.md#observable) 的 $r_z(t),X_{z,H},D_{z,H}$。令 $M=M_z,\rho=\rho_z$，$\mathbb E$ 表示在全轮上均匀移动起点 $T$。假定 $H\to\infty$，$H\le z^{1-\varepsilon}$，其中 $0<\varepsilon<1$ 固定。

<a id="boundary"></a>

## 一　孤立点给出一个精确差分

令 $w_z(t)=e_t b_M(t)$，$f(j)=\lim_{n\to\infty} f_n(j)$ 为[引理 12.48](3-12-pair-scale.md#single) 的单个正号相对于全负背景的对数响应。置
$$
h_l=\tfrac12 f(2l-1),\quad A_z(t)=\sum_{l\in\mathbb Z} h_l w_z(t-l),\quad
B_0=\sum_l h_l,\qquad C_{\rm end}=2\sum_l h_l^2 .
\tag{1}
$$
$w_z$ 按整轮作周期延拓。写 $\Delta A_z(t)=A_z(t+1)-A_z(t)$，并令
$$
r_z^\circ=r_z-\Delta A_z,\qquad
B_{z,H}=A_z(T+H)-A_z(T),\qquad X^\circ_{z,H}=X_{z,H}-B_{z,H}.
\tag{2}
$$

**引理 12.62（端点系数）。** 式 (1) 绝对收敛，且 $B_0<0$、$C_{\rm end}>0$。在 §12.18 式 (8) 的逐层分解中，所有单点项对第 $t$ 格读数的总贡献恰为 $\Delta A_z(t)$。因而删去它们不改变全轮平均。

**证明。** 令 $q=30/59$。由[引理 12.32](3-12-henon-local.md#slope)，
$|f(j)-f_n(j)|\le(45/22)q^n$。取 $n=|j|-1$，由有限传播得 $|f(j)|\le(45/22)q^{|j|-1}$，这里 $j\ne0$。固定中心格 $t$，合并到偶数深度 $n$ 的单点项。由引理 12.48 的逐项公式与入口换算，它们之和是
$$
\frac12\sum_{s\in\mathbb Z}w_z(s)
\big(f_n(2(t-s)+1)-f_n(2(t-s)-1)\big).
$$
两项的支集都落在所读块内。内词的贡献在相邻深度相消，且 $O((n+1)q^n)$ 的近似误差趋于零。取极限得到所述差分。

再判定符号。在单个正号的轨道上写 $a_j=|y_j|$，全负背景相应的值为 $a_*$，$g_*=u\exp\chi_\emptyset$。由 $6(\sup a_j)^2\le1+2u\sup a_j$ 得 $a_j\le a_*$。由 [§12.16 式 (2)](3-12-primorial-multipliers.md#rates)，整个参数带上 $g_*>7$。对 $j\ne0$ 有 $g_j>0$。由盒界 $y_0\ge1/3$，$y_2\ge-5/8$，得 $y_1^2\le31/144$，故 $g_1\le\sqrt{31}+1<g_*$。对 $j\le-1$ 或 $j\ge2$，
$$
g_*-g_j=12(a_*-a_j)+\frac{u^2}{g_*g_{j-1}}(g_*-g_{j-1}).
$$
递推系数非负且一致小于一。负半轴从负无穷迭代，正半轴从 $j=1$ 开始，得到所有 $j\ne0$ 都有 $g_j\le g_*$。故各 $h_l\le0$ 且 $h_1<0$，两个结论均成立。$\square$

<a id="moments"></a>

## 二　两个量级同时出现的二阶矩

**定理 12.63（任意增长窗的能量）。** 在本节范围内，即使 $H\rho^2\to0$，仍有
$$
\begin{aligned}
\mathbb E (X^\circ_{z,H})^2&=H\rho^2(V+o(1)),\\
\mathbb E X_{z,H}^2&=VH\rho^2+C_{\rm end}\rho+o(H\rho^2+\rho).
\end{aligned}
\tag{3}
$$
第二行是相对于两个尺度之和的误差界。当 $H\rho\to\infty$ 时，它不分辨次阶的 $\rho$ 项。

**证明第一行。** 由引理 12.62，在[定理 12.51](3-12-pair-scale.md#reduce)的证明中先逐层去掉单点项。此时移动边界的非零项至少需要两处幸存。相距 $d\le k$ 的两点同时幸存的概率至多 $k\rho^2$，故各层边界的二范数代价可由 $O(k^4\|F_n\|_\infty\rho)$ 控制。由同一截断和余项估计，对任意 $1\le L\le z^{1-\varepsilon}$ 有
$$
\begin{aligned}
\|X^\circ_{z,L}-Y_{z,L}^{(D)}\|_2
&\ll_\varepsilon \rho+\sqrt{L\rho^3}+\sqrt L\,\rho\eta_D+z^{-1},\\
\mathbb E|X^\circ_{z,L}|&\ll L\rho^2,\qquad
\mathbb E (X^\circ_{z,L})^2\ll_\varepsilon L\rho^2 .
\end{aligned}
\tag{4}
$$
一范数界直接对每层减去单点后的读数求和，二阶上界可在第一式取空截断 $D=0$。$Y^{(D)}$ 与 $\eta_D$ 均沿用 §12.18 的定义。

若 $H\rho^2$ 有正下界，用 §12.19 的证明及 (4)。若 $H\rho^2\to0$，固定 $D$ 展开 $\mathbb E(Y_{z,H}^{(D)})^2$。相同边的对角项为
$\sum_{d\le D} K_d^2(H-d)_+\rho^2\sigma_z(d)$。两条不同边共端点的总贡献绝对值为 $O_D(H\rho^3)$，无公共端点时为 $O_D(H^2\rho^4)$。这里直接用[引理 12.55](3-12-pair-limit.md#isolate)证明中分量数分别为一和二的放置估计，保留各自的幂次，无需假设 $H\rho^2$ 有下界。两项均为 $o(H\rho^2)$。在 (4) 中除以 $\sqrt H\,\rho$，先令 $z\to\infty$ 再令 $D\to\infty$。任意序列均可按 $H\rho^2$ 的子列极限归入这些情形，得第一行。

**证明第二行。** 对固定 $l$ 有 $\mathbb E w_z(T-l)^2=\rho$。将 (1) 截在 $|l|\le J$，不同位置的共同幸存率为 $O_J(\rho^2)$。被截尾部的二范数至多为 $\sqrt\rho\sum_{|l|>J}|h_l|$，所以 $\mathbb E A_z(T)^2/\rho\to\sum h_l^2$。若 $H\rho\to\infty$，由 $\|B_{z,H}\|_2=O(\sqrt\rho)$ 和第一行即得结论。

只需再看 $H\rho=O(1)$。固定 $J$，两端截断支持最终分开。由 CRT 和 Mertens 乘积，任意两处通过率至多为 $\rho^2\prod_{p\mid d}p/(p-1)\ll\rho^2\log(2+d)$，其中 $d$ 是两处的正距离。两端之间 $d\le H+2J$，故交叉项为 $o_J(\rho)$。再令 $J\to\infty$ 得 $\mathbb E B_{z,H}^2=C_{\rm end}\rho+o(\rho)$。

最后估计 $\mathbb E X^\circ_{z,H}B_{z,H}$。先在 (4) 取固定 $D$，对端点取固定 $J$。点对的一端和端点读数的位置重合时只有 $O_{D,J}(1)$ 项，代价 $O_{D,J}(\rho^2)$。三点互异时，按引理 12.55 中的局部因子界，总代价至多为 $O_{D,J}(H\rho^3(\log(H+2))^C)=o(\rho)$。由 Cauchy–Schwarz 和 (4)，两处截断带来的误差除以 $\rho$ 后上极限至多为常数乘 $\eta_D+\sum_{|l|>J}|h_l|$。放大 $D,J$ 得到交叉项为 $o(\rho)$。$\square$

一个例子是 $H=\lfloor\rho^{-3/2}\rfloor$，此时 $H\rho\to\infty$ 而 $H\rho^2\to0$。$X/(\sqrt H\,\rho)$ 依概率趋零，二阶矩却趋于 $V$。极少数恰好撞上近距离点对的窗口承担了这部分二阶矩。

<a id="fejer"></a>

## 三　全轮的一个确定性读数

对任意实周期序列 $v$，取中心指标 $|m|\le(M-1)/2$，记
$$
\theta_m=2\pi m/M,\qquad \widehat v_m=M^{-1}\sum_{t=0}^{M-1}v(t)e^{-it\theta_m},\qquad
F_H(\theta)=H^{-1}\left|\sum_{j=0}^{H-1}e^{ij\theta}\right|^2 .
$$

**推论 12.64（Fejér 平均）。** 若 $H\rho\to s\in[0,\infty]$，则
$$
\sum_m\frac{|\widehat r_{z,m}|^2}{\rho^2}F_H(\theta_m)
=\frac{\mathbb E X_{z,H}^2}{H\rho^2}
\longrightarrow
\begin{cases}
V,&s=\infty,\\
V+C_{\rm end}/s,&0<s<\infty,\\
+\infty,&s=0 .
\end{cases}
\tag{5}
$$
换用 $r_z^\circ$，三种情形都趋于 $V$。两式去掉 $m=0$ 后结论不变。

**证明。** 有限 Fourier 反演、Parseval 恒等式与 (3) 给出前两项结论。差分的零频系数为零，故两种序列的零频系数均为 $D_z$。[定理 12.41](3-12-primorial-multipliers.md#rates) 给 $H D_z^2/\rho^2=O(H/z)=o(1)$。$\square$

<a id="low"></a>

## 四　放大一段频带

若只看 (5)，还不能区分靠近零点的功率与核函数旁瓣带入的功率。以下对任何固定的有界频段给出极限。定义
$$
\nu_{z,H}(v)=\frac{H}{\rho^2}\sum_m|\widehat v_m|^2\,\delta_{H\theta_m}.
\tag{6}
$$
记 $\xrightarrow{v}$ 为对紧支撑连续函数的模糊收敛。这里的极限一般有无穷总质量。

**定理 12.65（低频谱与第二个临界尺度）。** 对修正后的读数，在本节全部窗长范围内有
$$
\nu_{z,H}(r_z^\circ)\ \xrightarrow{v}\ V\,\frac{d\xi}{2\pi}.
\tag{7}
$$
对原读数，若 $H^2\rho\to\eta\in(0,\infty]$，则
$$
\boxed{\qquad
\nu_{z,H}(r_z)\ \xrightarrow{v}\
\left(V+\frac{B_0^2}{\eta}\xi^2\right)\frac{d\xi}{2\pi}.
\qquad}
\tag{8}
$$
约定 $1/\infty=0$。若 $H^2\rho\to0$，则 $H^2\rho\,\nu_{z,H}(r_z)\xrightarrow{v} B_0^2\xi^2\,d\xi/(2\pi)$。以上极限均可用于任意固定有界区间的质量。

**证明第一步，两个序列的局部谱界。** 写 $\nu^\circ=\nu_{z,H}(r_z^\circ)$，另定义
$$
\mu=\frac H\rho\sum_m|\widehat w_{z,m}|^2\delta_{H\theta_m},\qquad
\omega=\frac{H}{\rho^{3/2}}\sum_m\widehat r^\circ_{z,m}\overline{\widehat w_{z,m}}\,\delta_{H\theta_m}.
$$
令 $S_L v=\sum_{j=0}^{L-1}v(T+j)$。幸存点的符号交替，故 $|S_Lw_z|\le1$，其平方是窗内幸存数为奇数的指示量。于是
$$
\mathbb E|S_Lw_z|^2\le L\rho,\qquad
\mathbb E|S_Lw_z|^2=L\rho+O(L^2\rho^2).
\tag{9}
$$
后一误差由幸存数的二阶下降阶乘矩控制。事实上
$\sum_{d\le L}\sigma_z(d)\le\sum_{d\le L}\prod_{p\mid d}(1+1/(p-1))\ll L$，
将乘积展开后对倍数计数，常数可取 $\prod_p(1+1/(p(p-1)))$。

对 $R\ge0$ 取 $L=\max(1,\lfloor H/(1+R)\rfloor)$。在 $|H\theta_m|\le R$ 上，长度 $L$ 的指数和的模至少为常数乘 $L$。由 Parseval、(4)、(9) 和 Cauchy–Schwarz，
$$
\nu^\circ([-R,R])+\mu([-R,R])+|\omega|([-R,R])\ll_\varepsilon1+R.
\tag{10}
$$
$|\omega|$ 表示全变差。故任一序列均可抽取三者同时模糊收敛的子列，记极限为 $\nu_*,\mu_*,\omega_*$。例如在逐个有界区间上对可数稠密的连续测试函数作对角抽取，再用 (10) 延拓。

**第二步，恢复平坦谱。** 固定 $s>0$，取 $L=\lfloor sH\rfloor$。必要时把窗长假设中的 $\varepsilon$ 换成 $\varepsilon/2$。置
$$
Q_s(\xi)=\left|\int_0^s e^{ix\xi}\,dx\right|^2
=\frac{2-2\cos(s\xi)}{\xi^2},\qquad Q_s(0)=s^2.
$$
离散核 $H^{-2}|\sum_{j<L}e^{ij\xi/H}|^2$ 在紧集上一致趋于 $Q_s$，在 $|\xi|\le\pi H$ 上至多为 $C_s/(1+\xi^2)$。由 (10) 对二进环带求和，$|\xi|>R$ 的积分为 $O_s(1/R)$。用 (3) 第一行及 Parseval 得
$$
\int Q_s\,d\nu_*=V|s|.
\tag{11}
$$
对负 $s$ 按偶性延拓。若 $H\rho\to0$，由 (9) 同样有 $\int Q_s\,d\mu_*=|s|$。

为说明 (11) 唯一确定这个偶测度，取关于 $t$ 的二阶差分
$$
Q_{t+s}+Q_{t-s}-2Q_t=2\cos(t\xi)Q_s.
$$
故有限偶测度 $Q_s\nu_*$ 的 Fourier 变换为 $V(s-|t|)_+$。它与 $Q_s(\xi)V\,d\xi/(2\pi)$ 的变换相同，后一式由 $[0,s]$ 指示函数的自相关直接得到。由有限测度 Fourier 变换的唯一性，两者相等。取 $s=1,\sqrt2$，两核没有公共零点，得到 (7)。同理在 $H\rho\to0$ 时有 $\mu_*=d\xi/(2\pi)$。

**第三步，交叉谱消失。** 将 $S_Lr_z^\circ$ 的起点平移 $\lfloor tH\rfloor$ 格，另一窗保持不动。由 (4) 与 $|S_L w_z|\le1$，乘积均值的模至多为 $O(L\rho^2)$。除以 $H\rho^{3/2}$，利用同样的尾部界，得到
$$
\int e^{it\xi}Q_s(\xi)\,d\omega_*(\xi)=0\qquad(t\in\mathbb R).
$$
这里保留了复指数，未假定交叉谱为偶测度。再取两个无公共零点的核，得 $\omega_*=0$。

**第四步，放回单点差分。** 令 $\widehat h(\theta)=\sum_l h_l e^{-il\theta}$。由 (1)–(2)，
$$
\widehat r_{z,m}=\widehat r^\circ_{z,m}
+(e^{i\theta_m}-1)\widehat h(\theta_m)\widehat w_{z,m}.
$$
在 (6) 的尺度上，置 $b_H(\xi)=(e^{i\xi/H}-1)\widehat h(\xi/H)/\sqrt\rho$，则
$$
\nu_{z,H}(r_z)=\nu^\circ+|b_H|^2\mu+2\operatorname{Re}(\overline{b_H}\,\omega).
$$
紧集上 $H\sqrt\rho\,b_H(\xi)\to i B_0\xi$ 一致成立。若 $H^2\rho\to\infty$，直接用 (10)。若 $H^2\rho$ 有界，则 $H\rho\to0$，可用第二步的 $\mu_*$。结合第三步，得到 (8) 与最后一个极限。所有子列极限相同，且极限密度连续，故固定有界区间的端点不影响结论。$\square$

<a id="scales"></a>

## 五　为什么三个临界窗长不冲突

| 窗长 $H$ 的量级 | 所问的问题 | 两项如何相遇 |
|---|---|---|
| $\rho^{-1/2}$ | 零频附近固定放大频带的形状 | 差分项带来的二次曲率与平坦谱同阶 |
| $\rho^{-1}$ | 矩形窗和的二阶矩 | 两端孤立点能量与窗内点对能量同阶 |
| $\rho^{-2}$ | 窗内差值的分布 | 固定间距点对开始以有限正强度出现 |

例如取 $H\sim\rho^{-1}$，(8) 的局部谱已经平坦，(5) 仍比 $V$ 多 $C_{\rm end}$。原因是模糊收敛只控制有界的放大频带，未修正的矩形窗还收集了更远的功率。再取 $H\sim\rho^{-2}$，局部谱仍相同，分布却由[定理 12.52](3-12-pair-limit.md#law)保留了全部跳幅。仅凭二阶谱不能辨认该分布是否高斯。

定理 12.65 提供了一个不需抽样的整轮极限。它使用所有靠近零频的频率，单独的零频项在此尺度上趋零。两相位整轮返回乘子之比的渐近、自然素数轴上有符号间隙的抵消、以及希尔伯特–波利亚问题中的自伴谱，仍需各自独立的论证。

[§12.22　同一起点跨筛层的更新](3-12-coupled-sieves.md) · [§11.11　系数、数值比较与复算](3-11-pair-scaling.md) · [§12.20　归一化分布的扰动谱](3-12-fluctuation-spectrum.md) · [§10.12　入口相位的柯西谱](3-10-primorial-spectrum.md#spectrum)
