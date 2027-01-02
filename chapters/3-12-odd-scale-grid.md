# 第十二章 §12.532　让任意正整数绕数进入同一张检验网格

<a id="main"></a>

## 一　用实际角频率的整数偏移

[单角阶检验](3-12-moving-receivers-cover.md#main)用奇数空间指标和偶数角偏移限制两端绕数中的二因子。现在同时测许多角阶，为每阶保留一整段空间指标。这样可以直接使用实际角频率的整数网格，无须先指定绕数的素因子。

取 $0<\alpha<1/3$、$c=\nu/2$、$r=4^\ell$、$b=\log_2 r$、$R=5\cdot4^r/(4c)$。保留[原来的物理周期](3-12-integer-growth-grid.md#main) $M_m$、[增长记忆返回及截断](3-12-long-memory-rule.md#formula)和[逐块原权重界](3-12-sync-rule.md#model) $B_*<\infty$。所有层的绕数均可为任意正整数，允许依赖预留记录。相位和各块之间的关联仍按原模型。以下用
$$
 L=\log(2b),\qquad N=\lceil C_1 L^2\rceil,\qquad \epsilon=.005 .
$$
本节至第 12.534 节用 $N$ 表示检验的角阶上限，$C_1\ge1$ 是稍后选定的常数。

取 $h=3$ 或 $4$ 使 $m_0=r-h$ 为[单块层](3-12-joint-modes-early.md#main)，令 $M_0=M_{m_0}$。逐记录选该块占比最大的绕数 $q_0$，并列时选最小者。记该类列号集合为 $\mathcal S_0$，$\varrho=|\mathcal S_0|/M_0$。由[最大绕数类引理](3-12-critical-scale.md#mass)有 $\mathbb E\varrho\ge c_*>0$。选择不读取均匀角 $U$。

取离 $1.8\cdot4^h$ 最近的整数 $J_0$。在正角侧测
$$
 \begin{aligned}
 &1\le n<N,\qquad v,j\in\mathbb Z,\qquad
 |v|\le\epsilon q_0,\quad |j|<M_0,\\
 &Y=n+v/q_0,\qquad Z=nJ_0+j/M_0,\qquad
 (\omega,\delta)=(q_0Y,YZ),\\
 &u=2^h\sqrt{5tY/(4Z)}\in[1.005,1.01].
 \end{aligned}
\tag{1}
$$
目标列在 $v=0$ 时读到角阶 $n$ 和空间指标 $nJ_0M_0+j$。负偏移 $j$ 仍对应正空间指标。以下期望含 $u$ 的归一化均匀平均、记录和 $V$ 的平均，已在 $U$ 上分离角频率。

## 二　物理指标有界，绕数可以任意大

**引理 12.812（普遍网格）。** 对物理块 $B$ 中绕数 $q$ 的一类列，约分 $A=q_0/q=T/C$。在 (1) 中只须保留[层截断](3-12-long-memory-rule.md#formula)内满足
$$
 N^{-1}\le A\le 2NJ_0M_m,\qquad
 u'=2^{m_0-m}Au\in[1,2)
\tag{2}
$$
的类。给定记录、$u,V$，把每列 $s$ 的质量 $1/M_m$ 均分到下列点，两个坐标均模一，
$$
 \begin{aligned}
 B'&=\frac{TM_0}{\gcd(TM_0,CM_m)},\\
 \eta&=\frac{\phi_{B,s}(u',V)+a}{q},\qquad
 x=\frac{s+1/2}{AM_0}+\frac{d}{B'},\qquad
 0\le a<q,\quad 0\le d<B' .
 \end{aligned}
\tag{3}
$$
其中 $a,d$ 为整数。记总测度为 $\mu$，$e(x)=\exp(2\pi\mathrm i x)$。在去宽度展开中，略去余弦因子 $1/2$ 的合并读数为
$$
 P_{n,v,j}=\int e\big((nq_0+v)\eta-(nJ_0M_0+j)x\big)\,d\mu .
\tag{4}
$$
令 $V_*=\mathscr V_R/\sqrt R$。一致有
$$
 \mathbb E\sum_{n,v,j} n^{-3}|P_{n,v,j}|^2
 \ll V_*+O(r^{-10}).
\tag{5}
$$

**证明。** 由 $t=4Zu^2/(5\cdot4^hY)$ 及 $|Z/n-1.8\cdot4^h|\le1.5$，所有读数均在 $1<t<2$。对每个指标，换元雅可比及其倒数都有统一上界，$\delta\asymp n^2$。实际角阶、空间指标依次为
$$
 k'=AY,\qquad j'=ZM_m/A .
$$
地址为 $2^{m_0}Au$。由 $k',j'\ge1$ 得 (2)。反过来，在 (2) 下这两个指标都至多为 $O(N^2J_0M_m)$。截断内 $\log M_m=O(b^{46})$，故只要是整数就落在原来的角阶和空间截断内。此处没有对 $q_0$ 的大小作假设。

(3) 的角根平均要求 $q\mid nq_0+v$，即 $k'$ 为整数。空间平移平均要求 $B'\mid nJ_0M_0+j$，等价于 $j'$ 为整数。余下指数正是 $k'\phi_{B,s}-j'(s+1/2)/M_m$，所以 (4) 保留了半格相移。整个检验只用一份 $\mu$，包括那些只在部分指标上有非零读数的列。

不同 $n$ 的角频段不交。固定角频率后，$j$ 由 $\delta$ 唯一确定。逐记录看，(1) 选出互异的 $(\omega,\delta)$，每项只取其对应的高度子区间。用[完整展开](3-12-long-memory-rule.md#formula)和[去宽度误差](3-12-sync-test.md#setup)，恢复余弦因子与高度权即得 (5)。即使记录使频率数目改变，所用的仍是同一份完整平方和的子和。$\square$

## 三　把目标、近层和远层分开

记目标类的提升测度为 $\mu_0$。除它以外，按 (2) 把 $A<L^{1000}$ 的全部列计入 $\mu_{\rm near}$，包括目标块内其他绕数。其余列计入 $\mu_{\rm far}$。因 $A\asymp2^{m-m_0}$，近层只占 $O(\log(2N)+\log L)$ 个层号，每层至多两块。于是
$$
 \mu=\mu_0+\mu_{\rm near}+\mu_{\rm far},\qquad
 \|\mu_{\rm near}\|\ll\log(2N)+\log L .
\tag{6}
$$
远层满足 $0<m-m_0\ll b^{46}$，由 (2) 的上界得到。下一节只对这些层作角带覆盖。

[§12.531　素因子筛选](3-12-odd-scale-filter.md#main) · [§12.533　统一遮罩](3-12-odd-scale-mask.md#main)
