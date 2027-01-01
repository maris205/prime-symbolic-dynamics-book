# 第十二章 §12.340　同步反相以后，邻阶在完整谱中留下多少能量

<a id="main"></a>

## 一　重新计算两种同步构造

**定理 12.621（同频合并后的邻阶下界）。** 取 $0<\alpha<1/3$，沿用[定理 12.615](3-12-sync-construction.md#main)的构造，或者[推论 12.617](3-12-sync-limits.md#example)的旧筛孔构造。两者均使用[二进分层抽样](3-12-sync-table.md#strata)中固定下来的表。令
$$
 r=4^j,\qquad H_r=\lceil(\log_2 r)^2\rceil,\qquad
 R=5\cdot4^r/(4c),\qquad z=\log_2\sqrt R .
$$
沿这列高度窗，即使只取邻阶中偏移为正的一侧，也有
$$
 \boxed{\displaystyle
 V_*(z)=\frac{\mathscr V_R}{\sqrt R}\gg H_r,\qquad
 \|Y-\mathcal M\|_2\gg R^{1/4}\sqrt{H_r}.}
\tag{1}
$$
其中使用二进分层的条件只在旧筛孔构造的重叠项估计中需要。两个构造的第一对指定投影仍趋于零。

<a id="source"></a>

## 二　先保留一批地址总在窗内的波

**证明。** 简写 $H=H_r$，与[全谱截断参数](3-12-long-memory-rule.md#formula)区分。取 $H\le i<2H$，令 $K=K_i$，对 $1\le\ell\le c_2H^2$ 写
$$
 k=K+\ell,\qquad
 \delta_{i,\ell}=1+\ell/K,\qquad \xi_{i,\ell}=k f/K .
$$
这里 $c_2>0$ 为足够小的固定常数。$K_i$ 的素因子下标都是 $r+O((\log r)^3)$，故 $\gcd(\ell,K_i)=1$。所有 $\delta_{i,\ell}$ 互异，因为最简分母 $K_i$ 具有恰好 $i$ 个不同素因子，同一分母下又由分子确定 $\ell$。

写 $u=\sqrt{5t/4}$。在层对 $r+h_i,r+h_i+1$ 中，地址为
$$
 w_k=2^r u K_i\sqrt{1+\ell/K_i}.
$$
由于 $1\le K_i/2^{h_i}<2$，$u$ 落在 $(1,2)$ 的固定紧子区间且 $\ell/K_i=o(1)$ 一致成立，每个 $t$ 恰有一层读到该地址。这个选择允许随 $\ell$ 变化。所选物理块的短表重复到整周期后，取空间 $1/K_i$ 的系数仍是同一短表的均值。

取角频率 $\xi_{i,\ell}$ 的正频率系数并乘二，消去余弦中的 $1/2$。记 $e(y)=\exp(2\pi\mathrm i y)$。忽略模为一的宽度相位，这一块贡献
$$
 T_{i,\ell}=\frac1{K_i}\sum_{B_s=1}
       e\big((K_i+\ell)\phi_s-(s+1/2)/K_i\big).
$$
由[反相表读数](3-12-sync-table.md#main)，$T_{i,0}=1/H+O(K_i^{-1})$。活动比例 $O(1/H)$，且 $\phi_s\le H^{-2}$，故 $|T_{i,\ell}-T_{i,0}|\ll c_2/H$。固定足够小的 $c_2$ 后，$|T_{i,\ell}|\gg1/H$，对相邻两张接收表均成立。相关层距为 $O((\log r)^3)$，角阶和空间指标的对数也至多同阶，故均在截断内。其他目标组相距 $\gg r$，均在截断外。

<a id="antichain"></a>

## 三　向前移动的筛孔区间互不包含

绕数一若能参与，必须有 $j'=M'/f$，与 $8\mid f$ 且充分大层的 $M'$ 为奇数矛盾。目标绕数 $f$ 则须 $k'=k/K_i$，不为整数。剩余候选只有各层对中绕数 $f/K_j$ 的活动列。同角频率要求
$$
 k'=(K_i+\ell)K_j/K_i,
 \qquad\text{故}\quad K_i\mid K_j .
\tag{2}
$$
对[第一种日程](3-12-sync-construction.md#schedule)，$K_i$ 的素因子下标区间为 $[r+h_i-i+1,r+h_i]$。因 $h_{i+1}\ge h_i+2$，两端点都随 $i$ 严格递增。这些区间两两互不包含，故 (2) 只允许 $j=i$。这一种日程下，$T_{i,\ell}$ 的模已经是合并后相应投影模的两倍。

<a id="nested"></a>

## 四　旧筛孔确实嵌套，收到的振幅却很小

对[第二种日程](3-12-sync-limits.md#example)，(2) 允许所有 $j>i$。令
$$
 d=K_j/K_i,\qquad F_j=\lfloor K_j/H^2\rfloor,\qquad
 m_j=\operatorname{round}(\pi K_j/(2H)).
$$
由[匹配引理](3-12-relay-resonance.md#main)，读数使用角阶 $K_j+d\ell$，空间频率 $1/K_j$，地址为 $d w_k$。每个 $j$ 至多一块活跃。按顺序将它的活动列写成 $s_a$，$0\le a<m_j$。相位为 $(\lfloor F_jY_a\rfloor+\eta_{s_a})/K_j$。故去掉宽度相位后，这一块读数为
$$
 \frac1{K_j}\sum_{a<m_j}v_a g(Y_a),\qquad
 \begin{aligned}
  v_a&=e\big((1+\ell/K_i)\eta_{s_a}-(s_a+1/2)/K_j\big),\\
  g(y)&=e\big(\ell\lfloor F_j y\rfloor/K_i\big).
 \end{aligned}
\tag{3}
$$
因 $\eta_{s_a}$ 至多改变两次，$\sum_{a<m_j-1}|v_{a+1}-v_a|\ll1$。由几何和及 $0<\ell/K_i<1/2$，有
$$
 \left|\int_0^1g(y)\,dy\right|
 \ll\frac{K_i}{\ell F_j}\ll\frac{H^2}{\ell d},\qquad
 \operatorname{Var}_{[0,1)}g\le2\pi\ell F_j/K_i
 \ll \ell d/H^2 .
\tag{4}
$$
第一式用 $F_j\ge K_j/(2H^2)$，第二式用 $F_j\le K_j/H^2$。这里 $\operatorname{Var}$ 表示总变差。

对每份固定的二进打乱表，长度 $2^a$、起点为 $2^a$ 的倍数的编号段在每个等长的 $2^{-a}$ 小区间各有一个点。该段的函数和与段长乘积分之差，模至多为各小区间振幅之和，因而至多为总变差。任何前缀可拆成 $O(\log(2m_j))$ 个这样的段。于是所有前缀上 $g(Y_a)-\int g$ 的部分和都为 $O(\log(2m_j)\operatorname{Var}g)$，无须对预留输入再作随机平均。

对 (3) 分部求和并用 (4)，其模至多为常数乘
$$
 \frac H{\ell d}+
 \frac{\log(2K_j)\,\ell}{K_iH^2}.
\tag{5}
$$
由于 $d\ge p_{r-2H}^{\,j-i}$，$\log K_j\ll H\log r$，对所有 $j>i$ 求和得
$$
 \ll \frac H{p_{r-2H}-1}+\frac{H^2\log r}{K_i}
 =o(1/H).
$$
因此即使这些项全都反相，它们也不足以消去 $T_{i,\ell}$。上述估计只用各项的模，真实宽度相位不影响结论。

<a id="variance"></a>

## 五　回到完整方差

两种日程都已证明
$$
 \left|\int_0^1 A_{\delta_{i,\ell}}(t)e(-\xi_{i,\ell} U)\,dU\right|
 \gg 1/H
$$
对所取的 $i,\ell,t$ 一致成立。现在才对合并后的系数取模方。由[完整方差](3-12-long-memory-rule.md#formula)，$\delta_{i,\ell}\asymp1$ 且互异，故
$$
 V_*(z)\gg H\lfloor c_2 H^2\rfloor H^{-2}-o(1)\gg H .
$$
再用[主部偏差界](3-12-phase-scale.md#linear)得到 (1)。$\square$

因此这里可以定位完整谱的损失。两种日程都将第一对投影压低，但在偏移仅有 $O(H_r^2)$ 的范围内，已经能找到总贡献随层数增长的投影。这个下界使用了原有绕数和相位表。允许改造接收表时，仍须重新检查[同频条件](3-12-relay-resonance.md#main)和匹配后的振幅。

[§12.339　邻阶匹配](3-12-relay-resonance.md#main) · [§12.341　接力问题](3-12-relay-rule.md#main)
