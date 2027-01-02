# 第十二章 §12.503　同一相位密度中有两种集中尺度

<a id="main"></a>

## 一　按较小的包络次数估计

固定一个标签，写 $m_-=\min(m_1,m_3)$，$\theta_-=\min(\theta_{\lambda,1},\theta_{\lambda,3})$，$\beta_0=23/24$。给定 $V_0$ 后，每个物理块内各细类的分层抽样相互独立。不同块可采用任意耦合，只要求每块给定 $V_0$ 的联合律不变。

**命题 12.783（两种宽度的预算）。** [联合返回](3-12-joint-modes-table.md#main)满足[逐块原权重界](3-12-sync-rule.md#model)。在实际驻相地址上，一个细类的低空间中心化谱范数平方至多为
$$
 O\left(A\theta_-^{-1/2}\beta_0^d\right)+O(G^{-1+o(1)}).
\tag{1}
$$

**证明。** 取足够大的次数上界 $D_0=10(2\max_h m_h+s)P$，$\log D_0\asymp b\log b$，把角圆等分为 $Q=\lceil(2D_0)^8\rceil$ 段，质量记为 $u_j$。由 $\rho_\sigma\le D_1(u)+D_3(3u)$，平方根次可加和[平方根积分估计](3-12-recursive-lobes-product.md#main)给出
$$
 \sum_j\sqrt{u_j/Q}
 \ll \sum_{h=1,3}\int_0^1\sqrt{D_h(hu)}\,du+D_0/\sqrt Q
 \ll m_-^{-1/2}\beta_0^d .
$$
只对包络估导数，因每个包络的系数模至多一，导数为 $O(D_0^2)$。取段上确界的损失正是上式中的误差量级。大的载频没有进入导数。

应用[两种求和](3-12-recursive-lobes-energy.md#main)，实际地址给出 (1)，整块中心化原权重至多
$$
 O\left(\sqrt A\log(2Q)+A+\sqrt{A/m_-}\,\beta_0^d\log G\right).
\tag{2}
$$
最后一项 $\ll \beta_0^d/(S\sqrt{\theta_-})\le\beta_0^d$。整数端同块有 $O(b)$ 个细类，但深度均为 $s$，$b\beta_0^s=o(1)$。接收端同一层对每个深度只有有界多个细类，按几何级数求和。其余两项即使乘 $O(b)$ 也趋零。

## 二　确定项和其余所有空间模

舍入的每类循环偏差 $O(b)$，所有类的总比例 $O(bA)$。按[原权重中的掩码估计](3-12-recursive-lobes-budget.md#main)，每阶确定舍入的空间范数平方 $\ll b^4\sqrt{bA}$。共同位置平移只乘模一因子。对理想均值，用[式 (4)](3-12-joint-modes-table.md#main)、$kj/G\asymp h^2$ 和 Parseval，单标签每阶组的原权重至多为常数乘
$$
 A^2 h^{-3}\int D_h^2\ll A^2 m_h(3/2)^s\ll A(3/2)^s .
$$
即使同块先加范数再平方，代价 $\ll b^2 A(3/2)^s=o(1)$。这就证明了逐块界。

在实际地址上，写 $x=j/G$。低空间模须 $k\gg G/C^2$，舍入再乘角阶尾和 $O(C/\sqrt G)$。$x\ge1/2$ 时须 $k\gg a^2$，按周期 Parseval，空间权和与角阶尾合计 $O(1/a)$。同绕数的公共平移在取模前可去掉。普通表被扣除的活动列也满足相同估计，因为总标签概率不随空间位置改变。详见[全谱尾项](3-12-recursive-lobes-upper.md#other)。以上各项对全部标签按范数相加仍为 $O(b^{-\infty})$。$\square$

[§12.502　联合表](3-12-joint-modes-table.md#main) · [§12.504　整段能量](3-12-joint-modes-bands.md#main)
