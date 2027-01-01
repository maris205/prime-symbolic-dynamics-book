# 第十二章 §12.370　把整张频率网络安排到真实筛层

<a id="main"></a>

## 一　每个基点同时安排全部分母

**引理 12.652（预定日程）。** 在[参数范围](3-12-mixed-network-rule.md#setup)内，以下相位表可以按原记忆条件布置，且满足逐块原权重上界。

**证明。** 取最近 $L_m$ 个筛孔为物理层的周期因子，记
$$
 L_m=\min\{m,\lceil32(\log_2(2m))^{16}\rceil\},\qquad
 K_i=\prod_{v=0}^{i-1}p_{r-v},\qquad f=2^r K_{2PD}.
$$
在目标层 $r$ 取一块，绕数 $f$，相位零。取 $P$ 个基点下标 $i=PD+jD$，$0\le j<P$。在每个基点令 $K=K_i$，对每个 $1\le C\le D$ 取
$$
 H=K_{i+C-1}=Kd,\quad
 \kappa=H/C,\quad q=fC/H,\quad h=\lfloor\log_2\kappa\rfloor .
\tag{1}
$$
这里 $H$ 表示支路短周期。$H\mid f$，$(C,H)=1$。层距 $h,h+1$ 各取一块。不同支路的短周期下标互异，前后两项对数位置之差至少为 $\log_2 p_{r-2PD}-\log_2 D$，故各层对不交。$\log_2 p_r\sim b$，$h\le(2+o(1))PD b$，$h+2PD+1$ 小于两层记忆长度，所以 $H$ 整除所在物理周期。各个 $r=4^j$ 的日程分离。所有未指定列用绕数一、相位零。

<a id="table"></a>

## 二　一个角度兼顾全部谐波

令
$$
 F=K_{i-1}\lfloor w K/K_{i-1}\rfloor,\qquad
 A=\frac{8D^2}{P},\quad L=32D+1,\quad
 \tau_n=-\lambda_{C,n}/(2D).
$$
$F/K=w(1+O(1/(w p_{r-2PD})))$，相对误差小于 $b$ 的任意固定负幂。使用[前缀舍入](3-12-offcenter-table.md#main)，在 $x_s=C(s+1/2)/H$ 处给活动类 $0\le v<L$ 的权重
$$
 p_v(x_s)=\frac A L\left[1-\frac1D\sum_{n=1}^D(-1)^{n+1}
      \cos(2\pi n x_s)\,\tau_n\cos(2\pi n v/L)\right].
\tag{2}
$$
另设不活动类权重 $1-A$。$|\tau_n|\le1/2$，故各权重非负。增大 $L$ 保留了 $L>2D$，还能在更大范围内排除小数相位的混叠。按最大欠额规则给每列选定一类，活动列取绕数 $q$、相位
$$
 \phi_s=(J(Y_t)+v/L)/\kappa,\qquad
 J(y)=K\lfloor dy\rfloor+\lfloor F\{dy\}\rfloor .
\tag{3}
$$
$t$ 是本类中连续的编号，与高度积分变量无关。对每个物理块和每类各用独立的[分层序列](3-12-sync-table.md#strata)。把面积坐标 $V$ 的二进位预先分给这些可数多的抛币即可。两相邻块使用同样的权重与列分类，分层序列相互独立。表在模 $H$ 上制成后重复。

<a id="energy"></a>

## 三　先验核对所有角阶

[多圈相位表的证明](3-12-offcenter-energy.md#main)只用到 $L>2D$ 及其显示的能量参数。这里将其 $w_0$ 换成 $w$。总变差参数为 $w_1\asymp Cw,C_1=C,p=d$。整数部分的平均记为 $\beta_l$，以 $H$ 为周期。模 $H$ 上乘 $C$ 是置换，故由 Parseval，
$$
 \sum_{l=1}^H|\beta_l|^2=H/(dF)\asymp 1/w .
$$
首周期内[能量引理 (1)](3-12-offcenter-energy.md#main)中的乘子至多一，后续周期按 $m^{-3/2}$ 求和。于是每块的原权重至多为常数乘
$$
 L^4\sqrt A+A^2/w+
 L\sqrt A\log^2(2/A)
 \big(\sqrt{Dw}\,PD b+\sqrt D\,Db\big)+A .
\tag{4}
$$
前两项分别为 $O(b^{-2})$ 与 $O(1)$。含 $\sqrt w$ 的项 $\ll\sqrt{PD^7 w}\, b\log^2 b\ll1$，另一项 $\ll D^{7/2}b\log^2 b/\sqrt P=o(1)$。完整物理周期的重复不改变估计。$\square$

这是一套对所有高度预先固定的可测函数。给定 $V$ 后每行关于 $U$ 仍均匀，位置导数为零。先把所需的相位平移除以绕数，作[分条前的可测水平剪切](3-12-dual-rule.md#model)，再用[分条映射](3-12-wind-return.md#map)实现保面积双射。[自伴接合与紧预解式](3-12-merge-return.md#operator)沿用原构造。用到独立性的地方仅是中心化抽样误差的合计，主要波仍由同一个 $U$ 驱动。

[§12.369　常数](3-12-mixed-network-constant.md#main) · [§12.371　精确相遇](3-12-mixed-network-envelope.md#main)
