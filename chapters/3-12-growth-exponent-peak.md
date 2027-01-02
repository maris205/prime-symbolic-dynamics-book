# 第十二章 §12.484　在旧点附近选出可以共同测试的新点

<a id="main"></a>

## 一　按局部点数决定测量长度

称[满足两项计数界](3-12-growth-exponent-shift.md#main)式 (6) 的保留旧点为好点，且只在该节 (3) 的事件上使用。所有计数均含重数。目标是在好点附近找到一批点，既可以贡献正对角，又不至于在扣低频时付出过大的代价。

**引理 12.762（邻域选择）。** 取[核衰减常数](3-12-growth-exponent-kernel.md#main) $c_1$。可由 $\lambda_0$ 中的完整原子选出子表 $\sigma_i$，下标 $i\ge0$ 在本节只表示点数档，$n_i=2^i\ll d_+^2(1+H)^8$。每个子表内同一原子至多取一次，允许不同子表交叠。对每组有
$$
 \sum_i \frac{\mathbb E\|\sigma_i\|}{n_i}\gg A .
\tag{1}
$$
对每个 $s\in\sigma_i$，按全表 $\lambda$ 的原子计数有
$$
 \begin{aligned}
 \sum_{z\in\lambda}\exp(-c_1\sqrt{\rho(s,z)})&\ll n_i,\\
 \frac1C\sum_{h<C}\sum_{z\in\lambda}
       \exp(-c_1\sqrt{\rho(s+(h/C,0),z)})&\ll \epsilon+o(1).
 \end{aligned}
\tag{2}
$$
第二个隐常数与 $\epsilon$ 无关。

**证明。** 对每个好点 $u$，记 $N_u(t)$ 为 $\lambda_0$ 中距离不超过 $t$ 的点数，$t\ge0$。固定 $0<\kappa<c_1/4$，在所有 $t$ 上最大化
$$
 N_u(t)\exp(-\kappa\sqrt t).
\tag{3}
$$
只需检查零及有限个原子距离，平局取最小值。因 $u$ 自己在表内，最大值至少为一。而 $N_u(t)\le K_4d_+^2(1+t)^8$。故取 $K_2$ 充分大后，$H=K_2\log^2(2d_+)$ 保证最大位置 $r_u\le H$。这里 $K_4$ 由旧质量及第一项计数界确定，不依赖 $K_2$，因为该计数只用 $H/Y_0=S/(K_3d_+)$。

取 $n=N_u(r_u)$。对该球内任一点 $s$ 和 $t\ge0$，
$$
 N_s(t)\le N_u(r_u+t)
 \le n\exp\big(\kappa(\sqrt{r_u+t}-\sqrt{r_u})\big)
 \le n e^{\kappa\sqrt t}.
\tag{4}
$$
依整数环带求和即得 (2) 第一行在 $\lambda_0$ 上的界。第二行用 $\rho(s,u)\le H$，每项指数衰减由常数乘 $(1+\rho(u+(h/C,0),z)/H)^{-8}$ 控制，故可直接用 $F_u$。

## 二　远点很多时不能把总点数当作误差常数

对 $z\in\nu-\nu_0$，它与 $u$ 的角距离至少 $G^{-.82}$，而 $s$ 的角位移至多 $H/(a_*Y_0)=G^{-1+o(1)}$。因此即使平移空间坐标，角距离乘 $a_*Y_0$ 后仍至少 $G^{.18-o(1)}$。不能直接乘以展开后的 $N_*$，因为其中 $Q$ 可能很大。

按 (1) 的[实际空间网格](3-12-growth-exponent-lift.md#main)，第 $l$ 层展开后的空间坐标落在网距 $1/(QM_l)$ 的半格网上，每格至多 $L_l$ 个角根。故任意宽 $1/(U_*Y_0)$ 的空间条至多有
$$
 L_l(1+M_l/(CY_0))=G^{1+o(1)}
$$
个点。指数衰减的一部分用于角距离，余下部分沿空间条可和。对所有层和所有平移平均后，远点所给误差仍为 $o(1)$。这补全了 (2)。

最后，把 $n_i\le n<2n_i$ 的全部球内 $\lambda_0$ 原子取并，得 $\sigma_i$。由[未平移的旧点计数](3-12-growth-exponent-shift.md#main)式 (2)，半径至多 $H$ 的各球交叠次数有界。每个好点所在球至少提供 $n_i$ 个点，除以 $N_*n_i$ 再相加并取平均，即得 (1)。$\square$

[§12.483　平移计数](3-12-growth-exponent-shift.md#main) · [§12.485　按档合成](3-12-growth-exponent-bound.md#main)
