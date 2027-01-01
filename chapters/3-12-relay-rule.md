# 第十二章 §12.341　把邻近角阶交给下一层

<a id="model"></a>

## 一　检测哪些波

[原来的两张反相表](3-12-relay-original.md#main)能够压低指定的第一对投影，但在同频合并以后，邻阶的贡献仍随接收层数增长。现在允许改动每一张接收表。问题是能否把这批波继续传下去，同时让倍角不再逐次回升。

沿用[增长记忆返回和完整展开](3-12-long-memory-rule.md#formula)，$0<\alpha<1/2$，$N=\sqrt R$，$z=\log_2 N$，$c=\nu/2$。周期是最近 $L_m$ 个素数之积，$L_m\to\infty$ 且 $L_m\log(2m)=o(\sqrt m)$。以下只要求[逐块原权重界](3-12-sync-rule.md#model)
$$
 B_*=\sup_B\sum_{k\ge1} k^{-3/2}E_{B,k}<\infty .
$$
绕数、相位及预留输入的约定不变。记 $V_*(z)=\mathscr V_R/N$。定义
$$
 Z_\varepsilon(y,n;t)=
 2\int_0^1 A_{ny}(t)e(-\varepsilon fyU)\,dU,\qquad
 \varepsilon=\pm1,\quad fy\in\mathbb N,\quad e(x)=\exp(2\pi\mathrm i x).
\tag{1}
$$
其中 $f$ 是早层绕数。对满足 $f\lambda\in\mathbb N$ 的正有理数 $\lambda$ 取 $y=n\lambda$，得到合成频率 $n^2\lambda$ 和角频率 $\pm nf\lambda$。用
$$
 \mathcal P(\lambda)=\sum_{\varepsilon=\pm1}\sum_{n\ge1}
 (n^2\lambda)^{-3/2}\int_1^2\sqrt t\,|Z_\varepsilon(n\lambda,n;t)|^2dt .
\tag{2}
$$
构造采用固定表。对不同 $\lambda$，这些投影互不重复，因为合成频率除以角频率绝对值为 $n/f$，先确定 $n$ 再确定 $\lambda$。故任意所选 $\lambda$ 的 (2) 之和乘 $\sqrt c/(4\pi^2)$ 给出完整方差的下界，另计原截断误差。

<a id="main"></a>

## 二　递归可以消去什么

**定理 12.622（递归回收与末层残留）。** 设 $0<\alpha<1/3$。存在预定的固定表，保持逐块原权重有界、单行角度均匀、可逆保面积返回和原自伴接合。可以只用已经进入的筛孔。取 $r=4^j$，$R=5\cdot4^r/(4c)$，$B_0=\log_2 r$。有 $B_0^{14}$ 条链，每条有 $B_0$ 次接力。每个节点以不同短周期 $K$ 标记，取
$$
 W=\lfloor B_0^{26}/4096\rfloor,\qquad
 \Lambda_K=\{1+\ell/K:0<|\ell|\le W\}.
$$
则沿这列高度窗，
$$
 \boxed{\displaystyle
 \mathcal P(1)+\sum_{K\ {\rm 非末层}}\sum_{\lambda\in\Lambda_K}
       \mathcal P(\lambda)\longrightarrow0,\qquad
 \sum_{K\ {\rm 末层}}\sum_{\lambda\in\Lambda_K}
       \mathcal P(\lambda)\gg B_0^{12}.}
\tag{3}
$$
每个非末节点在没有下一次接力时确实会发出这些邻阶波。消失的第一项计入了所有倍角。第二项说明，递归把能量转移到了更细的新频率上。因而这组完整谱的归一化方差反而发散。构造与证明见[§12.342](3-12-relay-energy.md#main)至[§12.346](3-12-relay-terminal.md#main)。所用对数幂为了分开各项误差，不主张最优。

<a id="general"></a>

## 三　允许其他接力规则

**定理 12.623（任意接力的定量限制）。** 对原模型，记 $\Lambda=\max_{|m-z|\le z^{0.51}}L_m$。只要求逐块界，也有
$$
 \boxed{\displaystyle V_*(z)\gg \exp\{-C\sqrt{\log(2+\Lambda)}\}.}
\tag{4}
$$
在[可参与层距的调和和受限](3-12-relay-harmonic.md#main)时进一步有 $V_*(z)\gg1$。特别地，如果后层绕数在和目标绕数约分时只留下有界分母，且 $L_m\le m^{19/40}$ 对大层成立，则有逐窗四次根下界。这里允许整数倍率随层号无限增长。

证明让合成频率随角频率一起移动，把中心和邻阶放进同一个非负核。式 (4) 在长记忆、大量交叉的情形下补充[原有的共同尺度判据](3-12-sync-floor.md#main)。它本身仍允许归一化均方根沿子列缓慢趋零。

[§12.340　原构造](3-12-relay-original.md#main) · [§12.342　提升表](3-12-relay-energy.md#main) · [§11.52　复算](3-11-relay.md#figure)
