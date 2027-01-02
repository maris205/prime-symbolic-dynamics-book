# 全书大纲　素数筛的符号动力学

预期读者具备初等数论、数学分析和线性代数基础。全书先从整除构造一个可直接观察的词，再研究能够产生或更新这个词的系统，最后考察系统的算子与谱。第 1–8、10–12 章已展开，第 9 章先写成短章。第一次通读可沿以下十二章的定义与主命题前进，第五章的四个专题可按需选读。[全书主线与核心假设](framework.md) · [首篇图录](figures/README.md)

贯穿全书的研究目标是希尔伯特–波利亚猜想。第一篇提供算术词和局部计数，第二篇检验从一维二次映射到保面积 Hénon 映射时哪些量保持，第三篇检验周期迹、算术长度和自伴表示。读者可以先沿 [§6.17](chapters/2-6-henon-lift.md)、[§12.9](chapters/3-12-henon-periodic-trace.md) 与 [§12.10](chapters/3-12-sieve-euler-trace.md) 阅读这条路线的构造、限制与开放问题。

## 第一篇　素数筛词与符号动力学

本篇的对象是整数位置上的 $L/R$ 词。固定筛层时，左移 $\sigma$ 让读者从下一个位置读起；改变筛层时，则得到另一条可以与旧词逐位比较的词。原论文的 AND 筛、极限词和次序猜想在这里各有算术检验。读完本篇可独立得到自然平方窗、局部因子、可允许前缀及整窗反例。

### 第 1 章　素数筛词与逐位 AND

从单孔周期词、左移和逐位 AND 定义有限素数表的筛词，证明其最小周期和一周期的幸存计数。取 $M+1$ 的一个素因子得到素数无穷性，用最小素因子证明自然平方窗定理。对固定位置取极限得到 $RLR^\infty$；在整轮上数相距二的幸存位置，得到 $2C_2$ 的截断欧拉乘积。[正文](chapters/1-1-foundations.md) · [形式化说明](lean/README.md)

### 第 2 章　从一个周期到一个自然窗口

[本章正文、有限词频率与 Pólya 截断](chapters/1-2-wheel-and-window.md)

以模 30 的轮为例，比较从全体相位、仅从幸存点、从指定自然窗口读取的点对数。由容斥推出勒让德计数公式；由中国剩余定理对每个模 $q$ 的禁位计数，得到完整轮上的多点幸存率和混合 $L/R$ 词的频率。两点情形给出完整轮上间隔 6 与间隔 2 的比值，Pólya 截断确定单点密度的尺度。这些都是有限余数类的计数，再对筛深或窗长取明示的极限。[自然窗口的经典计数（本地伴读）](source-audit.md#companion-natural-window-memory) · [完整轮与自然窗的方差（本地伴读）](source-audit.md#companion-wheel-variance)

原论文末节的两项推广也可以在词上表述。在平方窗的素数区间内，读连续字母 $LR^{2h-1}L$ 可识别相邻素数的间距 $2h$。将有限素数词与其反射逐位相乘并求和，可数出给定偶数的有序双素数表示。[有限词中的素数间隙与偶数表示](chapters/1-2-wheel-and-window.md#prime-patterns)

### 第 3 章　奇偶字典序、可允许性与反例

[本章正文与有限窗反例](chapters/1-3-admissibility.md)

用首个不同的字母定义奇偶字典序，公共前缀有奇数个 $R$ 时反转次序。证明相邻筛层严格递增，再把每一层与它自己的平移比较。模 6 词通过全部平移检验，$p=7$ 的自然平方窗却有一个可逐字核查的缺陷。由缺陷所需的素数间隙推出无条件可允许的长前缀；对每个给定的正规化因数和目标，能否得到整窗可允许的无穷子列，仍是开放问题。[算例与原文对照](source-audit.md) · [平方窗间隙判据（本地伴读）](source-audit.md#companion-square-window-paper) · [可允许前缀（本地伴读）](source-audit.md#companion-admissible-prefix)

## 第二篇　从符号编码到自治与非自治动力系统

给定一个筛词，现在反过来问，哪种演化能产生它？先固定一张映射和一个观测分区，把轨道编成词。再允许每一步的映射由已知筛信息决定，研究旧词及其相位怎样约束新词。第一篇得到的可允许性、返回间隙和两点频率给这两类模型提供相同的检验。

### 第 4 章　自治二次映射与筛词的实现

[本章正文、原图 1、3、4 与完整周期词的区间证明](chapters/2-4-quadratic-realization.md)

选定 $f_u(x)=1-ux^2$ 和临界值初态，按位置的正负或为零分别读出 $R,L,C$。先用区间证明实现两个完整周期筛词，再求出特殊参数 $u_c$，证明一条三点轨道与第一章极限词的移位轨道共轭。对移动的素数窗口，给定后继间隔还能用正逆支构造有限前缀。在 $[1.54,1.55]$ 中，若从位置 1 首次严格返回于奇数 $p$，以后负返回的间隔均为不大于 $p-1$ 的偶数。以 $p=23$ 为例，全部已匹配的参数中，后继为 $25,27,29$ 的份额分别约为 $42.89\%,23.61\%,13.59\%$。这一组同奇偶性的候选位置为第六章的驱动实验提供对照。[两段返回构造（本地伴读）](source-audit.md#companion-fixed-two-return-cylinder) · [上界证明与全区间整数证书（本地伴读）](source-audit.md#companion-fixed-return-widths-23)

### 第 5 章　筛层时间与位置时间

用奥多米特的加一映射解释沿整数位置读词时，第二章的整轮频率怎样成为柱集测度。再以加入下一道筛为一步，建立层状态与两时刻演化律。这个时钟下，同一段旧词可以有不同后继。以指定整数起点和均匀提升为两种实验，用中国剩余定理求后继个数与联合幸存概率，回答观察者需要多少相位信息才能恢复下一步。[正文与推论 5.4](chapters/2-5-nonautonomous.md) · [多层历史与终态计数（本地伴读）](source-audit.md#companion-nonautonomous-symbolic-dynamics)

若只报下一层的幸存数，命题 5.6 给出全部提升上的计数分布。命题 5.7 从第一章的逐位 AND 出发，证明旧总数、类人数的直方图、带标签的类人数向量分别刻画均值、完整分布和逐孔计数表。模 6 的三个旧窗见证这三种任务的区别，第六章据此给出缩减输入后的计数正确率上限。[一步计数分布](chapters/2-5-nonautonomous.md#one-step-count) · [三种计数任务](chapters/2-5-nonautonomous.md#count-information) · [参数驱动的检验](chapters/2-6-parameter-driving.md#count-input-bound)

专题 A 用一次加筛推出任意有限偏移集的局部因子，把全部有限词的转移算子放在同一组基上，并求七字词的精确概率。专题 B 回到指定整数起点，分解新孔位造成的偏差；当 $k3^k=o(H)$ 时，证明连续 $H$ 个起点上的两点比值一致接近前 $k$ 层的算术比值。最后用自然平方窗的单点反例说明，筛到足以辨认素数时必须另行研究两种间隔的误差能否相消。[专题 A　局部因子与有限词](chapters/2-5-prime-layer-update.md) · [专题 B　自然窗口与浅筛界](chapters/2-5-natural-window-update.md)

专题 C 将间隔 6 与间隔 2 的后续筛孔化为同一对剩余类，配对点对的完整命中历史。用反射证明固定原点的半轮有符号差恰等于 2，用共享孔位的更新式追踪一般窗口的偏差；再由经典筛法基本引理，得到筛深 $z$ 满足 $\log z=o(\log H)$ 时的指定窗口比值。末节用同一批候选起点逐层复算真实素数对。[专题 C　两种间隔的偏差能否相消](chapters/2-5-pair-cancellation.md)

专题 C 的附记固定筛层，沿位置时间移动半轮。一个整数值观测在奇起点上的跳幅可以区分三个素数共现与两个单独的点对事件。在首个倍长区间，只有一个二幂位置可能贡献额外的偶步修正。二维和三维筛的上界分别控制跳变总数与共现次数，并给出增量词数的次指数上界。[移动半轮与素数对读数](chapters/2-5-moving-half-wheel.md)

专题 D 按首次筛去第三位置的素数分解独有点对。完整轮上模 3 分支贡献不对称，对每个新素数 $q\ge5$ 两类标签精确配平。在指定浅筛窗口中，用阶乘矩证明重复命中的条件 Poisson 律；在自然平方窗中，给出单个标签、晚期标签总数的上界，以及整轮的多次命中律失效的一个具体事件。[专题 D　首次分流与重复命中](chapters/2-5-exclusive-pair-history.md)

### 第 6 章　参数和函数如何受筛驱动

[本章正文、原图 8、9 与加权极限定理](chapters/2-6-parameter-driving.md)

以冻结模型各滞后的两点质量相对滞后 2 的比值作为检验。对带合并参数，证明单带两步映射关于其绝对连续不变测度混合。对照第二章的局部因子，这给出每个奇素数对应的两列滞后上的长期差异。[两带混合与相关的证明附记](chapters/2-6-two-band-mixing.md)

第 6.6 节给区间映射逐个加入奇素数筛孔，证明两端筛深可以不同，归一化两点质量仍精确分解成整轮局部因子与区间观测的相关因子。以单点密度定标后，观测整条带得到 $2C_2$，观测负半轴则得到 $c(2)C_2$。两条逆支给出 $c(2)$ 的独立数值复算。[命题 6.5 与定标](chapters/2-6-parameter-driving.md#odd-prime-calibration) · [逆支递推](chapters/2-6-two-band-mixing.md#calibration-recursion)

第 6.7 节逐步计算变参数轨道的首返间隙。在固定小素数轮与随位置变化的保留率下，证明模 6 的离散峰和对数尺度上的指数分布可以同时出现，并在两个留出窗口中比较轻、强参数漂移及相同筛孔下的对照。[首返公式与定理 6.7](chapters/2-6-nonautonomous-prime-gaps.md#wheel-gap-law) · [真实相邻素数间隙对照](chapters/2-6-nonautonomous-prime-gaps.md#gap-fit)

第 6.8 节从提前返回的三点构型求固定间距的峰高修正，对真实素数逐项核对间距 6，并由大筛给出固定间距的逐阶容斥误差。对增长筛轮，证明在平均间隙尺度内恢复全部算术峰高的筛深充要条件。对变参数二次映射，给出能严格排除 $4\bmod8$ 间距的区间和实测误差下界。[固定间距与素数计数](chapters/2-6-first-return-laws.md#fixed-gap-correction) · [推论 6.9a](chapters/2-6-first-return-laws.md#prime-gap-truncation) · [定理 6.10](chapters/2-6-first-return-laws.md#growing-gap-threshold) · [命题 6.11](chapters/2-6-first-return-laws.md#eight-step-obstruction)

第 6.9 节给出非自治二次映射两步返回下带的充要条件，对原始三个初值证明无限时的奇偶性。整带观测精确实现算术筛，负半轴则可能给出正确的间距 2、6 端点质量却缺少全部三点修正。[两步返回判据](chapters/2-6-driven-band-clock.md#two-step-parity) · [绝对连续初值的八相位反例](chapters/2-6-driven-band-clock.md#eight-phase-counterexample) · [四项实测](chapters/2-6-driven-band-clock.md#held-out-four-counts)

第 6.10 节按五个中间位置分解间距 12 的三点计数。逆支给出条件均匀取样的严格几何基准，同参数预热与历史轨道揭示起点质量的影响。一对周期 28 的轨道证明，符号的全部两点功率谱仍不能确定两侧的三点修正。[算术比例](chapters/2-6-gap12-conditional-returns.md#gap12-arithmetic) · [条件逆支](chapters/2-6-gap12-conditional-returns.md#conditional-branches) · [周期测度反例](chapters/2-6-gap12-conditional-returns.md#homometric-periodic) · [有限时冻结估计](chapters/2-6-gap12-conditional-returns.md#matched-freeze)

第 6.11 节从四个历史正号推出六步返回的禁制，给出三个正号不够的整段反例。跟踪临界轨道与逆支边界的交点，推导新命中区间的平方根律。将指定初值律前推至多二十四步，证明条件质量相对几何基准的上下界，最后与三条历史轨道分组对照。[定理 6.19](chapters/2-6-gap12-critical-word.md#four-positive) · [平方根律与推论](chapters/2-6-gap12-critical-word.md#critical-opening) · [有限历史的质量界](chapters/2-6-gap12-critical-word.md#finite-history) · [分组计数](chapters/2-6-gap12-critical-word.md#branch-counts)

第 6.12 节由临界点回访计算新完整词的个数、长度和投影后的首项系数。独立扰动下几乎每条二次日程只出现一次或平方根两种长度尺度。对任意解析二次日程，以先前过零次数限制指数的分母，并构造所有正二进有理指数。[定理 6.24](chapters/2-6-word-opening-laws.md#return-theorem) · [定理 6.25](chapters/2-6-word-opening-laws.md#generic) · [定理 6.26](chapters/2-6-word-opening-laws.md#dyadic) · [达到分母上界的完整词](chapters/2-6-word-opening-laws.md#sharpness)

第 6.13 节查尽第二窗中的全部十一位词。把 24 步内的临界回访和端点变号列完，分段计算允许词数。两次观测共享同一次 22 步回访，平移两个时刻后，初值从一个中心变为两个中心。最后确定每次看到新词所需的最少符号。[定理 6.27](chapters/2-6-word-opening-census.md#census) · [双中心的半宽](chapters/2-6-word-opening-census.md#shifted-return) · [命题 6.28](chapters/2-6-word-opening-census.md#minimum-readout)

第 6.14 节沿一列临界参数 $v_m$，证明完整语言恰为首位自由、后缀禁 $m$ 连正。通过正逆支线性化计算参数聚集比，再与禁串计数的熵缺口合并得到指数。[定理 6.29](chapters/2-6-language-entropy.md#run-thresholds) · [熵的精确值](chapters/2-6-language-entropy.md#run-entropy) · [定理 6.31](chapters/2-6-language-entropy.md#accumulation)

第 6.15 节用从每个起点第一次离开正半轴的时长给出允许词比例的级数判据。对单调趋向带合并点的二次日程，计算临界速度，证明无限语言可以具有满熵、满维数和零公平币测度。[定理 6.34](chapters/2-6-driven-language-phase.md#phase-theorem) · [参数分界](chapters/2-6-driven-language-phase.md#quadratic-drift) · [分离熵与维数](chapters/2-6-driven-language-phase.md#separated-entropy)

第 6.16 节由端点的方向序列构造上三角矩阵，求逆得到全部词数。提取熵缺口中的非常数周期函数，证明非自治日程的累积损失与逐时冻结的熵缺口之和渐近等价。对数漂移保留周期起伏，临界幂次取整周期平均。最后求出同长词全部允许的等待时间。[精确计数](chapters/2-6-entropy-profile.md#triangular) · [重整化方程](chapters/2-6-entropy-profile.md#renormalization) · [定理 6.40](chapters/2-6-entropy-profile.md#same-profile) · [两种日程](chapters/2-6-entropy-profile.md#log-drift) · [推论 6.43](chapters/2-6-entropy-profile.md#waiting-time)

第 6.17 节明确区分保面积、保熵与保持符号语言。在原临界参数带证明两个 Hénon 偶步禁词，其中一个正是连续素数的间隙 $8,6,10$。另在四盒内构造两种等熵编码。[整数区间禁词证书](chapters/2-6-henon-lift.md#forbidden) · [等熵子系统](chapters/2-6-henon-lift.md#two-lifts)

第 6.18 节把奇数筛孔和相邻幸存点的 AND 分别写进允许条件与参数日程，计算允许词熵和返回点数，用连续轨道实现原禁词窗口。[熵与饱和读数](chapters/2-6-henon-sieve.md#entropy) · [真实整数日程](chapters/2-6-henon-sieve.md#natural)

第 6.19 节让新轮继续充当旧轮，推导乙相位的整商递推、单位圆上的非线性变换与分圆多项式表示。[整商公式](chapters/2-6-primorial-phase.md#step) · [相位重整化](chapters/2-6-primorial-phase.md#circle)

第 6.20 节在单位圆的复振幅空间求相位更新的固定点，沿实际筛层给出相对坐标中的精确线性化，并求单层与多层的谱。[固定点](chapters/2-6-phase-fixed-points.md#fixed) · [微分](chapters/2-6-phase-fixed-points.md#tangent) · [谱与强收敛](chapters/2-6-phase-fixed-points.md#spectrum)

第 6.21 节用逐个素数的反射判据，构造同局部计数、同掩码熵而时间方向不同的两种驱动。在实平面上从整轮多项式恢复原参数词。[反射判据](chapters/2-6-henon-reversal.md#reflection) · [同熵对照](chapters/2-6-henon-reversal.md#pair) · [参数次序](chapters/2-6-henon-reversal.md#faithful)

分别研究沿位置变化的 $u_{k,n}$，以及沿层变化的函数 $F_k$。固定初值和观测后，先交换两张参数卡，严格验证返回间隔由 $(2,4)$ 变为 $(4,2)$。再检验只读新筛孔位、加入两段旧间隙这两种驱动手中各有多少信息。在同观测值的多个起点上，以最多数后继的频数给出任何确定性预测器的上界。拟研究的问题是用已知筛信息指定一族 $u$ 或函数，并给出误差随层数的界。逐层利用已知 $p^+$ 反求参数作为拟合基准；预测实验在知晓后继以前固定规则。[参数交换的有理区间证书（本地伴读）](source-audit.md#companion-driven-critical-returns) · [完整轮上的对照（本地伴读）](source-audit.md#companion-sieve-driven-prediction)

本章也重审首篇论文的“老化”模型。对足够大的 $n$，给定 $u_n=u_c-\kappa/(\log n)^\alpha$、$\kappa,\alpha>0$，先说明初值分布和时间 $n$ 的推送测度，再计算三步词 $LRL$ 的概率。若用 $C_2$ 选定 $\kappa$，所得数值属于校准检验；从筛演化独立确定 $\kappa$ 并推出自然窗中相应统计量，则构成另一个明确的猜想。首篇校读给出了一个能检验此设想的弱收敛条件。[原式与冻结测度检验](source-audit.md)

另以第五章的一步计数为实验目标，固定同一条孔位和旧词反馈规则，从模 5 转到模 7。逐个提升的精确有理数计算和三步反例将误删定位到具体位置；再由空孔应保持旧词的要求，构造一个对任意无相邻 $L$ 的有限词成立的复位实现。[固定规则的模 5 与模 7 实验](chapters/2-6-parameter-driving.md#one-step-driver) · [空孔检验与复位构造](chapters/2-6-parameter-driving.md#empty-hole)

### 第 7 章　返回、记忆与尺度变化

在提升后的同一圆周上给旧幸存点排序。加筛删去某些点后，每个新返回间隙都是一段连续旧间隙之和，合并一整圈仍给出轮长。这给出了讨论记忆和重整化的起点。进一步研究两段间隙或其次序能保持多少层时，还要指定从哪些幸存点取样。[第七章正文](chapters/2-7-return-memory.md) · [记忆寿命（本地伴读）](source-audit.md#companion-gap-memory-lifetime) · [尺度变化下的间隙次序（本地伴读）](source-audit.md#companion-gap-order-memory)

在有限窗内，命题 7.2 用至多六个旧偏移恢复任意孔位下最先出现的两段新间隙。若旧筛已含 2 且新素数为奇数 $q$，命题 7.3 只用模 $q$ 类人数和偏移奇偶性即可恢复长度至多 $2q$ 的整个旧窗。两个长度 $2q+1$ 的整数窗说明这条窗长界不能统一放宽。[六个偏移的构造](chapters/2-7-return-memory.md#ordered-window) · [短窗恢复及反例](chapters/2-7-return-memory.md#parity-recovery)

从一道筛进入下一道时，命题 7.4 指明何时可以沿用原记录，以及必须补入哪些位置。定理 7.5 证明对预先给定的两道筛，只扫一遍旧窗，至多保存 $4k$ 个原偏移即可回答全部孔位对的前 $k$ 点查询。两个长度 19 的整数窗展示了一道筛记录相同而第二层间隙次序相反的情况。[两道筛的更新与存储界](chapters/2-7-return-memory.md#two-sieve-memory)

第 7.5 节在四个完整筛轮上统计必须新增的位置数。命题 7.6 给出短窗中补一点的次数，循环间隙给出长窗分布稳定的阈值。四轮中补两点的起点数由一个可逐层核验的四点构型决定。[补点频数与确定窗长的依据](chapters/2-7-return-memory.md#refresh-frequency)

第 7.6 节用中国剩余定理枚举可能需要补两点的深层窗口，再按起点核对实际补点。命题 7.7 定位到首次出现内部双补点的 $29\#$ 轮，给出内部与边界的分项窗长公式。[完整枚举与一个可手查的窗口](chapters/2-7-return-memory.md#interior-refill)

第 7.7 节在中心两侧直接筛选三十个奇偏移，独立重建十二个内部窗口，解释其共同的前驱和第五点。命题 7.9 将补点问题写成最先五个中间幸存位置的孔位查询，适用于其他筛层。[局部覆盖](chapters/2-7-return-memory.md#local-refill-cover) · [五点判据](chapters/2-7-return-memory.md#five-point-readout)

第 7.8 节按一个位置在各孔位下的最早排名，判定它是否属于最小记录。命题 7.11 给出三补点的窗长下界，并用同一整数窗比较递增与重排筛序的刷新代价。对 $5\le q\le137$ 及其后继素数，局部计数排除了整个筛层上的三补点。[必要位置的充要条件](chapters/2-7-return-memory.md#refill-rank) · [三补点的界与整数例子](chapters/2-7-return-memory.md#three-refills)

第 7.9 节证明充分大递增筛层上三补点的最短窗长等于 $6r+3$。引理 7.12 说明，一段长度与筛界同阶的整数窗可以恰好留下预先指定的、点数有界的可容许偏移集合。定理 7.13 将它用于七点旧窗，求出必须补存的三个位置。[覆盖引理与最短窗定理](chapters/2-7-return-memory.md#sharp-increasing-refill)

第 7.10 节给出均匀整轮上的补点分布，估计最短窗出现三补点的比例，并把筛层当作时间，推导同一起点上累积补点的泊松极限。固定自然起点 0 时可直接用连续素数写出每次补入的位置。[整轮比例](chapters/2-7-return-memory.md#refill-phase-density) · [跨层极限与自然起点](chapters/2-7-return-memory.md#refill-poisson)

### 第 8 章　非自治符号语言与自然起点

连续几层所读的词必须能由同一个整数起点产生。有限历史语言记录所有这样的词列，共同相位给出相容性检验。比较自然窗口和完整轮上的历史频数时，需要固定窗口、筛深及取样方式。缺陷随层变化的次数是这一比较的另一个算术观测。[第八章正文](chapters/2-8-history-language.md) · [自然窗缺陷的切换（本地伴读）](source-audit.md#companion-window-transitions)

第 8.1 节让同一整数起点跨过一段素数层，算出自然取样下补点层数占比的极限分布。第 8.2 节固定窗长 $2q$，把自然平方窗的补点计数分解为 $q$ 与 $q^2$ 两处的贡献，并用素数间隙控制平方端的修正。[移动起点](chapters/2-8-history-language.md#moving-natural-start) · [自然平方窗的计数与频率](chapters/2-8-history-language.md#natural-square-refill)

第 8.3 节固定查询长度，用补点计数恢复平方两侧的素数位置，给出窗端截断的检验。定理 8.10 确定大多数筛层上可恢复的项数。[跳幅与奇偶判据](chapters/2-8-history-language.md#square-jump-inverse) · [增长的查询长度](chapters/2-8-history-language.md#square-rank-capacity)

第 8.4 节对所有查询长度求和，用右端点计数曲线与首跳处的分项计数恢复整个平方邻域。左半窗为空时，恒等式也说明最靠近平方的右素数何时会从读数中消失。[全窗反演与边界条件](chapters/2-8-history-language.md#square-full-inverse)

## 第三篇　非自治筛系统的谱分析

### 第 9 章　单层算子能读出什么

固定筛层，区别完整圆周上的平移、幸存位置上的投影和幸存点的加权首返。若有序间隙为 $d_1,\ldots,d_h$，加权单圈的行列式为 $1-z^h\exp(-s\sum d_i)$。重排间隙仍得同一行列式，这解释了第十章为什么另保留位置与窗口信息。[第九章正文](chapters/3-9-single-layer-spectrum.md)

### 第 10 章　筛层之间的算子与有限时间谱

把旧轮函数提升至新轮，再施加新筛；明确每层的内积、伴随及复合顺序。以有限时间积的 Gram 算子和奇异值量化可见信息，在完整轮上用 CRT 求精确谱，再把终态观测限制到指定整数窗口。用相同旧词、不同自然相位的算例检查哪些差异能反映在奇异值中，哪些要额外保留位置标签或次序。章节给出手算数值作为第十一章的复算基准。[谱样章](chapters/3-10-spectral-model.md)

第 10.6–10.8 节回到第六章的区间语言。加权端点算子的可逆半径给出对起点一致的语言熵。不同的参数日程可以同谱，减去极限算子后的奇异值却能判别允许词的极限比例是否为正。还可保留原矩阵，利用临界速度下的积分核反演重整化轮廓。[可逆半径与同谱](chapters/3-10-endpoint-spectrum.md) · [奇异值的可和性](chapters/3-10-language-schatten.md) · [临界积分核](chapters/3-10-entropy-recovery.md#critical-kernel) · [反演与稀疏取样](chapters/3-10-entropy-recovery.md#sparse)

第 10.9–10.10 节把连续周期系数推广到局部有限测度，给出谱和收敛与损失测度收敛的等价条件，再分类单调和回落日程的可实现极限。[反演与指数](chapters/3-10-loss-measure.md) · [二次族的实现](chapters/3-10-quadratic-realization.md)

第 10.11 节计算两相位乘子的首次差异。邻对日程在一阶分开，常数日程在二阶分开。再证明例外参数的次数界与共同缩放的长度限制。[首次分裂](chapters/3-10-henon-splitting.md#split) · [长度匹配](chapters/3-10-henon-splitting.md#clock)

第 10.12 节推导按平均间距缩放的整轮点过程极限。跨一段筛层的更新趋于独立保留与时间缩放，相位功率谱有柯西弱极限。[筛层更新](chapters/3-10-primorial-spectrum.md#thin) · [谱极限](chapters/3-10-primorial-spectrum.md#spectrum)

第 10.13 节分类平稳有限强度下稀疏化的固定点，推导阶乘累积量的分层扰动谱，并说明固定间距点对需要更长的观测窗。[混合 Poisson 固定点](chapters/3-10-thinning-fixed-points.md#classification) · [扰动的圆周谱](chapters/3-10-thinning-fixed-points.md#linear) · [两点算术权重](chapters/3-10-thinning-fixed-points.md#pairs)

### 第 11 章　数值谱的构造、复算与误差

[本章正文、原图 5、6、7、10 与数值谱算例](chapters/3-11-numerical-observables.md)

第一节由真实素数表和窗口生成稀疏筛矩阵，第二节比较直接计数、精确 Gram 矩阵与矩阵无关的奇异值算法，第三节研究窗口长度、平移和截断的影响。小轮用第十章的精确谱逐重数核对；大轮报告空间、权重、数据范围、残差和同一统计量在移位对照上的值。若模型改为区间映射的离散转移矩阵，还须说明分箱与采样误差。目标是为某个有序返回观测给出可复算的有限时间谱差异。[时间依赖转移算子的数值方法](https://arxiv.org/abs/1008.1613)

第 11.7 节用整数端点符号与浮点奇异值核对有限矩阵，再用带状矩阵的逐列 Gram 递推计算到 $2^{18}$ 维。分别比较带宽、尺寸取样和相位差分造成的变化。[三条日程](chapters/3-11-endpoint-experiment.md#three) · [带宽误差](chapters/3-11-endpoint-experiment.md#band) · [临界指数](chapters/3-11-endpoint-experiment.md#mean) · [轮廓复算](chapters/3-11-endpoint-experiment.md#curve)

第 11.8 节对同一个原子构造先回落与后回落两条日程，复核归一化谱和的共同极限及相邻读数的不同极限。[脉冲位置与折角](chapters/3-11-atomic-profile.md)

第 11.9 节包含真实素数窗口、相位翻转、返回乘子和全素数判号的复算说明，区分整数证书与浮点对照。[图 11.9.1](chapters/3-11-henon-sieve.md#flip) · [区间判号](chapters/3-11-henon-sieve.md#classification)

第 11.10 节核对七层递增筛的相位谱和乘子差，给出孤立幸存点与八种间距的系数证书，并与真实素数窗对照。[图 11.10.1](chapters/3-11-primorial-checks.md#spectrum) · [乘子差判号](chapters/3-11-primorial-checks.md#signs) · [自然窗口](chapters/3-11-primorial-checks.md#natural)

第 11.11 节在整个参数带比较常数与邻对驱动，包围临界分布的方差和四阶累积量，分别核验窗端修正、低频谱、跨层删除与单步相位。[参数带判号](chapters/3-11-pair-scaling.md#band) · [常数证书](chapters/3-11-pair-scaling.md#certificate) · [图 11.11.1](chapters/3-11-pair-scaling.md#sampling) · [跨层对照](chapters/3-11-pair-scaling.md#coupled)

第 11.12 节对完整局部掩码历史与多层入口作联合计数，核验远距离点对系数的比值，用有理矩阵计算后缀翻转的谱及扩散系数。[整轮计数](chapters/3-11-phase-joint.md#joint) · [跳幅尾比](chapters/3-11-phase-joint.md#ratio) · [矩阵证书](chapters/3-11-phase-joint.md#matrix) · [图 11.12.1](chapters/3-11-phase-joint.md#figure)

第 11.13 节用 Fourier 矩阵比较两种返回规则下的谱测度与热相关，再以有理界和整数平方根复核所有距离的自由频率计数。[图 11.13.1](chapters/3-11-return-spectrum.md#figure) · [加密对照](chapters/3-11-return-spectrum.md#heat) · [计数与残差](chapters/3-11-return-spectrum.md#count)

第 11.14 节核对模 1155 的共端点三元组、逐层提升数码和倒速度和。追踪原同乘积分支的移动，再按每对距离的计数跳点分段积分，复算自由计数的方差。[筛轮复算](chapters/3-11-crt-coupling.md#sample) · [图 11.14.1](chapters/3-11-crt-coupling.md#figure) · [方差积分](chapters/3-11-crt-coupling.md#variance)

第 11.15 节从一个孔在不同距离上产生的命中字出发，整轮计算前缀方差与各行贡献之差。另用 Fourier 变换核对两点存留和相位和的二阶矩。[整轮条件均值](chapters/3-11-shared-holes.md#prefix) · [图 11.15.1](chapters/3-11-shared-holes.md#figure) · [存留数与积分](chapters/3-11-shared-holes.md#survivors)

第 11.16 节用相同命中字的两个距离区分端点归属和三点权重。对原点的十个窄窗作有理区间核验，另对自由谱直接求平方根相位的加权和。[图 11.16.1](chapters/3-11-origin.md#window) · [区间算法](chapters/3-11-origin.md#interval) · [两相位对照](chapters/3-11-origin.md#resonance)

第 11.17 节先核对截断图的孤点，再分别检验两条等权链的四阶信号和逐边调权的精确相消。最后核对[全层信号的下界](chapters/3-11-graph.md#layers)。[图 11.17.1](chapters/3-11-graph.md#figure) · [四步闭路](chapters/3-11-graph.md#fourth) · [相消检验](chapters/3-11-graph.md#cancel) · [复算](chapters/3-11-graph.md#run)

第 11.18 节用传递矩阵和有限元交叉核对两支频率。在模 $15$ 和模 $105$ 上逐个更换孔位，再计算独立返回角下计数的均值与标准差。[图 11.18.1](chapters/3-11-mixed.md#figure) · [有限元](chapters/3-11-mixed.md#transfer) · [交汇反演](chapters/3-11-mixed.md#decode) · [角度积分](chapters/3-11-mixed.md#average) · [复算](chapters/3-11-mixed.md#run)

第 11.19 节穷举第一批四个三行块的仿射置换，再比较十五行块的直接编码和逐层平移。全部阈值用整数运算核对取整点。另用双边速度图复核平移后的共振系数。[旋转反演](chapters/3-11-deterministic.md#rotation) · [第一批](chapters/3-11-deterministic.md#affine) · [图 11.19.1](chapters/3-11-deterministic.md#figure) · [复算](chapters/3-11-deterministic.md#run)

第 11.20 节在自然原点按多重命中数排列各族，再穷举八行块的 $4096$ 种互补交换。用整数量逐层复核方差，另用有理数验证模三共振证明中的常数。[图 11.20.1](chapters/3-11-anticorrelation.md#figure) · [原点](chapters/3-11-anticorrelation.md#origin) · [逐层方差](chapters/3-11-anticorrelation.md#variance) · [复算](chapters/3-11-anticorrelation.md#run)

第 11.21 节穷举同批的 $256$ 条成对交换路径，展示五个立方端点完全相同而中间相差七条谱线的例子。复核 $7875$ 个有限区间的二次式，另对协方差核求积，检查负尾与积分方差极限。[图 11.21.1](chapters/3-11-interval.md#figure) · [有限交换](chapters/3-11-interval.md#potential) · [图 11.21.2](chapters/3-11-interval.md#kernel) · [复算](chapters/3-11-interval.md#run)

第 11.22 节在八行块上穷举共享路径，复算自然原点方向，比较单点与长窗的方差首项，并给出有限搜索和连续最优值的有理数证书。[有限枚举](chapters/3-11-sharing.md#finite) · [原点计数](chapters/3-11-sharing.md#origin) · [图 11.22.1](chapters/3-11-sharing.md#figure) · [核验范围](chapters/3-11-sharing.md#run)

第 11.23 节以互逆的两组排列为例，比较同一张计数表与转置表上的方差，复核临界核恒等式和位置表的分类。[八行实验](chapters/3-11-adjacent.md#finite) · [图 11.23.1](chapters/3-11-adjacent.md#figure) · [复算](chapters/3-11-adjacent.md#run)

第 11.24 节检查四块轨迹在早先各层使用的方向编号。用同一张自然原点筛图复算五种规则，另以有理区间验证方差常数和最优混合比例。[图 11.24.1](chapters/3-11-shear.md#figure) · [方向碰撞](chapters/3-11-shear.md#collision) · [原点计数](chapters/3-11-shear.md#origin) · [程序](chapters/3-11-shear.md#run)

第 11.25 节检查两套三阶酉矩阵在全部 $105$ 个切口的方向差，枚举两种格点运动的循环，再对自然原点逐行核验 $512$ 个高度的二通道参考计数。[图 11.25.1](chapters/3-11-henon-tiles.md#drive) · [整数证书](chapters/3-11-henon-tiles.md#certificate) · [循环](chapters/3-11-henon-tiles.md#grid) · [原点](chapters/3-11-henon-tiles.md#origin)

第 11.26 节画出四行完全相消的四种排列，穷举邻格借位的 $256$ 条路径，逐项核对协方差矩阵。另在自然原点比较三列计数，用有理区间核验两种方差降幅。[图 11.26.1](chapters/3-11-cross.md#figure) · [有限矩阵](chapters/3-11-cross.md#finite) · [自然原点](chapters/3-11-cross.md#origin) · [复算](chapters/3-11-cross.md#run)

第 11.27 节把等待层数和逐项方差降幅并排画出。用路径约束和距离公式分别计算所有两行联合概率的修正，核对自然原点的三列参考计数，给出延迟无穷和的区间。[图 11.27.1](chapters/3-11-memory.md#figure) · [矩阵核验](chapters/3-11-memory.md#matrix) · [自然原点](chapters/3-11-memory.md#origin) · [区间和复算](chapters/3-11-memory.md#run)

第 11.28 节逐行给出两个孤立响应完全相消的有限例子，在一对四的设置下测量两端同时触及跳点的机会。另把自然原点的整数计数核对到高度 $2300$。[图 11.28.1](chapters/3-11-fold.md#figure) · [两处变化](chapters/3-11-fold.md#witness) · [四目标对照](chapters/3-11-fold.md#contact) · [自然原点](chapters/3-11-fold.md#origin) · [复算](chapters/3-11-fold.md#run)

第 11.29 节用一次双命中标出同一跳点曲线经过的三个角格，统计七种尺度的对齐机会，并用 Walsh 展开核验有限块总方差。[图 11.29.1](chapters/3-11-align.md#figure) · [位置组](chapters/3-11-align.md#contact) · [整数方差](chapters/3-11-align.md#walsh) · [自然原点](chapters/3-11-align.md#origin) · [复算](chapters/3-11-align.md#run)

第 11.30 节用八行表演示路径互解，在有限频率网格上扫描第一层掩码，并精确分解计数方差。[图 11.30.1](chapters/3-11-full.md#figure) · [相位](chapters/3-11-full.md#probe) · [方差](chapters/3-11-full.md#energy)

第 11.31 节从四行的三张读位表出发，比较自然原点和公共输入平均，核对三种首位方向的方差分解。[图 11.31.1](chapters/3-11-grouped.md#figure) · [自然原点](chapters/3-11-grouped.md#origin) · [联合方差](chapters/3-11-grouped.md#variance) · [适用范围](chapters/3-11-grouped.md#scope)

第 11.32 节固定速度和角度的边缘分布，比较同源与独立重配的首组方差，逐次包住整窗内的全部跳变。[图 11.32.1](chapters/3-11-common.md#figure) · [局部变号](chapters/3-11-common.md#local) · [整窗积分](chapters/3-11-common.md#windows) · [区间验证](chapters/3-11-common.md#check)

第 11.33 节用相同角字比较原行速度、仅重排、双向反馈与等速配对，区分方差和主部偏差。[图 11.33.1](chapters/3-11-twoway.md#figure) · [混合投影](chapters/3-11-twoway.md#pairs) · [整数复算](chapters/3-11-twoway.md#run)

第 11.34 节比较三种增长指数，叠加起点偏差的极限波形，再比较独立相位与两组反馈的临界常数。[图 11.34.1](chapters/3-11-merge.md#figure) · [波形复算](chapters/3-11-merge.md#profile) · [临界优化](chapters/3-11-merge.md#optimum)

第 11.35 节在同一速度列上比较独立相位与公共方向，逐层定位剩余方差，再展示同一对块的抵消随窗变成放大。[图 11.35.1](chapters/3-11-phase-memory.md#figure) · [跨块开关](chapters/3-11-phase-memory.md#cross) · [复算范围](chapters/3-11-phase-memory.md#run)

第 11.36 节穷举六个组的平移选择，比较极限方差和真实速度下的有限窗，再复算筛轮乘积前三阶的振幅。[图 11.36.1](chapters/3-11-winding.md#figure) · [有限窗](chapters/3-11-winding.md#height) · [复算](chapters/3-11-winding.md#run)

第 11.37 节对同一套相位规则比较四包、长链及靠近入口的两包，分别检查真实门槛、旋转平均和协方差上界。[图 11.37.1](chapters/3-11-chain.md#figure) · [长链常数](chapters/3-11-chain.md#limit) · [复算](chapters/3-11-chain.md#run)

第 11.38 节比较三种近邻选角，在三个高度窗里分开同角项和端部余项，复算全包分散的极限积分。[图 11.38.1](chapters/3-11-nearby.md#figure) · [三窗数据](chapters/3-11-nearby.md#windows) · [复算](chapters/3-11-nearby.md#run)

第 11.39 节区分同一高度频带的投影、两阶合计方差与全谱方差首项。以真实调和速度计算五对相邻块，再以两组截断复算对数周期曲线。[图 11.39.1](chapters/3-11-joint.md#figure) · [数据](chapters/3-11-joint.md#windows) · [全谱曲线](chapters/3-11-joint.md#profile) · [复算](chapters/3-11-joint.md#run)

第 11.40 节计算驻相振幅的倍角偏差，再用实际调和速度检验单向转动和往返剪切产生的零阶波。[图 11.40.1](chapters/3-11-stationary-shear.md#figure) · [六窗数据](chapters/3-11-stationary-shear.md#windows) · [驻相预测](chapters/3-11-stationary-shear.md#template) · [复算](chapters/3-11-stationary-shear.md#run)

第 11.41 节分别测量单个复波的高度分布、筛孔升频后的第一角谐波和相邻两块同步的剩余方差比。[图 11.41.1](chapters/3-11-chirp.md#figure) · [单波质量](chapters/3-11-chirp.md#mass) · [六窗对照](chapters/3-11-chirp.md#windows) · [两块同步](chapters/3-11-chirp.md#lock) · [复算](chapters/3-11-chirp.md#run)

第 11.42 节在重复块内部和后继两层分别检验谐波相消，比较原端部与统一相对端长后的方差比。[图 11.42.1](chapters/3-11-repeat.md#figure) · [真实门槛实验](chapters/3-11-repeat.md#ratios) · [驻相近似](chapters/3-11-repeat.md#template) · [复算](chapters/3-11-repeat.md#run)

第 11.43 节比较单块正反系数、三块空间平移后的真实方差比及每八组转一圈的两支振幅。[图 11.43.1](chapters/3-11-dual.md#figure) · [三块格点和](chapters/3-11-dual.md#lattice) · [八点实验](chapters/3-11-dual.md#eight) · [复算](chapters/3-11-dual.md#run)

第 11.44 节用两种相邻层采样规则比较角阶相关模，计算临界律与移动能量的对数周期曲线。[图 11.44.1](chapters/3-11-mobile.md#figure) · [格点和](chapters/3-11-mobile.md#lattice) · [极限积分](chapters/3-11-mobile.md#limit) · [复算](chapters/3-11-mobile.md#run)

第 11.45 节比较乘积周期的驻相模板与奇偶分读的真实格点，单独计算共享空间频带带来的方差收益。[图 11.45.1](chapters/3-11-shared.md#figure) · [地址对齐](chapters/3-11-shared.md#lattice) · [极限积分](chapters/3-11-shared.md#gain) · [复算](chapters/3-11-shared.md#run)

第 11.46 节展示跨层相消的符号表、组宽相移与零阶系数差的过渡，以及奇偶和差的互补性。[图 11.46.1](chapters/3-11-joint-winding.md#figure) · [普通项数据](chapters/3-11-joint-winding.md#data) · [复算](chapters/3-11-joint-winding.md#run)

第 11.47 节比较原筛序、相同标签的随机置换和全异绕数，另算跨层复用相位的完整方差降幅曲线。[图 11.47.1](chapters/3-11-growing-classes.md#figure) · [第一角阶](chapters/3-11-growing-classes.md#data) · [完整谱极限](chapters/3-11-growing-classes.md#profile) · [复算](chapters/3-11-growing-classes.md#run)

第 11.48 节分解共同模数下整数与非整数频带的收益，并核对连续多层的相位和。[图 11.48.1](chapters/3-11-memory-overlap.md#figure) · [长链实验](chapters/3-11-memory-overlap.md#chain)

第 11.49 节比较奇偶双链分开与接通后的末层波、空间和及归一化方差的对数平均。[图 11.49.1](chapters/3-11-cross-chain.md#figure) · [复算](chapters/3-11-cross-chain.md#run)

第 11.50 节以七孔表比较原权重总量和单项占比，核对相位细分与网格。[图 11.50.1](chapters/3-11-critical-focus.md#figure) · [复算](chapters/3-11-critical-focus.md#run)

第 11.51 节检查实际素数乘积决定的接收层、短表两对读数及其邻近角阶的能量。[图 11.51.1](chapters/3-11-sync-focus.md#figure) · [复算](chapters/3-11-sync-focus.md#run)

第 11.52 节按有限列计算接力前后的期望振幅，核对有理网格与补零正核。[图 11.52.1](chapters/3-11-relay.md#figure) · [复算](chapters/3-11-relay.md#run)

第 11.53 节对照不同绕数比能命中的偏移，复算单条邻波的两侧合并误差。[图 11.53.1](chapters/3-11-offcenter.md#figure) · [复算](chapters/3-11-offcenter.md#run)

第 11.54 节以分母一、二、三、六的回路为例，比较最优权重、删项和重新拟合。[图 11.54.1](chapters/3-11-mixed-network.md#figure) · [复算](chapters/3-11-mixed-network.md#run)

第 11.55 节比较四张非嵌套网格上的中心分配与邻波抵消。[图 11.55.1](chapters/3-11-shared-grid.md#figure) · [复算](chapters/3-11-shared-grid.md#run)

第 11.56 节比较八个素数分母的相消与两点筛选，并在舍入后的列上检查残差。[图 11.56.1](chapters/3-11-actual-frequency.md#figure) · [复算](chapters/3-11-actual-frequency.md#run)

第 11.57 节用共用周期的十一种分母检验差频关系、两端反相与补偿后的旁瓣。[图 11.57.1](chapters/3-11-difference-network.md#figure) · [复算](chapters/3-11-difference-network.md#run)

第 11.58 节用五对分母逐轮复算局部能量，并穷举一个小规模的双重树置换。[图 11.58.1](chapters/3-11-recursive-lobes.md#figure) · [复算](chapters/3-11-recursive-lobes.md#run)

第 11.59 节比较三叉平移的两个频段，核验根组、平移重数和三角权和。[图 11.59.1](chapters/3-11-shared-denominator.md#figure) · [复算](chapters/3-11-shared-denominator.md#run)

第 11.60 节用十五格重数分配六个尺度，比较负交叉项、均值和平均模方。[图 11.60.1](chapters/3-11-column-scales.md#figure) · [复算](chapters/3-11-column-scales.md#run)

第 11.61 节比较整包锁根和分层抽样在倍数阶与非倍数阶的条件方差。[图 11.61.1](chapters/3-11-root-strata.md#figure) · [复算](chapters/3-11-root-strata.md#run)

第 11.62 节比较两张在指定射线整数行上读数相同的表，检验分数行的能量。[图 11.62.1](chapters/3-11-growth-exponent.md#figure) · [复算](chapters/3-11-growth-exponent.md#run)

第 11.63 节比较三轮校正后的中心读数与第一组留下的 128 条旁瓣。[图 11.63.1](chapters/3-11-integer-growth.md#figure) · [复算](chapters/3-11-integer-growth.md#run)

第 11.64 节比较同一接收端的匹配、错配和分数模，另验奇偶筛选与地址分离。[图 11.64.1](chapters/3-11-joint-modes.md#figure) · [复算](chapters/3-11-joint-modes.md#run)

第 11.65 节用两个不同物理层对核验共用分母的五条频率，比较同号、独立与反号的条件均值能量。[图 11.65.1](chapters/3-11-moving-receivers.md#figure) · [复算](chapters/3-11-moving-receivers.md#run)

第 11.66 节精确合并两个前缀的奇数行旁瓣，比较两次接收后的剩余条数和平方和，另验双 Fejér 恒等式。[图 11.66.1](chapters/3-11-odd-scale.md#figure) · [复算](chapters/3-11-odd-scale.md#run)

第 11.67 节比较顺排和递归分根的物理空间读数，逐步核对确定选择与十二份平移。[图 11.67.1](chapters/3-11-root-order.md#figure) · [复算](chapters/3-11-root-order.md#run)

第 11.68 节核对扇区弧段与全部空间权重的恒等式，演示两个分母共同生成基础角和物理列。[图 11.68.1](chapters/3-11-sector-joint.md#figure) · [实际配位](chapters/3-11-sector-joint.md#joint) · [复算](chapters/3-11-sector-joint.md#run)

### 第 12 章　谱的可辨识性与长期问题

固定要恢复的读数，在允许的窗口中检验它是否由所选谱观测唯一决定。第十章的一对同谱窗口给出反例，带平移的矩阵元则恢复指定的两点计数。从有限层走向长期增长率需要指定时钟和归一化。自然筛的长期谱与素数误差项的联系仍属开放问题。[第十二章正文](chapters/3-12-spectral-identifiability.md)

第 12.3 节把第八章的补点跳幅写成矩阵，给出奇异值相同而右侧点距不同的整数筛轮例子。保留行列各自带标签的 Gram 对角线，便能恢复左右位置。[补点矩阵的反演](chapters/3-12-spectral-identifiability.md#refill-gram-inverse)

第 12.4 节用带位置标签的列 Gram 矩阵读取组长自相关，再用筛轮组长的奇偶性逐位恢复左侧点。缺少最后两个滞后时，整数筛轮上已有完整列 Gram 相同的反例。[自相关反演及其界限](chapters/3-12-spectral-identifiability.md#refill-column-gram)

第 12.5 节在少两个滞后时加入一个谱数值。平移最右列后取谱的二阶矩，或只取一个查询长度的投影特征值，都足以补全反演。[一个额外谱读数](chapters/3-12-spectral-identifiability.md#refill-extra-spectrum)

第 12.6 节允许缺失任意多个滞后，给出一个精确加权特征值的反演，并在真实筛轮上构造同 Gram 的多种左侧位置，量化补充读数的位数要求。[读数个数与精度](chapters/3-12-spectral-identifiability.md#refill-many-lags)

第 12.7 节把额外观测改为一位阈值比较，证明给定 Gram 时，剩余候选数决定最少位数。对右侧单点的筛窗，位数的最坏首项在一个无穷素数子列上为 $(t-2)\log_2 q$。[一位比较与位数首项](chapters/3-12-spectral-identifiability.md#refill-exact-bit-budget)

第 12.8 节专门估计两列 Gram 的最坏候选数。在固定缺失数 $t\ge14$ 时，上下界沿一个无穷素数子列给出相同首项 $(t-4)\log_2q$。较小缺失数有分段上界。[两列的首项系数](chapters/3-12-spectral-identifiability.md#refill-two-column-bit-budget)

第 12.9 节检验等熵 Hénon 提升的周期迹、乘子和素数长度，给出统一缩放加有限秩校正能命中的素数个数上界。第 12.10 节从完整筛轮读出每层长度，证明一个自伴算子级数若精确产生欧拉乘积，就只能给不同素数分配相互正交的秩一投影。[相位与周期](chapters/3-12-henon-periodic-trace.md#zeta) · [算术长度障碍](chapters/3-12-henon-periodic-trace.md#clock) · [自伴系数的刚性](chapters/3-12-sieve-euler-trace.md#rigidity) · [二维误差下界](chapters/3-12-sieve-euler-trace.md#finite)

第 12.11–12.12 节用相对相位的翻转率恢复递增加入的素数，再用移动起点的两条谱线恢复一般筛序下的删除信息，检验重复与混合迹。[翻转率反演](chapters/3-12-henon-phase-recovery.md#decode) · [移动起点反演](chapters/3-12-henon-history.md#inverse) · [邻对修正](chapters/3-12-henon-history.md#response)

第 12.13–12.14 节从单点删除公式估计实际参数下的对数乘子差，给出固定旧轮的主项、按剩余类反号的修正项和指数误差，完成旧轮 $15$ 的全素数判号。[局部估计](chapters/3-12-henon-local.md#estimate) · [剩余类展开](chapters/3-12-henon-residue.md#asymptotic) · [完整分类](chapters/3-12-henon-residue.md#fifteen)

第 12.15–12.16 节对整轮上带入口相位的词平均建立抵消界，由此得到两条轨道扩张率的共同一阶项、差值上界与逐素数递推。第 12.17 节把自然窗口的有限时间扩张差展开成按素数序号交替计数的间隙和。[抵消估计](chapters/3-12-primorial-cancellation.md#bound) · [共同项和单步递推](chapters/3-12-primorial-multipliers.md#one-step) · [有符号间隙](chapters/3-12-natural-henon-gaps.md#sieve)

第 12.18–12.19 节在完整筛轮上均匀移动窗口。由单点相消、候选间的换号和短点对分离，得到临界窗的跳跃分布、长窗的中心极限定理与有限维独立增量。[均方约化](chapters/3-12-pair-scale.md#reduce) · [两个极限](chapters/3-12-pair-limit.md#law) · [相邻子窗](chapters/3-12-pair-limit.md#increments)

第 12.20–12.21 节研究窗口合并的高斯固定点和四次扰动，分解端点差分并放大低频功率谱，区分三个临界窗长。[归一化分布的谱](chapters/3-12-fluctuation-spectrum.md#modes) · [首个非高斯项](chapters/3-12-fluctuation-spectrum.md#fourth) · [低频定理](chapters/3-12-low-frequency.md#low)

第 12.22–12.24 节保留同一起点，对比幂次加筛、固定倍数加筛和只加下一素数三种更新。由删除数的奇偶推导标记点对的更新、符号扰动谱及两层平方协方差。单步极限中，绝对值保留而方向重新随机化。[点对固定分布](chapters/3-12-coupled-sieves.md#power) · [相对相位](chapters/3-12-coupled-sieves.md#near) · [符号谱](chapters/3-12-mark-spectrum.md#walsh) · [平方相关](chapters/3-12-mark-spectrum.md#squares) · [单步极限](chapters/3-12-next-prime-limit.md#step) · [相对乘子差](chapters/3-12-next-prime-limit.md#scope)

第 12.25–12.27 节同时研究许多个筛层。入口与整个局部掩码历史渐近独立。孤立点对的远距离响应给出临界分布无原子、满支撑与维数上界。沿相邻素数累加扩张差，经实测平方和归一化后得到布朗运动。[联合入口](chapters/3-12-joint-entrances.md#joint) · [尾比](chapters/3-12-kernel-tail.md#ratio) · [奇异连续分布](chapters/3-12-kernel-tail.md#atom) · [函数极限](chapters/3-12-sieve-walk.md#brownian)

第 12.28–12.29 节改用对数筛层时间。统一入口后，删除点给出后缀翻号的路径极限。在带标记的点对空间上构造有界自伴算子，计算谱型、两个观测的谱测度及平方读数中的守恒部分。[路径定理](chapters/3-12-sieve-process.md#limit) · [空间与算子](chapters/3-12-sieve-generator.md#operator) · [谱型](chapters/3-12-sieve-generator.md#spectrum) · [守恒量](chapters/3-12-sieve-generator.md#invariant)

第 12.30–12.31 节先固定点对位置推导扩散极限和幂律尾，再让筛深与时间同时增长。筛到固定幂次时，存活概率与扩散权重的相消保留了尾常数，随机时钟的分布仍随幂次变化。[条件扩散](chapters/3-12-sieve-long-time.md#diffusion) · [长时方差](chapters/3-12-sieve-long-time.md#variance) · [同时极限](chapters/3-12-sieve-clock.md#clock) · [同一尾常数](chapters/3-12-sieve-clock.md#cancellation)

第 12.32–12.33 节从幂次加筛的均方差构造跨层项，引入窗口内的位置导数与窗口末端的标记交换，证明全构型空间的紧预解式判据、可逆性和撤去耦合时的谱测度极限。对单调势，用本征函数的原函数证明每个距离内的可见性。[跨层更新](chapters/3-12-return-form.md#increment) · [紧性判据](chapters/3-12-return-form.md#fock) · [可逆半群](chapters/3-12-return-spectrum.md#markov) · [连续极限](chapters/3-12-return-spectrum.md#limit) · [循环性](chapters/3-12-return-spectrum.md#odd)

第 12.34–12.35 节区分全空间、乘子差所在的第一阶奇分量与单个观测的谱。推导频率的两项计数律，构造同一乘积对应的过密频率簇，再计算接缝对相关函数的平方根修正。[全空间计数](chapters/3-12-return-counting.md#all) · [两项渐近](chapters/3-12-return-counting.md#count) · [过密的可见谱点](chapters/3-12-return-counting.md#cluster) · [高频质量](chapters/3-12-return-counting.md#mass) · [返回规则的对照](chapters/3-12-return-heat.md#periodic)

第 12.36–12.37 节把两种共端点的三点权重与居中提升数码引入跨距离微分算子。证明两项计数律的稳定性、典型平移的单位窗上界和固定整数起点的反例，另给出保正的距离跳跃模型。[三点权重](chapters/3-12-crt-coupling.md#triples) · [耦合与紧性](chapters/3-12-crt-coupling.md#speeds) · [单位窗定理](chapters/3-12-crt-counting.md#local) · [有限轮](chapters/3-12-crt-counting.md#finite) · [保正性](chapters/3-12-crt-counting.md#jump)

第 12.38–12.39 节研究计数的方差、高斯极限和反集中界。区分独立提升造成的累计偏差与反周期返回强制产生的近配对，再用复相位返回作对照。[计数方差](chapters/3-12-crt-fluctuations.md#variance) · [反集中界](chapters/3-12-crt-fluctuations.md#smallball) · [可见性与近配对](chapters/3-12-crt-doublets.md#visible) · [四分之一圈](chapters/3-12-crt-doublets.md#quarter)

第 12.40–12.41 节让各行读取同一孔位，并保留重复命中。给出余类响应的方差公式、互斥读法的方差修正界与格点局部中心极限定理。[编码与协方差](chapters/3-12-shared-hole.md#coding) · [逐层比较](chapters/3-12-shared-hole.md#comparison) · [单位窗](chapters/3-12-shared-late.md#local) · [格点极限](chapters/3-12-shared-late.md#lattice)

第 12.42–12.44 节考虑全部奇素数层。用双点存留与振荡和估计活跃行，求出给定前段之后的局部高斯律、平均条件方差首项和取整核积分。另比较两种读法在每个固定整数平移下的分支位移。[存留行](chapters/3-12-shared-full.md#survivors) · [反集中](chapters/3-12-shared-full.md#anti) · [整数与自然密度](chapters/3-12-shared-integers.md#density) · [双相位与方差](chapters/3-12-shared-asymptotic.md#asymptotic) · [取整积分](chapters/3-12-shared-asymptotic.md#integral)

第 12.45–12.47 节固定一个兼容平移，从原点的素因子记录出发，证明奇周期均值逼近与确定性计数上界。用平方根相位找出每个固定倍数频段内的正负四次根偏差。[原点编码](chapters/3-12-origin-code.md#code) · [取整误差](chapters/3-12-origin-count.md#phase) · [平滑平均与驻相](chapters/3-12-origin-resonance.md#smooth) · [固定环境的下界](chapters/3-12-origin-resonance.md#omega)

第 12.48–12.50 节先逐行估计余弦差，再证明任意允许强度的相邻二元组都存在累计偏差。最后返回窄窗，核验补位标签，并计算反复入窗的公共参数集维数。[逐行估计](chapters/3-12-origin-kernel.md#kernel) · [相邻配对的统一障碍](chapters/3-12-origin-universal.md#universal) · [有限窗口](chapters/3-12-origin-window.md#window) · [参数集维数](chapters/3-12-origin-window.md#dimension)

第 12.51–12.57 节把相邻配对改为同一筛孔内的跨距离连接。先证明自伴性、紧预解式和两项计数律，再给出使两个旧相位同时失效的连通例子。无周期时通过避开小孔的行证明总体障碍，最后计算两条完整链交汇的首项，并估计其余各层的总干扰。[距离图与倒速度](chapters/3-12-graph-operator.md#graph) · [谱平均](chapters/3-12-graph-trace.md#test) · [周期逼近](chapters/3-12-graph-periods.md#periods) · [两个测试相消](chapters/3-12-graph-cancel.md#cancel) · [无周期下界](chapters/3-12-graph-sparse.md#sparse) · [四阶律](chapters/3-12-graph-interaction.md#fourth) · [全层保留乘积频率](chapters/3-12-graph-layers.md#signal)

第 12.58–12.62 节在加权端值上引入不与速度对易的酉接合。两条相邻速度通道依次返回，精确频率和调和平均近似之间的偏移有一致界。固定扭角下，可以从一个复数反演两个孔位，同时检出强共振。[定义域与紧性](chapters/3-12-mixed-boundary.md#operator) · [两段传递矩阵](chapters/3-12-mixed-transfer.md#equation) · [计数与谐波](chapters/3-12-mixed-trace.md#test) · [交汇信号](chapters/3-12-mixed-signal.md#signal) · [孔位反演](chapters/3-12-mixed-decode.md#decode) · [固定扭角](chapters/3-12-mixed-decode.md#angle)

第 12.63–12.65 节从角度平均转向单个算子的计数。边缘均匀足以使期望计数经校准达到对数余项。独立选角具有正的方差主项与局部中心极限定理，固定相位的测试却同时消失。另保留角度标记，可以重新选出单个谐波。[单组公式](chapters/3-12-mixed-average.md#formula) · [平均计数](chapters/3-12-mixed-average.md#mean) · [方差](chapters/3-12-mixed-random.md#variance) · [几何阈值下的排除](chapters/3-12-mixed-random.md#small) · [固定相位消失](chapters/3-12-mixed-vanishing.md#vanish) · [按角度加权](chapters/3-12-mixed-vanishing.md#mark)

第 12.66–12.68 节用中国剩余定理建立角格计数，再用无理旋转研究移动的取整端点。显式旋转把模 $15$ 的信号移至另一相位，未标记的谱仍能反演孔位，并有双向四次根偏差。[有限编码](chapters/3-12-deterministic-wheel.md#digits) · [局部偏差](chapters/3-12-deterministic-wheel.md#count) · [截层误差](chapters/3-12-deterministic-rotation.md#speed) · [旋转上界](chapters/3-12-deterministic-rotation.md#rotation) · [共振条件](chapters/3-12-deterministic-phase.md#resonance) · [孔位反演](chapters/3-12-deterministic-phase.md#decode) · [双向偏差](chapters/3-12-deterministic-phase.md#omega)

第 12.69–12.71 节改用模素数的仿射置换。按角格细分跟踪仍可变的行，给出一列固定返回角及单个算子的 $O(X^{1/4}\log^{5/4}(2+X))$ 计数上界。把角度谐波同时列入选择目标，还可控制未标记极限并恢复带标记的交汇系数。[分层规则](chapters/3-12-deterministic-balance.md#split) · [同时选择](chapters/3-12-deterministic-balance.md#choose) · [仿射二阶矩](chapters/3-12-deterministic-quarter.md#variance) · [计数定理](chapters/3-12-deterministic-quarter.md#quarter) · [联合选择](chapters/3-12-deterministic-marked.md#phase) · [交汇系数](chapters/3-12-deterministic-marked.md#marked)

第 12.72–12.75 节研究四次根障碍。局部能量给出全谱平滑的必要条件，四重命中给出无需计数表的交换规则。公平交换时总方差为 $\sqrt X\log X$ 量级。把角度和速度放回同一张图以后，在几乎所有孔位上证明全高度上界及双向偏差。[前缀](chapters/3-12-anticorrelation-local.md#prefix) · [负相关](chapters/3-12-anticorrelation-local.md#cancel) · [生成角度](chapters/3-12-anticorrelation-sieve.md#rule) · [精确方差](chapters/3-12-anticorrelation-variance.md#pair) · [临界细分层](chapters/3-12-anticorrelation-variance.md#scale) · [单个算子的正负偏差](chapters/3-12-anticorrelation-limit.md#actual)

第 12.76–12.77 节分别考察直接读取自然原点的孔位和增加跨族反馈。直接读取的模三共振给出四次根下界。让两族共用一个反馈位，对任意给定的孔位可在同一算子上同时压低立方数与二的幂等指定高度的误差。[直接编码](chapters/3-12-anticorrelation-crt.md#result) · [曲率修正](chapters/3-12-anticorrelation-crt.md#tail) · [反馈定理](chapters/3-12-anticorrelation-feedback.md#target) · [舍入引理](chapters/3-12-anticorrelation-feedback.md#rounding) · [符号选择](chapters/3-12-anticorrelation-feedback.md#construction)

第 12.78–12.82 节从立方端点走向间隔内部。先计算纯筛孔下的临界相关尺度和公平交换下的短区间方差，再构造同时控制新增计数与指定高度的反馈，比较逐点覆盖和有符号面积。[相关尺度](chapters/3-12-interval-decorrelation.md#separation) · [增量方差](chapters/3-12-interval-increments.md#increment) · [区间反馈](chapters/3-12-interval-feedback.md#uniform) · [逐点覆盖](chapters/3-12-interval-cubes.md#cover) · [子段积分](chapters/3-12-interval-primitive.md#mean)

第 12.83–12.87 节先在平方根窗口得到高斯过程，求出相关核的唯一变号和长窗积分方差。再从有限角格控制面积，证明在全部立方间隔上，成对反馈的有符号平均为 $O(\log X)$，纯筛孔的有符号平均则在孔位总体上有 $X^{1/12}\sqrt{\log X}$ 尺度的非退化极限。[整条曲线](chapters/3-12-interval-process.md#process) · [零面积](chapters/3-12-interval-cancellation.md#zero) · [有限估计](chapters/3-12-interval-area.md#energy) · [立方端点](chapters/3-12-interval-priority.md#cubes) · [移动窗口](chapters/3-12-interval-priority.md#shift) · [长窗极限](chapters/3-12-interval-long.md#long)

第 12.88 节估计能把多段平均同时压低的方向路径比例。纯筛孔的典型图上，平均误差绝对值不超过 $A X^{1/12}$ 的立方间隔指标只有零密度。若新规则几乎处处使所有充分大的立方间隔达到对数平均界，给定小素数孔位后，方向路径相对于公平路径的平均条件相对熵至少为 $X^\alpha\log\log X$ 的常数倍，其中 $\alpha>0$ 为某个固定数。[候选比例](chapters/3-12-interval-selection.md#fraction) · [零密度](chapters/3-12-interval-selection.md#density) · [必要信息量](chapters/3-12-interval-selection.md#rate)

第 12.89–12.94 节让两族共用一次交汇。相邻父格方案中，只依赖上一层两个方向的十六条规则恰有一条同时降低两种方差首项。相隔半个顶层块时，即使复用同样多的方向位，两项主部也保持不变。[构造](chapters/3-12-sharing-rule.md#parents) · [条件分布](chapters/3-12-sharing-law.md#entropy) · [协方差](chapters/3-12-sharing-kernel.md#kernel) · [唯一共同改进](chapters/3-12-sharing-area.md#unique) · [实际谱极限](chapters/3-12-sharing-limits.md#actual) · [远距对照](chapters/3-12-sharing-far.md#far)

第 12.95–12.96 节允许相对方向读取四行位置。用折半枚举求 $2^{32}$ 条有限规则中共同降幅最大的四张表，再用一元凸函数求完整位置规则的最优值，证明所有这类局部规则仍保留四次根波动。[距离矩](chapters/3-12-sharing-design.md#distance) · [三十二格](chapters/3-12-sharing-design.md#optimal) · [最优权重](chapters/3-12-sharing-optimum.md#dual) · [有理包围](chapters/3-12-sharing-optimum.md#certificate)

第 12.97–12.100 节把相邻位置块在同一父格内配对，推导本层交叉项与下一层行距的共同作用。固定相对方向时，整个临界核与相邻角格方案相同。逐层变号时，绝对层号上的均值决定改变量。满足单个位置位条件平衡的四位表中恰有一张同时改进两项方差。[构造与转置](chapters/3-12-adjacent-rule.md#transpose) · [临界核](chapters/3-12-adjacent-kernel.md#dual) · [实际谱](chapters/3-12-adjacent-limits.md#actual) · [分类与证书](chapters/3-12-adjacent-balanced.md#certificate)

第 12.101–12.102 节允许相邻块的分组大小随顶层块长增长。用一行独占的角格和长窗端点的错位给出方差下界，再对较早方向取条件概率。即使组长达到 $C\sqrt M/(\log M)^{1+\eta}$，Haar 典型孔位在预定子列上仍留下以 $X^{1/4}\sqrt{\log\log X}$ 归一化的无界绝对偏差。[分组假设](chapters/3-12-adjacent-band.md#groups) · [孤立项](chapters/3-12-adjacent-band.md#isolation) · [反集中与立方间隔](chapters/3-12-adjacent-barrier.md#barrier)

第 12.103–12.107 节用保面积 Hénon 映射的复合构造剪切。先求两个位置块的交叉项，再证明一类有限剪切链的最优符号列，求顶层块日程的最大共同降幅。对直接使用二次剪切的方案，证明非常数多项式位移的匹配密度趋零。[保面积构造](chapters/3-12-shear-map.md#map) · [双距离乘积](chapters/3-12-shear-kernel.md#gain) · [有限链](chapters/3-12-shear-chain.md#chain) · [非自治日程](chapters/3-12-shear-mix.md#optimal) · [二次剪切](chapters/3-12-shear-henon.md#limit)

第 12.108–12.109 节允许分组与方向读取更早各层。轨迹长度增长时，用移动父格的孤立响应给出反集中下界。位置跨度有界时，角格可任意重排，单点仍有条件正态极限。追踪组合数后，跨度缓慢增长的下界也成立。[有限斜率的长窗](chapters/3-12-shear-barrier.md#windows) · [反集中](chapters/3-12-shear-barrier.md#barrier) · [任意角格](chapters/3-12-shear-placements.md#placement) · [缓慢增长](chapters/3-12-shear-placements.md#slow)

第 12.110–12.111 节让同一交汇在同一位置块中多次返回，引入线性双曲与 Hénon 格点置换。把第 6.21 节的日程放入三通道酉接合，证明通道数的限制、两项计数律和带组号的谱分辨。[格点周期](chapters/3-12-henon-tiles.md#cycles) · [最少通道数](chapters/3-12-henon-unitary.md#test) · [计数律](chapters/3-12-henon-unitary.md#operator) · [迹的恢复](chapters/3-12-henon-unitary.md#visible) · [反序等谱](chapters/3-12-henon-unitary.md#reverse)

第 12.112–12.113 节用前缀排斥找出孤立响应，再由倒速度截断和至多六次的边界行列式控制低速组。二通道交换及固定三通道矩阵在规定跨度内均有单点反集中下界。[前缀排斥](chapters/3-12-tile-isolation.md#prefix) · [临界层](chapters/3-12-tile-isolation.md#isolated) · [实际谱定理](chapters/3-12-tile-spectrum.md#actual) · [小组号的处理](chapters/3-12-tile-spectrum.md#polynomial)

第 12.114–12.116 节从四重交汇精确读取公平方向，刻画同格的两层分配。向相邻父格借位可在保持两层各自协方差的同时改变跨层项。由两种宽度的三角折线求交叉积分，算出单点和长窗积分的方差首项。[均匀条件](chapters/3-12-cross-fair.md#four) · [两种借位](chapters/3-12-cross-rule.md#borrow) · [交叉核](chapters/3-12-cross-kernel.md#kernel) · [折中比例](chapters/3-12-cross-kernel.md#optimum)

第 12.117–12.118 节将交叉核的两个降幅传到二通道实际计数，计算三通道高编号组的单点修正。再允许多层同时借位，利用层组边界上的条件均匀和孤立行给出实际计数的反集中下界。[二通道](chapters/3-12-cross-spectrum.md#actual) · [三通道](chapters/3-12-cross-spectrum.md#triple) · [宽度与下界](chapters/3-12-cross-barrier.md#barrier) · [孤立行](chapters/3-12-cross-barrier.md#isolation) · [区间概率](chapters/3-12-cross-barrier.md#chain) · [必要层数](chapters/3-12-cross-barrier.md#depth) · [不重试的代价](chapters/3-12-cross-barrier.md#retry)

第 12.119–12.121 节由位置号决定等待层数，用角格字的首次分岔证明单行均匀和二阶分解。计算两种错开复用规则的方差首项、衰减与无穷和，再用逆角格次序控制四阶矩，转到实际谱。[配对](chapters/3-12-memory-rule.md#match) · [路径](chapters/3-12-memory-rule.md#pair) · [协方差核](chapters/3-12-memory-kernel.md#kernel) · [两个符号](chapters/3-12-memory-kernel.md#cost) · [揭示次序](chapters/3-12-memory-spectrum.md#moments) · [实际谱](chapters/3-12-memory-spectrum.md#actual)

第 12.122–12.124 节不再要求各行同时重置。先留下能翻转读数的配对，再按需查询更晚的方向，最后直接截断角格，分别处理单次、重复和多个输入共同影响一次返回的规则。[单次复用](chapters/3-12-memory-barrier.md#barrier) · [按需取位](chapters/3-12-memory-tail.md#defer) · [作用范围](chapters/3-12-memory-cone.md#cone) · [截断](chapters/3-12-memory-cone.md#cut) · [下一步](chapters/3-12-memory-cone.md#meaning)

第 12.125–12.126 节把保面积 Hénon 演化作用到位置和角格高位。用祖格奇偶保证单行均匀，给出同层正交失效的例子，再从有限步多项式的次数控制两端同时触及跳点的数量。[旧模型的坐标](chapters/3-12-fold-rule.md#henon) · [非局部配对](chapters/3-12-fold-rule.md#match) · [同层反例](chapters/3-12-fold-rule.md#cycle) · [网格重数](chapters/3-12-fold-contact.md#fold) · [触及估计](chapters/3-12-fold-contact.md#touch)

第 12.127–12.128 节按角格传递方向分开揭示独立输入，证明双端触及稀少时的协方差比较，转回实际二通道计数和三通道高编号组。[两种顺序](chapters/3-12-fold-variance.md#order) · [方差比较](chapters/3-12-fold-variance.md#comparison) · [实际谱](chapters/3-12-fold-spectrum.md#actual) · [三通道](chapters/3-12-fold-spectrum.md#triple)

第 12.129–12.130 节不限制一对一置换的移动距离，按目标与源的响应行数估计未能相消的比例。再把每个源送往一个祖格的全部后代，区分响应总数和实际能相遇的配对数。[任意远配对](chapters/3-12-fold-average.md#average) · [翻转概率](chapters/3-12-fold-average.md#pulse) · [多次复用](chapters/3-12-fold-copies.md#copies) · [全覆盖下界](chapters/3-12-fold-copies.md#balanced)

第 12.131–12.132 节用筛轮命中重数指定面包师映射的分支。证明单行均匀、三个格同时触及的正比例下界，求出分成三项的临界协方差。[分支](chapters/3-12-align-rule.md#baker) · [方向](chapters/3-12-align-rule.md#wheel) · [几何对齐](chapters/3-12-align-kernel.md#contact) · [逐组平方和](chapters/3-12-align-kernel.md#pair) · [临界核](chapters/3-12-align-kernel.md#kernel)

第 12.133–12.134 节按单点和长窗积分分别计算跨层及同层贡献，比较 $512$ 张表，将主例和双源对照转到实际谱。[降幅](chapters/3-12-align-gains.md#parts) · [选择准则](chapters/3-12-align-gains.md#choice) · [两项对照](chapters/3-12-align-gains.md#collapse) · [实际计数](chapters/3-12-align-spectrum.md#actual)

第 12.135–12.136 节先给定源行，再反过来给定目标行，两种条件化分别控制固定延迟的任意置换和仍有独用地址的长记忆扩展。[路径概率](chapters/3-12-align-isolation.md#bits) · [孤立比例](chapters/3-12-align-isolation.md#isolation) · [反查源行](chapters/3-12-align-private.md#private) · [长程复用例](chapters/3-12-align-private.md#example)

第 12.137–12.142 节从所有预留交汇位构造共同输入，分别考察可重抽单块、全体块共用输入和预先固定随机掩码时的波动。[相位圆](chapters/3-12-full-rule.md#fold) · [零条件熵](chapters/3-12-full-path.md#entropy) · [单块下界](chapters/3-12-full-block.md#actual) · [投影尾界](chapters/3-12-full-circle.md#tail) · [共同输入的共振](chapters/3-12-full-resonance.md#trace) · [固定掩码](chapters/3-12-full-masks.md#window)

第 12.143–12.147 节区分固定频率、移动频率与许多行共同贡献的高度均方。固定速度且输入独立时，任何三角掩码都留下第一位下界。[中间位](chapters/3-12-full-middle.md#mask) · [移动频率](chapters/3-12-full-drift.md#drift) · [双命中与位对](chapters/3-12-full-pairs.md#uniform) · [配对尾界](chapters/3-12-full-first.md#tail) · [第一位下界](chapters/3-12-full-energy.md#main)

第 12.148–12.151 节用筛除重数选择可逆变换，在路径间留下有界选择。按谐波截断素数层，得到同源速度的扰动界，分别处理公共零字与任意两位置换。[分组规则](chapters/3-12-grouped-rule.md#rule) · [截层](chapters/3-12-grouped-trace.md#cut) · [共同原像](chapters/3-12-grouped-zero.md#resonance) · [有限证书](chapters/3-12-grouped-all.md#certificate)

第 12.152–12.154 节放宽为逐位置选表，分离首个公共字的全部谐波，给出固定速度的联合下界和一个同源速度下的位置平移模型。[向量尾界](chapters/3-12-grouped-local.md#tail) · [目标谐波](chapters/3-12-grouped-separate.md#power) · [可数例外](chapters/3-12-grouped-separate.md#generic) · [位置平移](chapters/3-12-grouped-shift.md#uniform)

第 12.155–12.159 节解决两位逐位置置换在速度与角度同源时的下界问题。先按公共字截层，再按行检验第一谐波，最后回到实际计数。[条件角格](chapters/3-12-common-cut.md#model) · [尾界](chapters/3-12-common-tail.md#tails) · [频率格](chapters/3-12-common-grid.md#grid) · [同源位移](chapters/3-12-common-drift.md#sum) · [首组方差](chapters/3-12-common-window.md#main) · [扣除均值](chapters/3-12-common-window.md#center)

第 12.160–12.164 节构造角位与速度相互作用的八行模型，保留自伴性和角格排列，分离单独观测与联合观测。[构造](chapters/3-12-twoway-rule.md#speed) · [共孔边](chapters/3-12-twoway-operator.md#edges) · [精确分解](chapters/3-12-twoway-mixed.md#zero) · [频率选择](chapters/3-12-twoway-frequency.md#separation) · [混合下界](chapters/3-12-twoway-bound.md#main)

第 12.165–12.167 节允许各块自行改写第三位，考察四格的间距条件，并构造整族谐波相消的等速对。[强制同号](chapters/3-12-twoway-four.md#tables) · [四格判据](chapters/3-12-twoway-gap.md#main) · [第二谐波](chapters/3-12-twoway-pairs.md#second)

第 12.168–12.171 节把等速组推广到任意宽度。先逐条重排谱标号，再推导速度合并的起点偏差和二进重整化不动点。[精确折叠](chapters/3-12-merge-fold.md#fold) · [跨组反馈](chapters/3-12-merge-return.md#couple) · [偏差估计](chapters/3-12-merge-bias.md#bound) · [极限波形](chapters/3-12-merge-profile.md#shape)

第 12.172–12.175 节计算均方根指数，推广到不规则分组，并在特定宽度下直接处理固定相位。最后求临界宽度的最优比例和位置函数。[幂次分界](chapters/3-12-merge-balance.md#main) · [组数下界](chapters/3-12-merge-irregular.md#main) · [不平均相位](chapters/3-12-merge-fixed.md#main) · [宽度优化](chapters/3-12-merge-optimal.md#width)

第 12.176–12.180 节用公共二进方向给细分组分配连续角度，计算临界层的方差，并证明相邻倍宽块的跨层负相关能消去固定比例的剩余方差。[公共相位](chapters/3-12-phase-tree.md#rule) · [逐对协方差](chapters/3-12-phase-energy.md#pair) · [临界层](chapters/3-12-phase-scale.md#scale) · [历史递推](chapters/3-12-phase-cross.md#kernel) · [跨块净抵消](chapters/3-12-phase-gain.md#main)

第 12.181–12.183 节允许全体速度块共用一个连续角。控制晚期入口的高频能量，检验第一谐波的剩余分量，再处理允许混阶的有界整数绕数。[频带估计](chapters/3-12-phase-band.md#band) · [全局公共角](chapters/3-12-phase-residual.md#main) · [混阶递推](chapters/3-12-phase-winding.md#odd)

第 12.184–12.186 节把无界绕数写成 Hénon 二次踢动与分条重排的非自治保面积返回。由两个方向上的频率分解比较六组奇次共振相同、总方差不同的例子。[可逆构造](chapters/3-12-wind-return.md#map) · [精确协方差](chapters/3-12-wind-slope.md#kernel) · [六组极值](chapters/3-12-wind-six.md#optimum)

第 12.187–12.190 节让多重筛除记录决定绕数之比和模平移。证明低阶读数的乘积衰减与高阶增强，给出总误差的子列指数及直接用重数增长时的下界。[固定日程](chapters/3-12-wind-wheel.md#schedule) · [低阶乘积](chapters/3-12-wind-product.md#product) · [总误差](chapters/3-12-wind-escape.md#total) · [无伙伴计数](chapters/3-12-wind-escape.md#necessary) · [直接使用重数](chapters/3-12-wind-density.md#main)

第 12.191–12.194 节由整数绕数的严格下降转向第一谐波的重复次数。用平方根门槛的曲率、各阶同频的带权计数和 Fejér 核，给出允许任意大绕数的窗方差下界。[链长](chapters/3-12-chain-descent.md#path) · [曲率](chapters/3-12-chain-curve.md#estimate) · [带权计数](chapters/3-12-chain-collisions.md#count) · [一般下界](chapters/3-12-chain-bound.md#main)

第 12.195–12.197 节用筛孔和奇标号构造越来越长的十一倍共振链，算出单链的净负相关，再对全部块证明方差首项。[地址与相位](chapters/3-12-chain-packets.md#rule) · [旋转平均](chapters/3-12-chain-transfer.md#limit) · [全谱首项](chapters/3-12-chain-total.md#main)

第 12.198–12.200 节把逐位共享的角格排列放入二维可逆保面积返回，区分同频重复次数与包内漂移所需的尺度，计算全包逐位分散的方差首项。[剪切与筛位](chapters/3-12-near-return.md#map) · [分层方差](chapters/3-12-near-variance.md#energy) · [闭式常数](chapters/3-12-near-constant.md#main)

第 12.201–12.205 节用中段同角与两端平滑去掉对数因子，证明相应的四次根下界。再以谐波与高度联合平均，给出有协方差条件的局部包子列下界。[权重的实现](chapters/3-12-near-taper.md#rule) · [正弦奇延拓](chapters/3-12-near-early.md#integral) · [晚期入口](chapters/3-12-near-late.md#entrance) · [精确量级](chapters/3-12-near-floor.md#main) · [固定平移表](chapters/3-12-near-floor.md#fixed) · [局部包](chapters/3-12-near-packets.md#main)

第 12.206–12.212 节联合调节非单调绕数与二次踢动。由驻相展开得到全谱首项，以相邻尺度二倍共振证明一致的方差收益，给出整块及小幂次分段的四次根下界。[三种频率](chapters/3-12-joint-scale.md#setup) · [格点对偶波](chapters/3-12-joint-poisson.md#main) · [首项公式](chapters/3-12-joint-energy.md#main) · [两带下界](chapters/3-12-joint-floor.md#main) · [相邻配对](chapters/3-12-joint-pair.md#rule) · [全周期检验](chapters/3-12-joint-gain.md#main) · [踢动失配](chapters/3-12-joint-gain.md#detune) · [四带下界](chapters/3-12-joint-finite.md#four)

第 12.213–12.221 节研究驻相区间内部由筛孔重数驱动的剪切。导出 Fresnel 相位、频带能量恒等式和另一高度尺度上的零阶驻点，证明固定幅度正弦剪切的全谱平方根律，给出一般周期剪切和缩幅方案的必要条件。[保面积返回](chapters/3-12-shear-return.md#rule) · [倍角偏差](chapters/3-12-shear-fresnel.md#defect) · [四带能量](chapters/3-12-shear-bands.md#four) · [零阶波](chapters/3-12-shear-zero.md#main) · [早期截断](chapters/3-12-shear-early.md#main) · [移动入口](chapters/3-12-shear-entry.md#main) · [全谱下界](chapters/3-12-shear-floor.md#main) · [必要条件](chapters/3-12-shear-linear.md#necessary) · [缩幅对照](chapters/3-12-shear-decay.md#main)

第 12.222–12.227 节让空间频率随位置变化。建立频率相交时的旧频带恒等式和允许折返的高度分布公式，控制早期块与晚期入口。[变频返回](chapters/3-12-chirp-return.md#rule) · [四带恒等式](chapters/3-12-chirp-critical.md#identity) · [推前公式](chapters/3-12-chirp-mass.md#main) · [变频驻点](chapters/3-12-chirp-saddle.md#main) · [早期截断](chapters/3-12-chirp-early.md#main) · [晚期入口](chapters/3-12-chirp-entry.md#main)

第 12.228–12.233 节对筛孔驱动的升频曲线证明逐窗平方根律。再允许一般的光滑曲线，构造相邻块的逐阶抵消，用位置和斜率的乘积控制跳层配对。[相遇条件](chapters/3-12-chirp-overlap.md#main) · [逐窗定理](chapters/3-12-chirp-floor.md#main) · [允许折返](chapters/3-12-chirp-fold.md#main) · [相邻同步](chapters/3-12-chirp-lock.md#cancel) · [连续两层](chapters/3-12-chirp-chain.md#main) · [多层下界](chapters/3-12-chirp-grid.md#main)

第 12.234–12.236 节让重复层和后继两层共用四个相位。证明前三组谐波的主项抵消，再检出最后一块新出现的第一阶。[四块结构](chapters/3-12-repeat-rule.md#rule) · [配对定理](chapters/3-12-repeat-lock.md#main) · [最低绕数](chapters/3-12-repeat-escape.md#main)

第 12.237–12.241 节以两个公共角符号区分角平移和空间相移，对固定正幅度的正弦剪切去掉斜率比限制。最后在一条固定组宽指数的子列上计算统一端长的收益。[振幅间隔](chapters/3-12-repeat-bessel.md#main) · [一般定理](chapters/3-12-repeat-minimum.md#main) · [共同位置检验](chapters/3-12-repeat-test.md#main) · [四轮归纳](chapters/3-12-repeat-floor.md#main) · [两条衰减律](chapters/3-12-repeat-rate.md#statement)

第 12.242–12.246 节用同一次筛除控制双谐波剪切，证明单支双零点，计算三块空间相移的余量，并在同一高度窗检验完整谱。[模型](chapters/3-12-dual-rule.md#model) · [单支与双支](chapters/3-12-dual-zero.md#main) · [三次相移](chapters/3-12-dual-three.md#main) · [局部指数](chapters/3-12-dual-rate.md#main) · [未配对的角阶](chapters/3-12-dual-escape.md#same)

第 12.247–12.249 节允许每块单独改变轮廓，在给定振幅和相位差范围内证明变频模型的全谱子列下界。[截尾](chapters/3-12-dual-tail.md#main) · [两支判别](chapters/3-12-dual-inverse.md#main) · [参数盒证书](chapters/3-12-dual-inverse.md#bounds) · [全谱下界](chapters/3-12-dual-floor.md#main)

第 12.250–12.252 节改变读取步长，证明八个余数类的返回在全部充分大的高度窗上具有四次根量级的均方根。[返回与端部](chapters/3-12-dual-cycle.md#main) · [全谱展开](chapters/3-12-dual-poisson.md#formula) · [两条最低频带](chapters/3-12-dual-quarter.md#main)

第 12.253–12.254 节允许各块独立选取三角多项式和慢变多项式，利用第二条频带的两个余数类，把四次根律推广到任意固定采样周期。[余数类的整段分离](chapters/3-12-dual-separation.md#main) · [一般定理](chapters/3-12-dual-period.md#main) · [两个相邻层](chapters/3-12-dual-period.md#small) · [大组宽](chapters/3-12-dual-period.md#large)

第 12.255–12.258 节引入随层增长的新素数周期，在原四次根尺度上控制误差，区分整数频带和移动频带。[模型与定理](chapters/3-12-mobile-rule.md#main) · [截尾](chapters/3-12-mobile-tail.md#main) · [有理频带](chapters/3-12-mobile-rational.md#main) · [两类上界](chapters/3-12-mobile-split.md#main)

第 12.259–12.260 节让两条移动频带读取同一地址，推出振幅临界律及任意逐层强度下的完整计数下界。[倍角配对](chapters/3-12-mobile-pair.md#pair) · [移动能量](chapters/3-12-mobile-pair.md#sum) · [充要判据](chapters/3-12-mobile-threshold.md#main) · [全窗下界](chapters/3-12-mobile-threshold.md#all)

第 12.261–12.262 节同时重整化角阶与组数尺度，证明对数周期极限和一类临界方差的非退化极限区间。[极限函数](chapters/3-12-mobile-limit.md#main) · [非恒定实例](chapters/3-12-mobile-orbit.md#main) · [两个相位](chapters/3-12-mobile-orbit.md#critical)

第 12.263–12.266 节让相邻素数共同决定快周期，分离双素数分母与共享频带，证明四次根下界并构造有符号的跨层收益。[乘积周期](chapters/3-12-shared-rule.md#main) · [频带分类](chapters/3-12-shared-bands.md#main) · [任意振幅](chapters/3-12-shared-floor.md#all) · [负交叉项](chapters/3-12-shared-edge.md#main)

第 12.267–12.270 节按地址奇偶分读新旧筛孔，证明任意对内耦合下的下界，再分别计量角度配对和共享空间频带对完整方差的贡献。[分读下界](chapters/3-12-shared-parity.md#floor) · [角度对照](chapters/3-12-shared-control.md#main) · [共享收益](chapters/3-12-shared-gain.md#main) · [比例界](chapters/3-12-shared-law.md#main)

第 12.271 节允许所有层的平移任意相关，在绕数固定时给出显式的四次根下界。[单块层的存在](chapters/3-12-shared-memory.md#single) · [最低角频率与倍角](chapters/3-12-shared-memory.md#projection)

第 12.272–12.274 节让同一次多重筛除控制读孔周期、绕数和相位，构造两条指定频带同时相消的例子。[模型及定理](chapters/3-12-joint-rule.md#main) · [四层符号](chapters/3-12-joint-chain.md#main) · [普通项的十二次幂](chapters/3-12-joint-columns.md#main)

第 12.275–12.277 节选择两批素数，分别从同一物理块读出奇偶两列的和与差，证明任意平移相关和非自治绕数下的全窗界。[选频](chapters/3-12-joint-probes.md#main) · [投影](chapters/3-12-joint-projection.md#main) · [完整上下界](chapters/3-12-joint-bound.md#main)

第 12.278–12.279 节在原相邻素数分读下，确定移动倍角的早层伙伴，利用其第四空间阶的振幅限制证明原立方阈值不变。[候选表](chapters/3-12-joint-partners.md#list) · [阈值与量级](chapters/3-12-joint-threshold.md#main)

第 12.280–12.282 节让新增素数决定地址类数，允许最近固定个数素数的乘积作周期。把每条检测频带变换到同一位置，用有限 Fourier 变换回收完整下界。[规则](chapters/3-12-growing-rule.md#main) · [代表选择](chapters/3-12-growing-position.md#product) · [整数频带](chapters/3-12-growing-floor.md#main)

第 12.283–12.285 节比较全异绕数与按连续筛除深度分组的量级，给出低频控制和离散极限。[平坦能量](chapters/3-12-growing-flat.md#main) · [前缀误差](chapters/3-12-growing-depth.md#main) · [深度原子](chapters/3-12-growing-atoms.md#main)

第 12.286–12.289 节计算相邻层匹配深度的共同相位收益，证明置换打乱的代价和方差降幅的最小对数周期。[独立基准](chapters/3-12-growing-baseline.md#main) · [收益](chapters/3-12-growing-reuse.md#main) · [置换](chapters/3-12-growing-permutation.md#main) · [最小周期](chapters/3-12-growing-profile.md#main)

第 12.290–12.293 节令记忆长度也随筛层增长，用一维线性筛选择同频代表，估计全部周期因子的代价。[模型与指数界](chapters/3-12-long-memory-rule.md#main) · [共同分母](chapters/3-12-long-memory-bands.md#gcd) · [筛选](chapters/3-12-long-memory-sift.md#main) · [合计竞争](chapters/3-12-long-memory-cost.md#main)

第 12.294–12.295 节证明 $\alpha\ge1/3$ 时有与记忆长度无关的正下界。[宽度相位](chapters/3-12-long-memory-width.md#main) · [临界斜率](chapters/3-12-long-memory-critical.md#main)

第 12.296–12.300 节构造共用筛孔的相邻配对与连续长链，计算平移收益和末层的低频代价。[两层标签](chapters/3-12-long-memory-pair.md#main) · [六组频率](chapters/3-12-long-memory-transfer.md#main) · [交叉项](chapters/3-12-long-memory-gain.md#main) · [相对降幅](chapters/3-12-long-memory-profile.md#mean) · [长链](chapters/3-12-long-memory-chain.md#main)

第 12.301–12.304 节提出低频条件，证明逐次接力的算术限制，构造奇偶交错的两条长链。[模型](chapters/3-12-cross-chain-rule.md#model) · [路径](chapters/3-12-cross-chain-paths.md#main) · [日程](chapters/3-12-cross-chain-schedule.md#map) · [末层接力](chapters/3-12-cross-chain-bridge.md#main)

第 12.305–12.306 节控制随段移动的频率并计算交叉耦合的完整方差收益。[完整求和](chapters/3-12-cross-chain-sum.md#main) · [对数均值](chapters/3-12-cross-chain-mean.md#main)

第 12.307–12.311 节由低频能量推出绕数的集中性，估计所有后层合计的抵消能力，给出四次根下界与原权重问题。[双重正平均](chapters/3-12-cross-chain-mass.md#fejer) · [检测](chapters/3-12-cross-chain-test.md#main) · [光滑核](chapters/3-12-cross-chain-kernel.md#main) · [下界](chapters/3-12-cross-chain-floor.md#finish) · [临界条件](chapters/3-12-cross-chain-edge.md#endpoint)

第 12.312–12.314 节提出临界权重的高度分布定理，构造真实的单阶集中并算出它在完整谱中的位置。[定理](chapters/3-12-critical-rule.md#main) · [七孔表](chapters/3-12-critical-focus.md#main) · [移动层](chapters/3-12-critical-transfer.md#main)

第 12.315–12.317 节用相位圆的二进细分控制所有尺度，并证明单个高角阶在固定正频带内的衰减。[分箱](chapters/3-12-critical-labels.md#main) · [跨尺度和](chapters/3-12-critical-scale.md#main) · [固定频带](chapters/3-12-critical-band.md#main)

第 12.318–12.323 节固定后层，合计它对所有早层的抵消能力，给出完整方差的例外比例和短区间结论。[检测](chapters/3-12-critical-test.md#main) · [密箱](chapters/3-12-critical-dense.md#main) · [疏箱](chapters/3-12-critical-grid.md#main) · [历史因子](chapters/3-12-critical-sparse.md#main) · [比例界](chapters/3-12-critical-density.md#density) · [短区间](chapters/3-12-critical-limit.md#main)

第 12.324–12.329 节固定目标和高度窗，检测同一位置上的倍角，用正核与两档分箱限制单块负贡献。[主定理](chapters/3-12-sync-rule.md#main) · [倍角](chapters/3-12-sync-moment.md#main) · [检测](chapters/3-12-sync-test.md#main) · [整除](chapters/3-12-sync-divisors.md#main) · [截峰](chapters/3-12-sync-mask.md#main) · [分箱](chapters/3-12-sync-block.md#main)

第 12.330–12.332 节按共同素因子归组，证明逐窗下界并估计假想突破需要的能量。[尺度数](chapters/3-12-sync-scale.md#main) · [合计](chapters/3-12-sync-floor.md#main) · [能量](chapters/3-12-sync-energy.md#main)

第 12.333–12.337 节构造整窗同步抵消，给出第一对指定投影的记忆门槛。[抽样](chapters/3-12-sync-table.md#main) · [无穷尾](chapters/3-12-sync-budget.md#main) · [构造](chapters/3-12-sync-construction.md#main) · [旧筛孔](chapters/3-12-sync-limits.md#main) · [投影门槛](chapters/3-12-sync-threshold.md#main)

第 12.338 节用整窗合并前总能量控制较远的后层，去掉共同因子个数的限制。[整窗总量判据](chapters/3-12-sync-total.md#main) · [突破的必要代价](chapters/3-12-sync-total.md#necessary)

第 12.339–12.341 节检查旧构造在同频合并后留下的邻阶，提出递归接力问题。[整数条件](chapters/3-12-relay-resonance.md#main) · [原表的下界](chapters/3-12-relay-original.md#main) · [接力定理](chapters/3-12-relay-rule.md#main)

第 12.342–12.346 节构造嵌套接收表，逐链回收旧邻阶，同时追踪所有倍角与末节点的能量。[能量](chapters/3-12-relay-energy.md#main) · [日程](chapters/3-12-relay-schedule.md#main) · [固定表](chapters/3-12-relay-samples.md#main) · [逐链相消](chapters/3-12-relay-telescope.md#main) · [末节点](chapters/3-12-relay-terminal.md#main)

第 12.347–12.353 节对任意接力规则移动检测频率，补回零阶并控制负贡献，给出逐窗定量界及去掉损失的条件。[移动投影](chapters/3-12-relay-packet.md#main) · [非负核](chapters/3-12-relay-positive.md#main) · [密箱](chapters/3-12-relay-guard.md#main) · [疏箱](chapters/3-12-relay-mask.md#main) · [通用下界](chapters/3-12-relay-lower.md#main) · [调和和判据](chapters/3-12-relay-harmonic.md#main) · [待解范围](chapters/3-12-relay-limits.md#main)

第 12.354–12.358 节构造能错开中心的接收层。[两种接法](chapters/3-12-offcenter-rule.md#main) · [有限相位](chapters/3-12-offcenter-table.md#main) · [原权重](chapters/3-12-offcenter-energy.md#main) · [余数类](chapters/3-12-offcenter-class.md#main) · [单条波](chapters/3-12-offcenter-single.md#main)

第 12.359–12.361 节用频率分子的筛法限制任意非整倍数增补。[逐块振幅](chapters/3-12-offcenter-budget.md#main) · [下界筛](chapters/3-12-offcenter-sieve.md#main) · [剩余方差](chapters/3-12-offcenter-lower.md#energy)

第 12.362–12.366 节允许重排全表，研究共同频率的连通性及多尺度代价。[中心分量](chapters/3-12-offcenter-graph.md#main) · [移除集](chapters/3-12-offcenter-mask.md#main) · [净贡献反例](chapters/3-12-offcenter-event.md#main) · [必要条件](chapters/3-12-offcenter-scales.md#main) · [交叉振幅](chapters/3-12-offcenter-scales.md#cut) · [结论](chapters/3-12-offcenter-limits.md#main)

第 12.367–12.369 节让整倍数与非整倍数共同生成频率网络。[完整谱定理](chapters/3-12-mixed-network-rule.md#main) · [Selberg 权重](chapters/3-12-mixed-network-weights.md#main) · [极限常数](chapters/3-12-mixed-network-constant.md#main)

第 12.370–12.374 节把权重放入同一张返回表，计算完整方差。[筛层安排](chapters/3-12-mixed-network-schedule.md#main) · [相遇条件](chapters/3-12-mixed-network-envelope.md#main) · [舍入与尾部](chapters/3-12-mixed-network-noise.md#main) · [整数峰](chapters/3-12-mixed-network-peaks.md#main) · [完整求和](chapters/3-12-mixed-network-total.md#main)

第 12.375–12.376 节检验交叠支路的贡献和相位宽度的限制。[删项与重新优化](chapters/3-12-mixed-network-diamond.md#main) · [宽度上限和方差下界](chapters/3-12-mixed-network-width.md#main)

第 12.377–12.379 节研究一般混合网络内两侧频率的必要抵消量。[跨分母代价](chapters/3-12-mixed-network-cut.md#main) · [连续权重](chapters/3-12-mixed-network-flow.md#main) · [串联判据](chapters/3-12-mixed-network-resistance.md#main)

第 12.380–12.382 节允许每条支路各自分配相位区间。[宽度与平移](chapters/3-12-mixed-network-shifts.md#main) · [非零 Fourier 矩](chapters/3-12-mixed-network-comb.md#main) · [结论与分段判据](chapters/3-12-mixed-network-limits.md#main)

第 12.383–12.384 节在所有交点合并后估计中心振幅的代价。[三次方下界](chapters/3-12-shared-grid-rule.md#main) · [角度集中](chapters/3-12-shared-grid-cost.md#main)

第 12.385–12.389 节将多段相位分布放入非嵌套周期。[公因子与复制](chapters/3-12-shared-grid-pair.md#main) · [层距安排](chapters/3-12-shared-grid-schedule.md#main) · [回路最优权重](chapters/3-12-shared-grid-weights.md#main) · [列分类](chapters/3-12-shared-grid-table.md#main) · [原权重预算](chapters/3-12-shared-grid-budget.md#main)

第 12.390–12.392 节从频率段过渡到完整谱。[完整方差](chapters/3-12-shared-grid-total.md#main) · [达到下界](chapters/3-12-shared-grid-sharp.md#main) · [远层重排的比较](chapters/3-12-shared-grid-compare.md#main)

第 12.393–12.396 节用平移筛选稠密网络的分母。[两点平移](chapters/3-12-shared-grid-filter.md#main) · [素因子判据](chapters/3-12-shared-grid-cover.md#main) · [必要的素数个数](chapters/3-12-shared-grid-dense.md#main) · [最小支撑](chapters/3-12-shared-grid-dense.md#optimal) · [结论与后续](chapters/3-12-shared-grid-limits.md#main)

第 12.397–12.401 节按实际偏移的同频合并能量研究近似消零。[加权残差](chapters/3-12-actual-frequency-rule.md#main) · [必要代价](chapters/3-12-actual-frequency-cost.md#main) · [约束舍入](chapters/3-12-actual-frequency-rounding.md#main) · [去掉强偏移](chapters/3-12-actual-frequency-tail.md#main) · [差集秩下界](chapters/3-12-actual-frequency-rank.md#main)

第 12.402–12.405 节设计由新素数分母驱动的稠密返回。[层距与分母](chapters/3-12-actual-frequency-plan.md#main) · [两点筛选](chapters/3-12-actual-frequency-sieve.md#main) · [实际相位表](chapters/3-12-actual-frequency-table.md#main) · [整段反相](chapters/3-12-actual-frequency-waves.md#main)

第 12.406–12.408 节核算完整谱并比较两种精度。[完整方差](chapters/3-12-actual-frequency-total.md#main) · [指数差距](chapters/3-12-actual-frequency-exact.md#main) · [两点最小残差](chapters/3-12-actual-frequency-window.md#main)

第 12.409–12.412 节研究抵抗少数平移所需的算术结构。[整数关系](chapters/3-12-actual-frequency-relation.md#main) · [同余选择](chapters/3-12-actual-frequency-crt.md#main) · [连续偏移](chapters/3-12-actual-frequency-hard.md#main) · [结论与后续](chapters/3-12-actual-frequency-limits.md#main)

第 12.413–12.416 节让同一批整数端接收邻波和中心。[主定理](chapters/3-12-difference-network-rule.md#main) · [共享筛孔](chapters/3-12-difference-network-schedule.md#main) · [整数关系](chapters/3-12-difference-network-relation.md#main) · [返回表](chapters/3-12-difference-network-table.md#main)

第 12.417–12.420 节从实际列读数计算平移残差和完整方差。[逐块预算](chapters/3-12-difference-network-budget.md#main) · [合并公式](chapters/3-12-difference-network-coupling.md#main) · [三角权](chapters/3-12-difference-network-resistance.md#main) · [完整谱](chapters/3-12-difference-network-total.md#main)

第 12.421–12.423 节给出两个适用于更一般相位表的必要条件。[列质量与中心代价](chapters/3-12-difference-network-floor.md#main) · [缩窗后的必要残差](chapters/3-12-difference-network-window.md#main) · [下一步](chapters/3-12-difference-network-limits.md#next)

第 12.424–12.427 节让更多列同时参加中心和旁瓣的递归合并。[主定理](chapters/3-12-recursive-lobes-rule.md#main) · [层距](chapters/3-12-recursive-lobes-grid.md#main) · [非负乘积](chapters/3-12-recursive-lobes-product.md#main) · [实际列角](chapters/3-12-recursive-lobes-table.md#main)

第 12.428–12.431 节用两次树随机化控制全部角阶，计算第一阶整段的渐近常数。[抽样](chapters/3-12-recursive-lobes-sampling.md#main) · [两个求和范围](chapters/3-12-recursive-lobes-energy.md#main) · [原权重](chapters/3-12-recursive-lobes-budget.md#main) · [第一频段](chapters/3-12-recursive-lobes-band.md#main)

第 12.432–12.436 节证明完整谱的匹配上下界和两个不同的算术限制。[完整方差](chapters/3-12-recursive-lobes-upper.md#main) · [其他空间模](chapters/3-12-recursive-lobes-lower.md#main) · [跨块相关](chapters/3-12-recursive-lobes-trade.md#main) · [旧相位下界](chapters/3-12-recursive-lobes-old.md#main) · [新接收端](chapters/3-12-recursive-lobes-limits.md#next)

第 12.437–12.440 节让新增筛孔扩大周期，让原有分母和频率比留在新层。[主结论](chapters/3-12-shared-denominator-rule.md#main) · [日程与均匀分列](chapters/3-12-shared-denominator-grid.md#main) · [逐块原权重](chapters/3-12-shared-denominator-budget.md#main) · [实际读数](chapters/3-12-shared-denominator-spectrum.md#main)

第 12.441–12.444 节研究旧检测区的衰减和其他频带的代价。[三叉平移](chapters/3-12-shared-denominator-recursion.md#main) · [逐点方差](chapters/3-12-shared-denominator-cone.md#main) · [任意平移的限制](chapters/3-12-shared-denominator-fejer.md#main) · [三倍位置的窄峰](chapters/3-12-shared-denominator-total.md#main)

第 12.445–12.447 节允许逐列响应，给出新增接收质量的必要下界。[正测度](chapters/3-12-shared-denominator-mass.md#main) · [多尺度检验](chapters/3-12-shared-denominator-cost.md#main) · [份数和后续问题](chapters/3-12-shared-denominator-limits.md#main)

第 12.448–12.451 节由同一份筛除记录分配尺度，并在保持原权重的同时保护第一阶。[主结论](chapters/3-12-column-scales-rule.md#main) · [分配规则](chapters/3-12-column-scales-grid.md#main) · [逐格预算](chapters/3-12-column-scales-budget.md#main) · [配对保护](chapters/3-12-column-scales-first.md#main)

第 12.452–12.454 节把负交叉项、随机平移的代价和确定性的振幅压低分开。[连续和二进覆盖](chapters/3-12-column-scales-response.md#main) · [低阶回升](chapters/3-12-column-scales-variance.md#main) · [多个区间](chapters/3-12-column-scales-deterministic.md#main)

第 12.455–12.457 节对任意逐列响应给出线性质量门槛。[斜率正核](chapters/3-12-column-scales-kernel.md#main) · [整倍数行](chapters/3-12-column-scales-remove.md#main) · [完整谱下界](chapters/3-12-column-scales-bound.md#main)

第 12.458–12.462 节求解旧投影的正测度放松问题，并把补偿放到新筛孔上。[连续密度](chapters/3-12-column-scales-relax.md#main) · [最小能量](chapters/3-12-column-scales-tail.md#main) · [独立排入真实列](chapters/3-12-column-scales-round.md#main) · [非倍数角阶](chapters/3-12-column-scales-leak.md#main) · [待解问题](chapters/3-12-column-scales-limits.md#main)

第 12.463–12.467 节由共同筛除记录给整组根分配分位层，比较包内与跨包相关。[主定理](chapters/3-12-root-strata-rule.md#main) · [所有根的共同周期](chapters/3-12-root-strata-lift.md#main) · [分层精度](chapters/3-12-root-strata-sample.md#main) · [非倍数阶](chapters/3-12-root-strata-leak.md#main) · [独立包簇](chapters/3-12-root-strata-cluster.md#main)

第 12.468–12.471 节由逐块原权重估计能够接近旧角的新增质量，允许任意活动列掩码。[双正核](chapters/3-12-root-strata-kernel.md#main) · [粗带覆盖](chapters/3-12-root-strata-cover.md#main) · [空间轴](chapters/3-12-root-strata-axis.md#main) · [细带分层](chapters/3-12-root-strata-split.md#main)

第 12.472–12.474 节保留旧表，允许最多 $d$ 个同分母后层，证明 $V_*\gg S/(1+d^2)$。[联合删带](chapters/3-12-root-strata-test.md#main) · [完整谱与新增角阶](chapters/3-12-root-strata-bound.md#main) · [逼近连续密度的代价](chapters/3-12-root-strata-limits.md#main)

第 12.475–12.479 节让后层数和旧表规模同时增长，区分局部负相关与目标倍角的质量下界。[主结论](chapters/3-12-growth-exponent-rule.md#main) · [增长日程](chapters/3-12-growth-exponent-grid.md#main) · [三叉负相关](chapters/3-12-growth-exponent-negative.md#main) · [未命中的波](chapters/3-12-growth-exponent-fixed.md#main) · [重做整数端](chapters/3-12-growth-exponent-target.md#main)

第 12.480–12.483 节保留物理周期中的分数空间指标，按等质量原子计算正核的对角项。[双坐标提升](chapters/3-12-growth-exponent-lift.md#main) · [可接近质量](chapters/3-12-growth-exponent-near.md#main) · [反向斜率](chapters/3-12-growth-exponent-kernel.md#main) · [移位计数](chapters/3-12-growth-exponent-shift.md#main)

第 12.484–12.486 节按局部点数选择测试尺度，证明指定锥的下界并检验 $\beta=1/2$ 附近的慢变化。[局部选点](chapters/3-12-growth-exponent-peak.md#main) · [全部尺度合并](chapters/3-12-growth-exponent-bound.md#main) · [端点附近](chapters/3-12-growth-exponent-limits.md#main)

第 12.487–12.490 节允许整数端总量增长，在物理块内合并所有可用绕数的预算，用一张角窗覆盖后层。[主结论](chapters/3-12-integer-growth-rule.md#main) · [奇数指标](chapters/3-12-integer-growth-grid.md#main) · [共同角网格](chapters/3-12-integer-growth-lift.md#main) · [角带覆盖](chapters/3-12-integer-growth-cover.md#main)

第 12.491–12.493 节给出单中心的三次下界及任意目标相位的两阶空间检验。[第三倍角](chapters/3-12-integer-growth-cost.md#main) · [变化目标](chapters/3-12-integer-growth-moving.md#main) · [三叉复制支路](chapters/3-12-integer-growth-legacy.md#main)

第 12.494–12.498 节用两个方向的列角逐组校正倍角，计算完整谱的首项，并与旧日程合用。[列角](chapters/3-12-integer-growth-packet.md#main) · [逐块原权重](chapters/3-12-integer-growth-budget.md#main) · [整条射线](chapters/3-12-integer-growth-ray.md#main) · [完整代价](chapters/3-12-integer-growth-full.md#main) · [联合日程与开放问题](chapters/3-12-integer-growth-limits.md#main)

第 12.499–12.502 节区分冻结整数表和两端共同演化，构造同一接收端的双空间模返回。[结论](chapters/3-12-joint-modes-rule.md#main) · [旧表下界](chapters/3-12-joint-modes-fixed.md#main) · [相对偏移](chapters/3-12-joint-modes-grid.md#main) · [四类联合表](chapters/3-12-joint-modes-table.md#main)

第 12.503–12.507 节合计邻带与分数空间模的代价，把第一、第三倍角的配对推广到全部倍角邻带。[预算](chapters/3-12-joint-modes-budget.md#main) · [中心与邻带](chapters/3-12-joint-modes-bands.md#main) · [分数模](chapters/3-12-joint-modes-fraction.md#main) · [两种精度](chapters/3-12-joint-modes-balance.md#main) · [成对分配](chapters/3-12-joint-modes-ladder.md#main)

第 12.508–12.511 节从不同早层观测完整计数，在任意重排下检验接收位置和总列质量。[两个奇偶条件](chapters/3-12-joint-modes-early.md#main) · [提前观测下界](chapters/3-12-joint-modes-guard.md#main) · [地址分离与必要质量](chapters/3-12-joint-modes-mass.md#main) · [移动接收端](chapters/3-12-joint-modes-limits.md#main)

第 12.512–12.515 节让不同接收端跟随不同早层，逐项核对共有筛孔、物理地址与同频条件。[主结论](chapters/3-12-moving-receivers-rule.md#main) · [共同指标](chapters/3-12-moving-receivers-match.md#main) · [日程](chapters/3-12-moving-receivers-grid.md#main) · [条件振幅](chapters/3-12-moving-receivers-table.md#main)

第 12.516–12.518 节在保持单块分布时比较完整方差，再估计既有抽样涨落能进入共同投影的部分。[原权重](chapters/3-12-moving-receivers-budget.md#main) · [交叉项](chapters/3-12-moving-receivers-energy.md#main) · [共同投影的容量](chapters/3-12-moving-receivers-thin.md#main)

第 12.519–12.523 节按实际层距合计原权重，用多张空间窗检测同一个早层，给出任意后层网络的必要条件。[位置加权](chapters/3-12-moving-receivers-weight.md#main) · [统一角窗](chapters/3-12-moving-receivers-cover.md#main) · [多窗下界](chapters/3-12-moving-receivers-guard.md#main) · [分母尺度](chapters/3-12-moving-receivers-scales.md#main) · [下一步](chapters/3-12-moving-receivers-limits.md#main)

第 12.524–12.527 节让整数比处理中心，奇分母递归接走已有旁瓣。[主结论](chapters/3-12-odd-scale-rule.md#main) · [层距与分母](chapters/3-12-odd-scale-plan.md#main) · [偏移选择](chapters/3-12-odd-scale-crt.md#main) · [物理块数与相位](chapters/3-12-odd-scale-table.md#main)

第 12.528–12.531 节在原权重下计算所有整数空间行与分数行，再考察多个分母共用素因子的影响。[误差](chapters/3-12-odd-scale-budget.md#main) · [整数谱](chapters/3-12-odd-scale-integer.md#main) · [分数谱](chapters/3-12-odd-scale-fraction.md#main) · [两点平移](chapters/3-12-odd-scale-filter.md#main)

第 12.532–12.535 节去掉早层绕数限制，构造多角阶和多空间行的联合检验，推广到任意高度窗。[实际网格](chapters/3-12-odd-scale-grid.md#main) · [角窗](chapters/3-12-odd-scale-mask.md#main) · [双 Fejér 下界](chapters/3-12-odd-scale-positive.md#main) · [对数幂记忆与下一步](chapters/3-12-odd-scale-limits.md#main)

第 12.536–12.540 节求非倍数角阶的最小原权重，给出由筛除重数和费用控制的确定配对。[主结论](chapters/3-12-root-order-rule.md#main) · [整包与位置](chapters/3-12-root-order-bundle.md#main) · [对数下界](chapters/3-12-root-order-lower.md#main) · [递归分根](chapters/3-12-root-order-tree.md#main) · [上界与条件均值](chapters/3-12-root-order-budget.md#main)

第 12.541–12.543 节把短表和十一张长表放回实际层位，计算同一批原始涨落的去向。[实际分列](chapters/3-12-root-order-sieve.md#main) · [地址及尾项](chapters/3-12-root-order-address.md#main) · [平移乘子](chapters/3-12-root-order-return.md#main)

第 12.544–12.548 节保留指定旧列，放开新根的排序、位置和跨块关联，对合并后的分数谱作下界。[公共网格](chapters/3-12-root-order-lift.md#main) · [旧角带](chapters/3-12-root-order-trim.md#main) · [局部计数](chapters/3-12-root-order-cover.md#main) · [共同锥下界](chapters/3-12-root-order-floor.md#main) · [适用范围与下一步](chapters/3-12-root-order-limits.md#main)

第 12.549–12.553 节从第一张表起，用筛除记录决定扇区分组、载频根、基础角与物理列。[主结论](chapters/3-12-sector-joint-rule.md#main) · [标签](chapters/3-12-sector-joint-plan.md#main) · [返回规则](chapters/3-12-sector-joint-table.md#main) · [联合配位](chapters/3-12-sector-joint-place.md#main) · [原权重](chapters/3-12-sector-joint-budget.md#main)

第 12.554–12.558 节由连续扇区上的计数偏差求空间权重，再以真实高度窗计算方差。[分色变换](chapters/3-12-sector-joint-spectrum.md#main) · [弧段恒等式](chapters/3-12-sector-joint-arc.md#main) · [地址上界](chapters/3-12-sector-joint-address.md#main) · [角阶段下界](chapters/3-12-sector-joint-variance.md#main) · [整数补偿](chapters/3-12-sector-joint-integer.md#main)

第 12.559–12.564 节在异色独立抽样时给出同阶上下界，再讨论异色相关时的限制。[完整谱](chapters/3-12-sector-joint-balance.md#main) · [任意划分](chapters/3-12-sector-joint-optimal.md#main) · [同一批标签](chapters/3-12-sector-joint-geometry.md#main) · [逐点加权](chapters/3-12-sector-joint-kernel.md#main) · [两尺度聚集](chapters/3-12-sector-joint-crowd.md#main) · [下一步](chapters/3-12-sector-joint-limits.md#main)

## 核心命题之间的依赖

| 从已建立的事实出发 | 能推出的结论 | 继续前进所需的证据 |
|---|---|---|
| 有限筛 AND、素因子存在、CRT | 自然平方窗、逐坐标极限词、整轮两点乘积 | 增长窗的次序与自然相位须单独估计 |
| 二次映射的符号编码、不动点方程、区间与返回估计 | 三点轨道实现极限词，部分周期词和有限前缀可实现；指定参数区间内的返回上界限制了追踪范围 | 在不给未来素数的条件下确定参数或函数更新律 |
| 显式层映射与均匀提升 | 历史计数、相关公式、带明示测度的统计结论 | 指定起点的偏差界，或能否建立因子的反例 |
| Hénon 四盒与两步相位编码 | 在选定子系统上保留二元语言与熵，逐词恢复投影周期计数 | 几何权重的重复、筛层与返回规则的对应须另外证明 |
| 完整筛轮的质量缺口与常数直线 | 在绝对收敛半平面按筛层恢复欧拉乘积 | 构造独立的零点算子，说明自伴域、解析延拓与重数 |
| 带内积的跨层线性算子 | 精确有限时间奇异值、窗口压缩与失去次序的反例 | 控制自然窗谱随层数及窗长增长，验证对目标观测的分辨率 |
| 两层点对极限、位置导数与交换返回 | 有紧预解式的自伴算子、可见谱点与局部聚集障碍 | 从筛层推导能改变高频主项的耦合，检验局部计数与重复权重 |
| 共端点三点计数、兼容平移与分行读数 | 典型单位窗对数上界、计数波动与返回近配对 | 检验共享素数因子造成的跨距离抵消，区分固定整数起点和整轮平均 |
| 共享孔位、重复命中与逐层方差分解 | 大素数互斥读法的局部极限、全层读法的反集中与后段平均方差首项 | 求前段预测值的方差，控制全层读法在固定整数起点的其他谐波 |
| 原点命中字、成对速度与平方根相位 | 固定算子的双向偏差、相邻配对的统一障碍、反复入窗的参数集维数 | 判定原参数沿 $15^m$ 是否无穷多次补位 |
| 多重筛除、共孔距离图与倒速度算子 | 连通性、两项计数、无周期的双向偏差与全层中识别两条素数链的判据 | 由谱线交汇信号反推原筛的孔位 |
| 速度通道交换、扭角与两段传递 | 共孔位置反演、平均计数的对数余项、单次计数的方差及标记谐波 | 跟踪确定性旋转后的新共振及其计数下界 |
| 移动跳点、分层角格与仿射置换 | 单个算子的四次根乘对数上界、固定相位消失与带标记的孔位反演 | 比较直接余类、四重命中与计数反馈的误差 |
| 前缀均方下界、交汇位和成对反馈 | 典型孔位的四次根障碍、原点逐位编码的模三共振、指定高度的改进 | 对原点固定连续素数对的交汇规则估计全谱，检验能否在全部高度产生跨段补偿 |
| 角格面积、临界相关核与优先舍入 | 纯筛孔的长窗极限、成对反馈在立方间隔上的对数平均界 | 任意平移的矩形窗能否保持对数界，能否同时压低平方根窗口内的逐点振荡 |
| 共享交汇、两组距离矩与方向选择 | 两位历史的唯一共同改进、远距复用的限制、有限与连续最优规则 | 比较沿位置和沿角格共享的共同结构 |
| 位置配对的两层修正、孤立响应及有条件的正态近似 | 临界核恒等式、平衡表的分类与增长分组的四次根障碍 | 考察共享轨迹上的角格如何随位置移动 |
| 保面积剪切、距离矩乘积与任意角格的组合估计 | 一类非自治日程的最优共同降幅、受限跨度下的四次根障碍 | 检验同一轨迹在一个位置块内多次返回的影响 |
| 筛轮反射、三通道接合、角格前缀 | 同密度驱动可改变反演对称性，固定跨度的重复返回仍有四次根障碍 | 区分单行均匀与给定所有旧位后的均匀 |
| 四重交汇复用、邻格借位、层组条件均匀 | 负交叉项可同时压低两个方差首项，局部有界层组仍有四次根下界 | 检查各行错开借位且无共同分组的规则 |
| 错开复用、角路径首次分岔、深层截断 | 每种延迟可有负贡献，独立源位向局部奇格传播仍有四次根下界 | 改变角格作用范围或允许回到源格 |
| 非局部保面积返回、折叠重数与响应行数 | 远处的孤立响应可以相消，两步 Hénon 返回仍保留四次根波动 | 增加相遇机会并检验符号与幅度，另行检验自然原点 |
| 细分速度组、连续角度与成对反号 | 跨块净抵消、第一谐波的必要条件、有界绕数下界 | 寻找能同时消去早期组第一谐波和对应高度频率的返回规则 |
| 多重筛除、无界绕数、二次踢动与角度读出 | 六组极值、筛轮的低阶消去与高阶增强、无伙伴第一谐波下界 | 减少没有伙伴的第一谐波，同时控制所有移动频段的能量 |
| 同阶标号重数、门槛曲率与长链共振 | 方差下界、单链降幅与全谱方差的首项 | 增加重复次数，同时在正比例的晚期包上检查真实高度内积 |
| 逐位剪切、近邻同频和端部平滑 | 消去全谱均方根的对数因子，给出四次根下界的适用范围 | 在组数与 $\sqrt R$ 同阶的块上同时耦合绕数、二次踢动与高度相位 |
| 非单调绕数、二次踢动与乘积频率 | 全谱方差的首项可下降，倍角关系仍给出四次根下界 | 让角度在驻相区间内变化，重新估计振幅和端部误差 |
| 驻相区间内的往返剪切 | 局部倍角失效，零阶波使固定幅度模型的均方根升至平方根 | 研究非周期相位，检验空间频率与门槛斜率的相遇 |
| 变频剪切与能量转移 | 相邻两阶可以同步，连续 $D$ 个单层且斜率比小于 $2^{D/2}$ 时有全谱下界 | 比较低阶相消与完整计数下界 |
| 重复层的内部耦合 | 四块能消去前三组主项，固定正幅度的单正弦剪切仍有全谱子列下界 | 比较角平移与整体空间平移的余量 |
| 双谐波剪切 | 三个指定角阶可低于四次根，八类读法的完整计数恰达四次根 | 逐块改变采样波形，检验第二带 |
| 固定周期采样 | 第一谐波不退化等条件下，第二带单独给出完整计数的四次根下界 | 跟踪采样周期随筛层增长时的常数与移动频带 |
| 新素数周期采样 | $\epsilon_r=O(M_r^{-3})$ 恰好守住四次根量级，临界归一化方差可以有非退化极限区间 | 相邻层同时读新旧两个筛孔，区分独有与共享频带 |
| 相邻层共享筛孔 | 共享频带可持续相消，但固定奇偶绕数时允许任意平移记忆仍有四次根下界 | 同时放开绕数与跨层平移，检查最低角频率与倍角的伙伴 |
| 绕数与平移联合变化 | 基频和倍角可以同时跨层相消，两批素数读出的和与差仍保证完整四次根下界 | 让块内地址类数随筛层增长，检查能被单独检出的能量占比 |
| 地址类数随筛层增长 | 原筛序能压低低频，共用相位可产生持续负相关。读最近固定个数的素数仍有四次根下界 | 让保留的筛孔个数也增长，检验余数代表的密度与整数频带的损失 |

**选读专题。** 若要进一步研究真素数对，可固定筛深和窗长，计算模 3 分支有符号差在整轮平移下的均方，再与自然平方窗中的读数比较。它是跨篇的一个具体应用，各章的基本定律可以独立阅读。[第五章的同端点公式](chapters/2-5-exclusive-pair-history.md#mod3-endpoint) · [第十章的投影与平移](chapters/3-10-spectral-model.md#mod3-projection)
