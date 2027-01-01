# 第十二章 §12.359　同一块能接走多少条邻波

<a id="setup"></a>

## 一　逐绕数计数，再按块求和

固定一个末节点 $K$ 和一组正偏移 $\mathcal L\subset[1,W]\cap\mathbb Z$。仅取第一阶正侧
$$
 \lambda_\ell=1+\ell/K,\qquad
 Z_\ell=Z_+(\lambda_\ell,1;t).
$$
对新增的绕数 $q$ 写 $a'=f/q=T/C$，$(T,C)=1$。命中时由[式 (1)](3-12-offcenter-rule.md#model)
$$
 k=a'\lambda_\ell,\qquad j/M_m=1/a',\qquad
 v=\frac{a'}{2^h}\sqrt{5t\lambda_\ell/4},\qquad h=m-r .
\tag{1}
$$
要求 $1\le v<2$。因 $k\ge1$，$a'\ge1/\lambda_\ell$，故大窗中 $h\ge0$。固定 $h$ 时 $a'\asymp 2^h$。每个绕数命中的偏移都落在 $\ell\equiv-K\bmod C$。

<a id="main"></a>

## 二　不按不同绕数的个数收费

**引理 12.642（接收振幅总量）。** 在一个物理块内，若每个所计绕数至多命中 $\mathcal L$ 中的 $m_0$ 个偏移，令 $G_{q,\ell}$ 为这一绕数在 (1) 上的实际读数，未命中时取零。则
$$
 \sum_{\ell\in\mathcal L}\sum_q
 \mathbb E\int_1^2|G_{q,\ell}|\,dt\ll m_0(1+h)^{-2/3}.
\tag{2}
$$
这里按每份记录中出现的不同绕数求和，界只依赖统一的逐块预算。允许同一个绕数的所有列一起设计。新增命中绕数与旧活动绕数因 $C>1$ 而互异，故可直接用合并后整块的原权重。

**证明。** 对每个绕数按递增次序列出满足整数条件、且在某处可能活跃的偏移。先各取同一序号的至多一个。对固定记录和绕数把 $t$ 换为 $v$，雅可比及倒数有统一界。扩充到完整位置区间后，所有绕数都在同一后层坐标上估计。半格相位与宽度修正的模均为一。对有界 $h$，各项按该绕数的列比例估计即可。

对大 $h$，令 $S=2^{h-3}$，门槛 $L=h^{2/3}$。用[分箱估计](3-12-critical-band.md#split)分解。因 $k/2^h=\sqrt{\lambda_\ell}\,v/\sqrt{5t/4}$，$k$ 离零至少有 $2S$，且 $k\ll2^h$。疏箱贡献按列质量合计至多 $O(\sqrt L F_S)$。密箱的权重均值记为 $d_q$。所读空间指标 $j$ 有 $0<j/M_m\ll2^{-h}$，因此
$$
 |G^{\rm d}_{q,\ell}|^2\le d_q\sum_{|l-k|<S}|C_{q,l,j}|^2
 \ll d_q\mathcal E_q .
$$
这里 $l$ 不取零，$lj/M_m\ll1$，$\mathcal E_q$ 是[双侧原能量](3-12-critical-labels.md#notation)中绕数 $q$ 的部分。由 $\sum_qd_q\ll L^{-1/2}F_S$，合计再平均有
$$
 \ll \sqrt L\langle F_S\rangle+
 L^{-1/4}\sqrt{\langle F_S\rangle\langle\mathcal E\rangle}
 \ll \sqrt L/h+L^{-1/4}/\sqrt h\ll h^{-2/3}.
$$
末步使用[相位跨尺度界](3-12-critical-scale.md#main)。对至多 $m_0$ 个序号相加即证。$\square$

<a id="count"></a>

## 三　层距的统一上限

约分后 $T\mid f$，同时 $T\mid M_m$。窗口内的所有 $M_m$ 都是奇数，故
$$
 K\mid T\mid K_{\max},\qquad 0\le h\le\log_2K_{\max}+O(1)\ll b^{16}.
\tag{3}
$$
这里用了保留 $f=2^r K_{\max}$ 这一条件。每层至多两个物理块。因而对分母均至少为 $Q$ 的命中，所有新增读数的绝对积分之和至多
$$
 C_0(1+W/Q)\sum_{0\le h\ll b^{16}}(1+h)^{-2/3}
 \ll(1+W/Q)b^{16/3}.
\tag{4}
$$
此处 $Q$ 是分母阈值。即便分母超过 $W$，仍要保留括号中的一。

[§12.358　单条接收](3-12-offcenter-single.md#main) · [§12.360　筛选分子](3-12-offcenter-sieve.md#main)
