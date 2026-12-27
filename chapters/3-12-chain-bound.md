# 第十二章 §12.194　有了伙伴以后，多少组必须共用第一谐波

<a id="main"></a>

## 一　按重复次数计的下界

沿用[§12.191](3-12-chain-descent.md#count)的 $\mathscr V_R$、$C_R$、$H=R^\alpha$、$N=R^{1-\alpha}$。所有输入在观测前指定，绕数和参数可依赖筛图及速度。

**定理 12.448（重复次数与取整方差）。** 取 $0<\alpha<1/2$ 和固定的 $0<\epsilon<\alpha/2$。对所有充分大的 $R$，有
$$
\boxed{\qquad
C_R\le R^{\alpha/2-\epsilon}
\quad\Longrightarrow\quad
\mathscr V_R\gg_{\nu,\alpha,\epsilon}\frac{R^{1-\alpha}}{C_R}.
\qquad}
\tag{1}
$$
用纯绕数标号 $\xi_i=q_i$ 时允许任意实二次踢动参数。用 $\xi_i=(q_i,m_i)$ 时要求 $m_i$ 为整数。两种版本都允许任意长的严格链与任意相位平移。标号重数的最大值可以远大于 $C_R$。

要把联合均方根压到 $o(R^{1/4})$，对每个固定的 $\epsilon>0$，必须最终满足
$$
C_R>R^{\min(\alpha/2,\,1/2-\alpha)-\epsilon}.
\tag{2}
$$
否则在违反 (2) 的子列上，(1) 至少给出 $\mathscr V_R\gg R^{1/2+\epsilon}$。对整数向量版，单是共用绕数还不够，二次踢动的整数标号也要重复。

<a id="fejer"></a>

## 二　用多个阶数一起读同标号的组

**证明第一步。** 采用[§12.192 的平方高度坐标](3-12-chain-curve.md#phase)。以 $e(t)=\exp(2\pi\mathrm i t)$ 记圆周字符。对正的角频率标号 $\rho$（向量时指第一坐标为正），令
$$
B_\rho(x)=
\sum_{j,k:\,k\xi_j=\rho}
\mathbf1_{x>b_j}\frac{e(k\beta_j)}{k}
\left(\exp(\mathrm i k\phi_j(x))-\exp(-\mathrm i k\phi_j(x))\right).
\tag{3}
$$
这是[取整误差的 Fourier 系数](3-12-wind-slope.md#ray)乘 $2\pi\mathrm i$。固定 $\rho$ 时每组至多给一个 $k$。下文证明 $\sum_\rho\|B_\rho\|_2^2\gg N/C_R$。对纯绕数标号，最后还要对 $V$ 平均，所得下界由 Parseval 传给 (1)。对二维标号，再用 $V^2$ 的密度下界 $1/2$ 即可。

令 $I$ 为[选定的块中段](3-12-chain-curve.md#phase)，$|I|\asymp N$。置 $D=\sum r_\xi^2=n_R C_R$。取 $L=\lceil A C_R\rceil$，其中 $A$ 为充分大常数。令
$$
\begin{aligned}
w_\ell&=1-\ell/(L+1),\\
S_{\ell,\xi}(x)&=\sum_{i\in I:\,\xi_i=\xi}
 e(\ell\beta_i)\exp(\mathrm i\ell\phi_i(x)),\\
E_*&=\sum_{\ell=1}^L w_\ell\sum_\xi\|S_{\ell,\xi}\|_2^2 .
\end{aligned}
\tag{4}
$$
由 Fejér 核恒等式
$$
1+2\sum_{\ell=1}^L w_\ell\cos(\ell u)
=\frac1{L+1}\left|\sum_{a=0}^L e^{\mathrm i a u}\right|^2\ge0 ,
\tag{5}
$$
一个标号下有 $d$ 个目标组时，逐点的加权平方和至少为 $d(L+1-d)/2$。这是将右端核对所有组对求和，保留对角值 $L+1$ 后扣去常数项。即使个别 $d>L$，相加后仍有
$$
E_*\ge\tfrac32((L+1)|I|-D)\gg LN .
\tag{6}
$$
因积分区间 $[1,4]$ 长三，系数为 $3/2$。

<a id="mix"></a>

## 三　检验时不丢掉其他高阶项

**第二步。** 对全部角频率构造检验
$$
T_\rho=\sum_{\ell\xi=\rho,\ 1\le\ell\le L}\ell w_\ell S_{\ell,\xi}.
$$
展开 $\operatorname{Re}\sum_\rho\int_1^4\overline{T_\rho}B_\rho\,dx$。当 $k=\ell$、$j\in I$ 时，(3) 的正指数项合计恰为 $E_*$。其余项分为三类。

1. **同阶正指数，目标段以外。** 只会在相同标号间出现。对每对 $i,j$，有贡献的区间 $J_j$ 与 $\ell$ 无关，角度与高度的相位差是 $\ell$ 乘固定函数。逐点用 (5)，各阶实部之和至少为 $-1/2$，故合计至少 $-3D/2$。选大 $A$ 使这项至多损失 $E_*/4$。
2. **和频以及 $k>C_0\ell$ 的差频。** 由[引理 12.446](3-12-chain-curve.md#estimate)和 $M_{\ell,k}\le D$，绝对值合计至多
$$
\frac{C D}{H}\sum_{\ell\le L}\sum_{k\ge1}
 \frac{\ell}{k(\ell+k)}
 \ll \frac{D L\log(2L)}H .
\tag{7}
$$
3. **不同阶且 $k\le C_0\ell$ 的差频。** 由[§12.193 式 (6)](3-12-chain-collisions.md#use)，其绝对值合计为
$$
O_\epsilon\left(\frac{L R^{\epsilon/2}D}{\sqrt H}\right).
\tag{8}
$$

由 $D\ll N C_R$ 和 (1) 的前提，(7)、(8) 都是 $o(LN)$。所以检验内积至少为 $E_*/2$。

**第三步，控制检验本身。** 展开 $\sum_\rho\|T_\rho\|_2^2$。同阶部分至多 $L^2 E_*$。不同阶项除以 $L^2$ 以后的权重至多 $\ell k/L^2\le\ell/k$，而且两端均在 $I$ 内。可直接沿用 (7)、(8) 的差频估计，得
$$
\sum_\rho\|T_\rho\|_2^2\ll L^2 E_* .
$$
由 Cauchy–Schwarz，$\sum_\rho\|B_\rho\|_2^2\gg E_*/L^2\gg N/L$，完成证明。$\square$

<a id="upper"></a>

## 四　重数只作次幂以下增长时

**推论 12.449（纯绕数的稀疏情形）。** 若按 $q_i$ 计算的 $C_R=R^{o(1)}$，则 $\mathscr V_R=R^{1-\alpha+o(1)}$。

**证明。** 下界用 (1)。上界固定 $V$，把每组在 $U$ 上的展开截到 $K=\lceil R^4\rceil$。单组尾部二范数为 $O(K^{-1/2})$，全体相加为 $o(1)$。截断部分按 Parseval 展开后去掉相位，使用 $1/(\ell k)\le1/\sqrt{\ell k}$ 与[引理 12.447](3-12-chain-collisions.md#count)，方差上界为 $O_\delta(R^\delta n_R C_R)$，其中 $\delta>0$ 任意。$\square$

此上界对纯绕数成立。若只知道二维标号稀疏，$V^2$ 的密度没有统一上界，不能直接反用面积下界。下一节将构造 $C_R$ 按正幂增长的模型，检验 (1) 的分母能否取到。

[§12.193　多阶计数](3-12-chain-collisions.md#count) · [§12.195　构造长链](3-12-chain-packets.md#rule) · [§11.37　复算](3-11-chain.md#figure)
