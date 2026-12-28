# 第十二章 §12.216　空间剪切使零阶出现驻点

<a id="main"></a>

## 一　一个比原临界块更晚的尺度

以下令 $X\asymp R^{2/3}$，故 $B\asymp X^{1+p}=o(R)$。此处仍远离入口。用[§12.214 的空间 Fourier 系数](3-12-shear-fresnel.md#main) $b_{B,k,r}$。对 $r>0$ 记
$$
a=\frac{cR}{X^{3/2}},\quad
u_0=\sqrt{\frac{kat}{r}},\qquad
\vartheta=\frac{c^2h^2 k}{Xrat},\qquad
\Psi_{B,k,r}=\sqrt{Xkrat}\,P(\vartheta).
\tag{1}
$$
本节 $P(\vartheta)=v+\sqrt{1-\vartheta v^2}/v$，其中 $v^2\sqrt{1-\vartheta v^2}=1$，取靠近一的根，如[§12.207 式 (2)](3-12-joint-poisson.md#main)。$\vartheta=O_{k,r}(X^{2p-1})=o(1)$。

**引理 12.484（零阶波的振幅）。** 固定 $k$，在高度与面积联合二范数下，
$$
\begin{aligned}
&\frac1{kX^{3/4}}\sum_{i<X} w_i C_{B,k}(n/\sqrt X)\sin(\pi k z_i)\\
&\quad=\frac1k\sum_{r>0}\mathbf1_{1\le u_0<2}
 \sqrt{\frac{u_0}{2r}}\,
 \operatorname{Im}\left[b_{B,k,r}\,e(\Psi_{B,k,r}+1/8)\right]+o(1).
\end{aligned}
\tag{2}
$$
每个固定 $k$ 只有有界多个 $r$ 可活跃。这里的零阶指格点对偶指标 $j=0$，角谐波 $k$ 和空间频率 $r$ 都是正数。

**证明。** 先给出一个会反复使用的估计。在 $B\le R/4$，置 $\rho=R/X^2$，$D=k\rho$。对任意与 $t$ 无关的系数，
$$
\int_1^2\left|\sum_i d_i e(k z_i/2)\right|^2dt
\ll(1+D^{-1})\sum_i|d_i|^2 .
\tag{3}
$$
在[早期差频估计](3-12-near-early.md#early)中，光滑扩大窗后非对角项至多 $C\min(1,(D|i-i'|)^{-2})$。逐行求和即得。这里 $D\asymp_k X^{-1/2}$，故对固定 $k$ 可先截断 $r$，再用固定光滑函数替代两端相对长度 $\delta$ 内的权重，归一化代价分别由 Fourier 绝对尾和及 $O_k(\sqrt\delta)$ 控制。

对每个保留的 $r$，以 $u=(n+\kappa_h)/X$ 换元。用[调和平均的中点展开](3-12-joint-poisson.md#grid)替换 $v_i/h$，这里 $v_i/h=n+\kappa_h+O(X^{-1})$，逐项相位误差 $O_k(X^{-3/2})$。正指数支的相位为
$$
\sqrt X\,F(u)-r\kappa_h/\sqrt X,\qquad
F(u)=k\sqrt{(at/u)^2-c^2h^2/X}+ru.
\tag{4}
$$
关于格点 $n$ 的导数和导数的总变差均为 $O_{k,r}(X^{-1/2})$。由[小导数求和引理](3-12-near-early.md#sum)，格点和与积分相差 $O_{k,r}(1)$。所以此时正是格点对偶零阶主导。

若 $r\le0$，$F'$ 一致离零，积分乘 $X$ 后为 $O(\sqrt X)$。若 $r>0$，实际驻点为 $u_*=u_0v$，二阶导数趋近 $2r/u_0$，$\sqrt X F(u_*)=\Psi_{B,k,r}$。由[同一驻相计算](3-12-joint-poisson.md#stationary)，积分乘 $X$ 后的振幅为
$$
X(\sqrt X)^{-1/2}\left(\sqrt{u_0/(2r)}+o(1)\right)=
 X^{3/4}\left(\sqrt{u_0/(2r)}+o(1)\right).
$$
其余常相位 $-r\kappa_h/\sqrt X$ 趋零。令 $\delta\downarrow0$，由 $du_0/dt=u_0/(2t)$ 可在二范数下改用 (2) 中的指示函数。$\square$

<a id="width"></a>

## 二　新的宽度分界

写 $y=Xu_0$。由 (1) 及 $P'(0)=-1/2$，
$$
\begin{aligned}
y&=\sqrt{kcRt\sqrt X/r},\\
\Psi_{B,k,r}
 &=2\sqrt{cRt}\,\frac{\sqrt{kr}}{X^{1/4}}
 -\frac{c^2 k^{3/2} h^2}{2\sqrt{Xrat}}
 +O_{k,r}(h^4/X^{3/2}).
\end{aligned}
\tag{5}
$$
展开对前两阶高度导数也成立。首相位量级为 $R^{1/3}$，修正量级为 $X^{2p-1/2}$。于是修正开始保留的分界为 $p=1/4$，即 $\alpha=1/5$。在正弦剪切的同一个 $r$ 上，修正随 $k^{3/2}$ 变化，不能把两阶都并入同一个角。在单向转动的正支上 $r=k$，修正反而对 $k$ 线性。

此尺度单块的振幅 $X^{3/4}$ 已与 $\sqrt R$ 同阶。要判定它是否留在实际计数中，必须证明两件事。远离这里的块不能合起来抵消它，同一尺度内也没有足够多的相遇项。

[§12.215　旧频带](3-12-shear-bands.md#main) · [§12.217　早期块](3-12-shear-early.md#main) · [§12.219　零阶下界](3-12-shear-floor.md#main)
