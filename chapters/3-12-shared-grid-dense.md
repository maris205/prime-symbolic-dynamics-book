# 第十二章 §12.395　分母有多大和需要多少个素数

<a id="main"></a>

## 一　允许多少种素因子

**推论 12.676（必要的素数个数）。** 设 $D$ 如[定理 12.675](3-12-shared-grid-cover.md#main)，$\Lambda\le2z^{19/40}$，$\epsilon_z\to0$。对每份输入，在所有使该定理 (1) 成立的素数集合中取最小基数，再取本质上确界，记为 $s_z$。若 $V_*\to0$，则
$$
 \boxed{\displaystyle
 s_z\ge2\log_2(1/\epsilon_z)-O(1).}
\tag{1}
$$
例如 $\Lambda\le(\log z)^a$，$a>0$ 固定，$Q=D$ 时，
$$
 s_z\ge2\log_2\!\left(\frac{\log z}{\log\log z}\right)-O_a(1).
$$
因此只靠固定有限组素数生成分母，哪怕指数任意增长、层距十分稠密，也无法在这个记忆范围内实现突破。

**证明。** 若 (1) 失效，取子列使 $2^{s_z/2}\epsilon_z\to0$，则[平移数上界](3-12-shared-grid-filter.md#remove)给出定理 12.675 的条件，矛盾。这里先对每份输入优化集合，并不要求所有输入共用一张素数表。$\square$

<a id="example"></a>

## 二　所有层距都能连接到中心的一组二次幂分母

沿用[§12.386 的目标和记忆](3-12-shared-grid-schedule.md#layers)，另作一套后层日程。令 $P=p_r,\ H=\lfloor\log_2 P\rfloor$。对每个 $12\le h\le H$ 取
$$
 C_h=2^{H-h},\qquad q_h=f C_h/P,\qquad a_h=P/C_h .
$$
在层距 $h,h+1$ 各准备一列，绕数为 $q_h$。每个物理块内需要至多两列，用模 $P$ 的不同列，其他列绕数一，相位全零。这里 $P$ 整除物理周期。单列的非零空间系数模为 $1/P$，带权平方和 $\ll P^{-1/2}$，按角阶求和仍有界。选择每层的一块即可。

对 $1\le u<2$，因 $a_h/2^h=P/2^H\in[1,2)$，每个层对恰有一个地址有效。取 $k$ 为最接近 $a_h$ 的整数，$|k/a_h-1|\le1/(2a_h)<1/64$。空间整数条件也满足。这条波 $y=k C_h/P$ 同时落在 $h=H$ 的网格上，该网格还能读到中心 $y=1$。因而每个层对都能连到目标，实际的单列读数非零。所用层距倒数和至少为常数乘 $\log H$，最大分母为 $2^{H-12}$。小层距和或小分母这两种检验均不能直接覆盖此图。取 $\mathcal S=\{2\}$ 就满足新判据。

这个例子说明图的连通性。单列振幅很小，不能据此推断抵消很强。定理 12.675 同样适用于任意重新安排的列，只要保持其预算、记忆条件和分母限制。

<a id="optimal"></a>

## 三　精确消去整类频率时，两个取值已经最省

**命题 12.677（有限平移的最小支撑）。** 给定 $N\in\mathbb N_{>0}$ 及有限素数表 $\mathcal S$，置 $P_p=p^{v_p(N)+1}$。设
$$
 \mathcal L=\sum_{t\in A} c_t\tau_t,\qquad
 A\subset\mathbb T\text{ 有限},\quad c_t\ne0,\quad\sum_t c_t=1 .
$$
若对每个 $p\in\mathcal S$ 及所有 $\omega\in P_p\mathbb Z$ 都消去 $e((\omega-N)x)$，则 $|A|\ge2^{|\mathcal S|}$。[两点平移的复合](3-12-shared-grid-filter.md#main)达到等号。

**证明。** 固定 $p$。对任意整数 $l$ 有
$$
 \sum_{t\in A} c_t e(-Nt)e(lP_pt)=0.
$$
将 $P_pt$ 相同的点归组。对互异的 $e(P_pt)$ 取连续的 $l$，由 Vandermonde 矩阵可逆，每组的 $c_t e(-Nt)$ 之和必须为零。故每个非空组至少有两个不同点。

令 $P_*=\prod_{p\in\mathcal S}P_p$。任取一个含支撑点的 $(1/P_*)\mathbb Z/\mathbb Z$ 陪集。上述每组都完全留在自己的陪集内。把该陪集平移到零，再按中国剩余定理写成 $\prod_p\mathbb Z/P_p\mathbb Z$。固定 $P_pt$ 相当于固定除了第 $p$ 个坐标外的所有坐标。于是每条非空坐标线至少有两点。对维数归纳，最后一个坐标至少有两个非空切片，每个切片的其余坐标仍有同样性质，故至少有 $2^{|\mathcal S|}$ 个点。$\square$

这一最小性只针对要求精确消去每个完整倍数类的有限平移算子。若只消去实际出现的波，或允许小误差，支撑可能更小。

[§12.394　素因子判据](3-12-shared-grid-cover.md#main) · [§12.396　结论与后续](3-12-shared-grid-limits.md#main)
