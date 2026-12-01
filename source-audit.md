# 首篇论文校读　从筛词到二次映射

Liang Wang 的 *The emergence of prime distribution from low-dimensional deterministic chaos*，载于 *Research in Mathematics* 13 (2026)，文章号 2684334。以下使用正文印刷页码；本地 PDF 第 1 页是封面，印刷页 8 对应 PDF 第 9 页。[原论文 PDF](https://github.com/maris205/hilbert-polya-structure/blob/133fba92087107b7251a1ef4706f3c683afa10e6/symplectic_map/docs/prior_work/papers/1-The%20emergence%20of%20prime%20distribution%20from%20low-dimensional%20deterministic%20chaos.pdf) · [出版信息](https://doi.org/10.1080/27684830.2026.2684334)

论文把周期筛与二次映射放在一起提出。书稿按证明所需的数据安排阅读次序。第一篇只给读者一个筛词，便可核验其平方窗、极限、奇偶序及不同间隔的计数。第二篇另给状态空间、映射和编码，先检验固定参数的轨道能实现哪些词，再考察驱动改变后能保留哪些观测。第三篇为这些观测选取算子，并检验谱能分辨哪些差异。[三篇大纲](outline.md)

## 1. 逐段核对主线

| 原文位置 | 审读对象 | 书稿采用的结论及理由 |
|---|---|---|
| 页 4，定义 2.1–2.4；页 5，图 2 | $L$ 表示幸存，$R$ 表示筛除；周期筛、逐位 AND、累积筛 $Q_k$ | 采用零基下标 $n\in\mathbb N_0$。前三个筛为模 $2,3,5$。页 6 的模 6 表把列标成 $1,\ldots,6$，字母依零相位从 $0$ 读；按定义 2.2 统一。 |
| 页 5，定义 2.5–2.7、定理 2.1；页 7，图 3 | 二次族、临界值行程、单峰奇偶序 | 从临界值 $1=f_u(0)$ 读，$x<0$ 记 $L$，$x>0$ 记 $R$，$x=0$ 另记 $C$。有限窗只比较可见的第一处分歧。无可见缺陷的有限词要成为无限 kneading 词，还需要指定延拓。 |
| 页 5–10，猜想 3.1、3.2、命题 3.4、3.5 和表 2 | 筛词单调、熵增长、极限参数及同构 | 可以证明 $Q_k$ 在奇偶序中严格递增、在乘积拓扑中趋于 $RLR^\infty$，并找到具有此临界值行程的代数参数。每个有限筛轮的轨道闭包拓扑熵均为零；表 2 没有给出各层词选定唯一参数的规则。见下文的完整区间反例。 |
| 页 8，假设 3.3 | 自然平方窗内的可允许性、与勒让德猜想的关系 | 对所有筛层的整窗断言已有反例。仅含大间隙上界的假设不能替代奇偶序的逐位比较，尤其相同首段间隙还需要比较后续字母。书稿保留长前缀、缺陷个数与整窗可允许的子列为不同命题。 |
| 页 10–11，定义 3.6、命题 3.7 | 可见有限词、正测度词、奇偶约束 | 先选轨道或概率测度，再定义相应语言。没有 $LL$ 只排除间隔 1；例如 $LRRL$ 没有 $LL$，仍有奇间隔 3。二次映射的偶返回定理须用两带交替的区间证明。 |
| 页 11–15，§§3.3、4.1–4.3；页 18–19，图 8–9 | $u_n=u_c-k/(\log n)^\alpha$、$LRL$ 柱集、线性响应、常数估计 | 把参数律作为建模选择，须给出起始时间、初始分布、取样方案和不变区间。§4.2.3 以 $k=2C_2/\mu_{LRL}$ 设置 $k$，§5.2 再用它估计 $C_2$。这可以检验校准后的一致性。独立预测需要另外取得 $k$ 和响应系数。 |
| 页 15–21，图 5–10；页 21–22，§6.2 | 间隙图、Lyapunov 指数、熵、与谱问题的联系 | 图 5 统计间隙取值的频数。第三篇选定空间和线性算子后定义算子谱。图 6–7 的有限数据估计还须指明观测编码、初值与测度。原文 §6.2 将量子化列为后续设想。 |

## 2. 可以脱离模型假设证明的三步

**算术与次序。** 记 $2=p_1<p_2<\cdots$，$P_k=\prod_{j\le k}p_j$，$k\ge1$。按定义，$Q_k(n)=L$ 当且仅当 $\gcd(n,P_k)=1$。这是因为逐位 AND 为真恰好等于每个筛都没有删掉 $n$。特别地，一轮 $Q_2(0),\ldots,Q_2(5)$ 为 $RLRRRL$。若 $p=p_{k+1}$，则在 $0\le n<p^2$ 中，幸存位置恰为 $1$ 和 $[p,p^2)$ 中的素数。合数 $n<p^2$ 有小于 $p$ 的素因子，而筛素数本身也被删去。

加入模 $p$ 的筛时，$Q_k$ 和 $Q_{k+1}$ 的最早分歧发生于 $p$，旧字母 $L$ 变为 $R$。此前公共前缀为 $RLR^{p-2}$，其中 $p-1$ 个 $R$ 构成偶数次翻转，所以 $Q_k\prec Q_{k+1}$。对 $K=RLR^\infty$ 也在 $p$ 首次分歧。因此若 $d_\theta$ 取为 $\theta^{\text{首异位}}$，$0<\theta<1$，就有 $d_\theta(Q_k,K)=\theta^p$。极限词只有位置 $1$ 幸存。素数信息保留在一层层向右移动的首异位。[既有详细证明](https://github.com/maris205/hilbert-polya-structure/blob/133fba92087107b7251a1ef4706f3c683afa10e6/zeta_mvp0/papers/RH-1-rigorous-sieve-kneading-reformulation/main.tex)

**同一条极限词的二次实现。** $P(u)=u^3-2u^2+2u-2$ 在 $(1,2)$ 上有唯一零点 $u_c$，因为 $P(1)<0<P(2)$ 且 $P'(u)=3u^2-4u+2>0$。令 $a=u_c-1$，方程等价于 $1-u_c a^2=a$。从临界点出发的轨道为 $0,1,-a,a,a,\ldots$，由临界值读出的词正好是 $K$。三个点 $1,-a,a$ 与三个后缀 $K,\sigma K,R^\infty$ 逐一对应，这给出限制在这两组三点上的共轭。第一章定理 1.7 给出算术极限，映射和这个有限共轭的证明位于第二篇开篇。[第一章](chapters/1-1-foundations.md) · [第四章](chapters/2-4-quadratic-realization.md)

**熵的比较。** 以单侧移位 $\sigma$ 作用于 $K$，其轨道闭包只有 $RLR^\infty,LR^\infty,R^\infty$ 三个点，拓扑熵为零。以 $f_{u_c}$ 作用于 $[-a,1]$，由 $[-a,0],[0,a],[a,1]$ 三段构成的 Markov 划分给出转移矩阵

$$
\begin{pmatrix}0&0&1\\0&0&1\\1&1&0\end{pmatrix}.
$$

前两段都覆盖第三段，第三段覆盖前两段。矩阵的谱半径为 $\sqrt2$，由分段单调 Markov 区间映射的熵公式，拓扑熵是 $\log\sqrt2$。拓扑共轭保持拓扑熵，所以这两套指定的系统不能拓扑共轭。页 3 的熵数值有明确的二次映射解释；它不能用作筛词移位闭包的熵。[Markov 划分与证明](https://github.com/maris205/hilbert-polya-structure/blob/133fba92087107b7251a1ef4706f3c683afa10e6/zeta_mvp0/papers/RH-1-rigorous-sieve-kneading-reformulation/main.tex)

## 3. 两个可以手算的检验

**整窗可允许性。** 取 $p=7$，即筛过 $2,3,5$，在 $[0,49)$ 读数。把自然词同从 $22$ 出发的词比较：

| 相对位置 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| 从 0 出发 | R | L | R | R | R | R | R | L | R | R |
| 从 22 出发 | R | L | R | R | R | R | R | L | R | L |

公共前缀有七个 $R$，次序翻转，平移词的 $L$ 胜过原词的 $R$。这一失败已在 $22+9=31<49$ 决出，任意延拓都不能改变结果。用同一规则枚举全部非零平移，$p=7$ 只有上述一个见证；$p=13$（筛过 $2,3,5,7,11$）也只有一个，平移 $112$、首异位 $13$、公共前缀有 $12$ 个 $R$，此时平移词在 $125$ 的 $R$ 胜过原词在 $13$ 的 $L$。[第 7 层见证的 Lean 证书](lean/SieveFoundations.lean) · [平方窗的定义与独立算例（本地伴读）](#companion-window-transitions)

**同一完整周期词对应一段参数。** 即使给全 $Q_1=(RL)^\infty$，参数也可以不唯一。取任意 $u\in[11/10,9/8]$，令 $A=[-1/8,0)$、$B=[31/32,1]$。对 $x\in A$ 有 $1\ge f_u(x)\ge 1-(9/8)(1/8)^2=503/512>31/32$。对 $x\in B$ 有 $-1/8\le f_u(x)\le1-(11/10)(31/32)^2<0$。故 $f_u(A)\subset B$、$f_u(B)\subset A$。从 $1\in B$ 出发，全部这些参数都有同一临界值行程 $(RL)^\infty$。表 2 若要沿筛层构造序列 $u_k$，需要说明选择哪个端点、中心或其他代表，以及相应选择是否存在。

## 4. 从自治的柱集测度到时变的事件概率

对于 $x_{n+1}=f_{u_n}(x_n)$，从时间 $n$ 开始读 $LRL$ 的初值组成

$$
C_n=I_L\cap f_{u_n}^{-1}(I_R)
       \cap(f_{u_{n+1}}\circ f_{u_n})^{-1}(I_L),
\qquad I_L=[-1,0),\quad I_R=(0,1].
$$

概率是 $\rho_n(C_n)$，其中 $\rho_n$ 表示推送到时刻 $n$ 的分布。在自治特例中，若用精确参数 $u_c$ 和精确临界值 $1$，这条轨道上 $LRL$ 的长期频率是零。原文报告的正值 $\mu_{LRL}\simeq0.1037$ 针对物理测度的数值估计。两种初值和取样方式在数学上有不同的可验证结论。

这也给“老化”假设提供了一个直接检验。若 $\rho_n$ 弱收敛到冻结系统的概率测度 $\mu_c$，$u_n\to u_c$，且 $\mu_c$ 不赋质量给 $0$ 及其前两级原像，则 $\rho_n(C_n)\to\mu_c(C_{LRL})$。理由是两个分区判号函数及其有限次复合在临界边界的任意小邻域外最终符号一致，而该邻域的测度可以取得任意小。若右端为正，只调整趋于零的参数偏差就不能在这些假设下推出绝对事件频率趋零。要得到 $(\log n)^{-2}$ 量级，须给出另一种取样、收缩目标或非平稳分布机制，并独立检验其响应。

第三篇分别研究固定筛轮的平移算子、相邻筛层之间的算子乘积及有限窗的间隙统计。原文报告的图形给出可复算的观测量。算子作用的空间、内积、边界与驱动顺序见谱章节。[第十章](chapters/3-10-spectral-model.md) · [第十一章](chapters/3-11-numerical-observables.md)

## 5. 从论文各节进入书稿

| 论文材料 | 对应书稿 |
|---|---|
| §1 的两条猜想、表 1 的统计比较与图 1 的研究路线 | [第四章](chapters/2-4-quadratic-realization.md)把算术编码和轨道实现接起来；[第十一章](chapters/3-11-numerical-observables.md)按实际统计量解释表 1 中的间隙、熵及分离率；双素数常数在第一、六章分别作算术和动力学解释。 |
| §2 的 AND 筛与单峰符号规则 | 第一章用 AND 推出整除与平方窗定理。第三章按公共前缀定义奇偶序，检验整窗可允许性。第四章给出二次映射的左右分支以及轨道的符号编码。[第一章](chapters/1-1-foundations.md) · [第三章](chapters/1-3-admissibility.md) · [第四章](chapters/2-4-quadratic-realization.md) |
| §§3.1–3.2 的层间次序、表 2 的参数、奇偶刚性 | 第三章区分层间单调与层内移位最大。第四章实现极限词，并对表 2 的两个初始筛层给出相应周期词的参数区间。固定模型的偶返回和两带相关分别可与筛词的奇偶性和奇素数局部因子比较。[第三章](chapters/1-3-admissibility.md) · [第四章](chapters/2-4-quadratic-realization.md) · [两带混合与相关](chapters/2-6-two-band-mixing.md) |
| §§3.3–4 的老化参数、线性响应、耦合式与积分修正 | [第六章](chapters/2-6-parameter-driving.md)给出驱动、测度与柱集的定义，并把正文中的变参数模型与归档程序中的时间权重分别计算。 |
| §5 的六幅实验图 | [第六章](chapters/2-6-parameter-driving.md)数 $LRL$ 与加权事件；[第十一章](chapters/3-11-numerical-observables.md)并列间隙直方图、分离斜率、有限块熵、随机抽稀和一个可解的谱问题。 |
| §6 的弱混沌、谱与推广设想 | 弱混沌分类所需的测度及极限见第十一章。第十章构造层间算子，第十二章用有限轮检验谱可以恢复哪些读数，并说明自伴实现与零点对应所需的进一步条件。[第十二章](chapters/3-12-spectral-identifiability.md) |

原论文 §6.3 还提出把双返回推广到间隔 $2h$，并把两条轨道的同步同哥德巴赫问题联系。第一篇将这两项推广写成有限词上的观测。在自然平方窗的素数区间内，词 $LR^{2h-1}L$ 识别相邻素数间距 $2h$。对一个指定的偶数，有限素数词与它的反射给出有序双素数表示数。若由区间映射进一步推导这样的计数，需要给出与自然位置相容的编码并估计其算术误差。[第二章的计数等式与算例](chapters/1-2-wheel-and-window.md#prime-patterns)

全部图像的原编号、印刷页码、程序和复算关系见[首篇图录](figures/README.md)。

另一项研究将固定轨道的校准系数与奥多米特的 Haar 柱集作了比较。这项研究的命题 5.2 出自奇偶墙路线手稿 v1.3。书中第二章用完整轮计数核对截断和单点归一化，第五章说明奥多米特的 Haar 测度如何给出同一有限相位分布，第六章用消去共同乘数的两点比值检验模型。补记中改变参数后分别预热、取样的实验衡量的是一族冻结系统。沿一条变参数轨道的收敛还须验证第六章命题 6.2 的测度条件。[研究补记](https://github.com/maris205/twin_primes/blob/138cf8404aa6c2db02605dca49919bb6c5221edd/research/dynamics-route/NOTE_K_CALIBRATION.md) · [算术基准](chapters/1-2-wheel-and-window.md) · [相位的动力学实现](chapters/2-5-nonautonomous.md) · [模型检验](chapters/2-6-parameter-driving.md)

<a id="local-companions"></a>

## 本地伴读材料

以下材料存放在与书稿并列的两个项目中。各路径以本书仓库根目录为起点，供持有配套项目的读者查找。

| 材料 | 配套项目中的路径 |
|---|---|
| <a id="companion-lectures"></a>十八讲目录 | <code>../prime-sieve-dynamics/README.md</code> |
| <a id="companion-natural-window-memory"></a>自然窗口中的筛计数 | <code>../prime-sieve-dynamics/natural-window-memory.md</code> |
| <a id="companion-wheel-variance"></a>整轮与自然窗的方差 | <code>../prime-sieve-dynamics/wheel-variance.md</code> |
| <a id="companion-admissible-prefix"></a>可允许前缀 | <code>../prime-sieve-dynamics/admissible-prefix.md</code> |
| <a id="companion-square-window-paper"></a>平方窗筛词的英文手稿 | <code>../prime-square-sieve-words/main.tex</code> |
| <a id="companion-window-transitions"></a>移动窗口的状态切换 | <code>../prime-sieve-dynamics/window-transitions.md</code> |
| <a id="companion-fixed-two-return-cylinder"></a>固定参数的两段返回构造 | <code>../prime-sieve-dynamics/fixed-two-return-cylinder.md</code> |
| <a id="companion-fixed-return-widths-23"></a>第 23 层的返回宽度和整数证书 | <code>../prime-sieve-dynamics/fixed-return-widths-23.md</code> |
| <a id="companion-driven-critical-returns"></a>变参数临界轨道的七步返回 | <code>../prime-sieve-dynamics/driven-critical-returns.md</code> |
| <a id="companion-sieve-driven-prediction"></a>逐根预测与跨轮检验 | <code>../prime-sieve-dynamics/sieve-driven-prediction.md</code> |
| <a id="companion-nonautonomous-symbolic-dynamics"></a>非自治筛的符号语言与历史 | <code>../prime-sieve-dynamics/nonautonomous-symbolic-dynamics.md</code> |
| <a id="companion-gap-merger"></a>整轮上的间隙合并 | <code>../prime-sieve-dynamics/gap-merger.md</code> |
| <a id="companion-gap-memory-lifetime"></a>间隙记忆的寿命 | <code>../prime-sieve-dynamics/gap-memory-lifetime.md</code> |
| <a id="companion-gap-order-memory"></a>不同尺度下的间隙次序 | <code>../prime-sieve-dynamics/gap-order-memory.md</code> |
