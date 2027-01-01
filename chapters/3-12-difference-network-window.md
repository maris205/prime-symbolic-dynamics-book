# 第十二章 §12.422　缩窗后的必要残差

<a id="main"></a>

## 一　只保留越来越靠近中心的波

沿用[定理 12.679](3-12-actual-frequency-cost.md#main)及其[输入与分组](3-12-actual-frequency-rule.md#setup)。特别地，$0<\alpha<1/3$，逐块原权重平均一致有界，$D$ 为充分大的固定二次幂，$Q\ge D$，且
$$
 \Lambda\le 2z^{19/40},\qquad
 \epsilon_z=\frac{\log(2Q)\log(2+\Lambda)}{\log z}\longrightarrow0 .
$$
选定 $0<\kappa<1$，置 $\rho_-=z^{-\kappa}$，$\rho_+=1/(128D)$。保持原来的目标分量不变，仅将三角权换为 $W_\rho(y-n)=(1-|y-n|/\rho)_+$。记相应的合成和为 $T_{n,\rho}$。

在小分母远层 $d_i>1,\ C_i\le Q$ 中，每列可取一个权重 $0\le w_{i,s}\le1$，整列共用，不能随频率 $y$ 或合成角 $x$ 改变。其加权和记为 $F^w_{n,\rho}$，令
$$
 H^w_{n,\rho}=T_{n,\rho}-b_n-F^w_{n,\rho},\qquad
 H^w_{n,0}=\int_{\mathbb T} H^w_{n,\rho}(x)\,dx,\qquad
 B^w_n=b_n+H^w_{n,0}.
$$
下标 $0$ 表示常数项。因为 $W_\rho(0)=1$，固定列权时它与半宽无关。把剩余部分的常数项并入中心，定义
$$
 \mathcal R^w_{n,\rho}(\mathcal L)
 =\|\mathcal L(H^w_{n,\rho}-H^w_{n,0})\|_2^2 .
$$

**定理 12.702（缩窗与逐列分配）。** 若沿一列窗 $V_*\to0$，则对每个固定 $K\ge1$，存在 $p_*,c_*,\delta>0$，使沿此列每个充分大的窗有概率至少 $p_*$ 的输入集。对其中每份输入，可先选定一个 $1\le n<D$，$|b_n|\ge c_D>0$。在同一输入、同一阶上，同时对

- 所有 $\rho_-\le\rho\le\rho_+$，
- 所有满足 $|B^w_n|\ge |b_n|/2$ 的上述列权，
- 所有整数 $1\le m\le\delta/\epsilon_z^2$ 及至多 $m$ 项的平移滤子 $\mathcal L=\sum_j c_j\tau_{t_j}$，$\sum_j c_j=1$，$\sum_j|c_j|\le K$，

都有
$$
 \boxed{\displaystyle
 \mathcal R^w_{n,\rho}(\mathcal L)\ge\frac{c_*}{m\epsilon_z^2}.}
\tag{1}
$$
常数可依赖固定的模型上界、$D,K,\kappa$。列权和滤子可以在给定输入、阶数和半宽后选择。取全部列权为一，$H^w_{n,0}=0$，就得到原大分母侧在缩窗后的同阶下界。

<a id="scale"></a>

## 二　按缩小后的频带重新分箱

**证明。** 先只处理最小半宽 $\rho_-$。由[小分母层距估计](3-12-mixed-network-flow.md#layers)，每个小分母远层的层距满足
$$
 h\ge\log_2 p_{\lfloor z\rfloor}-\log_2 Q-O_D(1)
 \ge(1-o(1))\log_2 z ,
$$
这里用了 $\log Q=o(\log z)$。所有可能层距的倒数和仍为 $O_D(\epsilon_z)$。令
$$
 X_h=\rho_-2^h,\qquad T_h=2^{\lfloor(\log_2 X_h)/2\rfloor}.
$$
则 $\log_2 X_h=h-\kappa\log_2 z\ge(1-\kappa)h/2$，故 $\log T_h\gg_\kappa h$。这一步用到 $\kappa<1$。

固定绕数 $q$，令 $a=f/q\asymp2^h$。由[地址换元](3-12-relay-packet.md#setup)，空间条件及读表位置与角阶无关。去掉列质量和模一因子，单列的核满足
$$
 \left|\sum_{k\in\mathbb Z} W_{\rho_-}(k/a-n)e(k\theta)\right|
 \ll \frac{X_h}{(1+X_h\|\theta\|)^2},\qquad
 \theta=qx+\phi_s .
\tag{2}
$$
直接计项得 $O(X_h)$，对平移后的三角权作两次差分，其二阶差分的绝对值和为 $O(1/X_h)$，合并即得 (2)。右侧对 $x$ 的积分为 $O(1)$，限制在 $\|\theta\|\ge1/T_h$ 上则为 $O(T_h/X_h)$。

用 $T_h$ 个箱及门槛 $L\ge1$ 作[密箱移除](3-12-relay-guard.md#dense)。以全部候选列作分箱和坏集，不先乘列权。由[跨尺度上界](3-12-critical-scale.md#main)，平均分箱量 $\langle F_{T_h}\rangle\ll_\kappa1/h$。逐绕数换元并扩到整块后，每块的平均坏集长度 $\ll_\kappa1/(h\sqrt L)$，平均疏箱质量 $\ll_\kappa\sqrt L/h$。密箱列在坏集以外用核尾，代价 $\ll T_h/X_h\ll_\kappa1/h$。

将所有坏集取并为 $E_n$，把每列在 (2) 的上界乘以原列质量后相加记为 $J_n(x)$。于是同时对所有列权有 $|F^w_{n,\rho_-}|\le J_n$，且
$$
 \mathbb E_0|E_n|\ll_{D,\kappa}\epsilon_z/\sqrt L,\qquad
 \mathbb E_0\int_{E_n^c}J_n\ll_{D,\kappa}\epsilon_z\sqrt L .
\tag{3}
$$
因而即使逐列权重在输入给定后才选，也无需对这些选择取概率并集。

<a id="uniform"></a>

## 三　一次选阶，覆盖所有较宽的窗口

由[中心下界和投影估计](3-12-shared-grid-cover.md#near)，在概率至少 $p_0$ 的集合上 $\max_n|b_n|\ge c_D$，且 $\mathbb E_0\sum_n\|T_{n,\rho_+}\|_2^2=o(1)$。Parseval 与三角权的单调性给出 $\|T_{n,\rho_-}\|_2\le\|T_{n,\rho_+}\|_2$。在 (3) 中取 $\sqrt L=\gamma/\epsilon_z$。先取小常数 $\gamma$，再取大常数 $C$，由 Markov 不等式和固定的阶数上限，在概率至少 $p_0/2$ 的输入集上可选 $|b_n|$ 最大的一阶，同时有
$$
 |b_n|\ge c_D,\quad |E_n|\le C\epsilon_z^2,\quad
 \int_{E_n^c}J_n\le c_D/(16K),\qquad
 \|T_{n,\rho_-}\|_2\le c_D/(16K).
$$

固定该输入和阶数，简记 $B=B^w_n$，$F=F^w_{n,\rho_-}$。对任一允许的列权与滤子，令 $E'=\bigcup_j(E_n-t_j)$。则 $|E'|\le Cm\epsilon_z^2$ 且
$$
 \int_{(E')^c}|\mathcal L F|\le |B|/8,\qquad
 \left|\int\mathcal L F\right|
 =\left|\int T_{n,\rho_-}-B\right|\ge7|B|/8 .
$$
两式都用了 $|B|\ge c_D/2$。由 Cauchy 不等式，$\|\mathcal L F\|_2\ge3|B|/(4\sqrt{Cm}\,\epsilon_z)$。从中扣除常数项 $B$ 和 $\mathcal L T_{n,\rho_-}$ 的范数至多损失 $9|B|/8$。取 $\sqrt{C\delta}\le1/6$，便有
$$
 \sqrt{\mathcal R^w_{n,\rho_-}(\mathcal L)}
 \ge \frac{|B|}{2\sqrt{Cm}\,\epsilon_z}.
$$
平方得最小半宽上的 (1)。

对固定列权和滤子，记 $h^w_d$ 为剩余部分在偏移 $d\ne0$ 的同频合并系数，尚未乘三角权。由[加权残差公式](3-12-actual-frequency-rule.md#main)，
$$
 \mathcal R^w_{n,\rho}(\mathcal L)
 =\sum_{d\ne0}W_\rho(d/f)^2 |h^w_d|^2 |p(d)|^2,\qquad
 p(d)=\sum_j c_j e(dt_j).
$$
每一项随 $\rho$ 单调不减。最小半宽处的估计已同时覆盖所有选择，故即使在更宽的窗口重新选权和滤子，(1) 仍成立。$\square$

[§12.421　完整谱下界](3-12-difference-network-floor.md#main) · [§12.423　结论与后续](3-12-difference-network-limits.md#main)
