# 第十二章 §12.207　从取整谐波到格点对偶波

用[§12.206 的记号](3-12-joint-scale.md#setup)。先固定 $H,K$，取 $N/H\le X=X_B\le HN$ 和 $1\le k\le K$。以下 $h=h_B$。设 $p=\alpha/(1-\alpha)<1$，则 $h\asymp_H N^p$。

<a id="main"></a>

## 一　对偶展开

令 $j\ge1$，$d=kj$，定义
$$
u_0=k\sqrt{ct/d},\qquad
\chi_{B,k,d}(t)=\mathbf1_{\{X\le Nu_0<2X\}},\qquad
\theta=\frac{c k^2 h^2}{d N^2 t}.
\tag{1}
$$
对 $0\le\theta\le1/10$，令 $v$ 为 $v^2\sqrt{1-\theta v^2}=1$ 在 $[1,6/5]$ 中的根。左端在该区间严格递增，端值夹住一。记
$$
P(\theta)=v+\frac{\sqrt{1-\theta v^2}}{v},\qquad
\Delta_{B,k,d}=N\sqrt{cdt}\,(P(\theta)-2).
\tag{2}
$$
为在无穷级数中统一记号，$\theta>1/10$ 时约定 $\Delta=0$。每个固定 $d$ 的活跃项在 $R$ 充分大时都落在第一种情形。

**引理 12.471（等振幅的因数分解）。** 在 $L^2([1,2],dt)$ 中有
$$
\boxed{\displaystyle
\frac{S_{B,k}}{\sqrt N}=
 \frac{(ct)^{1/4}}{\sqrt2}
 \sum_{j\ge1}\frac{(-1)^j\chi_{B,k,d}(t)}{d^{3/4}}\,
 \operatorname{Im} e\!\left(2N\sqrt{cdt}+\frac18+\Delta_{B,k,d}\right)
 +o_{H,K}(1),\qquad d=kj .}
\tag{3}
$$
在截断范围内，求和只有有界多个非零项。特别地，给定 $d$，不同的分解 $d=kj$ 经取整系数 $1/k$ 归一化后，首振幅完全相等。

<a id="grid"></a>

## 二　实际调和速度决定半格符号

**证明第一步。** 写 $n=X+i$，组内整数从 $hn-1$ 到 $h(n+1)-2$。在算术中点展开倒数，一次项平均为零，故
$$
v_i/h=n+\kappa_h+O(1/X),\qquad \kappa_h=\tfrac12-\frac{3}{2h}.
\tag{4}
$$
在此尺度，对 $v_i/h$ 求导，正弦相位导数为 $O_{H,K}(1)$。所以把所有 $v_i/h$ 换成 $n+\kappa_h$ 后，整和改变 $O_{H,K}(1)=o(\sqrt N)$。保留 $\kappa_h$ 到求和变换之后，避免把 $O(1/h)$ 逐组累加。

**第二步。** 为避开移动端点，先以固定小 $\delta>0$ 将权重换成光滑函数 $W((n+\kappa_h)/X)$。取 $W$ 支于 $(1,2)$，在 $[1+\delta,2-\delta]$ 等于一，且 $0\le W\le1$。原权重和新权重只在 $O(\delta X+L+1)$ 个位置可能不同，$L=o(X)$ 是端段长度。[早期差频的两次分部积分](3-12-near-early.md#early)对任意系数给出
$$
\int_1^2\left|\sum_i a_i e(k z_i/2)\right|^2dt\ll_{H,K}\sum_i |a_i|^2 .
\tag{5}
$$
确实，光滑扩大窗后，模方矩阵的非对角项至多为 $C_{H,K}|i-i'|^{-2}$。应用 (5) 后再做 (4) 的替换，归一化误差至多为 $O_{H,K}(\sqrt\delta)+o(1)$。

<a id="stationary"></a>

## 三　驻点位置、相位与振幅

**第三步。** 取 $u=(n+\kappa_h)/N$，$\varepsilon=h^2/N^2$。对正指数作 Poisson 求和，取虚部前的归一化表达式是
$$
\frac{\sqrt N}{k}\sum_{j\in\mathbb Z} e(-j\kappa_h)
 \int W(Nu/X)e\big(N\Phi_j(u)\big)\,du,\qquad
\Phi_j(u)=ck\sqrt{t^2/u^2-\varepsilon}+ju .
\tag{6}
$$
这里把 Fourier 指标改写为 $-j$。该公式可将光滑紧支的格点函数周期化后在 $\kappa_h$ 处展开得到。大 $|j|$ 时，$|\Phi_j'|\gg |j|$，分部两次给积分上界 $O_{H,K,\delta}(N^{-2}j^{-2})$。非正 $j$ 的有限余项也无驻点，贡献趋零。

对余下的正 $j$，极限相位 $ckt/u+ju$ 的驻点为 $u_0$，二阶导数为 $2j/u_0$。实际驻点方程为
$$
u^2\sqrt{1-\varepsilon u^2/t^2}=ckt/j .
$$
在支撑附近，二阶导数有正下界，驻点为 $u_*=u_0v$，代入得
$\Phi_j(u_*)=\sqrt{cdt}\,P(\theta)$。驻相公式给出积分的主项
$$
\frac{W(Nu_*/X)}{\sqrt{N\Phi_j''(u_*)}}\,
 e\big(N\Phi_j(u_*)+1/8\big) .
\tag{7}
$$
对这里的有限参数族，余项一致为 $O_{H,K,\delta}(N^{-1})$。具体地，可在一个包含支撑和有限个极限驻点的固定正紧区间上计算。离开驻点邻域用一次分部积分。邻域内以
$\operatorname{sgn}(u-u_*)\sqrt{2(\Phi_j(u)-\Phi_j(u_*))}$
为坐标。新振幅减去其零点值乘固定光滑截断后，余项可提出一个新坐标因子，再分部一次。常数部分用 $\int_{\mathbb R}e(Nx^2/2)\,dx=e(1/8)/\sqrt N$，可从带正高斯阻尼的积分取极限。驻点在支撑外时振幅取零。这也说明为何端点附近先用光滑权重。

最后 $e(-j\kappa_h)=(-1)^j+o(1)$，而
$$
\frac1k\sqrt{\frac{u_0}{2j}}=\frac{(ct)^{1/4}}{\sqrt2\,d^{3/4}} .
$$
在振幅中以 $u_0$ 代替 $u_*$ 只损失 $o_{H,K,\delta}(1)$。由于 $u_0$ 随 $t$ 严格递增且在所取范围内导数有正下界，$W(Nu_0/X)$ 与 (1) 的指示函数只在长 $O_{H,K}(\delta)$ 的集合内不同。先令 $R\to\infty$，再令 $\delta\downarrow0$ 得 (3)。$\square$

<a id="width"></a>

## 四　宽度修正在哪个指数上开始起作用

由驻点方程，$P(0)=2$，$P'(0)=-1/2$。对固定 $d$ 和活跃的 $B$，
$$
\Delta_{B,k,d}=
-\frac{c^{3/2}k^2 h_B^2}{2\sqrt{dt}\,N}
 +O_d(h_B^4/N^3).
\tag{8}
$$
余项也适用于至多两次 $t$ 导数。第一项尺度为 $N^{2p-1}$。因此 $\alpha<1/3$ 时修正消失，$\alpha=1/3$ 时保留有限相位，$\alpha>1/3$ 时会产生快速振荡。最后一种情形即使余项本身也会增长，它相对首项仍趋零，实际计算应使用 (2)。

[§12.206　三种频率](3-12-joint-scale.md#labels) · [§12.208　全谱方差](3-12-joint-energy.md#main)
