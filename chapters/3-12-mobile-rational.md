# 第十二章 §12.257　把完整方差按有理频带重排

<a id="main"></a>

## 一　哪些频率还会相遇

取[上一节的截断](3-12-mobile-tail.md#main)，保留 $N/H\le X\le NH,\ k\le K,\ 1\le j\le J$。各层 $M=M_r$ 一致满足 $M/m=1+o(1)$，因为 $|\log X-\log N|\le\sqrt{\log N}$。固定 $V$，令
$$
\begin{aligned}
D_{B,k,j}(u)
 &=\frac1M\sum_{s=0}^{M-1}
   \exp\big(\mathrm i k\epsilon_r F_{l_r,V}(2\pi(s/M+P_r(u)))\big)e(-js/M),\\
B_{B,k,j}(u)
 &=\tfrac12\left(e(kx_B)D_{B,k,j}(u)
        +e(-kx_B)\overline{D_{B,k,-j}(u)}\right).
\end{aligned}
\tag{1}
$$
写 $C_{l,V,j}(x)$ 为 $\exp(\mathrm i x F_{l,V}(\theta))$ 的第 $j$ 个 Fourier 系数。由[余数求和](3-12-dual-separation.md#main)，
$$
 D_{B,k,j}(u)=\sum_{a\equiv j\bmod M}
 C_{l_r,V,a}(k\epsilon_r)e(aP_r(u)).
\tag{2}
$$
给定正有理数 $\delta$，记 $w_k=kN\sqrt{ct/\delta}$。定义
$$
 A_\delta(t)=
 \sum_{\substack{B,k,j\ {\rm retained}\\ kj/M_r=\delta\\ X\le w_k<2X}}
 e\big(-j/(2M_r)+\Delta_{B,k,\delta}(t)\big)
 B_{B,k,j}(w_k/X).
\tag{3}
$$
$\Delta$ 由[§12.207 式 (1)–(2)](3-12-joint-poisson.md#main)定义，其中 $d$ 换成 $\delta$。特别地，角阶、格点频率同时加倍，驻点地址不动，修正严格满足
$$
\Delta_{B,2k,4\delta}(t)=2\Delta_{B,k,\delta}(t).
\tag{4}
$$
这是因为驻点方程的参数只含 $k^2/\delta$，相位前因子正比于 $\sqrt\delta$。

**命题 12.534（有理频带公式）。** 令
$$
\mathcal E(S)=\frac{\sqrt c}{\pi^2}
 \sum_{\delta\in S}\delta^{-3/2}\int_1^2\sqrt t\,\mathbb E_{U,V}|A_\delta(t)|^2\,dt.
$$
只对截断中实际出现的正有理数求和。记 $\mathcal I_R=\mathcal E(\mathbb Z_{>0})$，
$\mathcal D_R=\mathcal E(\mathbb Q_{>0}\setminus\mathbb Z)$。则
$$
\boxed{\displaystyle \mathscr V_R/N=\mathcal I_R+\mathcal D_R+o(1).}
\tag{5}
$$
相同的 $\delta$ 先合并复振幅再取模方。若 $\delta$ 不是整数，它的既约分母恰为新素数 $M_r$，所以不可能由另一层提供抵消。

<a id="stationary"></a>

## 二　允许截断和周期一起增长

**证明。** 为使固定周期的余项保持足够小，下面给出各步的依赖。记 $p=\alpha/(1-\alpha)<1$。固定有限个 $H$ 的幂次相乘仍是 $N^{o(1)}$。截断内 $X=N H^{O(1)}$，$h=N^pH^{O(1)}$，这里也用这个记号表示相应的双边多项式界。

先以 $n+\kappa_h,\ \kappa_h=1/2-3/(2h)$ 代替 $v_n/h$，见[调和中点式](3-12-joint-poisson.md#grid)。每组相位代价为 $O(H^{O(1)}/X)$，慢变相位的 $n/X$ 也可换为 $(n+\kappa_h)/X$。除以 $\sqrt N$ 后合计 $O(N^{-1/2}H^{O(1)})$。在 $n=Ml+s$ 上以 $v=(n+\kappa_h)/N$ 作 Poisson 求和，正高度支的相位除去 $N$ 为
$$
 \Phi_j(v)=ck\sqrt{t^2/v^2-h^2/N^2}+(j/M)v ,
$$
格点因子为 $e(-j(s+\kappa_h)/M)/M$。振幅为实际端部权重乘慢变角余弦。对 $v$ 的总变差为 $H^{O(1)}$，前两阶导数至多为 $N^{ap/4}H^{O(1)}$，$a=1,2$。

按[移动端点的驻相估计](3-12-joint-finite.md#uniform)，列出归一化后的误差。各列的密度和为一，保留项数至多 $H^{O(1)}$。

- $|j|>J$ 时 $|\Phi_j'|\gg |j|/M$，因为支撑上第一项的导数为 $O(KH^2)$。两次分部给出 $O(N^{-3/2+p/2}H^{O(1)}j^{-2})$。$-J\le j\le0$ 的导数模至少为 $H^{-O(1)}$，一次分部给出 $O(N^{-1/2}H^{O(1)})$。
- 对 $1\le j\le J$，取包含支撑与极限驻点的区间 $[H^{-C},H^C]$，$C$ 为充分大固定数。相位严格凸，二阶导数有 $H^{-O(1)}$ 下界，三阶导数为 $H^{O(1)}$。在实际驻点两侧距离 $N^{-2/5}$ 以外用一阶导数，代价为 $O(N^{-1/10}H^{O(1)})$。内部以二次相位和驻点振幅代替，误差为 $O((N^{-1/10}+N^{-3/10+p/4})H^{O(1)})$，由三次余项和振幅一阶导数直接积分得到。
- 将曲率因子和慢变角余弦改在极限驻点 $w_k/N$ 读取，代价 $O(N^{2p-2}H^{O(1)})$。格点相位以 $1/2$ 代替 $\kappa_h$ 的代价为 $O(N^{-p}H^{O(1)})$。端部权重换成 (3) 的指示函数，仅在长度 $O((N^{-p/4}+N^{2p-2})H^{O(1)})$ 的高度集上有差异，取二范数仍省固定幂次。

由[驻相值与曲率](3-12-joint-poisson.md#stationary)，乘入 $1/k$ 后的振幅为 $(ct)^{1/4}/(\sqrt2\,\delta^{3/4})$。把余数列相加再取虚部，得到
$$
 \frac{T_*}{\sqrt N}
 =\frac{\sqrt2}{\pi}(ct)^{1/4}\sum_{\delta}
 \delta^{-3/4}\operatorname{Im}\big(e(2N\sqrt{c\delta t}+1/8)A_\delta(t)\big)
 +O_{L^2}(N^{-\eta}H^{O(1)})
$$
其中 $\eta>0$ 可依赖 $\alpha$。实际宽度修正留在相位中，不要求它很小。

<a id="gap"></a>

## 三　接近的素数仍是不同的频带

若 $d/M\ne d'/M'$，则 $|dM'-d'M|\ge1$。在截断内，这给出 $|\sqrt\delta-\sqrt{\delta'}|\ge H^{-O(1)}$。相位修正的前两阶导数至多为 $N^{2p-1}H^{O(1)}$，比 $NH^{-O(1)}$ 小固定幂。在各活跃区间交集内，慢变振幅的一阶导数为 $H^{O(1)}$。因此不同频带的差频和全部和频经一次分部积分合计为 $o(1)$。同频的模方留下 $1/2$，再用[引理 12.533](3-12-mobile-tail.md#main)即得 (5)。最后的分母断言来自素数整除性。$\square$

[Lean 整数证明](../lean/MobilePeriod.lean)核对交叉乘积的间隔和非整倍数的分离。特别地，虽然 $p_{r+1}/p_r\to1$，相邻两层的非整数波仍不能当作同频波。高度相位还要乘 $N$，这个因子会放大频率差。

[§12.256　统一截断](3-12-mobile-tail.md#main) · [§12.258　两类能量](3-12-mobile-split.md#main)
