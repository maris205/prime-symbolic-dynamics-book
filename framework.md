# 全书主线　从一条筛词到它的谱

一条筛词记录哪些整数通过了已经加入的筛。全书围绕三个问题展开：哪些算术信息可以从词中直接读出？增加一道筛，这些信息怎样变化？把词交给一个算子以后，还能读回多少？下面的三个关系分别支撑一篇，在有限轮上都能直接核验。

全书以希尔伯特–波利亚问题为长期核心目标。早期工作把一维二次映射升到二维保面积 Hénon 映射。要判断升维能否服务于这个目标，先固定观测和时间单位，再依次检查语言、熵、周期重数、重复权重和算术长度。前几步可以独立成定理。最后还要从同一数学对象构造自伴算子并证明零点对应。[第六章的升维检验](chapters/2-6-henon-lift.md#geometry) · [第十二章的谱目标](chapters/3-12-henon-periodic-trace.md#hp)

## 第一篇　筛词记录了什么

取有限素数集 $P$，令 $M=\prod_{q\in P}q$。用 $1$ 表示字母 $L$（幸存），$0$ 表示 $R$（筛除）。筛的合成律为
$$
W_P(n)=\prod_{q\in P}\mathbf1_{q\nmid n},\qquad
W_{P\cup P'}=W_P\wedge W_{P'}.
$$
它有两个不同的算术读法。取 $P$ 为全部小于素数 $p\ge3$ 的素数，在 $[p,p^2)$ 读到 $L$ 当且仅当该位置是素数，因为这里每个合数都有小于 $p$ 的素因子。若在模 $M$ 的**整轮**上取均匀起点，一组有限偏移 $B$ 全是 $L$ 的比例则为 $\prod_{q\in P}(1-\nu_q(B)/q)$，其中 $\nu_q(B)$ 数 $B$ 占据的不同模 $q$ 余数。两种读法分别给出自然窗的逐点判别和整轮的精确频率。[第一章的平方窗定理](chapters/1-1-foundations.md) · [第二章的整轮计数](chapters/1-2-wheel-and-window.md)

## 第二篇　怎样实现和更新这条词

对自治映射 $f$ 和字母观测 $\ell$，行程 $\iota(x)_n=\ell(f^n x)$ 满足 $\iota(fx)=\sigma\iota(x)$，其中 $\sigma$ 是左移。某个筛词能由指定的 $f$ 实现，还须找到给出该行程的初值。第四章为极限词 $RLR^\infty$ 给出一条明确的三点轨道。[自治实现](chapters/2-4-quadratic-realization.md)

给两带映射加入独立的奇素数筛孔后，偶数滞后 $h$ 的归一化两点质量恰为 $S_w(h)c(h)/2$。其中 $w$ 取两端较浅的筛深，$S_w(h)$ 从算术筛轮计算，$c(h)$ 从区间观测计算。这个分解让同一模型能分别检验模素数的增强和带内短程相关。[第六章命题 6.5](chapters/2-6-parameter-driving.md#odd-prime-calibration)

对真实间隙还要在中间每一步排除命中。逐步推送可直接处理 $u_n$ 的变化。在固定小素数轮与按单点密度校准的非自治模型中，整数间距的局部因子 $S_M(h)$ 与无内部命中的指数因子同时出现。第 6.7 节用两个实际素数窗口检验了两项作用。[非自治首返与实测](chapters/2-6-nonautonomous-prime-gaps.md)

在增长筛轮中，固定间距的第一个峰高修正由中间还能命中的三点构型决定。在真实素数上，对固定间距逐阶扣除提前返回，经典上界筛保证误差上界每阶多一个 $1/\log X$。回到模型，每个固定间距只须筛深趋于无穷，同时读出 $h\le K\log n$ 的全部算术峰高则有精确阈值。对二次映射还可先检验候选端点的支持，某个八步不变区间能在任意抽稀前排除整类间距。[三点修正](chapters/2-6-first-return-laws.md#fixed-gap-correction) · [真实素数的误差界](chapters/2-6-first-return-laws.md#prime-gap-truncation) · [筛深的充要条件](chapters/2-6-first-return-laws.md#growing-gap-threshold) · [区间支持](chapters/2-6-first-return-laws.md#eight-step-obstruction)

把算术筛接回变参数二次映射，可以从两步返回下带的区间判据开始。合适的初始两带各半时，整带观测精确承担模 2；只读负半轴则出现稳定的八相位反例，所有 $h\equiv2\pmod4$ 的两点质量都可正确，间距 6 的三点修正却为零。两点与三点分开检验，才能解释一次具体的间隙拟合。[整带实现](chapters/2-6-driven-band-clock.md#whole-band) · [八相位反例](chapters/2-6-driven-band-clock.md#eight-phase-counterexample)

对间距 12，可以在条件起点区间上回拉六步和十二步的负半轴。只在十二步命中的质量减去只在六步命中的质量，就是左端一对负访问向右延伸时的返回率差。两条同参数的周期轨道能有相同的全部两点相关，却同时将左、右两种延伸的概率差从 $-1/3$ 改为 $1/3$。因此模型还须给出三点的条件质量。[逆支与长度](chapters/2-6-gap12-conditional-returns.md#conditional-branches) · [同谱反例](chapters/2-6-gap12-conditional-returns.md#homometric-periodic)

由历史符号可以进一步定位这项质量。第二窗中，沿同一奇偶类读到连续四正、两负，便能把十二步前的状态限制在临界点附近，并严格排除六步负返回。沿给定日程，临界轨道与十二步变号边界相交，新区间的半宽按参数差的平方根增长。此处符号决定可去的区间，初值分布决定该区间获得的质量。[四正号与临界轨道](chapters/2-6-gap12-critical-word.md#critical-opening) · [初值分布的推送](chapters/2-6-gap12-critical-word.md#finite-history)

对任意有限观测，先追踪初值区间的端点和临界轨道，再把完整词投影到实际读出的时刻。孤立的二次临界回访横截过零时，每个可达临界点的原像贡献两个新完整词，投影可能合并它们。若新词仍可见，初值长度保留平方根指数。若初值测度在中心半径 $r$ 的小区间上有质量 $\sim M r^\beta$，单个双侧分支的概率指数则为 $\beta/2$。由此可将词的允许性、可观测性和访问概率分别检验。[长度与质量](chapters/2-6-word-opening-laws.md#local-law) · [回访与投影](chapters/2-6-word-opening-laws.md#return-theorem) · [第二窗最少读哪几位](chapters/2-6-word-opening-census.md#minimum-readout)

把词长 $L$ 放开以后，每两步读一位。若 $N_L$ 个词允许，$L^{-1}\log N_L$ 衡量指数增长率，$N_L/2^L$ 则衡量在全部候选词中保留的比例。两者在本书的轻漂移日程下分别趋于 $\log2$ 和零。极限带合并点的两步乘子 $\Lambda$ 决定临界参数的聚集和指数 $\gamma=\log2/\log\Lambda$。它还控制哪些趋近速度能保留正比例的词。这里给二元候选词等权，指定初值的访问频率和真实素数起点的计数还需分开求。[参数与熵](chapters/2-6-language-entropy.md#accumulation) · [非自治比例判据](chapters/2-6-driven-language-phase.md#phase-theorem) · [冻结与漂移的共同首项](chapters/2-6-entropy-profile.md#same-profile)

对非自治的算术筛，固定整数起点 $c$，令 $S$ 为当前窗中幸存的偏移。加入新素数 $q\nmid M$ 的更新律为
$$
S'=S\setminus\{j:j\equiv-c\bmod q\}.
$$
沿位置移动是换起点，沿筛层演化是对同一批位置加筛。对完整轮，把一个旧起点的全部 $q$ 个提升都计入，得到 $N_{Mq}(B)=(q-\nu_q(B))N_M(B)$，其中 $N_M(B)$ 是整轮上保住 $B$ 的起点数。同一更新也决定了哪些旧间隙会合并、哪些有限词历史可以发生。[第五章的两种时间](chapters/2-5-nonautonomous.md) · [第七章的返回](chapters/2-7-return-memory.md) · [第八章的历史语言](chapters/2-8-history-language.md)

**计数需要保留多少旧信息？** 第一篇的逐位 AND 给出 $C_S(a)=K-m_a$，其中 $K$ 是旧幸存数，$m_a$ 是孔位类 $a$ 中的旧幸存数。对全部孔位等权取样，知道均值等价于知道 $K$，知道完整分布等价于知道类人数的直方图。若还要能对随后指定的任意孔位分别报数，整张答案表等价于带标签的向量 $(m_a)_a$。模 6 的三个旧窗已能区分这三项目标。[第五章命题 5.7](chapters/2-5-nonautonomous.md#count-information)

第六章把这条命题用于非自治驱动。读取完整旧词和孔位时，每个旧 $L$ 后的首个 $R$ 把状态复位，就能在模 2 已筛入的词上逐字实现一次加筛，孔位打空时原样保留旧词。若只能读取类人数的直方图和孔位，则在指定的十个提升上，连答对新幸存数的上限也只有八个。选取驱动输入时，这两项结果给出了可比较的基准。[复位构造](chapters/2-6-parameter-driving.md#empty-hole) · [缩减输入后的计数上限](chapters/2-6-parameter-driving.md#count-input-bound)

**间隙比计数多用什么信息？** 在旧筛含 2、$q$ 为奇素数时，把旧幸存偏移的奇偶性也交给模型，就能用带标签的类人数还原长度 $H\le2q$ 的整个旧窗。窗长多一格时，已有计数、奇偶性和孔位都相同而新间隙次序相反的整数例子。对任意窗长，若目标只取前两段新间隙，则可以先从旧词选存至多六个原偏移，回答所有孔位的查询。[第七章的有序返回](chapters/2-7-return-memory.md#ordered-window) · [窗长界与两个整数窗](chapters/2-7-return-memory.md#parity-recovery)

**同一份位置记录能用几层？** 若在第一孔确定后才准备下一道筛，原记录已含中间窗最先的 $k$ 个幸存点，为应对所有第二孔至多须再补 $k$ 个原位置，找点时可能要重读窗尾。若预先知道两道筛的素数，可以在读旧窗时直接保留至多 $4k$ 个原位置，供所有孔位对共用。对前两段间隙，这两种做法分别给出“最多补三点”和“预存至多十二点”。[命题 7.4 与两个整数窗](chapters/2-7-return-memory.md#two-sieve-memory) · [定理 7.5](chapters/2-7-return-memory.md#two-sieve-bound)

第七章还对四个完整中间轮逐起点计算了刷新开销。以模 30030 的中间轮为例，准备加筛 17 时，窗长达到 40 格后，30030 个起点中有 20802 个能直接沿用记录，9226 个要补一点，仅有两个相邻起点要补两点。四轮中这些少见的双补点都可追溯到同一形状的四个连续幸存位置 $(-r,-1,1,r)$。这是对固定筛轮的精确计数。[完整频数与窗长公式](chapters/2-7-return-memory.md#refresh-frequency)

继续逐素数加筛，首次需要在轮的内部补两点的是 $29\#$ 上准备筛 31 的窗口。长窗的 54 个双补点起点中，48 个来自内部，6 个来自跨边界的四元组。在 $31\#$ 上准备筛 37 时，内部贡献又为零。对非自治模型，能否沿用同一份记录取决于当前幸存点的间距和下一素数下的余数。[内部实例与整轮计数](chapters/2-7-return-memory.md#interior-refill)

这 48 个起点可从局部信息重建。保住中心两侧的 $c\pm31$ 后，内部只有两种孔位模板及其镜像。每种都给筛 29 留下三个可选内点，每个产生四个共享同一记录的起点。对其他筛层，可以直接检查中间窗最先五点的余数：前三点分属三类、第四点与第一点同类、第五点避开该类时，后两点中尚未存下的都必须补回。[局部分类与五点判据](chapters/2-7-return-memory.md#local-refill-cover)

同一整数窗还可以分开检验终态和逐层记忆。从 233357 起读 45 格，两种筛序最终都筛过所有不超过 23 的素数，最终幸存的位置相同。按递增顺序，在最后一次刷新只须补一点；将 5 和 7 留到最后，则须补三点。任一位置是否必须存下，可用它前面各余数类的人数逐点判定。[排名判据](chapters/2-7-return-memory.md#refill-rank) · [同窗两种筛序](chapters/2-7-return-memory.md#three-refills)

递增筛序在大筛层也能达到三补点。对每对充分大的相邻素数 $q<r$，存在起点使刷新记录必须补满三个位置，能出现这种情况的最短窗恰有 $6r+3$ 格。证明先用各素数的孔位在旧窗中恰好留出七点，再由下一层的两个孔读出互不相交的两组三点。[递增筛序的最短窗口](chapters/2-7-return-memory.md#sharp-increasing-refill)

同一筛层，抽取起点的方式也会改变补点律。对前三点查询与窗长 $H\ge2q$，在完整 $q\#$ 轮上均匀取起点，补一点的比例为 $4/q+O(e^{-c\sqrt q})$。若固定起点 0，充分大时每层都要补一点。用同一个均匀起点跟踪多层，补点次数在素数层区段 $(Q,Q^a]$ 上有泊松极限。[第七章 §7.10](chapters/2-7-return-memory.md#typical-refill)

变动起点也有可证明的算术规律。窗长为 $2q$ 时，在 $0,\ldots,q^2-1$ 中均匀选起点，记录只能因 $q$ 或 $q^2$ 触发补点。对相对密度为一的素数层，查询前三点的补点概率渐近于 $1/q$，为同层整轮概率的四分之一。[自然平方窗定理](chapters/2-8-history-language.md#natural-square-density)

局部素数的位置也可以由补点计数反求。固定查询前 $K$ 项，在平方两侧取窗并对起点求和。若计数曲线有 $K+1$ 次正跳跃，末值又小于 $q$，跳跃位置给出右侧素数，倒序累减跳幅给出左侧素数。[固定排名的双侧反演](chapters/2-8-history-language.md#square-jump-inverse)

若两侧各有至少一个素数，还可恢复平方两侧窗内的全部素数。先随右端点记录各查询长度的补点总数，再只在首跳处记录各长度的分项计数。首跳小于 $q$ 是完整反演的可观测条件。[全窗反演](chapters/2-8-history-language.md#square-full-inverse)

## 第三篇　算子保留了哪些读数

以旧、新**整个轮长**分别归一化内积，把旧幸存类上的函数提升到新幸存类，记一步提升为 $T_{M,Mq}$。每个旧幸存类有 $q-1$ 个幸存提升，因此
$$
T_{M,Mq}^*T_{M,Mq}=(1-1/q)I .
$$
这个谱读出筛除的比例。要读两点的相对位置，可把新轮的幸存词零延拓到整个圆周，记为 $v$，再引入循环平移 $J_hv(n)=v(n+h)$。对轮长 $N=Mq$，取 $\langle a,b\rangle=N^{-1}\sum_n\overline{a(n)}b(n)$，则 $N\langle v,J_hv\rangle$ 恰为相距 $h$ 的幸存点对数。[第九章的单层算子](chapters/3-9-single-layer-spectrum.md) · [第十章的层间算子](chapters/3-10-spectral-model.md) · [第十二章的可辨识性](chapters/3-12-spectral-identifiability.md)

第六章的区间语言还有一条通向第三篇的路径。把每个起点的端点符号乘积沿上三角矩阵逐行排开，每条斜线乘 $z^r$，得到 $\mathcal S(z)$。它的形式逆逐项给出新增词数。对趋于带合并点的日程，减去极限算子得到 $E(z)$。允许词保留正比例，当且仅当 $E(1/2)$ 的奇异值之和有限。临界幂次下，从原矩阵不同尺寸的奇异值还能反演第六章的尺度函数。这里按词等权，尚未引入自然整数窗口给词的权重。[端点矩阵](chapters/2-6-entropy-profile.md#triangular) · [谱判据](chapters/3-10-language-schatten.md#trace-test) · [反演公式](chapters/3-10-entropy-recovery.md#profile-inverse) · [数值对照](chapters/3-11-endpoint-experiment.md#curve)

允许参数回落后，可将损失按起点位置放成点质量。只要在每个紧尺度区间上总质量一致有界，极限谱和与极限测度相互确定。原子由折角两边斜率的比值给出。单调逼近带合并点时只能产生非增密度，允许稀疏回落后原二次族能实现任意二倍尺度不变的非负局部有限测度。[测度反演](chapters/3-10-loss-measure.md#recover) · [实现定理](chapters/3-10-quadratic-realization.md#classification)

第八章的补点观测也有对应的谱问题。跳幅矩阵的行 Gram 保存左侧组长及右侧点数所决定的统计，却对右侧点的整数坐标不敏感。结合两个带标签的 Gram 对角线能恢复窗内全部位置。[补点矩阵的谱与坐标](chapters/3-12-spectral-identifiability.md#refill-gram-inverse)

列 Gram 的非对角元还能读出左侧组长的自相关。若能取得全部滞后，组长的整数奇偶性给出逐位反演。筛 $23$ 的整数例子说明，少两个滞后时整个带标签的列 Gram 也可能相同。[自相关的逐位反演](chapters/3-12-spectral-identifiability.md#refill-column-gram)

若左侧点数至多比右侧多一个，可以给列 Gram 加一个读数完成反演。沿查询长度轴移动最右列后，增广 Gram 的二阶谱矩给出第一个缺失的自相关，组长总和给出第二个。[单个谱读数的恢复公式](chapters/3-12-spectral-identifiability.md#refill-extra-spectrum)

缺失更多滞后时，一次精确加权谱读数也能恢复位置。它把多个组长放进同一个整数，所需精度随缺失数增加。同 Gram 窗口的构造给出有限精度下必须区分的情形数。[加权反演与精度下界](chapters/3-12-spectral-identifiability.md#refill-many-lags)

若一次谱比较只返回一位，同一 Gram 下 $F$ 个候选位置恰须 $\lceil\log_2F\rceil$ 次比较。这把位数下界转成完整筛轮上同一组数据能容纳多少配置的问题。[有限精度下的最少位数](chapters/3-12-spectral-identifiability.md#refill-exact-bit-budget)

对两列 Gram，可把候选数化为同时满足总和、平方和及相邻乘积和的整数序列数。固定缺失数 $t\ge14$ 时，最坏位数的首项系数在一个无穷素数子列上为 $t-4$。[两列位数定理](chapters/3-12-spectral-identifiability.md#refill-two-column-bit-budget)

**同一个例子。** 模 6 时，滞后 2、6 的点对数依次为 1、2。加入 5 后，两种点对在模 5 下都占两个禁位，每个原先合格的点对起点留下三个合格提升，故模 30 上两数为 3、6。换用第三篇的记号，层间提升的两个奇异值均为 $\sqrt{4/5}$，而 $30\langle v,J_2v\rangle=3$、$30\langle v,J_6v\rangle=6$。这样可以用同一份算术数据检验三篇中的定义。[模 30 的点对表](chapters/2-5-prime-layer-update.md)

## 哪些地方还需要假设

| 性质 | 可检验的陈述 | 在书中的作用 |
|---|---|---|
| 待证的算术估计：从整轮到自然起点 | 取第二章的截断 $z_n=(n+2)^{e^{-\gamma}}$。记 $d_n$ 为该整轮的滞后 2 点对比例，$a_n$ 为指定起点 $n$ 的零一读数。能否证明 $\sum_{3\le n\le X}(a_n-d_n)=o(X/\log^2X)$？ | 此时 $a_n$ 对充分大的 $n$ 精确识别孪生素数对。由命题 2.6，$\sum_{3\le n\le X} d_n\sim 2C_2 X/\log^2X$。因此所问的误差估计与孪生素数对的预期主项同等强；后面各章可只研究较弱的有限窗问题。[第二章 §2.4](chapters/1-2-wheel-and-window.md) |
| 算术猜想：整窗可允许 | 记 $m=p^2-1$、$b(p)=\sigma_1(m)/(m e^\gamma\log\log m)$，其中 $\sigma_1$ 是因数和。对每个 $\alpha\in[0,1]$，能否找到素数 $p_j\to\infty$，使 $b(p_j)\to\alpha$ 且每个 $[0,p_j^2)$ 的筛词均通过第三章的有限移位检验？ | 长前缀已有无条件结果，整窗在 $p=7$ 有反例。这里要求选出满足两项条件的子列。[第三章](chapters/1-3-admissibility.md) |
| 模型假设：参数如何逼近 | 原论文取 $u_n=u_c-\kappa/(\log n)^\beta$，$\kappa,\beta>0$，从足够大的 $n$ 开始。要把这条位置驱动律用于素数统计，还需指定初始分布及观测，并从已知筛信息确定或检验参数。 | 第六章给出一个条件结论：若推送测度弱收敛且极限测度在三步判号的边界上无原子，则三步词概率趋于相应的冻结模型概率。参数趋近本身只给出其中一个条件。[第六章命题 6.2](chapters/2-6-parameter-driving.md) |
| 开放问题：谱能恢复多少次序 | 先固定允许的窗口与目标读数。若两个窗口给出相同的算子观测，却有不同的目标读数，则这组观测不足以恢复目标。 | 第十章已有窗口的整个 Gram 矩阵相同而滞后 2 点对数不同的例子。加入平移矩阵元能区分该例，能恢复哪些更长的有序返回仍须逐项证明。[第十章的反例](chapters/3-10-spectral-model.md) · [第十二章](chapters/3-12-spectral-identifiability.md) |

## 贯穿三篇的 Hilbert–Pólya 问题

原临界参数带上的 Hénon 横坐标偶步读法已有实际素数反例。改换区域和读法，可以严格保熵，但输出词 $0011$ 的两条八周期提升有不同乘子。即使给对数乘子加固定有限秩的校正，也只能逐个命中有限多种素数幂底数。[实际窗口](chapters/2-6-henon-lift.md#forbidden) · [重复权重](chapters/3-12-henon-periodic-trace.md#multiplier) · [素数个数上界](chapters/3-12-henon-periodic-trace.md#clock)

从整轮读出的单层质量缺口为 $1/p$。给每层保留一条常数直线，取负对数即给出长度 $\log p$，在绝对收敛区可恢复欧拉乘积。这里的素数来自筛层。若再要求每个 $p^{-s}$ 的算子系数都自伴，正确的素数幂与混合系数会迫使不同素数完全正交。[自伴系数的限制](chapters/3-12-sieve-euler-trace.md#rigidity)

把开头模 $30$ 的筛压到奇数格，得到旧轮 $M=15$。让筛孔决定可标记位置，把相邻两格的 AND 写入 Hénon 参数。两个相位读出同一个饱和词，返回乘子却会分开。一般旧轮上，移动起点可以恢复删除信息，用局部词便能估计新轮的实际对数乘子差。固定旧轮时，首项为旧轮差乘旧相位均值，下一项由新素数的剩余类决定。[筛层驱动](chapters/2-6-henon-sieve.md) · [两相位的解析分裂](chapters/3-10-henon-splitting.md#split) · [移动起点](chapters/3-12-henon-history.md#inverse) · [局部词估计](chapters/3-12-henon-local.md#estimate) · [模 30 的完整分类](chapters/3-12-henon-residue.md#fifteen)

旧轮也随筛层增长时，在单位圆上有精确关系 $E_{Mp}(x)=E_M(x)E_M(px)$。允许词熵每层乘以 $1-1/p$。将两条饱和轨道的平均扩张率减去全零背景，也得到相同的首阶更新因子。两相位的扩张率差则小于幸存密度的任意固定次幂。沿自然整数轴不能使用整轮抵消，扩张差的首批贡献由按素数序号交替计数的真实间隙给出。[相位重整化](chapters/2-6-primorial-phase.md#circle) · [极限谱](chapters/3-10-primorial-spectrum.md#spectrum) · [单层递推](chapters/3-12-primorial-multipliers.md#one-step) · [自然间隙](chapters/3-12-natural-henon-gaps.md#sieve)

在完整筛轮上均匀移动 $H$ 格窗口，两相位每原步的对数扩张率差为 $D_{z,H}$。固定参数带和日程，若 $H\rho_z^2\to\tau\in(0,\infty)$，则 $H D_{z,H}$ 有非退化的对称跳跃极限 $Y_\tau$。只加下一个素数 $p$，同一起点的两层联合极限为 $(Y_\tau,SY_\tau)$，其中 $S$ 是独立公平符号。换成 $H\rho_z^2\to\infty$、$H\le z^{1-\varepsilon}$，则 $\sqrt H D_{z,H}/\rho_z$ 有高斯极限。短点对的 CRT 权重和两条轨道的几何响应共同决定方差。[点对约化](chapters/3-12-pair-scale.md#reduce) · [跳跃分布与中心极限](chapters/3-12-pair-limit.md#law) · [低频功率](chapters/3-12-low-frequency.md#low) · [跨层符号谱](chapters/3-12-mark-spectrum.md#continuous) · [单步极限](chapters/3-12-next-prime-limit.md#step)

观察许多层时，先区分两种时间。对一小批相邻素数，入口相位与局部掩码历史渐近独立。沿筛层累加扩张差，除以整批读数的平方和开根号后，得到布朗运动极限。若改用 $t=\log(v/z)$，对齐入口后每道新筛可能翻转一段后缀。临界窗中，这个过程给出有界自伴算子 $\mathcal A$，其非零谱为绝对连续型。无符号点对能量是极限中的守恒量。继续筛到 $z^\alpha$ 时，端点也会消失，累积读数的扩散时钟由各条边的位置、权重和寿命决定。[多层入口](chapters/3-12-joint-entrances.md#joint) · [临界分布](chapters/3-12-kernel-tail.md#atom) · [布朗运动](chapters/3-12-sieve-walk.md#brownian) · [自伴算子](chapters/3-12-sieve-generator.md#operator) · [幂次加筛](chapters/3-12-sieve-clock.md#clock)

从连续谱转到离散谱时，加入的条件可以逐一检验。幂次加筛的两层联合分布给出均方差。位置导数、按整数间距放大观测、窗口返回时交换标记是新增的模型选择。这样得到的 $H_\varepsilon=\mathcal A+\varepsilon\,d\Gamma(L)$ 自伴且有紧预解式，半群保持概率。令 $\varepsilon\downarrow0$，预解式强收敛，乘子差的谱测度恢复原来的平坦密度。普通周期和翻号返回的相关缺口都有平方根首项，系数可以分别算出。[跨层差与返回](chapters/3-12-return-form.md#boundary) · [全空间紧性](chapters/3-12-return-form.md#fock) · [可逆性与连续极限](chapters/3-12-return-spectrum.md#limit) · [两种边界的区别](chapters/3-12-return-heat.md#periodic)

检验零点对应时，取能量的平方根作频率。全空间保留任意多个点对的对称张量乘积，计数超过任意幂次。只取第一阶符号奇分量，频率计数可以调齐黎曼零点公式的前两项。可是在 $P=15^m$ 时，每个 $d\mid P$ 都可配一个奇谐波 $k=P^3/d$，在同一个长度 $O(P^{-1})$ 的窗口里产生至少 $2(m+1)^2-O(1)$ 个乘子差实际看得见的频率。零点局部计数只容许 $O(m)$ 个。今后若沿这条路线改模型，应先检验新耦合能否分开这些同乘积的高频方向。[可见性证明](chapters/3-12-return-spectrum.md#odd) · [计数与局部障碍](chapters/3-12-return-counting.md#cluster) · [复算](chapters/3-11-return-spectrum.md)

进一步把相邻两种间距放进同一微分算子。完整轮上可以数出两条边共端点的频率，同一平移在每次换轮时也留下提升数码。如何把数码分给不同间距、怎样组成矩阵，是新增的模型选择。倒速度和逐对不变保证了两项计数律。用均匀兼容平移，几乎处处能把每个单位窗的频率条数压在对数尺度内。对任意固定整数起点，居中提升数码最终全零，原有聚集重现。若要求保持 Markov 性，可以把速度变化与距离跳跃分开处理。[共端点与提升数码](chapters/3-12-crt-coupling.md#digits) · [最高阶耦合](chapters/3-12-crt-coupling.md#speeds) · [整数与典型起点](chapters/3-12-crt-counting.md#local) · [保正对照](chapters/3-12-crt-counting.md#jump)

单位窗上界不足以检验全部计数。典型环境中，自由计数的标准差为 $T^{1/4}$ 量级，沿任意预先固定的几何阈值，和给定主式的绝对偏差除以 $\log T$ 几乎处处趋于无穷。翻号返回还保留正负谐波的近配对。四分之一圈相位能消除这种强制配对，仍留下累计偏差。[方差与极限分布](chapters/3-12-crt-fluctuations.md#variance) · [几何阈值检验](chapters/3-12-crt-fluctuations.md#exclude) · [返回相位对照](chapters/3-12-crt-doublets.md#quarter)

现在每个素数只抽一个孔，所有距离都读同一张筛表。只读大于两个右端的素数时，行间互斥带来的方差修正比主项小一个对数因子。全部奇素数都参加时，同余重合也能让多行一起变动。在均匀兼容平移下，先揭开 $q\le T^2$ 的全部孔位。剩余条件方差的期望与 $\sqrt T/(\log T)^3$ 同阶，主要距离带移到 $\sqrt T/\log T$ 附近。即使前段产生强抵消，后段仍足以排除典型环境中的对数余项。固定整数起点的后段不再提供这批随机性。前段条件均值的方差仍待估计。[方差分解](chapters/3-12-shared-hole.md#variance) · [大素数层](chapters/3-12-shared-late.md#lattice) · [全部素数层](chapters/3-12-shared-full.md#exclude) · [固定起点](chapters/3-12-shared-integers.md#integer) · [首项常数](chapters/3-12-shared-asymptotic.md#integral)

把起点固定以后，可以改沿距离方向平均。单行命中字恰好记录两个端点乘积的不同素因子，但不能恢复三点权重。全部筛层都读入时，速度的一阶位移可用奇周期序列作均值逼近。由此得到确定性的计数上界和固定环境中的双向四次根下界。进一步用两个相位对齐同一行，即使不要求周期平均，任意 $|b_n|\le1/2$ 的相邻配对也过不了计重数的对数余项检验。[算术编码](chapters/3-12-origin-code.md#code) · [取整上界](chapters/3-12-origin-count.md#saving) · [双向偏差](chapters/3-12-origin-resonance.md#omega) · [两种相位](chapters/3-12-origin-universal.md#tests) · [旧窗补位](chapters/3-12-origin-window.md#window)

保留一个距离被多个素数重复筛除的记录。每一层把相邻两次命中相连，整张图在原点连通。对角距离为 $D$，耦合 $K$ 有界自伴、对角为零且 $D+K\ge\delta D$，$\delta>0$。用 $W=D^{-1}+D^{-1}KD^{-1}$ 定义倒速度，可在失去逐对守恒后保留总倒速度差为零。采用共同距离旋转，提升后的算子自伴且有紧预解式，第一阶奇分量保持两项计数律。逐边调权可以使两个旧测试都为零，新的相位仍能检出偏差。若取每层边权 $q^{-2}$，[一个固定的谱平均](chapters/3-12-graph-layers.md#signal)可在无穷层中识别 $3,5$ 是否同时存在。即使没有周期，只要边的两端共孔，避开小孔的行就给出足够多靠近整数的速度。于是该类模型无法达到计重数的对数余项。下文撤去返回与速度对易的条件。[图与算子](chapters/3-12-graph-operator.md#graph) · [带权展开](chapters/3-12-graph-trace.md#test) · [周期逼近](chapters/3-12-graph-periods.md#detect) · [连通反例](chapters/3-12-graph-cancel.md#connected) · [远距离连接](chapters/3-12-graph-sparse.md#sparse) · [四阶位移](chapters/3-12-graph-interaction.md#fourth)

把 $w=Sf$ 的端值和端导一起作酉接合。一般酉返回仍可证明自伴性与紧预解式。选用相邻速度本征通道的交换，精确特征方程含两段波数，调和平均速度给出高频近似。固定扭角 $\pi/4$ 时，可以从未标记的谱恢复 $3,5$ 两层的交汇位置。将角度各自均匀化，取 $\varepsilon=1,c=4\pi^2 e^{2\gamma}$，平均计数与零点计数主部只差对数量级。然而固定公共角仍有四次根偏差，独立抽角则产生线性增长的方差。后者能消去全部固定正平方根相位的测试，说明通过这组测试还不足以控制计数。[酉接合](chapters/3-12-mixed-boundary.md#operator) · [两段传递](chapters/3-12-mixed-transfer.md#compare) · [位置反演](chapters/3-12-mixed-decode.md#decode) · [角度平均](chapters/3-12-mixed-average.md#mean) · [反集中](chapters/3-12-mixed-random.md#small) · [标记读数](chapters/3-12-mixed-vanishing.md#mark)

确定性返回在两个层面起作用。角格均匀控制固定端点，谱计数还要追踪随组号移动的端点。显式旋转把谐波移到可计算的新相位，仅凭未标记谱就能恢复两层交汇位置，也留下双向四次根偏差。另一种选择在每个筛轮中用仿射置换细分角格。每行至多有一个取整跳点，细分后它以至多 $1/q$ 的条件概率仍能影响该行。用此性质可以为同一列角度证明 $O(X^{1/4}\log^{5/4}(2+X))$ 的计数上界，并用角度标记恢复指定谐波。还需检验由筛孔直接决定的边界规则能否达到这一界，以及保留标记是否必要。[端点公式](chapters/3-12-deterministic-wheel.md#round) · [显式旋转](chapters/3-12-deterministic-rotation.md#rotation) · [双向偏差](chapters/3-12-deterministic-phase.md#omega) · [分层取样](chapters/3-12-deterministic-balance.md#split) · [跳点估计](chapters/3-12-deterministic-quarter.md#active) · [联合估计](chapters/3-12-deterministic-marked.md#marked)

四次根障碍需要分清三种平均。固定筛轮上，至少命中一孔的条件使两孔负相关。固定速度、平均交换方向时，同族两行的方差由左右半格响应之差决定。固定算子、平均计数高度时，前缀和补段的误差必须在加权平方平均中几乎相反，才可能越过四次根。由四重命中直接生成交换方向时，典型孔位仍留下波动。固定自然原点时，直接读余类的另一条规则会留下模三共振。保留两族交汇位的相对方向并用参考计数反馈，能在所有立方数等指定高度压低误差。如何在不预选高度的条件下实现跨段补偿仍然开放。[必要条件](chapters/3-12-anticorrelation-local.md#cancel) · [条件命中表](chapters/3-12-anticorrelation-sieve.md#conditioning) · [逐层方差](chapters/3-12-anticorrelation-variance.md#pair) · [实际算子](chapters/3-12-anticorrelation-limit.md#actual) · [模三共振](chapters/3-12-anticorrelation-crt.md#result) · [优先舍入](chapters/3-12-anticorrelation-feedback.md#rounding)

在高度方向，新增谱线的计数和计数误差的积分又是两个不同的量。前者取两端之差，后者保留内部的全部高度。纯筛孔下，间距按 $\sqrt X$ 缩放后的协方差核只有一次正轴变号，正负面积完全相消。要从固定窗过渡到随 $X$ 增长的窗，先对计数逐行积分，再比较同一父格内两行的导数。这样可同时估计单次交换的最大改变量和全部交换的平方和。前者用于优先舍入，给出全部立方间隔的对数平均界。后者用于纯筛孔下的长窗极限定理。逐点估计在 $\sqrt X$ 窗口上仍遇到四次根。[短距增量](chapters/3-12-interval-feedback.md#uniform) · [高斯过程](chapters/3-12-interval-process.md#process) · [积分方差](chapters/3-12-interval-cancellation.md#window) · [面积系数](chapters/3-12-interval-area.md#energy) · [优先控制](chapters/3-12-interval-priority.md#priority) · [长窗极限](chapters/3-12-interval-long.md#long) · [相对熵下界](chapters/3-12-interval-selection.md#rate)

共享方向的构造把上一层的两次实际交换带回本层。保持每行边缘均匀，使同一位置块内相邻的两个父格共用一次四重命中。单点方差读出两组距离的平方根矩之差，长窗积分方差读出相反方向的 $3/2$ 次矩之差。由此可在固定的规则类中精确选择相对方向。相隔半块的同父格复用具有同阶相对熵，两个方差主项却都没有改变。将共享范围移到相邻位置块，还需计算下一层的行距变化。[方向的条件分布](chapters/3-12-sharing-law.md#fair) · [临界核](chapters/3-12-sharing-kernel.md#history) · [实际谱](chapters/3-12-sharing-limits.md#actual) · [远距复用](chapters/3-12-sharing-far.md#entropy) · [距离矩](chapters/3-12-sharing-design.md#distance) · [连续最优规则](chapters/3-12-sharing-optimum.md#dual)

固定同向或反向时，相邻位置块配对给出相邻角格排列的逆，两个临界协方差核在全部高度差上相同。若改用四行的前后位，一项条件平衡性质能逐层保持，由此可对一类随位置变化的规则精确分类。即使容许每组的块数增长到 $C\sqrt M/(\log M)^{1+\eta}$，同一父格仍会在关键层留下孤立响应。条件于较早各层，再对这些响应估计短区间概率，可排除这类规则在典型孔位上的全高度对数误差。如果父格也随位置移动，孤立性就要比较角格与阈值各自的移动速度。[两层修正](chapters/3-12-adjacent-rule.md#change) · [核对称性](chapters/3-12-adjacent-kernel.md#dual) · [逐层变号](chapters/3-12-adjacent-limits.md#actual) · [平衡条件](chapters/3-12-adjacent-balanced.md#balance) · [孤立响应](chapters/3-12-adjacent-band.md#isolation) · [典型孔位的下界](chapters/3-12-adjacent-barrier.md#cubes)

在位置与角格组成的平面上，二次剪切可从保面积 Hénon 映射中分离出来。两次相反的二次剪切给出恒定步长。非零整数步长使前一层相遇的条件发生变化，方差修正成为两个距离积分的乘积。有限链的两项方差都在交替符号下最小。将不同方案分配给整块，可以用频率选择两个观测的共同降幅。直接保留二次剪切时，模角格匹配只占渐近零比例。对于更一般的轨迹，位置跨度增长但步长受限时还有孤立项。位置跨度有界时，任意角格重排也无法使足够多的行精确抵消。同一位置块内的多次返回还要考虑角格前缀的排斥。[保面积构造](chapters/3-12-shear-map.md#map) · [距离积分](chapters/3-12-shear-kernel.md#gain) · [链上的符号](chapters/3-12-shear-chain.md#optimal) · [非自治日程](chapters/3-12-shear-mix.md#mix) · [模匹配](chapters/3-12-shear-henon.md#sparse) · [长窗的错位](chapters/3-12-shear-barrier.md#windows) · [近似抵消的计数](chapters/3-12-shear-placements.md#proof)

把四格 AND 的时间次序传给三通道边界，可同时保留筛词来源、可逆演化和一个自伴算子上的计数前两项。每层的禁位数给出熵，禁位集合的反射性质控制整轮回文，方向差则须在实际矩阵上检验。带组号的谱能读出两种次序的迹差。若只把同一个词倒读，矩阵方向差变号，频率却[逐组等谱](chapters/3-12-henon-unitary.md#reverse)。另一边，同一位置内反复调用一个交汇位时，近邻行的旧角格前缀仍然不同。在临界层让计数跳点扫过足够多格，可以隔离一批没有伙伴的响应。固定空间跨度下，典型孔位的计数仍达不到对数余项。[筛轮反射](chapters/2-6-henon-reversal.md#reflection) · [格点循环](chapters/3-12-henon-tiles.md#rule) · [方向差](chapters/3-11-henon-tiles.md#drive) · [组内谱](chapters/3-12-henon-unitary.md#visible) · [前缀](chapters/3-12-tile-isolation.md#prefix) · [实际谱](chapters/3-12-tile-spectrum.md#actual)

单行角度均匀只需要给定这一行的旧角格后，下一位仍然公平。若给定所有行的旧角格后也公平，层间增量就正交。利用两种条件之间的差距，细层可以再次使用粗层的四重交汇。向邻格借位能让两个层内方差与独立交换时相同，单靠负交叉项就降低二通道谱计数的单点与积分方差。不过，每隔固定层数重新满足对全部历史的条件均匀，仍会使不同层组的增量正交。局部依赖下，有些孤立行在组内也找不到抵消对象。[图解](chapters/3-11-cross.md#figure) · [交叉项](chapters/3-12-cross-rule.md#identity) · [两个降幅](chapters/3-12-cross-kernel.md#optimum) · [三通道高编号组](chapters/3-12-cross-spectrum.md#triple) · [条件与下界](chapters/3-12-cross-barrier.md#packets)

让不同位置错开复用同一交汇，能让单行对自身前缀保持公平，同时使全体行在每个中间层都保留部分记忆。由两条角路径的首次分岔，可以把全部二阶效应拆成各个延迟的修正。前块反向传递时，单点和长窗积分每一项都获益，降幅分别按 $2^{-5k/2}$ 和 $2^{-3k/2}$ 的量级衰减。为什么还有四次根下界？若关键层有一批独立源位，影响只传给邻近的奇数父格，某些源位便能单独改变一行计数。等到更深的层有机会干预时，仍能改变读数的行已经太少。[位置与延迟](chapters/3-11-memory.md#figure) · [路径恒等式](chapters/3-12-memory-rule.md#pair) · [无穷和](chapters/3-12-memory-kernel.md#sum) · [二通道](chapters/3-12-memory-spectrum.md#actual) · [三通道](chapters/3-12-memory-spectrum.md#triple) · [深层截断](chapters/3-12-memory-cone.md#cut)

用保面积 Hénon 映射同时改变位置与角格高位，可以让相距很远的两行正好抵消。估计总量时要依次检查三件事。第一，目标端能改变计数的行是否足够多。第二，同一次交汇的两个地址能否同时触及跳点。第三，翻转方向时读数变化能否异号且大小相称。在本书的一对一日程里，延迟 $k$ 层，临界层上目标响应数与源响应数的期望之比至多趋近 $2^{-k}$。给每个源配上全部 $2^k$ 个后代可以补足数量。两步 Hénon 的折叠仍使同时触及的比例趋零。[有限相消](chapters/3-11-fold.md#witness) · [跳点相交](chapters/3-12-fold-contact.md#touch) · [实际谱](chapters/3-12-fold-spectrum.md#actual) · [响应数量](chapters/3-12-fold-average.md#pulse) · [补足数量后](chapters/3-12-fold-copies.md#balanced)

沿筛轮规定的角带拉伸两倍，再将竖条叠成横条，能使正比例的位置组同时触及三个角格。将两条跨层修正与目标之间的同层修正分开后，可以选择同时降低单点、长窗积分方差的规则。剩下的限制来自路径。目标行进入相应角格以后，源行仍需单独确定一些方向。沿着这一条件概率可以证明一类长记忆系统的四次根下界。[几何构造](chapters/3-12-align-rule.md#wheel) · [跨层贡献](chapters/3-12-align-gains.md#parts) · [谱极限](chapters/3-12-align-spectrum.md#actual) · [独用位转移矩阵](chapters/3-12-align-isolation.md#bits) · [长记忆判据](chapters/3-12-align-private.md#private)

将全部预留交汇位按块作异或，再将各块的结果累积成公共串。三角递推保证单行均匀，同时允许一条路径恢复其他行同深度的路径。新的障碍出现在第一位。若固定速度和掩码后公共串仍公平独立，相邻反号足以控制高次谐波，逐行检验再合并就得到计数方差下界。即使一切固定前缀的平方根相位投影在正紧频段上一致消失，该下界仍在。[有限对照](chapters/3-11-full.md#figure) · [三角递推](chapters/3-12-full-path.md#entropy) · [位对消去](chapters/3-12-full-pairs.md#uniform) · [适用范围](chapters/3-12-full-energy.md#scope)

允许在半组处留下两种选择，就能让不同重数的行读取不同的公平位，同时在组末恢复整个公共字。接下来要观察首个公共字所有条件均值的方差。保持零字的表可用同一个事件检验。若只按零次、一次、两次命中选两位表，三种符号的投影涵盖全部置换。允许行号高位决定平移后，各固定前缀的紧频段投影可以同时消失。在两位分组中，把同源速度按角格深度逐步加入，再合并不同的行频率，就能证明随位置换表仍留下四次根波动。[路径选择数](chapters/3-12-grouped-rule.md#bounded) · [同源速度](chapters/3-12-grouped-trace.md#projection) · [三类选表](chapters/3-12-grouped-all.md#bound) · [逐行频率](chapters/3-12-grouped-local.md#tail) · [候选规则](chapters/3-12-grouped-shift.md#shift) · [同源的逐层分解](chapters/3-12-common-cut.md#tower) · [扣除逐图均值](chapters/3-12-common-window.md#center)

改变速度分配后，先核对倒速度差之和、加权接合的自伴性及单行角度的边缘分布。给定一部分输入时须重新计算剩余角位的条件分布。两个单独的条件均值都不变时，联合条件均值仍可有正方差。若通过等速配对合并角格，还要检验合并后的最低几阶与主部偏差。[双向反馈](chapters/3-12-twoway-rule.md#input) · [混合方差](chapters/3-12-twoway-bound.md#main) · [返回表的限制](chapters/3-12-twoway-four.md#main) · [等速配对](chapters/3-12-twoway-pairs.md#cancel)

让每个等速组用遍整个角区间，按相邻格的正反顺序折叠，就能使最低谐波随宽度增长。组长达到行号平方根时，取整波动与连续平均的起点偏差同阶。若希望在保持条件均匀的模型中改善指数，窗口中段的组数必须多于平方根量级，还须耦合各组的后续相位。[折叠关系](chapters/3-12-merge-fold.md#harmonics) · [两组反馈](chapters/3-12-merge-return.md#moments) · [必要条件](chapters/3-12-merge-irregular.md#scope) · [固定相位检验](chapters/3-12-merge-fixed.md#vary)

把每个对齐位置段的角前缀铺满后，沿组号的门槛差与角格宽度在 $D\asymp N/\sqrt R$ 相遇。该层决定每块的剩余取整波动。对相邻倍宽块，先求两个前缀相同的概率，再估计各层协方差之和。若进一步允许所有块相关，检验第一谐波能否由其他组的高阶逼近，以及逼近时高度频率是否仍对齐。[临界层](chapters/3-12-phase-scale.md#linear) · [前缀递推](chapters/3-12-phase-cross.md#kernel) · [净抵消](chapters/3-12-phase-gain.md#gain) · [必要条件](chapters/3-12-phase-residual.md#main) · [奇次共振](chapters/3-12-phase-winding.md#odd)

无界绕数让角频率相遇，还要同时检查高度频率和二次踢动。一个可逆的实现用第二个坐标保存条带号。同一筛轮里，每多命中一个素数 $p$ 就把绕数除以 $p$，给出可分解的跨阶系数。对整数频率向量，先数有多少组的第一谐波找不到任何伙伴，再算相遇方向上的全阶能量。[保面积返回](chapters/3-12-wind-return.md#map) · [共振条件](chapters/3-12-wind-wheel.md#alias) · [增大的谐波阶数](chapters/3-12-wind-escape.md#main) · [无伙伴计数](chapters/3-12-wind-escape.md#necessary)

再看有伙伴的组。沿第一谐波指向另一组高阶的严格链，绕数每步至少减半。同阶标号的平均重复次数 $C_R$ 由活跃组中同标号的有序对数除以组数得到。若 $C_R\le R^{\alpha/2-\epsilon}$，则窗方差至少有 $R^{1-\alpha}/C_R$ 的量级。一个十一倍共振的长链模型在 $\alpha=1/4$ 时达到这一下界的量级。全谱方差的幂次改进来自包内等分角度，包间共享只能在部分高度窗里保留显著的负相关。[标号与链长](chapters/3-12-chain-descent.md#path) · [一般下界](chapters/3-12-chain-bound.md#main) · [两个极限](chapters/3-11-chain.md#figure) · [入口分离](chapters/3-12-chain-total.md#late)

当大量近邻速度组共用一个频率，包内的角度排列决定了漂移如何积累。每组都逐位分散会留下 $\sqrt R\log R$ 量级的方差。让中段共角并在两端逐步分散，端部余项与入口附近的同角项都能压到 $o(\sqrt R)$ 的方差。严格递增的块绕数仍在早期块留下 $\sqrt R$ 量级的方差。若继续压低指数，需要让这些块的第一谐波在角频率和二次踢动上同时遇到高阶伙伴。[临界尺度](chapters/3-12-near-return.md#scale) · [端部方差](chapters/3-12-near-taper.md#noise) · [剩余波动](chapters/3-12-near-floor.md#kick) · [局部包限制](chapters/3-12-near-packets.md#main)

对端部平滑模型，先将整块速度和作 Poisson 展开。角谐波 $k$ 和对偶整数 $j$ 共同决定高度主相位，跨阶相遇由 $kq,km,kj$ 三项控制。取第二阶接第一阶可以获得负相关，宽度修正在 $\alpha=1/3$ 开始影响首项。分段数按足够小的正幂增长时，四倍频带反复读到同一地址，前一轮抵消后，倍角使更多项同向。下一步应研究角度在一个驻相区间内已经显著变化时的振幅。[首项公式](chapters/3-12-joint-energy.md#main) · [相位修正](chapters/3-12-joint-poisson.md#width) · [全谱收益](chapters/3-12-joint-gain.md#main) · [分段下界](chapters/3-12-joint-finite.md#main)

在 $X$ 个组中让剪切每隔 $\sqrt X$ 组往返一次，会同时影响两个高度尺度。$R\asymp X^2$ 上，空间 Fourier 分量获得二次相位，频带平均仍保留倍角限制。$R\asymp X^{3/2}$ 上，门槛斜率与空间频率相遇，零阶波主导书中固定幅度正弦剪切的全谱方差。下一步可考察空间频率随位置漂移的剪切，并跟踪两种高度窗。[局部传播](chapters/3-12-shear-fresnel.md#defect) · [高度平均](chapters/3-12-shear-bands.md#main) · [全谱方差](chapters/3-12-shear-floor.md#main) · [缩幅门槛](chapters/3-12-shear-decay.md#main)

变频剪切把第 $k$ 个角谐波和第 $r$ 个空间频率的波动按 $t=r u^2\Phi'(u)/(ka)$ 分配到不同高度，其中 $a=cR/X^{3/2}$。即使多个位置进入同一高度，单波质量仍由位置积分给出。相邻块在相对位置上同步，可让第一、第二谐波配对。若后块的第一阶继续寻找伙伴，每跨过 $d$ 层，位置与斜率的乘积就要至少缩小到原来的 $2^{-d/2}$。在连续单层中取加权最小值，可检出一条无法抵消的波。[推前公式](chapters/3-12-chirp-mass.md#main) · [驻点相遇](chapters/3-12-chirp-overlap.md#main) · [相邻配对](chapters/3-12-chirp-lock.md#main) · [连续两层下界](chapters/3-12-chirp-chain.md#test) · [位置与斜率](chapters/3-12-chirp-grid.md#weight)

重复层允许两块在同一位置相消。角平移相差半圈时，第二阶回到同向。空间相位相差半圈时，第二空间频率回到同向。分别读出公共角的两个符号，再比较第一、第二、第四角阶的振幅，可将这两种情况分开。按位置与斜率的乘积作四次归纳，得到对任意有限斜率比成立的子列下界。另在指定的四块上比较端段过渡与组宽修正各自产生的误差。[两种半圈偏移](chapters/3-12-repeat-bessel.md#algebra) · [局部检验](chapters/3-12-repeat-test.md#main) · [四次归纳](chapters/3-12-repeat-floor.md#main) · [端部对齐](chapters/3-12-repeat-rate.md#main)

双谐波把单个 Bessel 系数换成卷积。正反两个空间系数的模可以不同，先要检验两支的合计能量。三块各错开三分之一圈，能使两对空间频率同时相消，组宽不同则留下可计算的下一项。改变空间读数的步长后，用八点 Fourier 系数和高度驻相把完整方差分解为按乘积频率排列的非负项。最低两带给出四次根下界。[筛孔与返回角](chapters/3-12-dual-rule.md#model) · [双支能量](chapters/3-12-dual-zero.md#moment) · [三块相移](chapters/3-12-dual-three.md#main) · [逐块轮廓](chapters/3-12-dual-floor.md#main) · [八类全谱公式](chapters/3-12-dual-poisson.md#formula) · [两带间隔](chapters/3-12-dual-quarter.md#two)

更一般地，第二条频带的两个地址相差一倍，恰好落在相邻组数层的同一相对位置。固定采样周期时，分解乘积二的两种方式选出不同余数类。用多项式相位的长平均和复指数的线性无关性，可以让重复块独立选取波形，仍然得到整窗四次根下界。[余数类分离](chapters/3-12-dual-separation.md#main) · [固定周期定理](chapters/3-12-dual-period.md#main)

让组数层 $r$ 读取第 $r$ 个筛孔，周期取 $M_r=p_r$。按 $kj/M_r$ 把频带分成整数与非整数两类，后者的既约分母唯一确定筛层。对 $\epsilon_r=M_r^{-s}$，移动能量主要来自 $k\asymp m^s$ 的角阶和 $X\asymp\sqrt R\,m^{(1+s)/2}$ 的地址，$m=p_{\lfloor\log_2\sqrt R\rfloor}$。按这两个尺度归一化，可以读出旧探针与重复层对极限方差的共同影响。[统一截断](chapters/3-12-mobile-tail.md#main) · [频带展开](chapters/3-12-mobile-rational.md#main) · [移动下界](chapters/3-12-mobile-pair.md#sum) · [重整化](chapters/3-12-mobile-limit.md#main) · [非恒定性](chapters/3-12-mobile-orbit.md#main)

相邻层共同读取 $p_r$ 时，先问哪些波能共享，再问这些波能承担多少方差。乘积周期把大部分移动能量留在双素数分母上。按奇偶分读后，同一素数可以连接左右两列的两倍地址。保持角平移的联合分布不变，用空间偏移选出 $h\asymp p_r^3$ 的角阶，按 $x=h/m^3$ 重整化后得到严格正的四周期收益函数。不同层对独立时，未配对的第一角阶仍给出 $\mathscr V_R\gg\sqrt R$。固定奇偶绕数后可去掉各层平移的独立性，有限个四倍频带中总有一层只有一个物理块，最低角频率或其倍角必留下能量。[频带分类](chapters/3-12-shared-bands.md#main) · [分读规则](chapters/3-12-shared-parity.md#model) · [三种分布](chapters/3-12-shared-control.md#main) · [重整化](chapters/3-12-shared-gain.md#limit) · [范围](chapters/3-12-shared-law.md#scope) · [长记忆下界](chapters/3-12-shared-memory.md#main)

放开绕数与平移相关后，最低角频率可以在不同层间转移。改用大奇素数 $P$，以 $\delta=P/2$ 和 $\delta=P$ 的两批频带瞄准同一单块层。角阶含 $P$ 的候选在每列至多碰撞有限次，角阶含所读筛孔的其余候选由高空间阶估计压低。剩余两批读出奇偶列的差与和，平行四边形恒等式给出全窗下界。[联合规则](chapters/3-12-joint-rule.md#model) · [两批素数](chapters/3-12-joint-probes.md#main) · [投影](chapters/3-12-joint-projection.md#main) · [同量级素数的上界](chapters/3-12-joint-bound.md#upper) · [早层的第四空间阶](chapters/3-12-joint-partners.md#size)

把两列推广到 $M$ 个余数类，每条空间频带各自改变高度积分变量，回到同一单块层的同一相对位置。非零余数通过选择同余代表隔离，零阶通过多条整数频带累计回收。Parseval 等式因而给出与余数类数无关的正下界，条件是只读最近固定个数的素数。上界由筛除标签的前缀误差控制，极限由深度标签的原子频率和重复层共同决定。[统一位置](chapters/3-12-growing-position.md#main) · [空间零阶](chapters/3-12-growing-floor.md#main) · [低频控制](chapters/3-12-growing-depth.md#sum) · [原子谱](chapters/3-12-growing-atoms.md#main) · [对数平移](chapters/3-12-growing-profile.md#combine)

记忆长度 $L_r\to\infty$ 且 $L_r\log(2r)=o(\sqrt r)$ 时，共同分母允许非整数频带在连续多层相遇。筛掉检测分子中的小素因子后，可得完整均方根 $R^{1/4+o(1)}$。若跨层绕数的整数商有界或 $1/3\le\alpha<1/2$，还有一致四次根下界。相邻配对的收益由两侧标签之间的 Fourier 相位差决定。连续长链可在指定频带上相消，但本书的长链构造会放大末层另一个低频投影。尚待判定的是 $0<\alpha<1/3$、无界整数商时能否有次幂以下的改善。[估计范围](chapters/3-12-long-memory-rule.md#main) · [检测代表元](chapters/3-12-long-memory-sift.md#main) · [临界宽度](chapters/3-12-long-memory-critical.md#main) · [配对收益](chapters/3-12-long-memory-gain.md#sign) · [末层投影](chapters/3-12-long-memory-chain.md#last)

对多条链，需区分某个频带的相消和所有频带的总能量。奇偶两链接通能把 $2/b$ 处的两项抵消，整条谱的归一化方差对数平均严格下降。若块内各角阶在 $0<x\le1/2$ 的 $x^{-3/2}$ 加权能量一致有界，则不同绕数的比例无法任意分散。由此可以选取一个有固定平均质量的角频率，控制所有后层的交叉项，得到与链长无关的四次根下界。[接力](chapters/3-12-cross-chain-bridge.md#main) · [负相关](chapters/3-12-cross-chain-mean.md#main) · [绕数集中](chapters/3-12-cross-chain-mass.md#main) · [更弱的充分条件](chapters/3-12-cross-chain-edge.md#main)

只给角阶原权重 $k^{-3/2}$ 时，单阶集中确实可能。相位分箱可以控制一份角度表在所有二进尺度上的贡献。固定后层，再估计它能接走多少早层波，得到归一化完整方差小于 $\lambda$ 的窗口在对数高度上的上比例为 $O(\lambda^{1/3})$。这排除了全高度的渐近改善。假设是同频合并以前每个物理块的原权重低频能量一致有界。[条件与定理](chapters/3-12-critical-rule.md#model) · [单阶集中](chapters/3-12-critical-focus.md#main) · [跨尺度估计](chapters/3-12-critical-scale.md#main) · [高度比例的适用范围](chapters/3-12-critical-limit.md#scope)

固定目标层和高度窗，在角频率 $nf$、合成频率 $n^2J$ 上同时读波，倍角共享同一物理位置。目标的 Fejér 正和至少按对数平方增长，同一列的负贡献却有统一上限。把空间整数平移合并后，可用分箱和共同素因子控制所有后层。对数平方记忆已足以消去第一对投影，完整谱仍有逐窗四次根下界。允许更长记忆时，还要检验能对准同一目标的角阶区间有多少合并前能量。[检测](chapters/3-12-sync-test.md#main) · [尺度数](chapters/3-12-sync-scale.md#main) · [合计](chapters/3-12-sync-floor.md#main) · [能量](chapters/3-12-sync-energy.md#main) · [构造](chapters/3-12-sync-construction.md#main) · [整窗能量的必要增长率](chapters/3-12-sync-total.md#necessary)

让角频率从 $nf$ 移到 $yf$，合成频率同步移到 $nJy$，按 $n/y$ 调整窗内位置，就能让邻阶也在同一处读表。对嵌套周期，单位根平均可把上一层整段输出接走。对任意接力，联合角频率与高度频率的非负核可限制所有竞争列的负贡献。[逐链相消](chapters/3-12-relay-telescope.md#main) · [移动投影](chapters/3-12-relay-packet.md#main) · [非负核](chapters/3-12-relay-positive.md#main) · [通用下界](chapters/3-12-relay-lower.md#main) · [调和和判据](chapters/3-12-relay-harmonic.md#main) · [待解范围](chapters/3-12-relay-limits.md#main)

非整倍数接收把频率分子按余数分开。固定原链时，在分子上施加下界筛可以保留一批难以同时命中的邻波。完全重排时，先按有理网格的交点取目标的连通分量，再按合并振幅判断哪些连接可以舍去。原权重只按块平均，不能假设移除密箱后其余输入仍平均抵消。[分母与接收](chapters/3-12-offcenter-rule.md#main) · [下界筛](chapters/3-12-offcenter-sieve.md#main) · [移除集反例](chapters/3-12-offcenter-event.md#sum) · [必要条件](chapters/3-12-offcenter-scales.md#main) · [交叉振幅](chapters/3-12-offcenter-scales.md#cut)

共同设计所有分母时，先在每个频率相加，再对全部频率求平方和。分母 $C,E$ 的交集密度为 $1/[C,E]$，因此可以用 Selberg 二次型解出各谐波的最优权重。共用分布时获得对数因子的相对收益，各支路分别平移时则要看相位在圆上能覆盖多长。对更一般的网络，按分母切开后，两侧各自合并的能量必须足够大，且合并方向必须接近反相，才有可能突破四次根下界。[最优权重](chapters/3-12-mixed-network-weights.md#main) · [完整方差](chapters/3-12-mixed-network-rule.md#main) · [跨分母条件及适用范围](chapters/3-12-mixed-network-cut.md#main) · [相位覆盖](chapters/3-12-mixed-network-limits.md#next)

非嵌套周期的交点由最大公因子指定。复制整数相位区间，就能使原来的近邻波移到公共网格。对层距倒数和为 $\eta$ 的一批远层，若其中心振幅 $M$ 远大于 $\eta$，合并后的第一阶频率段能量至少为常数乘 $M^3/\eta^2$。这一量级可以达到。允许更多后层参与时，还可按素数分别平移，保留中心并消去分母中素数幂过高的贡献。[代价](chapters/3-12-shared-grid-rule.md#main) · [非嵌套构造](chapters/3-12-shared-grid-schedule.md#main) · [完整谱](chapters/3-12-shared-grid-total.md#main) · [密集层距的检验](chapters/3-12-shared-grid-cover.md#main)

平移的误差按实际偏移上已合并的振幅平方计费。若存在四次根以下的稀疏窗，在相应记忆范围内，删去一批最强偏移后仍须留下大量能量，参与的绕数还须满足一定的整数关系。稠密频率网络给出一组对照，完整倍数类和实际有限段的精确消零都需要指数多个平移取值，而实际段的近似消零只需两个。物理返回仍须另行核算目标中心及整个方差。[截尾条件](chapters/3-12-actual-frequency-tail.md#main) · [稠密构造](chapters/3-12-actual-frequency-plan.md#main) · [完整谱](chapters/3-12-actual-frequency-total.md#main) · [整数关系](chapters/3-12-actual-frequency-relation.md#main)

多种绕数共用嵌套的筛孔前缀时，实际差频可组成加法三元组。同一整数端能配对大量邻波，并在原始第一中心补回振幅 $\lambda$。本构造仍须为非零旁瓣支付 $\lambda^3/\xi^2$ 量级的主项，其中 $\xi\to0$。对一般网络，固定宽度内有大量能量还不够。观测半宽收缩到 $z^{-\kappa}$（固定 $0<\kappa<1$）后，去掉已配对的列仍要满足相应的必要残差界，具体列权条件见定理 12.702。[联合返回](chapters/3-12-difference-network-rule.md#main) · [完整方差](chapters/3-12-difference-network-total.md#main) · [列质量限制](chapters/3-12-difference-network-floor.md#main) · [缩窗与列权](chapters/3-12-difference-network-window.md#main)

中心相位和接收支路可以一开始就按同一套同余条件分配。每对支路去掉一个余弦因子，剩余包络的中心合并，非零频率分离。采用本书的双重随机化，共同宽度参数为 $\theta$ 时，第一阶频段的合并能量 $\mathcal P_1\sim151\theta/140$，完整归一化方差却满足 $V_*\asymp\theta^{-1/2}$。关键在于两个投影的比值 $f\delta/|\omega|=j/C$。对产生下界的波，这个比值把贡献限定在唯一的支路上。[递归恒等式](chapters/3-12-recursive-lobes-product.md#main) · [第一阶频段](chapters/3-12-recursive-lobes-band.md#main) · [完整谱与跨块相关](chapters/3-12-recursive-lobes-trade.md#main) · [接收条件](chapters/3-12-recursive-lobes-limits.md#next)

若保留分母 $C$，变换 $(G,q,k,j)\mapsto(PG,q/P,Pk,j)$ 使 $kq$ 和 $kj/G$ 同时不变。整表平移的响应在原波上乘 $\sum_d e(k\beta_d-j\tau_d)$。原检测区可以整体衰减，但同时考察一段斜率就有 $V_*\gg S$。任意逐列响应在保留本组旧表时还满足 $\mathcal M_{\rm add}\ge c\log(S/V_*)-C_0$，其中一列服务多个分母时按分母计重。[逐块原权重](chapters/3-12-shared-denominator-budget.md#main) · [合并公式](chapters/3-12-shared-denominator-spectrum.md#main) · [平移下界](chapters/3-12-shared-denominator-fejer.md#main) · [质量定义](chapters/3-12-shared-denominator-mass.md#main) · [多尺度下界](chapters/3-12-shared-denominator-cost.md#main)

在同一旧表上，沿整数斜率叠加正核给出更强的 $V_*\gg S/(1+\mathcal M_{\rm add})$。固定旧表且新增质量为对数量级时，逐列响应可在连续角阶产生负交叉项，完整方差仍发散。在指定旧投影锥上，若允许连续正测度，则 $2\le T\le S^2$ 时最小能量 $\asymp S/T$。独立列可近似锥内读数，但新增非倍数角阶使原权重失控。[条件交叉项](chapters/3-12-column-scales-response.md#main) · [正核](chapters/3-12-column-scales-kernel.md#main) · [线性门槛](chapters/3-12-column-scales-bound.md#main) · [同阶界](chapters/3-12-column-scales-tail.md#main) · [排列表的限制](chapters/3-12-column-scales-leak.md#main)

整组根提升到最长前缀后可同时读取倍数阶和非倍数阶。用两次角带分层与逐块原权重，保留固定比例的旧原子，使至多 $d$ 个同分母后层能接近它们的总质量按全组平均只有 $O(1+d^2)$。在固定旧表和本组的同分母日程下有 $V_*\gg S/(1+d^2)$，允许根、包及层之间任意相关。[频率合并](chapters/3-12-root-strata-lift.md#main) · [角带覆盖](chapters/3-12-root-strata-cover.md#main) · [零角阶](chapters/3-12-root-strata-axis.md#main) · [按层合计](chapters/3-12-root-strata-test.md#main) · [四次根下界](chapters/3-12-root-strata-bound.md#main) · [范围](chapters/3-12-root-strata-limits.md#main)

当物理周期大于短表周期，在空间和角坐标同时取根可以恢复每个真实列的离散质量。把邻近新点也放进测试向量，按局部点数分档并控制频率重叠，在固定旧表的同分母模型中得到 $\mathcal E_C\gg S/[d_+\log^2(2d_+)]$，$d_+=\max(1,d)$。这条指定锥下界独立于完整模型的目标倍角限制。[增长问题](chapters/3-12-growth-exponent-rule.md#main) · [倍角射线](chapters/3-12-growth-exponent-target.md#main) · [双坐标](chapters/3-12-growth-exponent-lift.md#main) · [平移计数](chapters/3-12-growth-exponent-shift.md#main) · [邻域](chapters/3-12-growth-exponent-peak.md#main) · [下界](chapters/3-12-growth-exponent-bound.md#main) · [端点](chapters/3-12-growth-exponent-limits.md#main)

对共同目标绕数 $f=2^rG_J$，奇数空间指标排除所有偶数商。同样数目的筛孔子积对应有界多个物理块。逐块原权重因而能控制提升到共同角圆后的高密度带。由此在整数商及原三叉复制模型中，得到不依赖整数端总质量的四次根下界。共同相位目标的第三倍角若被压低固定比例，必有 $V_*\gg\kappa^{-2}$，$\kappa\asymp(\log b)/b$。双向分组校正使越来越多的倍角同时消失，完整谱达到这一量级。[条件](chapters/3-12-integer-growth-rule.md#main) · [覆盖](chapters/3-12-integer-growth-cover.md#main) · [三次界](chapters/3-12-integer-growth-cost.md#main) · [两阶测试](chapters/3-12-integer-growth-moving.md#main) · [双向返回](chapters/3-12-integer-growth-packet.md#main) · [中心尾项](chapters/3-12-integer-growth-ray.md#main) · [渐近首项](chapters/3-12-integer-growth-full.md#main) · [旧表与新表合用](chapters/3-12-integer-growth-limits.md#main)

把相对偏移固定后，同一非整数商接收端可用一张四类表读取 $C,3C$，不产生理想错配。分数行虽有零均值，在给定块内抽样律下仍付出 $\asymp(\min_h\theta_h)^{-1/2}$ 的代价。若改从多个早层做奇数空间模与偶数角偏移的联合检验，则在更一般的网络上得到非整数商质量的必要下界，允许任意跨层关联。[两条邻带](chapters/3-12-joint-modes-rule.md#main) · [抽样代价](chapters/3-12-joint-modes-fraction.md#main) · [全体倍角](chapters/3-12-joint-modes-ladder.md#main) · [提前读取](chapters/3-12-joint-modes-early.md#main) · [完整方差](chapters/3-12-joint-modes-guard.md#main) · [地址分离](chapters/3-12-joint-modes-mass.md#main) · [位置选择](chapters/3-12-joint-modes-limits.md#main)

两个接收端跟随提前量不同的早层，主绕数比用二的幂补偿位置差。共同频率容许分数空间模的负交叉项。对一般网络，按层距的倒数累计每个绕数的原权重，再以同一角窗检验许多互不相交的空间周期。早层绕数整除基准绕数时，这给出稀疏高度子列上的下界。[相遇条件](chapters/3-12-moving-receivers-match.md#main) · [双端相位](chapters/3-12-moving-receivers-table.md#main) · [完整方差](chapters/3-12-moving-receivers-energy.md#main) · [加权限制](chapters/3-12-moving-receivers-weight.md#main) · [空间窗平均](chapters/3-12-moving-receivers-guard.md#main) · [分母尺度](chapters/3-12-moving-receivers-scales.md#main)

整数商的中心补偿可以与跨尺度的奇分母接收同时实现，整数空间谱的能量整体趋零。在指定抽样下，重复使用分母只使很少的角阶得以跨前缀相遇。一般返回可用空间正核分开目标各列，再用角正核限制其余原子的负贡献。这给出不限制早层绕数的完整谱下界。[分谱比较](chapters/3-12-odd-scale-rule.md#main) · [整数行](chapters/3-12-odd-scale-integer.md#main) · [跨前缀相遇](chapters/3-12-odd-scale-fraction.md#main) · [素因子限制](chapters/3-12-odd-scale-filter.md#main) · [双正核](chapters/3-12-odd-scale-positive.md#main) · [任意高度](chapters/3-12-odd-scale-limits.md#main)

根编号决定非倍数角阶的有权空间读数，倍数角阶则只看整包的位置和基础角。按物理列的筛除重数给配对方向，再用条件均值限制费用，可以同时保住逐块预算和指定分数行的真实反相读数。若保留指定旧表，且只让所列同分母绕数系列参与，新增列再自由也仍有完整分数谱下界。[主结论](chapters/3-12-root-order-rule.md#main) · [递归编号](chapters/3-12-root-order-tree.md#main) · [最小代价](chapters/3-12-root-order-budget.md#main) · [实际地址](chapters/3-12-root-order-address.md#main) · [选择性抵消](chapters/3-12-root-order-return.md#main) · [下界](chapters/3-12-root-order-floor.md#main) · [开放问题](chapters/3-12-root-order-limits.md#main)

从第一张表起，把同一张小表用于相隔很远的空间扇区。用分组指示的 Fourier 变换和连续扇区的计数偏差，分别追踪整数补偿和分数波动。给定整数精度，轮排在异色独立树族中达到最小总方差的量级。允许各色共同抽样时，还可用实测点数决定正核检验的权重。[主结论](chapters/3-12-sector-joint-rule.md#main) · [生成](chapters/3-12-sector-joint-table.md#main) · [空间恒等式](chapters/3-12-sector-joint-arc.md#main) · [真实角阶](chapters/3-12-sector-joint-variance.md#main) · [最小量级](chapters/3-12-sector-joint-optimal.md#main) · [加权核](chapters/3-12-sector-joint-kernel.md#main) · [开放问题](chapters/3-12-sector-joint-limits.md#main)

原生成元和上述几种离散模型都未给出希尔伯特–波利亚所需的谱。仍待解决的是整轮平均差 $D_z$ 的精确渐近、临界分布的精确维数，以及自然素数窗中同一间距在奇偶序号之间的抵消强度。[两状态历史权重](chapters/3-12-henon-history.md#repeats)在 $p^2,p^3,pq$ 三处均未能给出正确的欧拉系数。仍需说明哪一种返回机制能产生这些系数。最终要独立构造自伴算子及其定义域，并证明谱与全部非平凡零点经 $\rho\mapsto(\rho-\tfrac12)/i$ 变换后的数值和重数相符。
