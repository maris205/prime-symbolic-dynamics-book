# 第十二章 §12.413　同一批筛层能否接走邻波和中心

<a id="main"></a>

## 一　把三个要求放到一张表里

[前一组稠密网格](3-12-actual-frequency-limits.md#next)能让大量邻波相消，但两个平移就能把关键一侧筛去。现在让许多绕数共用**完全相同的短周期**，再把这些短周期逐层嵌套。每个周期只设一个整数端。它用同一个绕数和同一张列角表接收所有邻波，同时在原始中心给出非零补偿。

沿用[逐块原权重模型](3-12-sync-rule.md#model)，$0<\alpha<1/3$。写 $e(x)=\exp(2\pi i x)$，$z=\log_2\sqrt R$，$V_*=\mathscr V_R/\sqrt R$。第一阶正侧读数先去宽度、乘二，以 $y=\omega/f$ 标记 $(\delta,\omega)=(y,fy)$。目标中心 $y=1$ 的读数为 $-1$。负侧也要计入完整方差。

**定理 12.693（共享短周期的联合补偿）。** 存在一列预定的目标窗和一族单行角度均匀、逐块原权重平均有界的可逆保面积返回，保留自伴接合和紧预解式。以 $b\sim\log_2 z$ 编号，令 $N$ 为共享周期的组数，$L$ 为每组的大分母绕数数目，$\xi$ 为[层距参数](3-12-difference-network-schedule.md#main)，则
$$
 N\sim b^{42},\qquad L\sim b^4/10,\qquad \xi\sim2\log b/b .
$$
可预选任意 $\xi\le\lambda\le1$。同一构造满足下列结论。

1. 每组三个不同的大分母绕数都能产生非零的[实际差频三元组](3-12-difference-network-relation.md#main) $d_1+d_2=d_3$，其中 $d=\omega-f$。在任一固定半宽 $0<\rho\le1/64$ 的第一阶检测段，大分母端单独合并后的[最小残差](3-12-difference-network-resistance.md#main)满足
$$
 \inf_{\#\mathrm{supp}\le m,\ p(0)=1,\ \|c\|_1\le K}
       \mathcal R_1(p)\asymp_\rho N/m,
 \qquad 1\le m\le L/(4K^2),\quad K\ge1 .
\tag{1}
$$
2. 同时开启整数端，所有大分母端的理想低空间读数逐频率抵消。原始第一中心变成 $-1+\lambda$，实际中心在 $L^2(V)$ 中的误差小于 $b$ 的每个固定负幂。这里抵消的是配对的两个分量，同一位置还可以叠加新的波。
3. 以关掉这两端的模型为基准，$V_0\asymp1$。完整方差满足
$$
 \boxed{\displaystyle V_*=V_0+C_c\big(\lambda^2-2\lambda+
              \lambda^3/\xi^2\big)+\mathcal R+o(\lambda),\qquad
 0\le\mathcal R\ll\lambda ,}
\tag{2}
$$
其中 $C_c=\sqrt c\int_1^2\sqrt t\,dt/(2\pi^2)$，$c=\nu/2$。

## 二　最容易漏掉的部分

取 $\lambda=1$，两个方向的第一中心都只剩均方可忽略的误差，而 $V_*\sim C_c/\xi^2$ 发散。新增代价来自离中心极近的非零频率。下文分别给出[完整谱计算](3-12-difference-network-total.md#main)、[不依赖这张相位表的下界](3-12-difference-network-floor.md#main)及[一般网络的缩窗检验](3-12-difference-network-window.md#main)。这三条所用的假设不同。

[§12.412　问题](3-12-actual-frequency-limits.md#next) · [§12.414　日程](3-12-difference-network-schedule.md#main) · [§11.57　图与复算](3-11-difference-network.md#figure)
