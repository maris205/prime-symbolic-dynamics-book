# 第十二章 §12.59　两个不同速度接成一圈以后

[上一节](3-12-mixed-boundary.md#operator)规定一次返回把两个速度通道互换，两次返回积累相位 $\theta$。沿着这条路径看，波在第一段走得慢，在第二段走得快。可以用走完全程的时间定义一个平均速度。它在多大精度上能代替两段实际的介质？下面先给出精确的特征方程，再证明一个对全部振荡次数同时有效的误差界。

<a id="equation"></a>

## 一　两段传递矩阵

本节取[§12.51](3-12-graph-operator.md#operator)的速度列 $s_j=j+O(1)$。只看第一阶符号奇分量。固定 $c,\varepsilon>0$、$0<\theta<\pi$，先取 $B=0$。对第 $n$ 组，记
$$
\begin{aligned}
a=s_{2n-1},\qquad b=s_{2n},\qquad
m_n=\frac{2}{1/a+1/b},\qquad d_n=\frac{b-a}{a+b},\\
x=\frac{\omega}{2\pi\sqrt\varepsilon},\qquad
z=\frac{\pi x}{m_n},\qquad \beta=\frac{\theta}{\pi}.
\end{aligned}
\tag{1}
$$
于是 $m_n/a=1+d_n$，$m_n/b=1-d_n$。由 $s_j=j+O(1)$ 得 $m_n=2n+O(1)$、$d_n=O(1/n)$。

把归一化的 $w=S f$ 的两个分量按先后顺序接成 $[0,2]$ 上的函数 $u$。用 $t$ 表示接合后的位置。令 $\rho_d(t)$ 在 $0<t<1$ 取 $(1+d)^2$，在 $1<t<2$ 取 $(1-d)^2$。取 $d=d_n$，问题变成
$$
\begin{aligned}
-u''+cu&=z^2\rho_d u,\\
u(2)&=e^{i\theta}u(0),\qquad u'(2)=e^{i\theta}u'(0).
\end{aligned}
\tag{2}
$$
在 $t=1$，$u,u'$ 均连续。这直接来自两次使用 $U_\theta(z_1,z_2)=(z_2,e^{i\theta}z_1)$，一次用于端值，一次用于端导。原范数平方在这一组成为 $m_n^{-2}\int_0^2 \rho_d|u|^2\,dt$。

定义 $C(v)=\cos\sqrt v$、$J(v)=\sin(\sqrt v)/\sqrt v$。两者按幂级数延伸，$J(0)=1$，$v<0$ 时分别为 $\cosh\sqrt{-v}$、$\sinh(\sqrt{-v})/\sqrt{-v}$。记
$$
v_\pm=z^2(1\pm d)^2-c,\qquad
P(v)=\begin{pmatrix} C(v)&J(v)\\ -vJ(v)& C(v)\end{pmatrix}.
$$

**命题 12.179（两段的精确特征方程）。** 一组内的全部正频率由下式给出，每个正根在组内只计一次。
$$
\boxed{\quad
C(v_+)C(v_-)-\frac{v_++v_-}{2}J(v_+)J(v_-)=\cos\theta .
\quad}
\tag{3}
$$
若 $v_\pm>0$，置 $k_\pm=\sqrt{v_\pm}$，则 (3) 等价于
$$
\cos(k_++k_-)
-\frac{(k_+-k_-)^2}{2k_+k_-}\sin k_+\sin k_-
=\cos\theta .
\tag{4}
$$

**证明。** 一段长度一的演化将列向量 $(u,u')^{\mathsf T}$ 左乘 $P(v)$。全程矩阵 $M=P(v_-)P(v_+)$ 的行列式为一，故
$$
\det(M-e^{i\theta}I)=e^{i\theta}(2\cos\theta-\operatorname{Tr}M).
$$
方程 (2) 有非零解当且仅当这个行列式为零。相乘取迹即得 (3)，再用余弦加法公式得 (4)。关于周期方程的传递矩阵与 Floquet 判别式，可参看 [Teschl《常微分方程与动力系统》](https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf#page=187)。在某一段的波数接近零时可直接用 (3)。

在根处，$M$ 的两个本征值 $e^{i\theta},e^{-i\theta}$ 不同，因此满足 (2) 的初值空间为一维。自伴性保证相应谱重数为一。还可验证特征方程本身的根也是简单的。若行列式对 $z$ 的导数为零，取 $A=M-e^{i\theta}I$ 及非零 $p\in\ker A$，则 $M'p$ 属于 $A$ 的像。事实上将 $A$ 以固定可逆行列变换化成 $\operatorname{diag}(1,0)$，行列式导数为零恰表示变换后的导数矩阵右下元为零。于是可选 $p_1$ 使 $Ap_1=-M'p$。在该根 $z$ 处，以初值 $p+\eta p_1$ 解参数 $z+\eta$ 的方程，再对 $\eta$ 求导。导数 $V$ 满足相同的接合与返回条件，且
$$
(-\partial_t^2+c-z^2\rho_d)V=2z\rho_d u .
$$
左端与 $u$ 的内积由分部积分为零，右端给出 $2z\int_0^2\rho_d|u|^2\,dt>0$，矛盾。不同组之间仍可有重数。$\square$

[独立 Lean 文件](../lean/MixedReturn.lean)验证了两段初值的消元、整数矩阵的行列式与迹恒等式，以及 $\theta=\pi/2$ 时的整数矩阵判据。这些代数检验不涉及微分方程的解析估计。

<a id="compare"></a>

## 二　调和平均能控制全部振荡次数

令两段的速度都等于 $m_n$，即在 (2) 中取 $d=0$。这时 $u(t)=e^{i(\pi l+\theta/2)t}$，得到参考频率
$$
h_l=|\pi l+\theta/2|,\qquad Z_l=\sqrt{c+h_l^2},\qquad
x^0_{n,l}=\frac{m_n Z_l}{\pi}
=\frac{m_n}{2}\sqrt{(2l+\beta)^2+4c/\pi^2},\qquad l\in\mathbb Z .
\tag{5}
$$
按从小到大的次序，编号依次为 $0,-1,1,-2,2,\ldots$。实际频率也按组内同一次序标记。

**定理 12.180（逐支一致比较）。** 设 $s_j>0$ 非降且 $s_j=j+O(1)$。对固定 $0<\theta<\pi$ 和 $B\ge0$，组内计重数的实际频率 $x_{n,l}(B)$ 满足
$$
\boxed{\qquad
\sup_{l\in\mathbb Z}|x_{n,l}(B)-x^0_{n,l}|\le C/n
\qquad(n\ge1).
\qquad}
\tag{6}
$$
常数可依赖速度列与固定参数。对充分大的 $n$，自由情形 $B=0$ 的右端可取为 $C m_n d_n^2$。

**证明第一步，控制两段的相位和。** 暂取 $B=0$。在第 $n$ 组内固定 $m_n$，将 $d$ 从零连续变到 $d_n$。记 (2) 对应的正根为 $z_l(d)$。变分商为
$$
\frac{\int_0^2 (|u'|^2+c|u|^2)\,dt}
     {\int_0^2\rho_d |u|^2\,dt},
\qquad u\in H^1([0,2]),\quad u(2)=e^{i\theta}u(0).
$$
型域固定。密度之比在参数接近时一致趋于一，故极小极大原理给出逐支连续性，并有
$$
\frac{Z_l}{1+|d|}\le z_l(d)\le\frac{Z_l}{1-|d|}.
\tag{7}
$$
因 $Z_l\ge\sqrt{c+\theta^2/4}>\sqrt c$，可选仅依赖 $c,\theta$ 的 $d_0>0$，使 $|d|\le d_0$ 时，在任一根 $z=z_l(d)$ 处都有
$$
k(r)=\sqrt{z^2(1+r)^2-c}\ \ge c_0 z
\qquad(|r|\le |d|)
$$
其中 $c_0>0$。这保证下文的估计同时覆盖最低支和任意高的谱支。求导得到
$$
k'(r)=\frac{z^2(1+r)}{k(r)}=O(z),\qquad
k''(r)=-\frac{cz^2}{k(r)^3}=O(1/z).
$$
写 $h=\sqrt{z^2-c}$，则
$$
k(d)+k(-d)=2h+O(d^2/z),\qquad
\frac{(k(d)-k(-d))^2}{2k(d)k(-d)}=O(d^2).
$$
代入 (4) 可得 $|\cos(2h)-\cos\theta|\le C_1 d^2$。即使两段的单独相位差很大，相位和的一次项仍精确相消。

**第二步，保持编号并处理少数低组。** 在非负实轴上，$\cos(2h)-\cos\theta$ 的零点为 $h_l$，相邻间隔至少为 $\min(\theta,\pi-\theta)$，各点导数的绝对值为 $2\sin\theta$。由周期性及零点附近的线性下界，$h$ 距某个 $h_l$ 至多为 $C_2 d^2$。缩小 $d_0$ 使这些邻域互不相交，由 (7) 后的连续编号可知，每一支只会落在其起始点的邻域内。因此
$$
|z_l(d)-Z_l|\le |h-h_l|\le C_2 d^2 .
$$
对 $d_n\le d_0$ 的各组乘回 $m_n/\pi$，得到所需估计。

尚余有限多组。将两个区间完全断开，各自取 Dirichlet 或 Neumann 端点。原型域包含断开后的 Dirichlet 型域，且包含在断开后的 Neumann 型域内。故在阈值 $x$ 下，原组计数夹在这两种计数之间。每段速度 $s$ 对应的 Dirichlet 计数为
$\lfloor\sqrt{\max((x/s)^2-c/\pi^2,0)}\rfloor$，Neumann 计数只可能再增加一个常数模。因此
$$
N_n(x)=x/a+x/b+O_c(1)=2x/m_n+O_c(1).
$$
参考组也满足同式。按序反演给出两列频率在该组内相差 $O_c(m_n)$，与振荡次数无关。由于组数有限，可增大 (6) 的常数覆盖它们。

**第三步，加回位置势。** 势在两段上分别为 $Bt$ 和 $B(t-1)$，都在 $[0,B]$ 内。按原能量作极小极大比较，
$$
0\le x_{n,l}(B)^2-x_{n,l}(0)^2\le B/(4\pi^2\varepsilon).
$$
自由频率由 (7) 至少为常数倍的 $m_n$。除以两频率之和，增加量为 $O(1/n)$。$\square$

这里要求扭角固定在开区间内。若 $\theta=\pi$，余弦在参考根处导数为零，第二步只能直接得到 $O(|d|)$ 的相位误差。不能把 (6) 的常数对端点作一致延拓。

<a id="shift"></a>

## 三　平均速度遗漏了哪一项

先看最低频率。对 $B=0$，在变分商中使用 $u(t)=e^{i\theta t/2}$，得到
$$
x_{n,0}(0)\le \frac{x^0_{n,0}}{\sqrt{1+d_n^2}}<x^0_{n,0}
\qquad (a\ne b).
\tag{8}
$$
所以即使全程的平均速度完全相同，改变速度差也会影响谱。

再固定一个编号 $l$。由 (3) 的对称性和根的简单性，$z_l(d)$ 在零附近为偶解析函数。在 $z$ 固定、$h=\sqrt{z^2-c}$ 接近 $h_l$ 时，(4) 左侧展开为
$$
\cos(2h)+d^2\left(\frac{cz^2}{h^3}\sin(2h)
-\frac{2z^4}{h^4}\sin^2 h\right)+O_l(d^4).
$$
利用 $\partial_z\cos(2h)=-2z\sin(2h)/h$，得到
$$
x_{n,l}(0)=x^0_{n,l}
\left[1+\frac{d_n^2}{2h_l^2}
\left(c-\frac{Z_l^2}{h_l}\tan h_l\right)+O_l(d_n^4)\right].
\tag{9}
$$
最低支 $h_0=\theta/2$，有 $\tan h_0>h_0$，括号中二次项的系数小于 $-1/2$。下一支 $h_{-1}=\pi-\theta/2$，此时 $\tan h_{-1}<0$，二次项的系数为正。两支向相反方向移动。因而在固定 $c,\theta$ 下，把同一个速度乘到所有参考谐波上，无法同时恢复这两支。式 (9) 的余项只针对固定编号。累加全部频率时应使用 (6)。

[§12.58　混合返回的定义域](3-12-mixed-boundary.md#operator) · [§12.60　计数与带权和](3-12-mixed-trace.md#count)
