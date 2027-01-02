# 第十二章 §12.519　把接收位置按层距加权

<a id="main"></a>

## 一　任意重排的后层

现在完全放弃前面规定的短周期、符号与抽样律。保留[物理周期、$r,b,R,f$ 和截断](3-12-integer-growth-grid.md#main)以及[逐块原权重](3-12-sync-rule.md#model)。令 $K_*=G_J$，故 $f=2^r K_*$。先假设在本窗截断内
$$
 q\mid f\quad(m<r),\qquad q\in\mathbb N_{>0}\quad(m\ge r).
\tag{1}
$$
在一份记录下，把块 $B$ 内绕数相同的列合在一起。写 $s$ 为物理列号，定义
$$
 \begin{aligned}
 H_{B,q}(k,j;u,V)
 &=\frac1{M_m}\sum_{s:q_s=q}
 e\left(k\phi_s(u,V)-j(s+1/2)/M_m\right),\\
 \mathcal B_{B,q}
 &=\int_1^2 \mathbb E_V
 \sum_{k\ne0,\ 0<|j|\le M_m/2}
 (|kj|/M_m)^{-3/2}|H_{B,q}(k,j;u,V)|^2\,du .
 \end{aligned}
\tag{2}
$$
由[双侧原权重](3-12-root-strata-kernel.md#main)的角正交性，
$\mathbb E_{\rm rec}\sum_q\mathcal B_{B,q}\le8B_*$。这里没有把期望上界提升为逐记录上界。

令 $D_{\max}=\lceil\log_2 K_*\rceil+2=O(b^{43})$，定义
$$
 \mathscr D=\mathbb E_{\rm rec}
 \sum_{r\le m\le r+D_{\max}}\frac1{1+m-r}
   \sum_{B\text{ 在层 }m}\ \sum_{q\nmid f}\mathcal B_{B,q}.
\tag{3}
$$
层距的倒数来自该绕数可用的不同角分辨率数目。这里按实际原权重收费，同层的许多绕数共同使用一个块的预算。

**定理 12.799（位置加权的必要条件）。** 在 (1) 下存在与 $b$ 无关的常数，使
$$
 \boxed{\min\{b,\log_2^+(1/V_*)\}\ll 1+\mathscr D,\qquad
        \mathscr D\ll B_*\log(2b).}
\tag{4}
$$
特别地，对某个固定 $C_0>0$ 有 $V_*\gg b^{-C_0}$。若 $\mathscr D=O(1)$ 则 $V_*\gg1$。后一结论不要求所有非整数商列的总质量有界。证明见[统一角窗](3-12-moving-receivers-cover.md#main)与[多窗检验](3-12-moving-receivers-guard.md#main)。

## 二　什么样的位置增长才有用

把 $1+m-r$ 分为 $[2^a,2^{a+1})$。在每个这样的区间，(3) 的贡献至多为常数乘 $B_*$，因为每层至多两块。若只有 $N_b$ 个区间使用非整数商，则
$$
 V_*\ \ge\ c_1\,2^{-c_2 B_* N_b}
\tag{5}
$$
对充分大 $b$ 成立。常数允许依赖固定的逐块界和模型参数。确实 $N_b=O(\log b)$，故 (4) 左边最终不能在 $b$ 截止。

在[前述日程](3-12-moving-receivers-grid.md#main)中，虽然早层位置向零移动，接收块却都在 $m-r\sim b^{41}$。因此即使允许整个区间 $b^{41}/2\le m-r\le 2b^{41}$ 的每一层参与，重新设计全部整数商和非整数商列，限制 (1) 仍使完整均方根至少为常数乘 $R^{1/4}$。更一般地，任意固定数量的区间 $[T_i,cT_i]$ 都有该下界，其中 $c$ 固定而 $T_i$ 可随 $b$ 改变。

[§12.518　旧涨落的投影](3-12-moving-receivers-thin.md#main) · [§12.520　角窗估计](3-12-moving-receivers-cover.md#main) · [§12.521　定理证明](3-12-moving-receivers-guard.md#main)
