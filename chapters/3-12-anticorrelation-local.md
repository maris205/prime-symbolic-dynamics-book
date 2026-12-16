# 第十二章 §12.72　哪些计数波动必须由别的组抵消

[分层选角](3-12-deterministic-quarter.md#quarter)把全谱计数误差压到了四次根乘对数的尺度。现在把阈值写成 $x=N^2u$，让 $u$ 在 $(1,2)$ 内变化。只看组号在 $N$ 附近的一小段，无论怎样预先挑选返回角，这一段都留下至少为 $\sqrt N$ 量级的均方根误差。对[素数命中链](3-12-mixed-signal.md#labels)，同一结论还适用于从第一组开始的一整个前缀。若要让全谱误差小于四次根，余下的组必须怎样响应？

固定 $c,\varepsilon>0$、$B\ge0$，使用[两段交换返回](3-12-mixed-boundary.md#pair)。$\kappa=2\pi\sqrt\varepsilon$，实际频率的截点是 $\kappa x$。对第 $n$ 组取任意固定的 $\theta_n=\pi\beta_n\in(0,\pi)$。沿用[单组取整公式](3-12-deterministic-wheel.md#round)，记
$$
\nu=\sqrt c/\pi,\quad m_n=\frac{2}{1/s_{2n-1}+1/s_{2n}},\quad
L_n(x)=2\sqrt{\big((x/m_n)^2-\nu^2\big)_+}.
$$
对于有限组号集 $I$，令 $\mathcal N_I(\kappa x)$ 计入第一阶符号奇分量中属于这些组的正频率，按重数计。以连续角平均为基准，定义
$$
\begin{aligned}
D_I(x)&=\sum_{n\in I} L_n(x),\\
E_I^0(x)&=\sum_{n\in I}F(L_n(x),\beta_n),\\
E_I(x)&=\mathcal N_I(\kappa x)-D_I(x).
\end{aligned}
\tag{1}
$$
第一种误差使用参考频率，第二种使用实际频率。固定 $w\in C_c^\infty((1,2))$，$w\ge0$ 且 $\int w=1$。下文的平均只在阈值变量 $u$ 上进行。记
$$
\langle f,g\rangle_w=\int w(u)f(u)\overline{g(u)}\,du,\qquad
\|f\|_w^2=\langle f,f\rangle_w,\qquad
\mathrm e(v)=\exp(2\pi i v).
$$

<a id="local"></a>

## 一　短段上的普遍下界

**定理 12.211（短段计数的均方下界）。** 设速度满足[§12.51 式 (7)](3-12-graph-operator.md#operator)。存在 $\delta_0>0$，对每个固定的 $0<\delta\le\delta_0$，令
$$
I_N=[N,(1+\delta)N]\cap\mathbb N.
$$
则当正整数 $N\to\infty$ 时，
$$
\boxed{\quad
\|E_{I_N}^0(N^2\,\cdot)\|_w^2\gg_{\delta,w}N,\qquad
\|E_{I_N}(N^2\,\cdot)\|_w^2\gg_{\delta,w}N .
\quad}
\tag{2}
$$
常数可依赖固定模型，一致于全部角度列。参考计数部分只用到 $m_n>0$ 和 $m_n=2n+O(1)$，允许速度重复。

**证明第一步，取整误差的谐波。** 先取一个辅助权 $\chi\ge0$，积分为一，光滑且紧支于 $\{u\in(1,2):w(u)>0\}$。取这样的内支撑，是为了最后能把谱线向两侧平移。由[速度估计](3-12-graph-operator.md#operator)有 $s_j=j+O(1)$，故可固定 $A\ge1$ 使 $|m_n-2n|\le A$。

下面的展开也供第二节使用。对 $1\le n\le2N$，$1\le u\le2$，令
$$
\lambda_n=\frac{N^2}{m_n},\qquad
z_n(u)=\frac{L_n(N^2u)}2=\lambda_n u+r_n(u),\qquad
r_n(u)=-\frac{\nu^2}{\lambda_n u+\sqrt{(\lambda_n u)^2-\nu^2}} .
\tag{3}
$$
当 $N$ 充分大，$\lambda_n\gg N$，根号内严格为正。分母提出 $\lambda_n$ 后，其余因子及倒数的各阶导数一致有界，所以 $\|r_n\|_{C^p([1,2])}\ll_p 1/\lambda_n$ 对每个固定 $p$ 成立。

写 $\psi(t)=1/2-\{t\}$。由两个地板函数，
$$
F(2z,\beta_n)=\psi(z+\beta_n/2)+\psi(z-\beta_n/2)
=\sum_{k\ne0}c_{n,k}\,\mathrm e(kz),\qquad
c_{n,k}=\frac{\cos(k\theta_n)}{\pi i k}.
\tag{4}
$$
末式在连续点按 Fejér 平均理解。事实上 $\psi$ 的非零 Fourier 系数由分部积分给出 $1/(2\pi i k)$，常数项为零。截到 $|k|<J$ 并乘 $1-|k|/J$ 等于与核
$$
K_J(v)=\frac1J\left|\sum_{a=0}^{J-1}\mathrm e(av)\right|^2
=1+2\sum_{h=1}^{J-1}(1-h/J)\cos(2\pi h v)
\tag{5}
$$
作周期卷积。此核非负、积分为一，离开整数的固定邻域后为 $O(1/J)$。卷积一致有界并在连续点收敛。每个 $z_n$ 严格递增，跳点的原像为零测集，故可先对有限和积分再取极限。

**第二步，分开各阶谐波。** 取整数 $H\ge2$，稍后定其大小。限制 $\delta\le1/(8H)$。若 $n,j\in I_N$、$1\le h<H$、$k\ne0,h$，当 $N$ 充分大时，
$$
|k\lambda_n-h\lambda_j|
=\lambda_n|k-hm_n/m_j|
\gg N|k-h| .
$$
这里 $h|m_n/m_j-1|<1/2$。令 $\Phi(u)=kz_n(u)-h\lambda_j u$。由 (3)，$\Phi/(N|k-h|)$ 的一阶导数绝对值有正下界，至四阶的导数一致有界，常数可依赖 $H$。特别是 $k$ 很大时也成立，因为 $|k|/|k-h|\le1+H$。用 $\mathrm e(\Phi)=(2\pi i\Phi')^{-1}(\mathrm e(\Phi))'$ 分部积分三次，得
$$
\left|\int\chi(u)\mathrm e(kz_n(u)-h\lambda_j u)\,du\right|
\ll_{H,\chi}(N|k-h|)^{-3}.
\tag{6}
$$
因此所有异阶项乘上 (4) 中的系数后，对固定 $n,j,h$ 合计 $O_{H,\chi}(N^{-3})$。

同阶 $k=h$ 时，先把 $\mathrm e(hr_n)$ 换为一。由于 $\chi(\mathrm e(hr_n)-1)$ 的 $C^2$ 范数是 $O_{H,\chi}(1/N)$，直接估计或分部积分两次，误差至多为
$$
\frac{C_{H,\chi}}{N}(1+|\lambda_n-\lambda_j|)^{-2}.
\tag{7}
$$
当 $|n-j|>2A$ 时，
$$
|\lambda_n-\lambda_j|=\frac{N^2|m_n-m_j|}{m_nm_j}\gg |n-j|.
\tag{8}
$$
所以 (7) 对全部 $n,j$ 相加只花 $O_{H,\chi}(1)$。余下的至多 $4A+1$ 个近邻是按每个固定 $j$ 来数的，在这些位置上无须假设间距。

**第三步，用非负核控制近邻。** 令 $a_h=1-h/H$，构造有限测试和
$$
P(u)=\sum_{j\in I_N}\sum_{h=1}^{H-1}
h^2a_h c_{j,h}\,\mathrm e(h\lambda_j u).
$$
固定 $h$ 展开平方后，由 $\left|\int\chi(u)\mathrm e(vu)\,du\right|\ll_\chi (1+|v|)^{-2}$ 和 (8)，每个 $j$ 对应的绝对行和有界。再对有限个 $h$ 用 Cauchy–Schwarz，得 $\|P\|_\chi^2\ll_{H,\chi} |I_N|$。由 (4)、(6)、(7)，
$$
\begin{aligned}
\pi^2\operatorname{Re}\langle E^0_{I_N}(N^2\,\cdot),P\rangle_\chi
&=\sum_{n,j\in I_N} B_{nj}+O_{H,\chi}(1),\\
B_{nj}&=\int\chi(u)\sum_{h=1}^{H-1}a_h
\cos(h\theta_n)\cos(h\theta_j)
\cos\big(2\pi h(\lambda_n-\lambda_j)u\big)\,du .
\end{aligned}
\tag{9}
$$
测试和中的 $h^2$ 抵掉了两个 Fourier 系数的分母。由 (5)，任意 $t$ 都有 $\sum_{h=1}^{H-1}a_h\cos(ht)\ge-1/2$。把三个余弦的乘积写成四个余弦的平均，得 $B_{nj}\ge-1/2$，即使两个速度完全重合也成立。对角上用 $\cos^2 t=(1+\cos(2t))/2$ 和 $\sum a_h=(H-1)/2$，得
$$
B_{jj}\ge H/4-1/2 .
$$
对远邻 $|n-j|>2A$，先对 $u$ 积分再用 (8)，
$$
|B_{nj}|\ll_\chi\sum_{h=1}^{H-1}(h|n-j|)^{-2}
\ll_\chi |n-j|^{-2}.
$$
最后一个常数独立于 $H$。这样每个 $j$ 的近邻损失与远邻损失之和有一个与 $H$ 无关的上界。先取 $H$ 充分大，使 $\sum_n B_{nj}\ge1$，再定 $\delta_0=1/(8H)$。由 (9) 和 Cauchy–Schwarz，
$$
\|E_{I_N}^0(N^2\,\cdot)\|_\chi^2\gg_{H,\chi}|I_N|\gg_\delta N .
\tag{10}
$$
因 $\chi\ll w$，这也给出 (2) 的第一项。

**第四步，换回实际频率。** [引理 12.194](3-12-mixed-vanishing.md#uniform)给出逐支一致位移界 $C$。故每个参考截点以下的频率都能在实际截点向右移 $C$ 后计入，反向同理。对 $I\subset[1,2N]$ 和 $x\in[N^2-C,2N^2+C]$，
$$
0\le D_I'(x)=\sum_{n\in I}\frac{2}{m_n}
\left(1-\frac{\nu^2m_n^2}{x^2}\right)^{-1/2}
\ll\sum_{n\in I}\frac1{m_n}.
$$
记右端求和为 $d_I$。对于 $x=N^2u$，$1\le u\le2$，存在固定常数 $C'$ 使
$$
E_I(x-C)-C'd_I\le E_I^0(x)\le E_I(x+C)+C'd_I .
$$
因此 $|E_I^0(x)|^2\ll |E_I(x-C)|^2+|E_I(x+C)|^2+d_I^2$。平移 $u$ 的距离仅为 $C/N^2$，在 $\chi$ 的支撑稍许扩张后 $w$ 仍有正下界。换元可得
$$
\|E_I^0(N^2\,\cdot)\|_\chi^2
\ll_{\chi,w}\|E_I(N^2\,\cdot)\|_w^2+d_I^2 .
\tag{11}
$$
对短段 $d_{I_N}=O(1)$，由 (10) 得 (2) 的第二项。$\square$

<a id="prefix"></a>

## 二　素数命中链上，整个前缀也有波动

在短段外加入更小的组号，会不会抵消刚才的波动？现在使用筛链速度的额外信息。前缀末端的第二谐波最可能与前面约一半组号处的第一谐波相撞。配对速度中的半整数位移给这两者留下了间隙。

**定理 12.212（筛链前缀的均方下界）。** 设速度来自[§12.61 式 (1)](3-12-mixed-signal.md#labels)的逐层常权素数链，也允许 $g=0$。存在 $\tau_0>0$，对任意固定的 $0<\tau\le\tau_0$，取
$$
R=\lfloor\tau N\rfloor,\qquad I_N=\{1,\ldots,R\}.
$$
则对全部返回角列一致有
$$
\boxed{\quad
\|E_{I_N}^0(N^2\,\cdot)\|_w^2\gg_{\tau,w} N,\qquad
\|E_{I_N}(N^2\,\cdot)\|_w^2\gg_{\tau,w} N .
\quad}
\tag{12}
$$

**证明第一步，前两阶的间距。** 在[引理 12.185 的证明](3-12-mixed-signal.md#shift)中，双边位移满足
$|\delta_l|\le |F(0)|\le \|L e_l\|^2/(1-\|L\|)$，其中 $L$ 是双边耦合矩阵，$F(0)$ 是该处的预解式二次型。每个步长至多对应两条边，$\|L\|<0.44$，故
$$
|\delta_l|\le\frac{2}{0.56}\sum_{r\ge3}r^{-4}
\le\frac{2}{0.56}\left(3^{-4}+\int_3^\infty t^{-4}\,dt\right)<0.089 .
$$
由[引理 12.184](3-12-mixed-signal.md#labels)中速度按整数标号的结论及调和平均与算术平均之差 $O(1/n)$，得到
$$
m_n=2n-\tfrac12+\eta_n,\qquad |\eta_n|\le0.09
\quad(n\text{ 充分大}).
\tag{13}
$$
$g=0$ 时也可直接从 $s_j=j$ 得到此式。

只在 $J_R=[4R/5,R]\cap\mathbb N$ 内取检测组号 $j$。对 $1\le n\le R$ 和 $h,k\in\{1,2\}$，若 $(n,k)\ne(j,h)$，则
$$
|k m_j-hm_n|\gg 1+|kj-hn|.
\tag{14}
$$
事实上对充分大的 $n,j$，左端是 $2(kj-hn)+(h-k)/2+k\eta_j-h\eta_n$ 的绝对值。同阶时 $kj-hn$ 是非零整数。异阶时半整数项的绝对值为 $1/2$，扰动至多 $0.27$，即使 $kj=hn$ 也至少留下 $0.23$。其余有限个小 $n$ 由 $j\to\infty$ 直接得到 (14)。因此
$$
|k\lambda_n-h\lambda_j|\gg\tau^{-2}(1+|kj-hn|).
\tag{15}
$$

**第二步，在前缀末端检测。** 固定第一节的 $\chi$，令 $0<\tau\le1$。对 $j\in J_R$、$h=1,2$，记
$$
A_{j,h}=\int\chi(u)E^0_{I_N}(N^2u)\mathrm e(-h\lambda_j u)\,du .
$$
用 (4) 展开。自身项 $(n,k)=(j,h)$ 由 (3) 给出 $c_{j,h}+O_\chi(R/N^2)$。其余的 $k=1,2$ 项，把 $\chi\,\mathrm e(kr_n)$ 当作 $C^2$ 范数一致有界的振幅，分部积分两次。由 (15)，这些项合计为
$$
O_\chi\left(\tau^4 \sum_{k=1,2}\sum_{n\le R}
(1+|kj-hn|)^{-2}\right)=O_\chi(\tau^4).
$$
对 $k\ge3$ 或 $k<0$，有 $0<hm_n/m_j\le 2.6$，因为对充分大的 $R$，该比值至多 $2(2R+O(1))/(8R/5+O(1))$。所以
$|k\lambda_n-h\lambda_j|\gg |k|\lambda_n$。将 (6) 中相位改除以 $|k|\lambda_n$，同样分部积分三次，得每项积分为 $O_\chi((|k|\lambda_n)^{-3})$。全部这些阶次和组号合计为 $O_\chi(R(R/N^2)^3)$。于是
$$
A_{j,h}=c_{j,h}+O_\chi(\tau^4)+o(1).
\tag{16}
$$
这里 $\tau^4$ 前的常数与 $\tau$ 无关，极限在固定 $\tau$ 后取。

对任意角度，
$$
\pi^2\big(|c_{j,1}|^2+|c_{j,2}|^2\big)
=\cos^2\theta_j+\tfrac14\cos^2(2\theta_j)
=\cos^4\theta_j+\tfrac14 .
\tag{17}
$$
故先取 $\tau_0$ 充分小，再取 $N$ 充分大，(16) 给出 $\sum_{j\in J_R,h=1,2}|A_{j,h}|^2\gg R$。为把这一界转回原函数，取
$$
P_*(u)=\sum_{j\in J_R}\sum_{h=1,2} A_{j,h}\,\mathrm e(h\lambda_j u).
$$
由 (15) 和 $\chi$ 的 Fourier 衰减，每个检测频率与全部检测频率的加权内积绝对值之和为 $O_\chi(1)$。展开 $\|P_*\|_\chi^2$，用 $2|ab|\le |a|^2+|b|^2$，得到
$$
\|P_*\|_\chi^2\ll_\chi\sum_{j,h}|A_{j,h}|^2,\qquad
\langle E_{I_N}^0(N^2\,\cdot),P_*\rangle_\chi=\sum_{j,h}|A_{j,h}|^2 .
$$
Cauchy–Schwarz 给出 $\|E_{I_N}^0(N^2\,\cdot)\|_\chi^2\gg R$。由 $\chi\ll w$ 及 (11)，这次 $d_{I_N}=O(\log N)$，仍有 $d_{I_N}^2=o(R)$，故两种计数都满足 (12)。$\square$

<a id="cancel"></a>

## 三　全谱若更平滑，补段必须怎样抵消

记全谱计数为 $\mathcal N(\kappa x)$，沿用[§12.66 式 (4)](3-12-deterministic-wheel.md#round)的主部
$$
M(x)=x\big(\log x+\gamma+\log(2/\nu)-1\big).
$$
选用上述任一定理中的 $I_N$，定义两个实函数
$$
\begin{aligned}
A_N(u)&=E_{I_N}(N^2u),\\
B_N(u)&=\mathcal N(\kappa N^2u)-\mathcal N_{I_N}(\kappa N^2u)
-\big(M(N^2u)-D_{I_N}(N^2u)\big).
\end{aligned}
$$
这样补段以全谱主部减去已取段的连续平均为基准，$A_N+B_N$ 正好等于全谱误差。

**推论（跨段抵消的必要条件）。** 若 $\|A_N+B_N\|_w=o(\sqrt N)$，特别是若 $\mathcal N(\kappa x)-M(x)=o(x^{1/4})$，则
$$
\frac{\|B_N\|_w}{\|A_N\|_w}\longrightarrow1,\qquad
\rho_N=\frac{\langle A_N,B_N\rangle_w}{\|A_N\|_w\|B_N\|_w}
\longrightarrow -1 .
\tag{18}
$$
事实上 $\|A_N\|_w\gg\sqrt N$，由反三角不等式先得到第一式，所以大 $N$ 时两个范数都非零。再用恒等式
$$
\|A_N+B_N\|_w^2=
(\|A_N\|_w-\|B_N\|_w)^2
+2\|A_N\|_w\|B_N\|_w(1+\rho_N)
$$
即得第二式。若沿某个子列 $\rho_N$ 与 $-1$ 保持正距离，沿该子列全谱均方根也至少为常数倍的 $\sqrt N$。这可由上式分 $\|B_N\|_w<\|A_N\|_w/2$ 和其余情形看出。

这里的 $\rho_N$ 是加权 $L^2$ 夹角的余弦。两段共用同一个阈值变量，没有再减去各自的窗口均值，也没有对角度引入独立抽样。定理 12.212 将筛链上的抵消要求推到了前缀外部，即 $n>R$ 的组。两项局部下界都允许这样的跨段抵消，全谱是否仍必有四次根波动尚待证明。

[§12.71　计数与交汇信号](3-12-deterministic-marked.md#marked) · [§12.73　筛法与反相关选角](3-12-anticorrelation-sieve.md)
