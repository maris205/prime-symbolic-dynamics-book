# 第十二章 §12.16　递增筛的两个扩张率如何靠拢

把 $3,5,7,11,\ldots$ 依次乘进旧轮。在邻对日程 $u=1$ 下，从 $3$ 到 $17$，两相位的扩张率差逐层换号，加入 $19$ 时却没有换号。[整数区间证书](3-11-primorial-checks.md#signs) 排除了严格交替律。本节证明一个不依赖符号猜测的结论。在 $u=1$ 时，两条轨道的扩张率有同一个非零的一阶修正，而它们的差小于幸存密度的任意固定次幂。

<a id="rates"></a>

## 一　整轮量和每步量

令 $M=M_z$，$\rho=\rho_z$，取 [§10.11](3-10-henon-splitting.md#scaled) 的邻对或常数日程。固定 $u\in[\sqrt{60/61},1]$。以第零格读 $A$ 为正初相位，以读 $B$ 为负初相位。令
$$
\chi_z^\pm=\frac{\log L_\pm(M,u)}{2M},\qquad
D_z=\chi_z^+-\chi_z^-,\qquad \bar\chi_z=\frac{\chi_z^++\chi_z^-}{2}.
\tag{1}
$$
此处下标 $z$ 指筛深，已经将所有不超过 $z$ 的奇素数加入。令 $\chi_\emptyset$ 为全零词的每原步扩张率。此时 $a=6/u^2$，负不动点和扩张率分别为
$$
x_\emptyset=\frac{-1-\sqrt{1+a}}a,\qquad
\chi_\emptyset=\operatorname{arcosh}(1+\sqrt{1+a}).
\tag{2}
$$
这由 $ax^2+2x-1=0$ 及行列式一直接得到。

**定理 12.41（共同一阶项与相位差上界）。** 对上述两种日程有同一个连续系数 $c(u)$，并且
$$
\begin{aligned}
\chi_z^\pm&=\chi_\emptyset+c(u)\rho_z+O(\rho_z^2),\\
|D_z|&\ll \frac1{\sqrt z\log z}=o(\rho_z^m)\qquad\text{对每个固定 }m>0 .
\end{aligned}
\tag{3}
$$
误差对上述参数带一致。特别在 $u=1$，
$$
-0.448053775030771<c(1)<-0.448053775030769 .
\tag{4}
$$
第一行的一阶系数在 $u=1$ 非零，故每个扩张率偏离全零背景的量级确为 $\rho_z$。第二行是上界，没有给出匹配的下界。乘回 $2M$ 后不能由此推出 $L_+/L_-\to1$，也不能推出两个整轮乘子之差趋零。

<a id="layers"></a>

## 二　把实轨道分解为越来越长的有限词

为避免用一个很长的窗口承担全部误差，取偶数 $n\ge0$，$k=n+2$。按 [§12.13 式 (5)](3-12-henon-local.md#slope) 迭代 $n$ 次。在第 $1+n/2$ 组，对其两原步的 $\log |g_j^{(n)}|$ 求和，正、负初相位的两种值记为 $P_n^+(w),P_n^-(w)$。置
$$
G_n=P_n^+-P_n^-,\qquad H_n=(P_n^++P_n^-)/2 .
$$
真实导数每原步还需减 $\log u$。这个公共项只在最后算平均扩张率时补入。取 $w^\circ$ 为 $w$ 去首尾后的词。定义
$$
\begin{aligned}
F_0&=G_0=0,\qquad J_0=H_0,\\
F_n(w)&=G_n(w)-(-1)^{w_0}G_{n-2}(w^\circ),\\
J_n(w)&=H_n(w)-H_{n-2}(w^\circ)\qquad(n\ge2).
\end{aligned}
\tag{5}
$$
内词的中心仍是原中心，入口却晚了一格。只有相位差需要乘 $(-1)^{w_0}$。漏掉这个因子，后面的相消就不成立。

**引理 12.42（可求和的分解）。** 令 $q=30/59$。对偶数 $n\ge2$，
$$
F_n(0^k)=0,\qquad
\|F_n\|_\infty\le\frac{45}{11}(q^n+q^{n-2}),\qquad
\|J_n\|_\infty\le\frac{45}{22}(q^n+q^{n-2}).
\tag{6}
$$
令 $\langle J\rangle_z=M^{-1}\sum_{t\bmod M}J(W_t)$，$S_z$ 如 [§12.15](3-12-primorial-cancellation.md#bound)，则
$$
D_z=\frac12\sum_{n\ {\rm even}\ge0} S_z(F_n),\qquad
\bar\chi_z=-\log u+\frac12\sum_{n\ {\rm even}\ge0}\langle J_n\rangle_z .
\tag{7}
$$

**证明。** 将有限块在两端补零，按同一初相位延拓。两种深度都在逼近同一组两原步的真实扩张。引理 12.32 的误差按原步和相位相加即得 (6)。在全零块上两种初相位的输出相同。整轮求和时，$e(t)(-1)^{b(t)}=e(t+1)$，故 (5) 的内词项平移一格后正好消去前一深度。取极限，按每组两步除二，得到 (7)。$\square$

**证明定理 12.41 的第二行。** 在 (7) 第一式中，对 $n\le 4\log z$ 的项应用定理 12.38 第二式。由 (6)，$\sum_n(n+3)^4\|F_n\|_\infty$ 一致有界。剩余尾项为 $O(q^{4\log z})$，小于所需误差。由 Mertens 乘积 $\rho_z\sim2e^{-\gamma}/\log z$ 即得最后的比较。$\square$

<a id="common"></a>

## 三　一个孤立幸存点的贡献

对 $k$ 位词函数 $J$，记 $\delta_i$ 为只在第 $i$ 位取一的词。若 $w$ 中至多一个一，则
$$
J(w)=J(0^k)+\sum_{i<k}w_i\big(J(\delta_i)-J(0^k)\big).
$$
一般情形两边差的绝对值至多 $2(k+1)\|J\|_\infty$。两点距为 $d>0$ 时，CRT 给出共同幸存率至多 $\rho_z^2\prod_{q\mid d,\,q\mid M} q/(q-1)\le d\rho_z^2$。所以一个 $k$ 格块有两次以上幸存的概率为 $O(k^3\rho_z^2)$。

**证明定理 12.41 的第一行。** 将上式逐层用于 $J_n$。全零项给出 (2)。每一位置的幸存率都是 $\rho_z$，因此
$$
c(u)=\frac12\sum_{n\ {\rm even}\ge0}
\sum_{i=0}^{n+1}\big(J_n(\delta_i)-J_n(0^{n+2})\big).
\tag{8}
$$
余项由 $\rho_z^2\sum_n O((n+3)^4\|J_n\|_\infty)$ 控制。所有级数一致收敛，有限项连续。在只有一个一的块中，从不会同时有相邻两个一，故两种日程的 $c(u)$ 相同。得到平均扩张率的展开，再用已证的相位差界即得两条各自的展开。

将 (8) 截至偶数 $n$，中间项相消，所得值就是 $\frac12\sum_i(H_n(\delta_i)-H_n(0^{n+2}))$。由 (6) 尾项不超过
$$
\frac{45}{22}q^n(1+q^2)
\left(\frac{n+4}{1-q^2}+\frac{2q^2}{(1-q^2)^2}\right).
\tag{9}
$$
取 $u=1,n=60$，用[整数区间程序](../examples/henon_single_defect.py)得到包含完整尾项的区间 $[-0.448053775030770364,-0.448053775030769295]$，证得 (4)。$\square$

<a id="renormalize"></a>

## 四　哪些量具有确定的尺度倍率

以 [§6.18 的每组允许词熵](2-6-henon-sieve.md#entropy) $h_z=\rho_z\log2$ 为尺度。由 (3)，
$$
\lim_{z\to\infty}\frac{\chi_z^\pm-\chi_\emptyset}{h_z}=\frac{c(u)}{\log2},
\qquad \frac{D_z}{h_z^m}\longrightarrow0\quad(m>0).
\tag{10}
$$
分母是整套允许词的熵，分子则在两条饱和轨道上测量。每条单独周期轨道的熵仍为零。

**推论 12.43（跨尺度的扩张率）。** 对固定 $\alpha>1$ 和 $c(u)\ne0$ 的参数，特别是 $u=1$，
$$
\lim_{z\to\infty}
\frac{\chi_{z^\alpha}^\pm-\chi_\emptyset}
{\chi_z^\pm-\chi_\emptyset}=\frac1\alpha .
\tag{11}
$$
因为 $\rho_{z^\alpha}/\rho_z\to1/\alpha$。这正是[筛层稀疏化](3-10-primorial-spectrum.md#thin)在同一尺度上的保留率。

式 (11) 说明两条轨道共同偏离背景的部分如何重标。若先相减，共同项消失，不能把 (11) 的倍率转给 $D_z$。在相邻筛层 $z\to p$ 上，$\rho_z/p$ 已远小于 (3) 第一行的误差。要算出逐素数增量，可以回到一次加筛的精确更新。

<a id="one-step"></a>

## 五　逐个素数的重整化关系

**定理 12.44（共同扩张率的单步递推）。** 设 $p$ 是大于 $z$ 的第一个素数。则
$$
\begin{aligned}
\bar\chi_p-\bar\chi_z
&=-\frac{c(u)\rho_z}{p}+O\left(\frac{\rho_z^2}{p}\right),\\
\bar\chi_p-\chi_\emptyset
&=\left(1-\frac1p\right)(\bar\chi_z-\chi_\emptyset)
+O\left(\frac{\rho_z^2}{p}\right).
\end{aligned}
\tag{12}
$$
在 $u=1$，平均扩张率自某层以后每次加筛都严格上升，趋向 $\chi_\emptyset$。

**证明。** 对 $k\le p$ 的词函数 $J$，由[定理 12.31 的普通计数式](3-12-henon-local.md#local)，
$$
p\big(\langle J\rangle_p-\langle J\rangle_z\big)
=\left\langle\sum_{i:w_i=1}(J(w^{(i)})-J(w))\right\rangle_z .
$$
在至多一次幸存的块上，内和正好是 $\sum_i w_i(J(0^k)-J(\delta_i))$。其余块上替换误差至多 $4k\|J\|_\infty$，发生率为 $O(k^3\rho_z^2)$。取 $J=J_n$，对 $n\le p-3$ 求和，由 (6) 与 (8) 得到第一式的主项和误差。余下的几何尾项以及 (8) 被截去的尾项均为 $O(pq^{p-3})$，远小于 $\rho_z^2/p$。用 (3) 代入第一式即得第二式，最后用 (4) 判号。$\square$

这一单步结论属于两相位平均。对单条轨道，还要加上 $\pm(D_p-D_z)/2$。目前扩张率差的现有上界大于 (12) 的单步主项，故不能由平均值的单调性推出单条轨道也最终单调。

[§12.17　自然整数轴上的有符号间隙](3-12-natural-henon-gaps.md) · [§11.10　七层筛轮与单点系数证书](3-11-primorial-checks.md#signs)

[§12.18　移动窗口的临界尺度](3-12-pair-scale.md#observable) · [§12.24　下一素数与乘子差的联合极限](3-12-next-prime-limit.md#step)
