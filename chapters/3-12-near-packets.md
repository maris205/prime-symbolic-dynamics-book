# 第十二章 §12.205　临界包内任意重排能否去掉对数

[定理 12.459](3-12-near-constant.md#main)针对指定的逐位表，[定理 12.467](3-12-near-floor.md#main)则让整块共用一个绕数。这里放开包内的角格排列。为把局部下界相加，需要额外控制不同包的协方差。

<a id="main"></a>

## 一　从临界长度到更长的包

在[§12.198 的速度列](3-12-near-return.md#scale)上，各块按连续组分包。允许同块的包长不同。每包内取共同均匀角加任意预定平移 $\theta_i$，平移也可由另一个坐标决定，只要给定它们以后本包公共角仍均匀。记 $V_P(y)$ 为固定高度的包方差，$V(y)$ 为全谱方差。

**定理 12.469（局部包的对数下界）。** 设固定 $\epsilon>0$，每个充分大块的包长均满足
$$
1\le K\le B^{1-2\alpha-\epsilon}.
\tag{1}
$$
若 $V(y)\ge\sum_P V_P(y)-O(1)$ 一致成立，则
$$
\limsup_{R\to\infty}\frac{\mathscr V_R}{\sqrt R\log R}>0 .
\tag{2}
$$
例如 $\alpha=1/4$ 时，包长为 $B^{1/4}$ 量级，甚至增至 $B^{1/2-\epsilon}$ 以内，在这个协方差条件下都不能全高度去掉对数。结论是子列下界。

包间独立时假设自动成立。另一个满足假设的二维返回是依次给包取互异素数绕数 $q_P>2^P K_P$。给定 $V$ 后，由[角频率协方差级数](3-12-wind-slope.md#kernel)，两包每对组的协方差模至多为 $C/(q_P q_Q)$，求和即得。一般的整除链未必满足该条件。

<a id="positive"></a>

## 二　谐波阶数与高度一起平均

**证明。** 固定一包，组按 $i=0,\ldots,K-1$ 编号。若有辅助坐标先给定它，以下各界与平移无关。令 $e(u)=\exp(2\pi\mathrm i u)$，定义
$$
d=\frac{\nu h^2}{2v_0^2}\asymp X^{-2},\qquad
\lambda_i=\frac{\nu h}{2d}\left(\frac1{v_0}-\frac1{v_i}\right).
$$
由[倒速度微分](3-12-near-early.md#sum)，$\lambda_j-\lambda_i\asymp j-i$ 对 $j>i$ 成立。保留这些真实间距。

对二次幂 $M$ 满足 $4\le M\le B^{\epsilon/4}$，取 $J=\lceil A M\rceil$，其中 $A$ 为充分大的固定常数。记
$$
P_\ell(s)=\sum_{i<K} e(\ell\theta_i-\lambda_i s).
$$
将 $|P_\ell(s)|^2$ 乘 $(1-|\ell|/(J+1))_+(1-M|s|)_+$，对整数 $\ell$ 求和并对实数 $s$ 积分。每对组的贡献非负，因两个权分别给出[Fejér 核](3-12-chain-bound.md#fejer)和 $M^{-1}(\sin(\pi u/M)/(\pi u/M))^2$，其中 $u=\lambda_i-\lambda_j$。只保留对角项得到下界 $K(J+1)/M$。$\ell=0$ 项至多为
$$
\frac{C K}{M}\left(1+\sum_{j\ge1}\min(1,M^2/j^2)\right)\ll K .
$$
取大 $A$ 后，去掉权重，利用 $(\ell,s)\mapsto(-\ell,-s)$ 的共轭对称，得到
$$
\sum_{\ell=1}^J\int_0^{1/M}
 (|P_\ell(s)|^2+|P_\ell(-s)|^2)\,ds\gg K.
\tag{3}
$$

<a id="root"></a>

## 三　把两列指数合成真实正弦

对每个 $\ell$ 置 $s=\ell d y$，删去 $y<4B$。在 (3) 中损失至多
$$
C K^2 M^2 B/X^2=o(K)
$$
因为 $K B/X^2\ll B^{-\epsilon}$。余下区域 $4B\le y\le C X^2$ 远离所有入口。令
$$
Q_\ell^\pm(s)=\sum_{i<K} e(\ell\theta_i\pm\ell z_i(y)/2),\qquad
 z_i(y)=\nu h\sqrt{(y/v_i)^2-1}.
$$
这里用实际高度 $y$ 为自变量。去除公共因子 $e(\pm\ell z_0(y)/2)$ 后，两列分别是 $P_\ell(\pm s)$ 乘入逐项的小相位。由平方根对倒速度的导数，真实导数与线性导数之比为 $(1-(v_i/y)^2)^{-1/2}=1+O((B/y)^2)$。故相邻两项的相位修正之差至多为
$$
C s (B/y)^2\ll M B/X^2=:\delta/K,\qquad \delta=K M B/X^2 .
\tag{4}
$$

每个 $P_\ell$ 的任一前缀和在 $[-1/M,1/M]$ 上的二范数为 $O(\sqrt K)$。用 $2(1-|s|)_+$ 覆盖此区间，展开模方后用 $\lambda_i$ 的间距及三角权的 Fourier 衰减，逐行求和即可。相位修正从零起步，由 (4)，相应指数因子减一的上界为 $C\delta$，相邻差的上界为 $C\delta/K$，两者对 $s$ 一致。对组序号分部求和再用二范数三角不等式，换回真实相位的平方误差合计
$$
O(MK\delta^2)=o(K).
$$
因此 (3) 的下界仍对两列 $Q_\ell^\pm$ 成立。

再看正负两列的交叉项。对每一对组，$\ell(z_i+z_j)/2$ 对 $s$ 的导数单调且 $\gg X$，因为 $y\ge4B$ 且 $d\asymp X^{-2}$。每个交叉积分至多 $C/X$，总计 $O(M K^2/X)=o(K)$。令
$$
S_\ell(s)=\sum_{i<K}e(\ell\theta_i)\sin(\pi\ell z_i(s/(\ell d))).
$$
由 $2\mathrm i S_\ell=Q_\ell^+-Q_\ell^-$，得到
$$
\sum_{1\le\ell\le J}\int_{4B\ell d}^{1/M}|S_\ell(s)|^2\,ds\gg K .
\tag{5}
$$
各小量对所取 $M$ 一致，因为 $M^3(KB/X^2)^2\ll B^{-5\epsilon/4}$ 且 $MK/X\ll B^{-\alpha-3\epsilon/4}$。

<a id="windows"></a>

## 四　从单包到无穷多个高度窗

对 (5) 在所有允许的二次幂 $M$ 上相加。每个 $(\ell,s)$ 至多由 $\ell/(A+1)\le M\le1/s$ 的矩形覆盖，次数至多为 $C_A(\ell s)^{-3/2}$。而
$$
\ell^{-2}\frac{dy}{y^{3/2}}
=\sqrt d\,(\ell s)^{-3/2}ds .
$$
由单包公共角的 Parseval 公式，$V_P(y)$ 等于 $2/\pi^2$ 乘以 $\sum_{\ell\ge1}\ell^{-2}|S_\ell(\ell d y)|^2$，用辅助坐标时再对它平均。故
$$
\int_{4B}^{C X^2} V_P(y)\frac{dy}{y^{3/2}}
 \gg_{\epsilon} \frac KX\log B .
\tag{6}
$$
同块所有包相加，$K/X$ 的和为一。取 $0<a<b<1/(2-2\alpha)$，对 $Z^a\le B\le Z^b$ 中所有二进块相加，(6) 的积分区间都在 $[Z^a,Z]$ 内。利用定理的协方差条件得到
$$
\int_{Z^a}^Z V(y)\frac{dy}{y^{3/2}}\gg (\log Z)^2 .
$$
左端可用 $O(\log Z)$ 个二进窗覆盖，每窗积分至多为 $\mathscr V_R/\sqrt R$。所以必有 $Z^a/2\le R\le Z$ 满足 (2) 所需的下界。令 $Z\to\infty$ 即得。$\square$

**范围。** 对数损失在这里来自许多高度尺度的联合检验，不能由 (2) 断言每个窗都大。若坚持使用临界长度的包，必须让包间负协方差也能在这些尺度上累积。整块端部平滑直接超出了 (1) 的长度范围。

[§12.204　整块方案](3-12-near-floor.md#main) · [§12.200　逐位对照](3-12-near-constant.md#main) · [§11.38　复算](3-11-nearby.md#figure) · [§12.206　同时对齐三种频率](3-12-joint-scale.md#setup)
