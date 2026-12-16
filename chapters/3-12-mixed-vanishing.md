# 第十二章 §12.65　独立返回角能消去哪些谱信号

[定理 12.193](3-12-mixed-random.md#small)已经说明，独立选角以后，单个算子的计数仍有很大的波动。这些波动还会反复出现在某个固定的平方根相位上吗？本节证明，对几乎每一列独立抽出的角度，所有固定正相位的归一化极限同时为零。如果还记录谱线所属的组及该组的返回角，就能分离出各个谐波，重新读出两层筛的交汇。

固定 $c,\varepsilon>0$、$B\ge0$，使用[§12.58 的两两交换](3-12-mixed-boundary.md#pair)及[§12.51 的速度算子](3-12-graph-operator.md#operator)。令 $\kappa=2\pi\sqrt\varepsilon$，只取第一阶符号奇分量的正频率，按重数计。第 $n$ 组使用角度 $\theta_n\in(0,\pi)$，记 $\beta_n=\theta_n/\pi$。沿用[§12.59](3-12-mixed-transfer.md#compare)的组内编号 $l\in\mathbb Z$。写 $x_{n,l}=\omega_{n,l}/\kappa$，相应的参考频率为
$$
x^0_{n,l}=\frac{m_n}{2}\sqrt{(2l+\beta_n)^2+4c/\pi^2},
\qquad m_n=\frac{2}{1/s_{2n-1}+1/s_{2n}} .
\tag{1}
$$

<a id="uniform"></a>

## 一　扭角靠近两个端点时的谱支

逐组抽角时，不能指望全部角都离开 $0,\pi$ 一段固定距离。[定理 12.180](3-12-mixed-transfer.md#compare)的 $O(1/n)$ 界允许常数依赖扭角。这里改用较弱但对角度一致的估计。

**引理 12.194（全角度的逐支比较）。** 对任意角度列，有
$$
\sup_{n\ge1,\ l\in\mathbb Z}|x_{n,l}-x^0_{n,l}|\le C ,
\tag{2}
$$
其中 $C$ 只依赖速度列、$c,\varepsilon,B$。

**证明。** 先取 $B=0$。记 $a=s_{2n-1}, b=s_{2n}$，$d_n=(b-a)/(a+b)=O(1/n)$。固定一组，写 $\theta=\theta_n$。在[两段的方程](3-12-mixed-transfer.md#equation)中保持 $m_n$ 不变，将相对速度差 $d$ 从零增加到 $d_n$，记 $z=\pi x/m_n$ 的有序正根为 $z_l(d)$，起始值为
$$
Z_l=\sqrt{c+(\pi l+\theta/2)^2}.
$$
由[§12.59 式 (7)](3-12-mixed-transfer.md#compare)，各支连续，且
$Z_l/(1+d)\le z_l(d)\le Z_l/(1-d)$。对充分大的 $n$，可设 $d_n\le1/4$。若 $Z_l\le 2\sqrt c+2$，直接得 $|z_l(d)-Z_l|\ll_c d_n$。

若 $Z_l>2\sqrt c+2$，全程 $z=z_l(d)>\sqrt c$，令 $h=\sqrt{z^2-c}$。由[引理 12.189 式 (2)](3-12-mixed-average.md#compare)，
$$
2|\sin(h+\theta/2)\sin(h-\theta/2)|
=|\cos(2h)-\cos\theta|\le C_c d_n^2.
$$
至少有一个正弦的绝对值至多为常数倍的 $d_n$。故 $h$ 始终处于点集 $\{\pi k\pm\theta/2:k\in\mathbb Z\}$ 的 $C'_c d_n$ 邻域内。相邻点的间距交替为 $\theta,\pi-\theta$，其中至少一个不小于 $\pi/2$。当 $n$ 足够大，邻域的每个连通分支至多包含两个中心，其直径至多为 $4C'_c d_n$。连续变化的 $h$ 留在起始分支上，故 $\big|h-|\pi l+\theta/2|\big|\ll_c d_n$。由 $z=\sqrt{c+h^2}$ 得相同的 $z$ 位移界。乘回 $m_n/\pi$，使用 $m_nd_n=O(1)$。

余下有限组由[断开两段的计数夹逼](3-12-mixed-transfer.md#compare)给出逐组的 $O_c(m_n)$ 频率差，夹逼与角度无关。加回势使 $x^2$ 的增加量至多为 $B/\kappa^2$，不影响 (2)。$\square$

<a id="vanish"></a>

## 二　一个算子上的全部固定相位

现在各组的角度相互独立，均匀分布在 $(0,\pi)$，抽取一次后固定。令 $\mathrm e(u)=\exp(2\pi i u)$。固定非负非零光滑函数 $w$，支撑紧含于 $(0,\infty)$。对有界可测函数 $b:(0,\pi)\to\mathbb R$，定义
$$
Z_R[b]\!(\alpha)=
\sqrt\alpha\,\mathrm e(-1/8)R^{-3/2}
\sum_{n,l} b(\theta_n)
w\!\left(\frac{\sqrt{x_{n,l}}}{R}\right)
\mathrm e(-\alpha\sqrt{x_{n,l}}).
\tag{3}
$$
先令 $b=1$。这时只使用全谱，归一化与[§12.60 式 (7)](3-12-mixed-trace.md#test)相同。

**定理 12.195（独立选角消去固定平方根相位）。** 对几乎每一列角度，同时对每个紧区间 $I\subset(0,\infty)$ 有
$$
\boxed{\qquad
\sup_{\alpha\in I}|Z_R[1]\!(\alpha)|=O_I(R^{-1/4}\sqrt{\log R}),
\qquad R\longrightarrow\infty .
\qquad}
\tag{4}
$$
这里 $R$ 取任意实数趋于无穷。概率一的集合可依赖预先选定的 $w$ 和模型参数。结论不要求速度的 Fourier 平均存在。

**证明第一步，均值与参考谱。** 先估计 $\mathbb E Z_R[1]$。按[定理 12.191](3-12-mixed-average.md#mean)，
$$
\mathbb E N_{\boldsymbol\theta}(\kappa y^2)
=y^2(2\log y+C_c)+O(\log R)
\qquad (y\asymp R).
$$
将未归一化的期望写成 $w(y/R)\mathrm e(-\alpha y)$ 对此计数的 Stieltjes 积分。主部有光滑密度，对振荡项分部积分两次，贡献 $O_I(\log R)$。余项分部积分一次，权的导数绝对值积分为 $O_I(R)$，故贡献 $O_I(R\log R)$。乘回归一化因子得到
$$
\sup_{\alpha\in I}|\mathbb E Z_R[1]\!(\alpha)|\ll_I R^{-1/2}\log R .
\tag{5}
$$

记 $Z_R^0[b]$ 为 (3) 中换用 (1) 的和。参考频率与 $n(1+|l|)$ 同阶，常数对角度一致，这里用到 $c>0$。由 (2)，两种和合计只涉及 $O(R^2\log R)$ 个编号。在权可能非零处，$\sqrt x$ 坐标的位移至多为 $O(1/R)$，故对任意角度列都有
$$
\sup_{\alpha\in I}|Z_R[b]\!(\alpha)-Z_R^0[b]\!(\alpha)|
\ll_{I,b} R^{-1/2}\log R .
\tag{6}
$$
下面估计带任意固定 $b$ 的参考谱相对自身期望的波动。

**第二步，估计一组的振荡和。** 记 $P=\sqrt2 R,\ \xi=\alpha/\sqrt2$。取 $K=P^2/m_n$，$r(t)=\sqrt{t^2+4c/\pi^2}$，则第 $n$ 组未归一化的参考和为 $b(\theta_n)Q_n(\beta_n)$，其中
$$
Q_n(\beta)=\sum_{l\in\mathbb Z}
w\big(\sqrt{r(2l+\beta)/K}\big)\,
\mathrm e\big(-\xi P\sqrt{r(2l+\beta)/K}\big).
$$
对全部 $0<\beta<1$ 和 $\alpha\in I$，我们有
$$
|Q_n(\beta)|\ll_I \min(\sqrt P,P^2/n).
\tag{7}
$$
事实上，若有贡献，$K$ 有固定正下界，格点数为 $O(K)$。这给出第二个界，并处理了 $K\le\sqrt P$ 的情况。

当 $K\ge P$ 时，$m_n\le P$，由[§12.60 式 (11)](3-12-mixed-trace.md#test)的驻相展开得 $Q_n(\beta)=O_I(\sqrt P)$。该式在这里对 $\beta$ 一致，因为换回移位整数格时，有效的 $|2l+\beta|\asymp K$，总误差为 $O_I(P/K)$，而 Poisson 求和中的移位因子模为一。驻点只有有界多个，$\xi$ 限于正紧区间。若 $w$ 的支撑不在 $(1,\infty)$ 内，可先选固定 $a>0$ 使 $w(au)$ 的支撑落在某个 $(1,\sqrt\lambda)$ 内，将尺度换成 $aP$，估计只改变常数。

当 $\sqrt P<K<P$ 时，正负两列分别有 $|2l+\beta|\asymp K$，沿 $l$ 的相位二阶导数绝对值与 $P/K^2$ 同阶。在各列上，[二阶导数估计](3-12-shared-full.md#survivors)给出任一子段的无权和为 $O_I(\sqrt P+K/\sqrt P)=O_I(\sqrt P)$。权的总变差一致有界，分部求和后仍得同一上界，证明了 (7)。因而
$$
\sum_n\sup_{0<\beta<1}|Q_n(\beta)|^2
\ll_I \sum_{n\le P^{3/2}}P+\sum_{n>P^{3/2}}\frac{P^4}{n^2}
\ll P^{5/2}.
\tag{8}
$$

**第三步，同时控制一段相位。** 对 $b(\theta_n)Q_n(\beta_n)$ 减去期望后的实部或虚部，分别记为 $Y_n$。令 $H_n=2\|b\|_\infty\sup_\beta|Q_n(\beta)|$。由 $|Y_n|\le H_n$ 和 $\mathbb E Y_n=0$，将指数函数用端点处的弦作上界，得到
$$
\mathbb E e^{\lambda Y_n}\le \cosh(\lambda H_n)\le \exp(\lambda^2 H_n^2/2).
$$
最后一步由幂级数逐项比较即可。由独立性，相乘并用 (8) 得 $\mathbb E\exp(\lambda\sum_n Y_n)\le\exp(C\lambda^2 P^{5/2}/2)$。取 $\lambda=u/(C P^{5/2})$，得
$\Pr(\sum_nY_n>u)\le\exp(-u^2/(2C P^{5/2}))$。
令 $u=L P^{5/4}\sqrt{\log P}$，选取 $L$ 充分大，使右侧至多为 $P^{-6}$。同样控制负尾，合并实部和虚部，就得到在每个固定 $(R,\alpha)$ 处的估计
$$
\Pr\!\left(
|Z_R^0[b]\!(\alpha)-\mathbb E Z_R^0[b]\!(\alpha)|
>C' R^{-1/4}\sqrt{\log R}\right)\ll_{I,b} R^{-6}.
\tag{9}
$$

先令 $R$ 取整数，在 $I$ 中取网距至多 $R^{-2}$ 的 $O_I(R^2)$ 个等距点。所有网点上 (9) 的概率对 $R$ 求和有限，故几乎处处只有有限多次越界。再由支撑附近的编号数，直接对 (3) 的参考和求导得
$$
|\partial_\alpha Z_R^0[b]|\ll_{I,b} R^{3/2}\log R,\qquad
|\partial_R Z_R^0[b]|\ll_{I,b} R^{-1/2}\log R.
$$
两式对期望同样成立。先插入相位网点之间的值，再从整数 $R$ 扩展到全部实数 $R$，误差都在 (9) 的尺度内。用 (6) 换回实际谱，得到几乎处处
$$
\sup_{\alpha\in I}|Z_R[b]\!(\alpha)-\mathbb E Z_R[b]\!(\alpha)|
=O_{I,b}(R^{-1/4}\sqrt{\log R}).
\tag{10}
$$
对 $I=[1/j,j]$，$j=2,3,\ldots$ 取可数交集，即可同时覆盖全部正紧区间。令 $b=1$ 并用 (5)，得 (4)。$\square$

(4) 与[局部中心极限定理](3-12-mixed-random.md#small)可以在同一个概率一的集合上成立。即使所有这些固定相位的信号都消失，独立选角造成的计数波动仍足以排除对数余项。这里的相位范围固定且离开零，没有估计随 $R$ 趋于零或无穷大的相位。

<a id="mark"></a>

## 三　已知返回角时怎样读出单个谐波

若实验还保留每条频率的组号 $n$ 和对应的 $\theta_n$，就可以在求和前乘一个已知的角度函数。重数也要按所属的组分别记录。只有一张未标明来源的频率表时，无法直接进行这项加权。

**推论 12.196（带角度标记的测试）。** 设[§12.60 式 (7)](3-12-mixed-trace.md#test)中的 $B_m(f)$ 对每个 $f>0$ 存在。取 $b_k(\theta)=2\cos(k\theta)$，$k$ 为正整数。写 $J=\int_0^\infty\sqrt u\,w(u)\,du$。几乎处处，对全部正整数 $k$ 和全部固定 $t>0$，有
$$
\boxed{\qquad
\lim_{R\to\infty} Z_R[b_k]\!(2\sqrt t)=2J B_m(t/k).
\qquad}
\tag{11}
$$

**证明。** 将所有组改用同一个角度 $\theta$ 的未加权测试记为 $Z_{\theta,R}$。每个阈值只涉及有限多组，由期望的线性性及各组边缘分布相同，
$$
\mathbb E Z_R[b_k]\!(\alpha)=
\frac1\pi\int_0^\pi 2\cos(k\theta)\, Z_{\theta,R}(\alpha)\,d\theta .
$$
对固定 $\alpha>0$，右端被积函数关于 $R\ge2$ 和 $\theta$ 一致有界。说明这一点时可先由 (6) 换至参考谱。按[定理 12.182](3-12-mixed-trace.md#test)的证明，固定充分大的 $A$，低段由该节式 (11) 的驻相展开给出每组 $O_A(\sqrt R)$，共有 $O_A(R)$ 组。高段由该节式 (12) 得总和 $O(R^{3/2}/A+R\log R)$。这两个界都对角度一致。低段的理由见上面 (7) 的证明，高段的二阶导数估计只涉及大格点，直接计项的部分及最后的一阶差分求和可用 $r_l\ge2\sqrt c/\pi$ 控制。归一化后得到所需上界。

所以可在积分内取极限。若 $w$ 的支撑不在 $(1,\infty)$ 内，先取固定 $a>0$ 使 $w(au)$ 的支撑落在某个 $(1,\sqrt\lambda)$ 内，将尺度换成 $aR$，归一化补偿因子 $a^{3/2}$ 正好消去 $J$ 的变化。由[定理 12.182](3-12-mixed-trace.md#test)，在 $\alpha=2\sqrt t$ 处的极限为
$$
\frac{2J}{\pi}\int_0^\pi 2\cos(k\theta)
\sum_{h\ge1}\cos(h\theta)B_m(t/h)\,d\theta=2J B_m(t/k).
$$
这里用到级数绝对收敛与余弦正交性。最后对 (10) 中的 $b_k$ 取可数交集，其波动控制已同时覆盖全部固定正相位。故 (11) 成立。$\square$

取 $k=1,t=1/15$，在[§12.61](3-12-mixed-signal.md#signal)的逐层常权条件下，缺少 $3$ 或 $5$ 任一层时 $B_m(1/15)=0$。两层都按规定强度加入时，由该节式 (10) 得
$$
\operatorname{Re}\!\left[\mathrm e(l_0/15)\,2J B_m(1/15)\right]
>1.6\cdot10^{-8}J|g|^4 .
$$
因此在同一列独立返回角上，未标记的测试趋于零，带角度标记的测试仍能识别这两层。进一步，由[§12.62 式 (5)](3-12-mixed-decode.md#decode)，乘以 $\mathrm e(l_0/15)$ 后结果恰在实轴正半轴上，交汇位置可由方向恢复。这里使用了额外的组号与角度信息。

[§12.60　公共角度的谐波展开](3-12-mixed-trace.md#test) · [§12.63　平均计数](3-12-mixed-average.md#mean) · [§12.64　独立选角的计数波动](3-12-mixed-random.md#small) · [§12.66　确定性选角](3-12-deterministic-wheel.md#digits)
