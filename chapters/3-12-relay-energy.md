# 第十二章 §12.342　把一张相位表提升到素数倍周期

<a id="setup"></a>

## 一　复制整数部分，单独安排小数部分

取短周期 $K=dP$，整数 $1\le F\le P$，$w=F/P$。正向输出用 $d=1$，复制上一张表时 $P$ 为旧周期，$d$ 为新加的素数。把活动列以 $t=0,1,\ldots$ 顺序编号。它们占比为 $a+O(1/K)$，任意连续区间中计数与 $a$ 乘长度之差有绝对常数界，$aK\ge1$。令 $x_s=(s+1/2)/K$，取
$$
 J(y)=P\lfloor dy\rfloor+\lfloor F\{dy\}\rfloor,\qquad
 \phi_s=(J(Y_t)+\eta_s)/K .
\tag{1}
$$
$Y_t$ 用[二进分层抽样](3-12-sync-table.md#strata)。另在各活动列独立抽取 $\eta_s\in[0,1)$，与分层表独立。给定整数 $D\ge1$、符号 $\sigma=\pm1$，其密度为
$$
 \rho^\sigma(\eta\mid x)=1+\frac{\sigma}{D}
 \sum_{n=1}^D(-1)^{n+1}\cos(2\pi n x)\cos(2\pi n\eta).
\tag{2}
$$
每个余弦乘积的绝对值至多一，故密度非负，积分为一。活动列共用一个绕数。计算能量时只计这些列的变换，其余列暂时置零。

<a id="main"></a>

## 二　复制的额外代价

**引理 12.624（提升表的能量）。** 用 $\mathcal H$ 表示[短周期空间范数的平方](3-12-sync-budget.md#main)，令 $Q$ 为活动列指示函数。则
$$
 \mathbb E\sum_{l\ge1}l^{-3/2}\mathcal H(Qe(l\phi))
 \ll D^2\left[\sqrt a\log(2d)+\sqrt{aw}\log(2K)\right]+a^2/w .
\tag{3}
$$
正负角阶相同，重复至整周期保持此界。

**证明。** 写 $g_l(y)=e(lJ(y)/K)$，均值为 $\beta_l$。$J$ 逐段递增。段内总变差贡献为 $O(lw)$，段间跳跃至多 $d-1$ 次，每次振幅至多二。也可以对整个单调序列用总相位变化 $2\pi l$。故
$$
 \operatorname{Var}g_l\ll v_l:=lw+\min(l,d),\qquad
 \sum_{l=1}^K|\beta_l|^2=\frac{K}{dF}=1/w .
\tag{4}
$$
第二式是 $dF$ 个等质量整数的 Parseval 等式。

先减去给定分层表后关于 $\eta_s$ 的条件均值。独立余量在每个空间指标上的均方至多为 $C a K^{-1}\min(1,l/K)^2$，因为 $|e(l\eta_s/K)-1|\le2\pi l/K$。乘入空间权重求和至多为 $C a\sqrt K\min(1,l/K)^2$。再以 $l^{-3/2}$ 求和得 $O(a)$。

写 $\chi_l(x)=\int_0^1e(l\eta/K)\rho^\sigma(\eta\mid x)\,d\eta$。有
$$
 |\chi_l|\le1,\quad |\chi_l-1|\ll\min(1,l/K),\quad
 \operatorname{Var}_x\chi_l\ll D.
$$
条件均值为 $Q\chi_l(x_s)g_l(Y_t)$。其中 $Q\chi_l\beta_l$ 的能量按[相干项估计](3-12-sync-budget.md#mean)处理。$Q$ 的短和偏差有界且均方 $\ll aL$，故 $\mathcal H(Q)\ll\sqrt a$。含 $\chi_l-1$ 的部分每个系数至多为 $C a\min(1,l/K)$，再用 (4) 的周期平方和，合计 $O(\sqrt a+a^2/w)$。

<a id="fluct"></a>

## 三　把分层波动加到所有角阶

对连续 $b$ 个活动编号，[分层方差证明](3-12-sync-table.md#strata)只用到了总变差和模有界。因此 $g_l-\beta_l$ 的部分和均方至多为
$$
 C\min\{b,\ v_l(1+\log_+(b/v_l))^2\}.
$$
对 $\chi_l(x_s)$ 分部求和，每个前缀都可用上式右端作界。均方范数用三角不等式，平方后多出 $O(D^2)$。再依[短和分段与空间求和](3-12-sync-budget.md#random)，长度 $L$ 的空间区间只需将 $b$ 换为 $aL$。当 $aL<1$ 时，活动数有界，含活动列的起点比例为 $O(aL)$，且 $v_l\ge1$。得到每阶空间代价
$$
 \ll D^2\min(\sqrt{a v_l},a\sqrt K).
$$
在 $l\le K$ 上，$\sqrt{lw}$ 一项产生 $\sqrt{aw}\log(2K)$，$\sqrt{\min(l,d)}$ 一项产生 $\sqrt a\log(2d)$。更高角阶用第二个界求和即得 (3)。$\square$

两种相位表可以占据同一物理块的不同列。若绕数相同，先将变换相加，再用 $|x+y|^2\le2(|x|^2+|y|^2)$。这里每个节点至多要合并两张表，常数不会随接力次数相乘。

[§12.341　定理](3-12-relay-rule.md#main) · [§12.343　日程](3-12-relay-schedule.md#main)
