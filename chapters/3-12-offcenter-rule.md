# 第十二章 §12.354　错开中心的交叉接收

<a id="model"></a>

## 一　同一段波有两种接法

[整倍数接力](3-12-relay-rule.md#main)用一个后层接走一整段旧波，同时在更细的网格上发出新波。现在保留已经做好的链，允许加进绕数比为非整数的列。先问能接走多少，再问接完后完整谱是否仍有下界。

沿用[日程](3-12-relay-schedule.md#main)及[投影](3-12-relay-rule.md#model)。取 $0<\alpha<1/3$，$r=4^j$，$R=5\cdot4^r/(4c)$，$b=\log_2 r$，$D=b$，$P_0=b^{14}$，$a=4D/P_0$，$W=\lfloor b^{26}/4096\rfloor$。目标绕数为 $f=2^rK_{\max}$。对末节点短周期 $K$ 写
$$
 \lambda=1+\ell/K,\qquad 0<|\ell|\le W .
$$
读数 $Z_\varepsilon(n\lambda,n;t)$ 同时指定合成频率 $n^2\lambda$ 和角频率 $\varepsilon nf\lambda$。$\mathcal P(\lambda)$ 计入两侧与全部倍角，$V_*=\mathscr V_R/\sqrt R$ 是完整方差的归一化值。

把 $f/q$ 约成 $T/C$。要接到第一阶，必须有
$$
 K\mid T,\qquad T\mid M_m,\qquad C\mid K+\ell .
\tag{1}
$$
这是[双频匹配](3-12-relay-resonance.md#main)的另一种写法。此时 $C>1$ 使它错开中心第一阶。中心第 $n$ 阶也需要 $C\mid n$。下文说的分母总指约分后的 $C$。

<a id="main"></a>

## 二　两种接收都能实现

**定理 12.636（跨层选择邻阶）。** 可以在原日程的空闲块中同时布置两类接收表。短周期只用已经进入的素数，绕数仍允许任意正整数。两类接收表均保持[逐块原权重有界](3-12-sync-rule.md#model)、单行角度均匀、保面积双射及原自伴接合。所有接收层都严格晚于各自的发送层，均错开前 $D$ 个中心倍角。

1. 除最后一条链外，在每个末节点用同一素数 $b^2<C_*<2b^2$，接走 $C_*\mid K+\ell$ 的全部指定邻阶。
2. 在第一条链的末节点，另可从一个明确的候选集中任选 $\lfloor b^{14}/2\rfloor$ 条正邻阶，逐条接走。每个接收比的分母为 $(K+\ell)/8$，大于 $b$ 的任意固定次幂。这些邻阶与第一类不重复。

记上述两类选中的 $\lambda$ 组成的集合为 $\mathcal S$。则
$$
 \boxed{\displaystyle
 \sum_{\lambda\in\mathcal S}\mathcal P_{\rm old}(\lambda)\gg b^{10},
 \qquad
 \mathcal P(1)+\sum_{\lambda\in\mathcal S\,\cup\,\mathcal S_0}
 \mathcal P(\lambda)=o(1).}
\tag{2}
$$
$\mathcal P_{\rm old}$ 表示加表前的投影能量。$\mathcal S_0$ 是原来全部非末节点的指定邻阶。第一式的量级由第一类提供。第二类说明超大分母也有实际振幅。两类共用[相位表](3-12-offcenter-table.md#main)及[能量估计](3-12-offcenter-energy.md#main)，分别在[§12.357](3-12-offcenter-class.md#main)、[§12.358](3-12-offcenter-single.md#main)实现。

<a id="lower"></a>

## 三　允许任意非整倍数增补

**定理 12.637（固定原链后的剩余方差）。** 保留原目标及所有原活动列。在其余位置任意加表，允许共用记录、共用相位输入、双向跨层匹配。要求整个模型仍满足[增长记忆返回](3-12-long-memory-rule.md#model)和逐块原权重界。对每个所考察的窗，只要求能够命中末节点正邻阶第一对投影的新增绕数满足 $C>1$。则
$$
 \boxed{\displaystyle V_*\gg b^6/\log b .}
\tag{3}
$$
若所有这类命中均有 $C\ge b^{20}$，进一步有 $V_*\gg b^{12}$。这里的下界已经合并所有同频贡献。[证明](3-12-offcenter-lower.md#main)用筛法在每段末波里挑出一组难以同时命中的分子。

式 (3) 排除了在这张底表上只靠非整倍数增补实现突破。对于完全重排原表的情形，另有[中心连通分量判据](3-12-offcenter-graph.md#main)。一般问题仍然开放。

[§12.353　出发点](3-12-relay-limits.md#next) · [§12.355　相位表](3-12-offcenter-table.md#main) · [§11.53　复算](3-11-offcenter.md#figure)
