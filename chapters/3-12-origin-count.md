# 第十二章 §12.46　固定算子的计数余项上界

[定理 12.120](3-12-crt-counting.md#global)对任意成对速度给出了 $O(\sqrt T)$ 余项。那里对每个取整误差都取了绝对值。现在固定全层共享环境，把每个距离的取整相位放回去。重复命中越多，已经确定的编码区间通常越短。利用不同区间的实际宽度，可以省下接近三个对数因子。

<a id="saving"></a>

## 一　固定起点的两项公式

仍记 $X=T/(2\pi\sqrt\varepsilon)$，$r_k=\sqrt{k^2+c/\pi^2}$，$k$ 取正奇数。记 $\Delta(c)=2\sum_k(r_k^{-1}-k^{-1})$，第一阶符号奇空间的正频率按重数计。

**定理 12.149（全层共享的确定性上界）。** 对固定 $\varepsilon,c>0$、$B\ge0$，全层共享反周期模型在每一个兼容环境中均满足
$$
\boxed{\quad
N(T)=X\big(\log X+2\gamma+\log2+\Delta(c)-1\big)
+O_{\varepsilon,c,B}\left(
\sqrt X\left(\frac{\log\log X}{\log X}\right)^3\right).
\quad}
\tag{1}
$$
该界对环境一致，特别包括 $t=0$。它仍远大于对数余项。[下一节](3-12-origin-resonance.md#omega)给出不能把余项压到对数阶的独立理由。

先证所需的取整估计。下文只考虑充分大的 $X$，写
$$
W=\sqrt X,\qquad R=\log X,\qquad
z=\exp\!\left(\frac{R}{1000\log R}\right).
\tag{2}
$$
将[§12.45 式 (9)–(10)](3-12-origin-code.md#mean)中的左端 $u_z(n)$、宽度 $\ell_z(n)$ 和三点权重 $\beta_{n,z}$ 用作有限输入，定义 $v_z(1+v_z)=\beta_{n,z}u_z(n)$，$v_z\ge0$。对 $d=2n-1$、$e=d+1$，令
$$
F_{1,z}=\tfrac12(1+X/d+\eta_d v_z),\qquad
F_{2,z}=\tfrac12(1+X/e-\eta_d v_z),\qquad
\eta_d=X/(de).
\tag{3}
$$

<a id="phase"></a>

## 二　有限算术信息下的相位平均

每层指定至多五个特殊余类
$$
d\equiv0,\ -1,\ -1/2,\ H_q,\ H_q-1\pmod q .
\tag{4}
$$
前三个决定三点因子，后两个决定命中位，重合时只列一次。这里的三点公式见[上一节式 (5)](3-12-origin-code.md#collision)。记录 $d$ 落入哪个特殊类或其余类，就能确定 (3) 中的 $v_z$ 和宽度。把这些记录统称为标签，模三和模五直接记录整个余类。记 $\mathbb E_z$ 为按各层独立均匀余类计算的平均，它只是求和工具。

**引理 12.150（带标签的取整与短弧估计）。** 令 $W/R^4\le D\le WR^4$，在 $[D,2D)$ 的任一子区间中对奇数 $d$ 求和，项数记为 $m$。给定任意仅依赖标签的权重 $0\le A\le1$，对 $F=F_{1,z}$ 或 $F_{2,z}$ 有
$$
\begin{aligned}
\sum_d A&=m\mathbb E_z A+O(DR^{-40}),\\
\sum_d A\big(\tfrac12-\{F\}\big)&=O(DR^{-18}),\\
\sum_d A\,\mathbf1_{\{\|F\|\le\delta\}}
&\ll D\big(\delta\,\mathbb E_z A+R^{-18}\big)
\qquad(0\le\delta\le1).
\end{aligned}
\tag{5}
$$
$\|\cdot\|$ 表示到整数的距离。误差不依赖所选权重和孔位。

**证明。** 沿用[引理 12.142 的容斥展开](3-12-shared-asymptotic.md#asymptotic)，这里需要核对增大 $z$ 后的误差。先固定模 $15$ 的类。对 $q\ge7$，给每个特殊类一个标签。把实际出现的标签集记作 $J_0$。对任意绝对值不超过一的函数 $G(d,J_0)$，用
$$
G(d,J_0)=\sum_{J\subseteq J_0}\sum_{K\subseteq J}(-1)^{|J|-|K|}G(d,K)
$$
展开。$G(d,K)$ 的非算术变量 $d$ 保留，算术记录只打开 $K$ 中的特殊类。固定相容的 $J$，条件 $J\subseteq J_0$ 限制到一条等差数列。

只保留 $|J|\le l=\lceil100\log R\rceil$。令 $k=l+1$，$r=|J_0|$。截断误差逐行至多为 $2\cdot3^k\binom rk$，因为 $r\ge k$ 时 $\binom ri\le\binom rk\binom ki$ 对 $i<k$ 成立。由每层至多五个特殊余类和中国剩余定理，
$$
\sum_d\binom rk
\le C D\frac{(5\sum_{q\le z}1/q)^k}{k!}+(5z)^k .
\tag{6}
$$
整轮期望中只需第一项除去 $CD$ 的部分。由[素数的 Mertens 乘积](1-2-wheel-and-window.md)，$\sum_{q\le z}1/q\le\log\log z+O(1)\le\log R+O(1)$。乘上 $3^k$ 后，第一项由 $k!\ge(k/\mathrm e)^k$ 至多为 $D(15\mathrm e/100+o(1))^{100\log R}=O(DR^{-80})$，这里 $\mathrm e$ 是自然对数的底。第二项以及所有保留项拆开后的项数都至多为 $X^{0.11}$，因为 $(15z)^k=X^{0.1+o(1)}$。步长也不超过 $X^{0.11}$。对 $G=A$ 逐条级数计数，整轮密度就是相应的级数密度，每项误差至多一，得到第一式，误差实际为 $O(DR^{-80})$。

对 $G=A\exp(2\pi i hF)$，$1\le h\le R^{44}$，展开后单项中的 $v_z$ 是常数。在 $d\asymp D$ 上，相位二阶导数与 $\lambda=hX/D^3$ 同阶，来自 $X/(2d)$ 或 $X/(2e)$ 的一项占主导。步长 $b\le X^{0.11}$ 使二阶导数乘 $b^2$，仍趋于零。[§12.42 式 (8) 的证明](3-12-shared-full.md#survivors)给每条数列的指数和上界
$$
O\left((D/b+1)b\sqrt\lambda+\frac1{b\sqrt\lambda}\right)
\ll X^{1/4+o(1)}.
$$
乘以项数后仍为 $o(DR^{-80})$，加回截断误差得到
$$
\left|\sum_d A\exp(2\pi i hF)\right|\ll DR^{-80}.
\tag{7}
$$

最后取 $H=\lfloor R^{44}\rfloor$。核 $K_H(x)=H^{-1}|\sum_{j=0}^{H-1}\exp(2\pi i jx)|^2$ 积分为一，各 Fourier 系数至多一，在 $\|x\|\le1/(2H)$ 上至少为常数倍的 $H$。用 (7) 及第一式估计任意平移后的核平均，得每条长 $1/H$ 的弧上权重和 $\ll D(\mathbb E_z A+R^{-36})/H$。覆盖整条短弧即得第三式。

将 $1/2-\{x\}$ 与 $K_H$ 卷积。卷积结果均值为零，按 (7) 求和得 $O(DR^{-36})$。距整数超过 $R^{-20}$ 时，卷积误差为 $O(R^{-20}+R^{20}/H)$，这是分别对 $\|x\|\le R^{-20}$ 用线性变化、对其余部分用 $K_H(x)\ll1/(H\|x\|^2)$ 得到的。余下邻域用第三式即可，故第二式也成立。$\square$

<a id="width"></a>

## 三　真实前缀宽度为什么带来三次幂

**证明定理 12.149。** 先去掉 $By$。在上述二倍区间上，由[上一节式 (10)](3-12-origin-code.md#mean)的素因子尾界，$|\beta_n-\beta_{n,z}|\ll R/z$，因为 $d(d+1)(2d+1)$ 至多有 $O(R)$ 个不同素因子。故真实速度对应的取整相位
$$
F_j=\frac{1+\sqrt{(X/s_{n,j})^2-c/\pi^2}}2
$$
与 (3) 相差至多
$$
|F_j-F_{j,z}|\ll \frac{X}{D^2}\ell_z(n)+R^{-40}.
\tag{8}
$$
这里 $X/D^2\le R^8$，根号修正为 $O_c(D/X)$，都已计入。

将宽度按二倍分组，低于 $R^{-50}$ 的归为一组，共 $O(\log R)$ 组。对每组在 (5) 取 $A$ 为组指标。若宽度的组上端为 $u$，由 (8)，两个锯齿函数值的差至多为常数倍的 $\min(1,Xu/D^2+R^{-40})$ 加上距整数在同样大小以内的指标。利用 (5) 的三式并对各组合并，得
$$
\left|\sum_{d\asymp D}\big(\tfrac12-\{F_j\}\big)\right|
\ll D\,\mathbb E_z\min(1,X\ell_z/D^2)+O(DR^{-16}).
\tag{9}
$$
最后一小组用 $Xu/D^2\le R^{-42}$ 即可。子区间同样成立。

对每个固定 $\ell$，几何求和给出 $\sum_D\min(D,X\ell/D)\ll\sqrt{X\ell}$，其中 $D$ 按二倍递增。再按整轮字长求平均。每个字出现概率就是对应长度，因此
$$
\mathbb E_z\sqrt{\ell_z}
=\sum_{\text{字}}\ell_z^{3/2}
=p(z)^{3/2}\prod_{3\le q\le z}\left(1+\left(\frac2{q-2}\right)^{3/2}\right)
\ll(\log z)^{-3}.
\tag{10}
$$
这里和[定理 12.144](3-12-shared-asymptotic.md#asymptotic)出现了同一个区间长度的 $3/2$ 次矩。本节用它估计固定环境中的取整误差，§12.44 用它计算随机环境中的平均条件方差。

**合并双曲线两侧。** 令 $J$ 为不超过 $WR^4$ 的最大偶数，$K=X/J$。按支的原整数编号 $l$ 记速度为 $s_l$。对 $l\le J$，沿用 (8) 之前定义的 $F_j$，[每支的自由计数](3-12-crt-fluctuations.md#variance)为
$$
2\lfloor F_j\rfloor=X/s_l+2(1/2-\{F_j\})+O_c(l/X).
$$
$d<W/R^4$ 直接计 $O(W/R^4)$ 的取整误差。其余用 (9)–(10)，再用倒速度和守恒。前 $J$ 支合计
$$
X(\log J+\gamma)+O\big(W(\log z)^{-3}+X/J+J^2/X\big).
$$
对 $l>J$，因 $s_l=l+O(1)$ 且 $s_l>J$，固定 $r_k\le K$ 有 $X/r_k-J+O(1)$ 个合格速度，$r_k>K$ 不贡献。由[奇数倒数和公式](3-12-return-counting.md#count)得
$$
2\sum_{r_k\le K}\big(X/r_k-J+O(1)\big)
=X(\log K+\gamma+\log2+\Delta(c)-1)+O_c(J+K).
$$
这里单独保留 $O(J)$ 会丢掉节省。为消去它，令 $m$ 为 $r_k\le K$ 的正奇数个数，用真实端点 $2m=K+O_c(1)$。由中点求和或调和数展开
$$
2\sum_{r_k\le K}r_k^{-1}
=\log(2m)+\gamma+\log2+\Delta(c)+O_c(K^{-2}).
$$
事实上 $2H_{2m}-H_m$ 的一次倒数项正好消掉，曲率修正的尾部为 $O_c(K^{-2})$。又 $X\log(2m/K)-J(2m-K)=O_c(X/K^2)$。所以尾部总误差实为 $O_c(X/K^2+K)$。代入 (2) 即得 (1)。加势时用 $N^0(\sqrt{T^2-B})\le N(T)\le N^0(T)$，主式只变动 $O((\log T)/T)$。$\square$

[§12.45　沿距离的均值](3-12-origin-code.md#mean) · [§12.47　双向四次根下界](3-12-origin-resonance.md#omega)
