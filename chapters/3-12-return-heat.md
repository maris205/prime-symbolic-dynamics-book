# 第十二章 §12.35　返回边界与相关函数的平方根律

[上一节](3-12-return-counting.md#count)逐个计入一阶奇块中的本征态。现在把权重交还给实际观测 $F=\sum_i K_{d_i}s_i$。当耦合强度 $\varepsilon$ 趋于零时，它的热相关怎样回到[原生成元的平坦谱](3-12-sieve-generator.md#measures)？窗口接缝处有两种跳跃。线性势在回到起点时跳回零，常数观测在反周期延拓时翻号。本节将这两项对热相关的影响分开。

<a id="heat"></a>

## 一　观测给出的距离权重

取 $y=x/\tau$、$b=e^\gamma$、$B=b\tau$，其中 $\tau>0$。在[一阶奇块](3-12-return-spectrum.md#odd)中取 $c=1$，能量算子为
$$
H_{\varepsilon,d}=By+\varepsilon(2d)^2(-\partial_y^2+1)
\quad (0<y<1).
$$
当 $\varepsilon>0$，定义域为满足 $f(1)=-f(0)$ 和 $f'(1)=-f'(0)$ 的 $H^2(0,1)$ 函数。当 $\varepsilon=0$，取整个 $L^2(0,1)$ 上的乘法算子。记
$$
V=\sum_{d\ge1}\sigma(d)K_d^2,\qquad
\pi_d=\frac{\sigma(d)K_d^2}{V},\qquad m_j=\sum_{d\ge1}d^j\pi_d.
$$
由[间距响应的指数尾](3-12-kernel-tail.md#ratio)及 $\sigma(d)\le d$，这些权重构成概率分布，各阶矩都有限。$F$ 的平方范数为 $\tau V$，除去这一因子后的热相关为
$$
C_\varepsilon(t)=\sum_{d\ge1}\pi_d
\langle 1,e^{-tH_{\varepsilon,d}}1\rangle_{L^2(0,1)},\qquad
C_0(t)=\frac{1-e^{-Bt}}{Bt}.
$$
这里取热半群的时间 $t$。对 $\varepsilon>0$，核函数 $1$ 不在反周期导数能量的型域内，直接对 $\varepsilon$ 作一阶微分缺少依据。

固定 $t>0$，定义
$$
L_B(t)=
\frac{4(1-e^{-Bt})}{B\sqrt{\pi t}}
+\frac{2B}{\sqrt\pi}\int_0^t
  \sqrt u\,\big(e^{-B(t-u)}-e^{-Bu}\big)\,du .
\tag{1}
$$

**定理 12.114（反周期返回的相关缺口）。** 在上述模型中，$\varepsilon\downarrow0$ 时
$$
\boxed{\quad
C_0(t)-C_\varepsilon(t)
=2m_1 L_B(t)\sqrt{\varepsilon}
+O_{B,t}(m_2\varepsilon).
\quad}
\tag{2}
$$
$L_B(t)>0$。更一般地，任意具有有限二阶矩的距离概率权重都满足同一公式。这里的首项来自窗口两端的拼接。窗口内部线性势的平滑变化和能量中的常数项只产生 $O_{B,t}(m_2\varepsilon)$ 的误差。

## 二　将接缝附近的运动放大到整条直线

**证明。** 固定 $d$，令 $\delta=2d\sqrt\varepsilon$，先设 $0<\delta\le1$。写
$$
P(y)=B(y-\lfloor y\rfloor),\qquad J(y)=(-1)^{\lfloor y\rfloor}.
$$
前者是线性势的周期延拓，后者是常数的反周期延拓。令 $Z_u=\sqrt2\,W_u$，其中 $W$ 是标准布朗运动。记 $X_u=y+\delta Z_u$。以接缝为中心，取 $I=[-1/2,1/2)$。有
$$
\begin{aligned}
\langle1,e^{-tH_{\varepsilon,d}}1\rangle
&=e^{-\delta^2 t}\int_I \mathbb E A_\delta(y)\,dy,\\
A_\delta(y)&=J(y)J(X_t)
\exp\!\left(-\int_0^t P(X_u)\,du\right).
\end{aligned}
\tag{3}
$$

可直接验证此热核表示。自由热半群将反周期延拓的函数 $f$ 送到 $\mathbb E f(y+\delta Z_t)$，因为每个频率 $k=(2j+1)\pi$ 的倍率恰为 $e^{-\delta^2 k^2 t}$。把 (3) 中含 $P$ 的指数展开，按 $0<u_1<\cdots<u_n<t$ 排列积分时刻。独立增量给出自由半群和乘法 $-P$ 交替作用的第 $n$ 项，其算子范数至多为 $(Bt)^n/n!$。这些项求和解出有界势的 Duhamel 积分方程，迭代同一估计得解唯一。内积中的两个反周期因子相乘后周期为一，故可在 $I$ 上积分。

为分离窗口内部的效应，取沿出发点所在直线继续延拓的参考量
$$
G_\delta(y)=\exp\!\left(-tP(y)-B\delta\int_0^t Z_u\,du\right).
$$
积分 $\int_0^t Z_u\,du$ 是方差 $2t^3/3$ 的中心高斯量，故
$$
\int_I\mathbb E G_\delta(y)\,dy
=e^{B^2\delta^2t^3/3}C_0(t).
$$
又有 $|A_\delta|\le1$。所以单个距离的相关缺口等于 $\int_I\mathbb E(G_\delta-A_\delta)\,dy+O_{B,t}(\delta^2)$。

定义阶梯势 $P_0(z)=B\mathbf1_{z<0}$ 和符号 $h(z)=1-2\mathbf1_{z<0}$。令
$$
D_t(z)=e^{-tP_0(z)}
-h(z)h(z+Z_t)
\exp\!\left(-\int_0^t P_0(z+Z_u)\,du\right),\qquad
R_t=\sup_{0\le u\le t}|Z_u|.
\tag{4}
$$
逐条路径有 $|D_t(z)|\le2\mathbf1_{|z|\le R_t}$。由布朗运动的反射原理，$\Pr(R_t>r)\le4e^{-r^2/(4t)}$，故 $R_t$ 有一切正指数矩。

当 $\delta R_t<1/2$ 时，任取 $y\in I$，整条路径都留在 $(-1,1)$ 内。此时 $P(X_u)=P_0(X_u)+BX_u$，$J(X_u)=h(X_u)$。换元 $y=\delta z$ 后，利用 (4) 的支撑得到
$$
\int_I(G_\delta-A_\delta)\,dy
=\delta\int_{\mathbb R}D_t(z)
\exp\!\left(-B\delta\left(tz+\int_0^t Z_u\,du\right)\right)dz .
\tag{5}
$$
把指数因子换成一，误差至多为 $8Bt\delta^2 R_t^2 e^{2Bt\delta R_t}$。在其余路径上，左端绝对值至多为 $1+e^{BtR_t}$，而 $\delta\int|D_t(z)|\,dz\le4\delta R_t$。用 $\mathbf1_{\delta R_t\ge1/2}\le4\delta^2R_t^2$ 可知，这些路径对两式之差的期望贡献也是 $O_{B,t}(\delta^2)$。于是
$$
C_0(t)-\langle1,e^{-tH_{\varepsilon,d}}1\rangle
=\delta\,L(t)+O_{B,t}(\delta^2),\qquad
L(t)=\int_{\mathbb R}\mathbb E D_t(z)\,dz .
\tag{6}
$$
由 (4) 有 $|L(t)|\le4\mathbb E R_t=O(\sqrt t)$。$\delta>1$ 时两项相关的绝对值均至多为一，放大误差常数即可使 (6) 对所有距离同时成立。

## 三　计算接缝系数

取 Laplace 参数 $s>0$，写 $v=\sqrt s$、$w=\sqrt{s+B}$。考虑有界函数
$$
U_s(z)=\int_0^\infty e^{-st}\,
\mathbb E\!\left[h(z+Z_t)\exp\!\left(-\int_0^t P_0(z+Z_u)\,du\right)\right]dt .
$$
它满足
$$
-U_s''+(s+P_0)U_s=h,
\qquad U_s,\ U_s'\ \text{在零点连续}.
\tag{7}
$$
事实上，将路径上的指数写成
$1-\int_0^t P_0(z+Z_r)\exp(-\int_r^t P_0(z+Z_u)\,du)\,dr$，
在 $r$ 处取条件期望，再对 $t$ 作 Laplace 变换，得到
$U_s=G_s*(h-P_0 U_s)$，其中 $G_s(z)=e^{-v|z|}/(2v)$ 是自由热核的 Laplace 变换。此核满足 $(-\partial_z^2+s)G_s=\delta_0$，核及一阶导数都可积，故卷积给出 (7)。这一计算只用到有界函数，无须假定 $h\in L^2(\mathbb R)$。

有界性与两处匹配条件给出
$$
U_s(z)=
\begin{cases}
v^{-2}+a e^{-vz},& z>0,\\
-w^{-2}+c e^{wz},& z<0,
\end{cases}
\qquad
(a,c)=\frac{v^{-2}+w^{-2}}{v+w}(-w,v).
$$
由 (4) 的绝对积分界可交换 $t,z$ 两个积分。将常数特解抵消以后，
$$
\begin{aligned}
\int_0^\infty e^{-st}L(t)\,dt
&=-\frac av+\frac cw
=\frac{(2s+B)^2}{v^3w^3(v+w)}\\
&=\frac4B\left(\frac1v-\frac1w\right)
+B\left(\frac1{v^3w^2}-\frac1{v^2w^3}\right).
\end{aligned}
\tag{8}
$$
最后一步用 $w^2-v^2=B$。分别对 $1/\sqrt s$、$1/s$ 和 $1/s^{3/2}$ 使用逆变换 $1/\sqrt{\pi t}$、$1$ 和 $2\sqrt{t/\pi}$，对乘积用卷积，得到 (1)。对固定 $t>0$，布朗路径连续且 $\Pr(z+Z_t=0)=0$，用 (4) 在紧时间区间上的可积控制可知 $L$ 连续。因此 Laplace 变换的唯一性给出每个 $t>0$ 上的等式 $L(t)=L_B(t)$。

把 (1) 中的 $u$ 和 $t-u$ 配对，在 $t/2<u<t$ 上得到两个正因子 $\sqrt u-\sqrt{t-u}$ 和 $e^{-B(t-u)}-e^{-Bu}$。第一项也严格为正。最后将 (6) 乘以 $\pi_d$ 求和，$\sum_d \pi_d\delta=2m_1\sqrt\varepsilon$，$\sum_d \pi_d\delta^2=4m_2\varepsilon$，即得 (2)。$\square$

<a id="periodic"></a>

## 四　把标记交换改为原样返回

**推论 12.115（两种返回规则的差）。** 若在[单点边界](3-12-return-form.md#boundary)上原样返回，奇块变成普通周期边界。记对应的相关为 $C_\varepsilon^{\rm per}$，仍用 $C_\varepsilon$ 表示交换标记的情形。则
$$
C_\varepsilon^{\rm per}(t)-C_\varepsilon(t)
= \frac{8m_1(1-e^{-Bt})}{B\sqrt{\pi t}}\sqrt\varepsilon
+O_{B,t}(m_2\varepsilon).
\tag{9}
$$
普通周期返回时，$C_0-C_\varepsilon^{\rm per}$ 的平方根系数正好是 (1) 的第二项乘 $2m_1$。只要 $B>0$，这项仍严格为正。

**证明。** 令 (3) 与 (4) 中的 $J,h$ 恒为一，路径估计不变。(7) 的负半轴常数特解变成 $w^{-2}$，两指数的系数变为
$$
(a,c)=\frac{v^{-2}-w^{-2}}{v+w}(-w,v).
$$
用 $h=1$ 积分时，(8) 的结果变为
$$
-\frac av-\frac cw=B\left(\frac1{v^3w^2}-\frac1{v^2w^3}\right).
$$
这正是 (1) 第二项的 Laplace 变换。两种返回规则相减便得 (9)。$\square$

固定一般 $c>0$ 时，单距离的常数势因子从 $e^{-\delta^2t}$ 改成 $e^{-c\delta^2t}$。这只改变二阶误差的常数，(2) 和 (9) 的平方根系数都保持不变。

**一个可复算的例子。** 取 $\tau=t=1$，则 $L_B(1)\approx1.26601318$。对邻对日程 $u=1$，只取前八种距离并将权重重新归一化，式 (2) 的首项系数约为 $2.68079261$。这个数用一次积分和已知的间距权重算出。用反周期 Fourier 矩阵直接计算相关时，固定频率截断会漏掉接缝附近的高频成分，须随 $\varepsilon$ 减小核对加密结果。

[§11.13　相关的数值复算](3-11-return-spectrum.md#heat) · [§12.33　一阶奇块](3-12-return-spectrum.md#odd) · [§12.34　频率计数](3-12-return-counting.md#count) · [§12.36　跨距离耦合](3-12-crt-coupling.md#triples)
