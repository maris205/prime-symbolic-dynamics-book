# 第十二章 §12.146　只看第一位，计数还能留下多少波动

[§12.145](3-12-full-pairs.md#uniform)消去了整个正紧频段上的条件平均。要检查高度均方，可以换一个办法。每一行都有自己的振荡周期。取很多个检验函数，各自对准一行的首个谐波，再把读数的模平方加起来。这一步甚至不需要观察第二个公共位。

<a id="wave"></a>

## 一　首位投影是一列有符号的三角波

取[§12.138 的共用日程](3-12-full-path.md#entropy)。本节与[下一节](3-12-full-energy.md#main)要求给定速度与掩码后，公共串 $U$ 仍为独立公平位。此条件在 $g=0$ 时对实际筛图生成的串成立，允许先给定 $H_3,H_5$ 并用这两孔选掩码。对一般速度图可另用独立串作对照。记 $\mathbb E_U$ 为此条件下的期望。

写 $\Omega=(-1)^{U_1}$，$b_n=T/m_n$。对 $n=M+r\ge2$ 令
$$
\sigma_n=(-1)^{r+B_{M,1,\lfloor r/2\rfloor,0}},\qquad
\sigma_{2i+1}=-\sigma_{2i}\quad(i\ge1).
\tag{1}
$$
令 $\rho(v)=1$ 于 $[0,1/2)$，在 $[1/2,1]$ 上为 $-1$。记
$$
L(y)=2\sqrt{(y^2-\nu^2)_+},\quad
\Phi(y)=\int_0^1\rho(v)G(L(y),v)\,dv,\quad
P_T(t)=\sum_{n\ge2}\sigma_n\Phi(b_n t).
\tag{2}
$$

**引理 12.371（首位响应）。** 取[§12.139 的实际计数误差](3-12-full-block.md#actual)。对 $1\le t\le2$ 一致有
$$
\mathbb E_U[\Omega E_{H,B,U}(Tt)]=P_T(t)+O(\log T).
\tag{3}
$$
写 $L(y)=q+v$，$q$ 为整数，$0\le v<1$。则
$$
\Phi(y)=(-1)^q\min(v,1-v)
=\sum_{\substack{h\ge1\\h\ {\rm odd}}}
\frac{4\sin(\pi h/2)}{\pi^2h^2}
\sin\left(2\pi h\sqrt{(y^2-\nu^2)_+}\right).
\tag{4}
$$

**证明。** 由首个角位的定义，$\Omega=\sigma_n\rho(\beta_n)$，且 $\beta_n$ 逐行均匀。对参考计数，带符号平均就是 (2) 的中点求积。由[§12.66 式 (6)](3-12-deterministic-wheel.md#round)，$G$ 除去整数部分只剩初段或末段指示函数。整数部分的符号平均为零，每行误差至多 $1/M$。只有 $O(T)$ 行参与，合计 $O(\log T)$。首个单行块与输入无关。将指示函数积分即得 (4) 第一式。作为 $L$ 的函数，它是连续的周期二三角波，按每半段斜率积分两次得第二式，级数绝对一致收敛。

对实际计数，逐支比较给出
$$
|\mathcal N_{H,B,U}(\kappa X)-N^0_{H,B,U}(X)|
\le N^0_{H,B,U}(X+C)-N^0_{H,B,U}(X-C).
$$
右边取无符号期望，参考计数的中点均值为 $\mathcal M(X)+O(\log X)$，由[§12.66 式 (7)](3-12-deterministic-wheel.md#round)与同一取整估计得到。固定平移后主部只差 $O(\log T)$，故即使乘上 $\Omega$ 也只损失此量。主部乘 $\Omega$ 后均值为零。$\square$

<a id="tail"></a>

## 二　相邻行如何控制所有高次谐波

以下只用 $m_n$ 递增、$m_n=2n+O(1)$。固定非负光滑权 $\psi$，支撑紧含于 $(1,2)$，积分为一。记
$$
\mathcal L_\lambda(F)=\int\psi(t)F(t)e(-\lambda t)\,dt,
\qquad e(u)=\exp(2\pi i u).
$$
令 $N$ 为不超过 $T^{4/5}$ 的最大奇数。将 $P_T$ 限制于 $2\le n\le N$ 并只保留 (4) 中 $h\le H$ 的项，记为 $P_{T,H}$。

**引理 12.372（配对后的频率尾界）。** 对 $\lambda\asymp_A\sqrt T$，存在仅依赖 $\nu,\psi$ 的常数 $C$，使
$$
\left|\mathcal L_\lambda(P_T-P_{T,H})\right|
\le C/H+o_A(1)
\tag{5}
$$
对全部符号 (1) 一致。这里 $T\to\infty$，$H\ge1$，$A$ 固定。

**证明第一步，对速度尺度微分。** 令 $K_F(b)=\int\psi(t)e(-\lambda t)F(bt)\,dt$。由 (1)，任一批完整相邻对的带符号和的模不超过
$$
\sum_i |K_F(b_{2i})-K_F(b_{2i+1})|
\le\int |\partial_{\log b}K_F(b)|\,\frac{db}{b}.
\tag{6}
$$
积分取覆盖各对的区间，各对的尺度区间内部不交。在 $y=bt$ 下微分再换回，得到
$$
\partial_{\log b}K_F(b)
=\int\left[-\psi(t)-t\psi'(t)+2\pi i\lambda t\psi(t)\right]
 e(-\lambda t)F(bt)\,dt .
\tag{7}
$$
求导只花费一个 $O(\lambda)$ 因子，无须对 $F$ 求导。

**第二步，$n>N$ 的全波。** 用 $F=\Phi$，只须积分 $\nu/2\le b\le C_1T^{1/5}$。取充分大的固定 $B_0$。当 $b\ge B_0$，在 $1\le t\le2$ 上，$\Phi(bt)$ 连续分段光滑，斜率 $O(b)$，斜率的总变差 $O(b^2)$。这是因为 $L(bt)$ 的前两阶导数均为 $O(b)$，而三角波至多经过 $O(b)$ 个折点。对 (7) 中每个固定光滑权作两次分部积分，第二次可用有界变差函数的测度导数。由 (6) 得
$$
\int_{B_0}^{C_1T^{1/5}}|\partial_{\log b}K_\Phi(b)|\,\frac{db}{b}
\ll T^{2/5}/\lambda=o_A(1).
$$

在 $\nu/2\le b\le B_0$ 内，$\Phi$ 局部绝对连续，阈值处的导数奇性至多为 $O((y-\nu)^{-1/2})$，可积。对 (7) 中任一固定光滑权 $a$，$(a(t)\Phi(bt))'$ 随 $b$ 在 $L^1$ 中连续。可先将局部可积的 $\Phi'$ 在有关紧段上用连续函数逼近，再作尺度变化。因此这些导数组成紧集。对有限近似网用 Riemann–Lebesgue 引理，分部积分一次得 $\int a(t)\Phi(bt)e(-\lambda t)\,dt=o(1/\lambda)$ 一致成立。代入 (7) 再积分得 $o(1)$。

**第三步，$n\le N$ 的高次谐波。** 此时 $c_1T^{1/5}\le b\le C_2T$。逐个处理 $h>H$ 的两支指数，暂不计 $O(h^{-2})$ 系数。在 (7) 中相位是
$$
\pm h\sqrt{b^2t^2-\nu^2}-\lambda t.
$$
负支，或正支且 $hb\notin[\lambda/2,2\lambda]$ 时，一阶导数模至少为常数倍的 $\lambda+hb$。二、三阶导数为 $O_\nu(h/b)$。分部积分两次给出 $O((\lambda+hb)^{-2})$，暂未乘 (7) 中的 $\lambda$。沿 $db/b$ 积分并计入该因子，每支总计 $O(\log T/\lambda)$。

正支在 $\lambda/2\le hb\le2\lambda$ 时，置 $W=1+h^2/\lambda$。把 $h(\sqrt{b^2t^2-\nu^2}-bt)$ 放入振幅，其指数因子前两阶求导代价分别为 $O_\nu(W)$ 与 $O_\nu(W^2)$。对线性相位分部积分两次并结合平凡界，固定权的积分模至多
$$
C_{\nu,\psi}(1+|hb-\lambda|/W)^{-2}.
$$
在此区间 $db/b\le 2\,d(hb)/\lambda$，故 (6)–(7) 合计至多 $C_{\nu,\psi}' W$。非空区间还要求 $h\ll\lambda T^{-1/5}$。把 (4) 的系数乘回，近区总计至多
$$
C_{\nu,\psi}''\sum_{H<h\ll\lambda T^{-1/5}}
\left(h^{-2}+\lambda^{-1}\right)
\le C/H+O(T^{-1/5}).
$$
远区乘 $h^{-2}$ 后可求和。合并各项就得 (5)。$\square$

[§12.145　位对掩码](3-12-full-pairs.md#energy) · [§12.147　任意掩码的下界](3-12-full-energy.md#main) · [§11.30　逐层方差](3-11-full.md#energy)
