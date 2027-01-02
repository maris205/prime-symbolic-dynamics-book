# 素数筛的符号动力学

**从筛词的算术结构到自治与非自治动力系统，再到谱分析**  
中文数学专著 · 三篇十二章 · 初稿于 2026 年 11 月 25 日，本版更新于 2027 年 1 月 2 日

**[打开全书路线图](roadmap.html)**　选择章节查看问题和结论，按节号或关键词查正文。研究前沿页可切换扇区分色、十二份平移、奇分母接收、移动接收端等十二项实验。在本地用浏览器打开书库根目录的 <code>roadmap.html</code>，无需启动服务。页脚可切换同目录正文和 GitHub 排版。GitHub 仓库里的 HTML 链接显示源文件，下载后打开即可交互。

更新大纲或章节后运行 <code>python tools/build_roadmap.py</code> 重建，追加 <code>--check</code> 可核对现有页面。脚本按篇章编号扫描正文，章节导读单独维护在 [roadmap_content.json](tools/roadmap_content.json)。

为什么同一套筛有极简单的极限词 $RLR^\infty$，却能在越来越长的窗口中读出真正的素数？第一篇直接在整数上写出筛词，用移位比较字母、间隙和有限词的出现次数。第二篇沿用这些词作观测，问一条轨道能实现哪些词，以及加入下一道筛以后，应当怎样改变演化规则。第三篇把这些观测写成算子，研究其谱能分辨哪些素数分布信息。

**贯穿全书的长期目标是希尔伯特–波利亚（Hilbert–Pólya）猜想。** 从一维二次映射升到保面积 Hénon 映射，目的是在可逆动力学中研究符号、闭轨道与算子谱的关系。书中分别检验保面积、等熵、逐词实现和周期重数，再问同一组轨道能否给出素数幂的迹公式。目标算子及其与全部非平凡零点的对应仍待构造。[升维与实际素数窗口](chapters/2-6-henon-lift.md) · [同词同周期的乘子反例](chapters/3-12-henon-periodic-trace.md#multiplier) · [筛层与自伴权重](chapters/3-12-sieve-euler-trace.md)

**加一道筛，哪条 Hénon 轨道扩张得更快？** 固定模 $3,5$ 的旧筛，按邻对改变参数，取 $u=1$。每次单独加入奇素数 $p\nmid15$，从第零格读 $A$ 的轨道仅在 $p=19,23$ 时扩张较慢。证明用旧轮的局部词计算新轮乘子差，再用模 $30$ 的八个剩余类覆盖无限尾部。[筛孔与日程](chapters/2-6-henon-sieve.md) · [相位反演](chapters/3-12-henon-phase-recovery.md#decode) · [局部更新](chapters/3-12-henon-local.md) · [全素数判号](chapters/3-12-henon-residue.md#fifteen) · [复算](chapters/3-11-henon-sieve.md#classification)

**把新轮继续用作旧轮，扩张率怎样变化？** 相位在单位圆上满足 $E_{Mp}(x)=E_M(x)E_M(px)$。按平均间距缩放后，整轮相位功率谱弱收敛到柯西分布。两个扩张率的共同部分与允许词熵有相同的首阶更新倍率，两者之差则有更快的衰减上界。沿真实整数轴，间隙要按左端素数的序号交替计数。[相位递推](chapters/2-6-primorial-phase.md) · [极限谱](chapters/3-10-primorial-spectrum.md) · [单步扩张率](chapters/3-12-primorial-multipliers.md#one-step) · [真实间隙](chapters/3-12-natural-henon-gaps.md) · [图和复算](chapters/3-11-primorial-checks.md)

**两相位的差能否重新归一化？** 在完整筛轮上均匀移动窗口，单个孤立幸存点只留下窗端项。设幸存密度为 $\rho$，读 $H$ 个奇数格。$H\rho^2$ 趋于正的有限值时，窗口的对数扩张差有非高斯跳跃极限。只加下一个素数，同一起点两层的极限读数为 $(Y,SY)$，其中 $S$ 为独立公平符号。两读数零相关，平方却完全相同。[直接归一化乘子差](chapters/3-12-next-prime-limit.md#scope) · [单步主定理](chapters/3-12-next-prime-limit.md#step) · [三种窗长](chapters/3-12-low-frequency.md#scales) · [固定点与扰动谱](chapters/2-6-phase-fixed-points.md) · [跨层的平方相关](chapters/3-12-mark-spectrum.md#squares) · [区间证书和实验](chapters/3-11-pair-scaling.md)

**连续加入许多道素数筛，哪些量会留下来？** 沿一小批相邻层，符号渐近独立而幅度共享。用同一批读数归一化，累积路径趋于布朗运动。按筛深比的对数计时，统一窗口入口后，每个删点会翻转其右侧的点对符号。极限生成元给出一个能算清谱型的自伴算子。它在守恒部分之外只有绝对连续谱。筛到 $z^\alpha$ 时，点对还会失去端点，留下一个由边位置与寿命决定的随机时钟。[多层定理](chapters/3-12-joint-entrances.md#joint) · [跳幅尾比与奇异连续分布](chapters/3-12-kernel-tail.md#atom) · [沿层累加](chapters/3-12-sieve-walk.md#brownian) · [生成元与守恒量](chapters/3-12-sieve-generator.md#spectrum) · [随机时钟](chapters/3-12-sieve-clock.md#clock) · [核验与图示](chapters/3-11-phase-joint.md)

**连续谱能变成离散谱吗？** 把两层筛的均方差与位置导数合在一起，给窗口规定返回条件，可在原构型空间上得到有紧预解式的自伴算子。减弱耦合后，乘子差的离散谱测度回到平坦密度。取整数距离作权重，第一阶奇分量的频率计数能调到与黎曼零点相同的前两项，但在越来越短的区间中，乘子差看见的谱点仍然过多。这给出了排除此类零点模型的局部检验。[紧性判据](chapters/3-12-return-form.md#fock) · [连续极限](chapters/3-12-return-spectrum.md#limit) · [每个谱点的可见性](chapters/3-12-return-spectrum.md#odd) · [局部聚集定理](chapters/3-12-return-counting.md#cluster) · [两种返回的平方根律](chapters/3-12-return-heat.md#periodic) · [图和复算](chapters/3-11-return-spectrum.md#figure)

**不同间距相互耦合以后，旧的频率簇能拆开吗？** 对同一起点的各层提升数码分行，用两种共端点三元组的整轮频率调节耦合强度。对均匀兼容平移，几乎处处能拆开旧频率簇并保留计数的前两项，但每个固定整数起点最终仍会出现原来的聚集。换成四分之一圈返回，极近配对显著减少，累计计数的标准差仍为 $T^{1/4}$ 量级。这一族模型尚不能给出零点谱。[三点权重与算子](chapters/3-12-crt-coupling.md#triples) · [单位窗定理与整数反例](chapters/3-12-crt-counting.md#local) · [累计计数的波动](chapters/3-12-crt-fluctuations.md#variance) · [近配对与返回相位](chapters/3-12-crt-doublets.md#doublets) · [整轮核验与图示](chapters/3-11-crt-coupling.md#figure)

**同一个素数筛掉多处，能把谱计数的波动压到对数尺度吗？** 每个素数只开一个孔，把同一位置被不同素数重复命中的记录也保留下来。各行的协方差贡献可正可负。全层共享时，对均匀兼容平移，典型计数仍过不了对数余项检验。固定整数起点则有不同的行为，原来造成聚集的那些分支几乎全部远离旧窗口。[共享孔位与方差](chapters/3-12-shared-hole.md#variance) · [反集中定理](chapters/3-12-shared-full.md#full) · [整数起点](chapters/3-12-shared-integers.md#integer) · [后段方差的首项](chapters/3-12-shared-asymptotic.md#asymptotic) · [整轮复算](chapters/3-11-shared-holes.md#figure)

**如果把起点固定为零，还能排除这个模型吗？** 可以。用两个平方根相位检测同一个算子的累计计数，即使每对距离的耦合强度都能独立选择，只要仍在指定的相邻二元组内配对，正负两个方向都会出现至少四次根量级的偏差。窄窗里也找到了原有乘积族之外的补位编号。[命中字碰撞](chapters/3-12-origin-code.md#collision) · [确定性上界](chapters/3-12-origin-count.md#saving) · [固定原点的共振](chapters/3-12-origin-resonance.md#coefficient) · [相邻配对的统一障碍](chapters/3-12-origin-universal.md#universal) · [补位参数集的维数](chapters/3-12-origin-window.md#dimension) · [图与复算](chapters/3-11-origin.md#window)

**从谱里能看出 3 和 5 是否同时参加了筛法吗？** 取每层边权 $q^{-2}$，相位 $\sqrt{2/15}$ 的归一化系数 $A(1/15)$ 在缺任一层时为零，两层都在时其模大于 $1.1\cdot10^{-8}$，一直保持到无穷多层。[全层判据](chapters/3-12-graph-layers.md#signal) · [常数复算](chapters/3-11-graph.md#layers)

**同一筛孔能把多个距离连起来吗？** 在原点，所有奇素数的命中链合在一起得到连通图。只接一条双边链，整数谱不动。接入两个不同奇素数 $p,q$ 后，交汇处四个邻点出现四阶位移，相位 $\sqrt{2/(pq)}$ 能读出这个信号。逐边调权甚至能让上一节的两个测试同时失效。但只要仍用同孔连接、有界零对角耦合、正性下界和同一距离旋转，计重数的对数余项仍然不成立。[从图看起](chapters/3-11-graph.md#figure) · [自伴性与两项计数](chapters/3-12-graph-operator.md#operator) · [两相位同时消失](chapters/3-12-graph-cancel.md#connected) · [无周期的障碍](chapters/3-12-graph-sparse.md#sparse) · [双层交汇的四阶律](chapters/3-12-graph-interaction.md#fourth)

**每次返回都换一条速度通道，能从谱中恢复筛孔吗？** 在加权端点上作酉接合，仍有自伴性和紧预解式。相邻速度互换，两段合计转过 $\pi/4$ 时，一个复数的方向就能给出 $3,5$ 两层的交汇位置。任意固定的公共扭角仍有强共振。[边界条件](chapters/3-12-mixed-boundary.md#operator) · [两段的频率](chapters/3-12-mixed-transfer.md#equation) · [相位展开](chapters/3-12-mixed-trace.md#test) · [全层判据](chapters/3-12-mixed-signal.md#signal) · [位置反演](chapters/3-12-mixed-decode.md#decode) · [图与复算](chapters/3-11-mixed.md#figure)

**如果让各组独立选角呢？** 均匀角度下，期望计数经校准达到对数余项。对几乎每个抽出的算子，固定正平方根相位的测试同时趋零，计数却有平方根量级的标准差。保留组号与返回角后，余弦加权能重新分离出交汇信号。[角度平均](chapters/3-12-mixed-average.md#mean) · [独立选角的方差](chapters/3-12-mixed-random.md#variance) · [单个算子的限制](chapters/3-12-mixed-random.md#small) · [未标记与标记测试](chapters/3-12-mixed-vanishing.md#vanish)

**能否提前选好一列角度，让同一个算子的计数波动更小？** 无理旋转会把模 $15$ 的交汇信号移到新相位，同时留下正负两个方向的四次根波动。按筛轮分层、在模素数的仿射置换中联合选角，可把第一阶符号奇分量的计数误差控制在 $O(X^{1/4}\log^{5/4}(2+X))$。联合选角后，未标记的平方根相位测试在每个正紧区间上一致趋零，保留组号和角度仍可读出交汇位置。[筛轮](chapters/3-12-deterministic-wheel.md#digits) · [旋转与新共振](chapters/3-12-deterministic-phase.md#decode) · [四次根上界](chapters/3-12-deterministic-quarter.md#quarter) · [联合选角](chapters/3-12-deterministic-marked.md#phase) · [第一批复算](chapters/3-11-deterministic.md#affine)

**四次根波动能被多重筛除消去吗？** 任意选角下，一段速度组都必须留下四次根量级的均方根波动。全谱若要更平滑，其余组必须提供几乎相反的误差。用四层交汇直接决定互补交换，几乎所有孔位上的全高度上界为 $O(X^{1/4}\log X)$，且正负大偏差仍会反复出现。再让每两族共用一个反馈位，保留交汇给出的相对方向，可以在包括自然原点的任意孔位上同时控制指定高度。例如在全部 $X=j^3$ 上有 $O(X^{1/6}\log X)$，在 $X=2^{j^2}$ 上有 $O(\log X)$。全高度越过四次根仍待解决。[局部下界](chapters/3-12-anticorrelation-local.md#prefix) · [四重命中](chapters/3-12-anticorrelation-sieve.md#rule) · [方差](chapters/3-12-anticorrelation-variance.md#scale) · [典型孔位](chapters/3-12-anticorrelation-limit.md#actual) · [原点逐位编码](chapters/3-12-anticorrelation-crt.md#result) · [反馈定理](chapters/3-12-anticorrelation-feedback.md#target) · [复算](chapters/3-11-anticorrelation.md#figure)

**如果把两个立方数之间的误差累加起来呢？** 令 $X=j^3$。在整个 $[j^3,(j+1)^3]$ 上，先对谱计数误差积分，再除以区间长度。只读四重命中时，这个有符号平均在孔位总体上有 $X^{1/12}\sqrt{\log X}$ 尺度的高斯波动，相邻两段的相关系数趋于 $-1/2$。保留成对交汇的相对方向，并让反馈读取模型自身的累计计数，任意孔位都能用一个固定算子把每段的有符号平均压到 $O(\log X)$。逐点的 $O(X^{1/6}\log X)$ 界则覆盖每个立方数两侧宽 $j$ 的窗口，也覆盖预先稀疏选定的完整间隔。[两幅图](chapters/3-11-interval.md#figure) · [逐点覆盖](chapters/3-12-interval-cubes.md#cubes) · [正负相关的抵消](chapters/3-12-interval-cancellation.md#zero) · [全部立方间隔的对数界](chapters/3-12-interval-priority.md#cubes) · [纯筛孔的波动](chapters/3-12-interval-long.md#cubes) · [小平均的零密度与方向约束](chapters/3-12-interval-selection.md#density)

**只用筛孔和交换历史，能让两种方差同时变小吗？** 对相邻父角格，两族共用一次四重命中。若相对方向只读上一层左右两次交换，十六张真值表中恰有一张同时降低单点计数和长窗积分的方差首项。上层同向，本层反向。上层反向，本层同向。若再读四行位置，以两项相对降幅的较小者为目标，每行再读一位可达约 $0.63925\%$，读取完整位置的最优值在 $0.732789\%$ 与 $0.733214\%$ 之间。把相同数量的方向约束改到相隔半块的同一父格，两种方差首项均保持不变。以上比较针对 Haar 孔位总体，逐点的四次根量级仍然存在。[共享规则](chapters/3-12-sharing-rule.md#rule) · [方差取舍图](chapters/3-11-sharing.md#figure) · [两位历史](chapters/3-12-sharing-area.md#unique) · [远距对照](chapters/3-12-sharing-far.md#far) · [有限最优表](chapters/3-12-sharing-design.md#optimal) · [完整位置的上限](chapters/3-12-sharing-optimum.md#certificate)

**把共用方向的相邻位置块越接越多，能越过四次根吗？** 固定同向或反向时，沿位置配对与沿角格配对的整个临界协方差核相同。在满足单个位置位条件平衡的 $222$ 张表里，恰有一张同时降低单点和长窗的方差首项。进一步允许同一父格在至多 $C M^{1/2-\eta}$ 个相邻块间共用方向，分组与正负号均可依赖本顶层块先前各层。对任何预定规则，Haar 典型孔位的单点绝对误差仍会无穷多次超过 $X^{1/4}\sqrt{\log X}$ 的任意固定倍数，立方间隔的平均误差也有相应的 $X^{1/12}\sqrt{\log X}$ 下界。固定自然原点仍待判断。[有限转置](chapters/3-12-adjacent-rule.md#transpose) · [两层修正图](chapters/3-11-adjacent.md#figure) · [核的恒等式](chapters/3-12-adjacent-kernel.md#dual) · [四位表](chapters/3-12-adjacent-balanced.md#gain) · [孤立响应](chapters/3-12-adjacent-band.md#isolation) · [反集中定理](chapters/3-12-adjacent-barrier.md#barrier)

**让位置和角格同时移动，保面积映射能改变什么？** 从保面积 Hénon 映射与逆映射的复合中取出线性剪切。四个相邻块沿斜率交替的轨迹共用方向，单点与长窗积分的方差首项分别下降约 $1.0013\%$ 和 $10.1042\%$。在所列规则的顶层块日程中，最优共同降幅约为 $1.7087\%$。直接保留二次剪切时，两项修正在主阶消失。进一步允许角格随历史任意重排，只要共享的位置跨度有界、每个位置块中每条轨迹至多经过一个父格，典型孔位的单点误差仍有双向四次根波动。[Hénon 复合](chapters/3-12-shear-map.md#map) · [四块剪切图](chapters/3-11-shear.md#figure) · [双距离乘积](chapters/3-12-shear-kernel.md#gain) · [符号最优性](chapters/3-12-shear-chain.md#optimal) · [混合日程](chapters/3-12-shear-mix.md#optimal) · [二次剪切](chapters/3-12-shear-henon.md#quadratic) · [增长轨迹](chapters/3-12-shear-barrier.md#barrier) · [任意角格的下界](chapters/3-12-shear-placements.md#placement)

**保持每层筛除数不变，能否用筛词的次序改变边界对称性？** 两种四格 AND 在每个奇素数上排除相同数量的余类。到模 $105$ 时，连四段间距都相同，只有一种次序允许回文。把这一轮驱动的 Hénon 分裂演化接入三条速度通道，另一种次序能排除所有二通道酉返回都保留的一类反演对称。带组号的实际谱能区分这两种安排，却无法区分同一轮的正放和倒放。去掉组号后，允许一条轨道在同一位置块内多次返回，固定跨度下的典型筛图仍有四次根波动。[反射判据](chapters/2-6-henon-reversal.md#reflection) · [105 个切口的图](chapters/3-11-henon-tiles.md#drive) · [二维循环](chapters/3-12-henon-tiles.md#cycles) · [三通道边界](chapters/3-12-henon-unitary.md#test) · [计数前两项](chapters/3-12-henon-unitary.md#operator) · [反序等谱](chapters/3-12-henon-unitary.md#reverse) · [孤立响应](chapters/3-12-tile-isolation.md#isolated) · [实际谱下界](chapters/3-12-tile-spectrum.md#actual)

**同一次多重筛除能让两层的误差相消吗？** 四行就能做到。每行落在四个角格的概率都相同，粗层与细层计数的协方差却是 $-1/8$，合计方差为零。把粗层方向借给相邻父格，负交叉项还能保留到二通道实际谱。在两种借位规则的最佳折中下，单点与长窗积分的方差首项比独立交换都低约 $0.5392\%$。但只要每隔有界层数就恢复对全部过去的条件均匀，且位置和角格的依赖范围有界，Haar 典型筛图仍有四次根波动。[图和复算](chapters/3-11-cross.md#figure) · [四行相消](chapters/3-12-cross-fair.md#example) · [邻格借位](chapters/3-12-cross-rule.md#borrow) · [降幅的精确式](chapters/3-12-cross-kernel.md#constants) · [实际谱](chapters/3-12-cross-spectrum.md#actual) · [多层下界](chapters/3-12-cross-barrier.md#barrier)

**取消同步重置，让不同位置隔不同层数再用同一次交汇，能否继续相消？** 令第 $p$ 个位置块等待 $1+v_2(p+1)$ 层，把旧方向交给兄弟格的后代。同一路径只会遇到配对的一端，所以单行仍然均匀。向前一个位置块反向传递时，每个固定延迟对二通道的两种方差首项都有负贡献。累加全部延迟，单点方差下降约 $0.1570\%$，长窗积分方差下降约 $4.9767\%$。两列降幅都可求和。即使后续方向能同时读取许多旧位，在独立源位与局部传播等条件下仍有四次根下界。[延迟图](chapters/3-11-memory.md#figure) · [单行公平](chapters/3-12-memory-rule.md#match) · [衰减律](chapters/3-12-memory-kernel.md#cost) · [实际谱](chapters/3-12-memory-spectrum.md#actual) · [翻转一位](chapters/3-12-memory-barrier.md#pivots) · [多次复用](chapters/3-12-memory-tail.md#many) · [多输入下界](chapters/3-12-memory-cone.md#cone)

**非局部的 Hénon 返回能让孤立响应找到伙伴吗？** 能。在一个 $1024$ 行的参考表中，翻转同一次交汇，第 $1346$ 行多一条，第 $1875$ 行少一条，整块计数不变。但将位置和角格高位一起折叠时，源、目标两端都能影响读数的配对太少。两步规则在二通道实际谱上的单点和长窗积分方差首项都回到独立基准。即使按角格宽度给每个源补足全部后代，在规定的非局部配对中仍有四次根下界。[相消例和对照图](chapters/3-11-fold.md#figure) · [格点规则](chapters/3-12-fold-rule.md#match) · [折叠重数](chapters/3-12-fold-contact.md#fold) · [方差比较](chapters/3-12-fold-variance.md#comparison) · [实际谱](chapters/3-12-fold-spectrum.md#actual) · [任意远配对](chapters/3-12-fold-average.md#average) · [全部后代](chapters/3-12-fold-copies.md#balanced)

**沿角带对齐跳点能留下负相关吗？** 用模 $3,5$ 的命中重数决定如何摆放两个横条，保留单行均匀。在 $512$ 张规则表中，$40$ 张使单点和长窗积分的总方差与跨层部分同时改善。主例的两个方差首项分别下降约 $0.429\%$、$0.604\%$。但即使允许任意预定置换，固定延迟的全后代规则仍受两行能否同时到达的限制。只要保留一类独用地址，规定的长记忆扩展也仍有四次根下界。[图与核验](chapters/3-11-align.md#figure) · [自然原点第 78 行](chapters/3-11-align.md#origin) · [保面积映射](chapters/3-12-align-rule.md#baker) · [三处触及](chapters/3-12-align-kernel.md#contact) · [规则选择](chapters/3-12-align-gains.md#choice) · [实际谱](chapters/3-12-align-spectrum.md#actual) · [孤立比例](chapters/3-12-align-isolation.md#isolation) · [反查源行](chapters/3-12-align-private.md#private)

**一条角路径就能推出其余路径，还能有四次根波动吗？** 所有预留交汇位按块取奇偶，再跨块累积。三角递推使单行均匀，两行等长路径的条件熵为零。按行号位对和模十五双命中选方向，可以让整个正紧频段的有限前缀投影一致消失。给定速度与掩码后输入若仍独立公平，仅第一位的计数差就有四次根均方根下界。速度和角度同源时另有三个显式模型的下界。[图与复算](chapters/3-11-full.md#figure) · [路径互解](chapters/3-12-full-path.md#entropy) · [移动频率](chapters/3-12-full-drift.md#drift) · [位对规则](chapters/3-12-full-pairs.md#pairs) · [第一位下界](chapters/3-12-full-energy.md#main)

**让筛除重数选择首位，能否避开四次根下界？** 零次、一次和两次命中分别读取 $u,v,u\oplus v$。单行均匀，组末唯一解码，半组最多两种选择。统一的首位控制被打破，首组仍可留下波动。在速度与角度同源的模型中，固定宽度的线性变换都有共同零字下界。首组只按三类重数选两位置换时，即使允许平移也有下界。[图与复算](chapters/3-11-grouped.md#figure) · [分组规则](chapters/3-12-grouped-rule.md#rule) · [同源估计](chapters/3-12-grouped-trace.md#cut) · [共同原像](chapters/3-12-grouped-zero.md#anchor) · [有限证书](chapters/3-12-grouped-all.md#certificate) · [随位置平移](chapters/3-12-grouped-shift.md#open)

**同一次筛除同时改变速度和角度，能抵消多少？** 有限参考模型出现局部抵消和放大。对无穷常权链的实际计数，任意允许的两位逐位置置换都有首组方差下界。即使扣除每张图在独立公平输入下的均值，联合均方根仍至少为四次根尺度。[三个整窗的对照](chapters/3-11-common.md#windows) · [保留相关性的分解](chapters/3-12-common-cut.md#tower) · [同源位移界](chapters/3-12-common-drift.md#sum) · [下界与适用范围](chapters/3-12-common-window.md#main)

**让角度选择速度，速度再决定下一角位，会发生什么？** 八行反馈使首字和第三位各自的投影严格归零。三个混合观测仍分别留下四次根波动。等速配对能消去连续角格响应中所有四倍阶，第二谐波仍有下界。[图与四种对照](chapters/3-11-twoway.md#figure) · [反馈律](chapters/3-12-twoway-rule.md#input) · [自伴实现](chapters/3-12-twoway-operator.md#operator) · [同频相加](chapters/3-12-twoway-four.md#tables) · [消去四倍阶](chapters/3-12-twoway-pairs.md#cancel)

**等速组随筛层增长，能否突破四次根？** 正反交替的角格把最低保留谐波推到组长。组越大，越多速度支同时越过计数起点。两组反馈下，平方根组长使总均方根指数最小。对两种优化宽度，即使完全固定组相位，也有四次根下界。[图与复算](chapters/3-11-merge.md#figure) · [逐条折叠](chapters/3-12-merge-fold.md#fold) · [重整化波形](chapters/3-12-merge-profile.md#rg) · [任意组长](chapters/3-12-merge-irregular.md#main) · [固定相位](chapters/3-12-merge-fixed.md#main) · [最优宽度](chapters/3-12-merge-optimal.md#width)

**相位记得更久，负相关能持续吗？** 细分速度组共用整串方向，能在保持单行均匀和条件均值的同时抵掉独立取整方差的首项。相邻倍宽块再共享方向，可继续消去固定比例的剩余方差。均方根仍有四次根乘根号对数的量级。另对全局公共角和有界整数绕数给出下界。[图与复算](chapters/3-11-phase-memory.md#figure) · [相位构造](chapters/3-12-phase-tree.md#rule) · [方差尺度](chapters/3-12-phase-scale.md#scale) · [跨块净抵消](chapters/3-12-phase-gain.md#main) · [第一谐波检验](chapters/3-12-phase-residual.md#main) · [绕数下界](chapters/3-12-phase-winding.md#main)

**无界绕数能把低阶消去变成总误差的改进吗？** 让二次踢动决定不同组能否相遇，用分条重排保留绕圈时的原像编号。六组例子把局部方差从 1 压到 13/30。更大的筛轮能同时削弱越来越多的低阶读数，却仍有移动的高阶和无伙伴的第一谐波。[图与复算](chapters/3-11-winding.md#figure) · [二维返回](chapters/3-12-wind-return.md#map) · [六组极值](chapters/3-12-wind-six.md#optimum) · [筛轮乘积](chapters/3-12-wind-product.md#product) · [必要条件](chapters/3-12-wind-escape.md#necessary) · [重数下界](chapters/3-12-wind-density.md#main)

**几乎每组都有伙伴，为什么还会留下波动？** 先数一个活跃组平均和多少组共用第一谐波。重复次数太少时，任意长的跨阶共振链也有方差下界。构造中一条长链在对齐窗里能省约 6.97% 的方差，换到全部速度组时，包间共享的收益在首项里消失。[两个高度窗](chapters/3-11-chain.md#figure) · [重复次数下界](chapters/3-12-chain-bound.md#main) · [链的构造](chapters/3-12-chain-packets.md#rule) · [单链极限](chapters/3-12-chain-transfer.md#limit) · [全谱首项](chapters/3-12-chain-total.md#main)

**近邻组同频，怎样去掉四次根旁边的对数？** 全包逐位分散时，临界长度和整块长度有相同的方差首项。改为中间同角、两端逐位平滑，在筛孔驱动的二维返回里，联合均方根从 $R^{1/4}\sqrt{\log R}$ 降至 $R^{1/4}$ 量级。相应下界把剩余波动定位到组数约为 $\sqrt R$ 的块。[三窗实验](chapters/3-11-nearby.md#figure) · [保面积剪切](chapters/3-12-near-return.md#map) · [首项常数](chapters/3-12-near-constant.md#main) · [端部选角](chapters/3-12-near-taper.md#rule) · [全谱定理](chapters/3-12-near-floor.md#main) · [局部包下界](chapters/3-12-near-packets.md#main)

**三种频率对齐以后，方差能降多少？** 后块的绕数与二次踢动标号同时减半，第二谐波便能抵消前块第一谐波的一部分。在 $0<\alpha<1/3$ 时，一套固定配对使全谱方差相对原递增绕数的渐近降幅超过 $1\%$。在整块或小幂次分段共角、两端平滑的模型中，均方根仍为四次根量级。[双块与全谱对照](chapters/3-11-joint.md#figure) · [驻相展开](chapters/3-12-joint-poisson.md#main) · [配对日程](chapters/3-12-joint-pair.md#rule) · [全周期证明](chapters/3-12-joint-gain.md#main) · [四条频带的限制](chapters/3-12-joint-finite.md#four)

**在驻相区间里往返转动一次，能突破四次根吗？** 多重筛除驱动的 Hénon 剪切能改变局部倍角关系，但同频分量经过相同的二次相位，旧频带仍有能量。更低的高度窗里又出现零阶驻点。对书中固定幅度的正弦剪切及 $0<\alpha<1/3$，联合均方根升至 $R^{1/2}$ 量级。[图与实算](chapters/3-11-stationary-shear.md#figure) · [返回构造](chapters/3-12-shear-return.md#rule) · [零阶驻点](chapters/3-12-shear-zero.md#main) · [全谱定理](chapters/3-12-shear-floor.md#main) · [周期剪切检验](chapters/3-12-shear-linear.md#necessary) · [缩幅对照](chapters/3-12-shear-decay.md#main)

**让空间频率随位置改变，能把抵消传给下一层吗？** 升频能将一部分能量移出短窗。按 $\sqrt2$ 的局部斜率比同步相邻两块，在 $0<\alpha<1/5$ 时，前块奇数阶可与后块对应的偶数阶相消。在这一组宽范围内，若剪切幅度保持在书中给定的正区间，最大与最小斜率之比小于四，仍有无穷多个窗的全谱均方根至少为平方根量级。实验使用 $\alpha=1/12$，此时该下界覆盖斜率比小于 32 的情形。[图与实算](chapters/3-11-chirp.md#figure) · [高度分布](chapters/3-12-chirp-mass.md#main) · [逐窗定理](chapters/3-12-chirp-floor.md#main) · [两块同步](chapters/3-12-chirp-lock.md#cancel) · [连续两层的限制](chapters/3-12-chirp-chain.md#main) · [多层下界](chapters/3-12-chirp-grid.md#main)

**重复的两块能否让抵消持续下去？** 让两个重复块与后面两层共用一次筛除记录，四个相位可消去前三组谐波的主项。在 $\alpha=1/7$ 的一条重复层子列上，统一端段占比使前三组的方差比从 $X^{-1/24}$ 量级降到 $X^{-1/3}$。对于 $0<\alpha<1/5$、幅度在 $[1/10,1/2]$ 的正弦剪切，任意固定的正斜率上下界下，完整计数仍有平方根量级的均方根下界沿一列窗成立。[图与实算](chapters/3-11-repeat.md#figure) · [四个相位](chapters/3-12-repeat-rule.md#phase) · [相消定理](chapters/3-12-repeat-lock.md#main) · [全谱限制](chapters/3-12-repeat-minimum.md#main) · [端部衰减律](chapters/3-12-repeat-rate.md#statement)

**双谐波剪切能消去前两个空间频率吗？** 同一次筛除决定两个振幅和相位差。让三个块将整个轮廓各错开三分之一圈，可以同时消去正反两支的前两阶主项。取 $\alpha=1/19$，在指定高度窗里三个角阶的合计均方根为 $R^{13/54}$ 量级，同窗完整计数仍至少为 $R^{1/2}$ 量级。改用固定周期 $M\ge2$ 采样并叠加多项式慢变相位，在第一谐波不退化等条件下，完整计数的均方根在所有大窗恰为 $R^{1/4}$ 量级。即使重复块各选波形，第二条频带也足以给出下界。[图与实算](chapters/3-11-dual.md#figure) · [单支双零点](chapters/3-12-dual-zero.md#main) · [三项余量](chapters/3-12-dual-rate.md#main) · [同窗检验](chapters/3-12-dual-escape.md#same) · [八个余数类](chapters/3-12-dual-cycle.md#main) · [固定周期定理](chapters/3-12-dual-period.md#main)

**每层换一个新素数作周期，会把能量移到哪里？** 当 $M_r=p_r$ 时，新分母把不同层的非整数频带分开。对本书的双谐波返回，两个振幅共同乘 $\epsilon_r$，完整均方根在所有大窗保持四次根量级的充要条件是 $\epsilon_r=O(M_r^{-3})$。任意逐层强度都留下四次根下界。在一组周期重复的日程上，临界振幅下的归一化方差有一整个区间的子列极限。[实验](chapters/3-11-mobile.md#figure) · [临界律](chapters/3-12-mobile-rule.md#main) · [同一地址的两带](chapters/3-12-mobile-pair.md#main) · [全窗下界](chapters/3-12-mobile-threshold.md#all) · [极限区间](chapters/3-12-mobile-orbit.md#critical)

**相邻层共享筛孔，能否持续相消？** 直接取相邻素数的乘积作周期，只有很少的频带能找到跨层伙伴。改为奇数地址读新孔、偶数地址读旧孔，可在保持单行角度均匀的同时，让共享频带持续产生负交叉项。一套明确的配对规则使完整方差比独立平移低 $1.5\%$ 到 $3.7\%$，其中角度配对贡献超过总收益的 $99.9\%$。当奇偶两列各自的绕数固定时，即使所有层共用平移记录，均方根仍有四次根下界。[图与数据](chapters/3-11-shared.md#figure) · [乘积周期](chapters/3-12-shared-rule.md#main) · [分读下界](chapters/3-12-shared-parity.md#floor) · [共享收益](chapters/3-12-shared-gain.md#main) · [完整比较](chapters/3-12-shared-law.md#main) · [任意平移记忆](chapters/3-12-shared-memory.md#main)

**让绕数和平移一起变化，能让基频和倍角同时消失吗？** 四层共读一份筛除记录，绕数依次为 $8g,4g,2g,g$，可以让指定频带及其四倍频带的首项同时跨层相消。对每个物理块仍分奇偶两列、每列预选一个同量级素数与一个正整数绕数的模型，两批检测素数分别读出同一块的和与差。即使平移任意相关，完整均方根仍有四次根下界。原相邻素数分读的立方振幅阈值也保持不变。[图与数据](chapters/3-11-joint-winding.md#figure) · [四层构造](chapters/3-12-joint-chain.md#main) · [一般下界](chapters/3-12-joint-rule.md#main) · [和与差](chapters/3-12-joint-projection.md#main) · [阈值](chapters/3-12-joint-threshold.md#main)

**让新增筛孔决定余数类数，能否压低完整波动？** 取 $M=p_r$，把相同深度的筛除记录分给各余数。保留原筛序时完整方差与 $\sqrt R$ 同阶，随机打乱同一批标签后，置换平均的方差多出一个 $\sqrt m$ 因子。相邻层复用同一份相位可进一步降低方差，指定日程的严格降幅界为 $1.11\%$ 至 $1.89\%$。即使按最近固定个数素数的乘积划分、每类任意选正整数绕数和相位，完整均方根仍有四次根下界。[图与数据](chapters/3-11-growing-classes.md#figure) · [统一位置的证明](chapters/3-12-growing-position.md#main) · [筛除深度](chapters/3-12-growing-depth.md#main) · [打乱对照](chapters/3-12-growing-permutation.md#main) · [相位收益](chapters/3-12-growing-reuse.md#main) · [最小周期](chapters/3-12-growing-profile.md#main)

**长期共用筛孔，能否让一条波穿过任意多层？** 可以。取偶数个连续层，可使指定频带上相邻两项的相关趋于 $-1$，整段合振幅趋零。但在另一列高度窗，末层的低频贡献随链长增长。相邻配对则能稳定降低完整方差，$\alpha=1/7$ 时，两个归一化首项分别取周期平均后相差约 $14.50\%$。在 $L_r\log(2r)=o(\sqrt r)$ 的增长记忆模型中，完整均方根仍为 $R^{1/4+o(1)}$。[图与复算](chapters/3-11-memory-overlap.md#figure) · [一般下界](chapters/3-12-long-memory-rule.md#main) · [平移三格](chapters/3-12-long-memory-gain.md#main) · [连续长链](chapters/3-12-long-memory-chain.md#main)

**能否让另一条长链接走末层波？** 在奇偶交错的两条链中，频带 $2/b$ 上的一对末层波可以相消，$1/b$ 上仍有独立贡献。每个角阶的低频能量一致有界。在 $\alpha=1/7$ 时，接通两条链后归一化方差的对数均值降低约 $21.86\%$。对更一般的多链耦合，只要满足书中的块内低频条件，完整均方根仍有一致四次根下界。[图与数据](chapters/3-11-cross-chain.md#figure) · [两条末层波](chapters/3-12-cross-chain-bridge.md#main) · [降幅公式](chapters/3-12-cross-chain-mean.md#main) · [一般下界](chapters/3-12-cross-chain-rule.md#main) · [原权重问题](chapters/3-12-cross-chain-edge.md#endpoint)

**原权重能否容许高角阶集中？** 七个连续筛孔足以使单个高角阶和空间指标占据几乎全部加权低频能量。该项的合成频率趋零。对任意多链共享输入，只要各块的原权重总量一致有界，归一化完整方差低于 $\lambda$ 的对数高度窗上比例为 $O(\lambda^{1/3})$。因此无法在所有高度上改善到 $o(R^{1/4})$。[图与数据](chapters/3-11-critical-focus.md#figure) · [单阶集中](chapters/3-12-critical-focus.md#main) · [相位细分](chapters/3-12-critical-scale.md#main) · [高度比例](chapters/3-12-critical-density.md#density) · [局部区间](chapters/3-12-critical-limit.md#main)

**同一个窗中，许多后层能同时抵消早层吗？** 可以把第一对指定投影消到趋零，第二对仍有固定振幅。只假设逐块原权重有界，记忆长 $O((\log r)^2)$ 时，完整谱在每个充分大窗都保留四次根下界。绕数只使用已进入的素因子时，记忆可放宽到 $O((\log r)^3)$。任意允许的记忆日程下，如果整窗合并前低频总量为 $O((\log z)^2)$，其中 $z=\log_2\sqrt R$，同样排除稀疏子列突破。[整窗总量定理](chapters/3-12-sync-total.md#main) · [图 11.51.1](chapters/3-11-sync-focus.md#figure) · [主定理](chapters/3-12-sync-rule.md#main) · [能量](chapters/3-12-sync-energy.md#main) · [构造](chapters/3-12-sync-construction.md#main) · [旧筛孔](chapters/3-12-sync-limits.md#main) · [投影门槛](chapters/3-12-sync-threshold.md#main)

**把邻阶继续传下去，能避免倍角回升吗？** 用嵌套的素数乘积接力，可以使中心与所有非末节点指定邻阶的倍角加权和一起趋零。末节点仍留下不同分母的波。任意逐块有界的返回都不能沿稀疏高度节省固定正幂的对数因子。满足层距求和条件时仍有一致四次根下界。[图 11.52.1](chapters/3-11-relay.md#figure) · [接力定理](chapters/3-12-relay-rule.md#main) · [逐链相消](chapters/3-12-relay-telescope.md#main) · [末节点](chapters/3-12-relay-terminal.md#main) · [通用下界](chapters/3-12-relay-lower.md#main) · [调和和判据](chapters/3-12-relay-harmonic.md#main) · [待解范围](chapters/3-12-relay-limits.md#main)

**错开中心的层能接走末波吗？** 一张表能接收一个余数类的波，超大分母也能逐条反相。固定原链时，总有一批分子避开小素因子的波留下。对重新设计的表，只需检查与中心相连的频率以及切开连接时损失的实际振幅。[图 11.53.1](chapters/3-11-offcenter.md#figure) · [交叉接收](chapters/3-12-offcenter-rule.md#main) · [剩余下界](chapters/3-12-offcenter-lower.md#energy) · [连通分量](chapters/3-12-offcenter-graph.md#main) · [移除集反例](chapters/3-12-offcenter-mask.md#main) · [跨尺度判据](chapters/3-12-offcenter-scales.md#main) · [结论与后续](chapters/3-12-offcenter-limits.md#main)

**整倍数与非整倍数可以从头一起设计吗？** 可以。按分母的交集分配各次谐波的权重，在共用相位分布的模型里，混合网络把完整方差降低了一个对数因子。但归一化方差仍然增长。即便允许各支路独立平移，短区间上的相位分布仍会在邻波上留下能量。[图 11.54.1](chapters/3-11-mixed-network.md#figure) · [完整谱主项](chapters/3-12-mixed-network-rule.md#main) · [删去一条支路](chapters/3-12-mixed-network-diamond.md#main) · [一般网络的必要条件](chapters/3-12-mixed-network-cut.md#main) · [平移后的下界](chapters/3-12-mixed-network-comb.md#main) · [分段判据](chapters/3-12-mixed-network-limits.md#next)

**不同筛孔周期能共享邻波吗？** 可以把相位区间按公因子复制，在四张网格上分别抵消。补回中心的代价按振幅的三次方增长。只改很远的少数层，能节省的完整方差有限。层距很密时，还能用素数平移检验分母种类是否足够多。[图 11.55.1](chapters/3-11-shared-grid.md#figure) · [三次方下界](chapters/3-12-shared-grid-rule.md#main) · [达到下界的构造](chapters/3-12-shared-grid-sharp.md#main) · [完整方差比较](chapters/3-12-shared-grid-compare.md#main) · [素因子判据](chapters/3-12-shared-grid-cover.md#main) · [结论与后续](chapters/3-12-shared-grid-limits.md#main)

**精确筛选和近似筛选能差多少？** 在同一组实际出现的邻波上，精确消零需要指数多个平移取值，近似消零只需两个。逐层增加素数分母能使两端的新增能量相互抵消，目标中心仍然保留。[图 11.56.1](chapters/3-11-actual-frequency.md#figure) · [必要残差](chapters/3-12-actual-frequency-cost.md#main) · [完整方差](chapters/3-12-actual-frequency-total.md#main) · [精确与近似](chapters/3-12-actual-frequency-exact.md#main) · [绕数的整数关系](chapters/3-12-actual-frequency-relation.md#main) · [结论与后续](chapters/3-12-actual-frequency-limits.md#main)

**让接收邻波的整数端同时补偿中心，会怎样？** 共享筛孔的绕数可以产生 $8+18=26$ 这样的实际偏移关系。新构造让配对邻波反相，也消去了原始第一中心的主项。完整方差却被更窄的旁瓣抬高。若要沿稀疏高度子列突破四次根下界，缩小观测带宽后仍须有足够能量抵抗少数平移。[图 11.57.1](chapters/3-11-difference-network.md#figure) · [联合补偿](chapters/3-12-difference-network-rule.md#main) · [完整方差](chapters/3-12-difference-network-total.md#main) · [缩窗检验](chapters/3-12-difference-network-window.md#main) · [后续问题](chapters/3-12-difference-network-limits.md#next)

**中心两侧的波能递归消掉吗？** 让更多列共同参与，重新设计整数端的相位密度。每次用两支波消去一个因子，含中心的单组理想能量剩下 $2/3$。在真实返回中，第一阶整个固定频段的能量可以趋零。新的代价来自其他空间模。在这组分母和块内抽样律下，即使不同物理块任意相关，也不能突破四次根。[图 11.58.1](chapters/3-11-recursive-lobes.md#figure) · [递归构造](chapters/3-12-recursive-lobes-rule.md#main) · [完整谱权衡](chapters/3-12-recursive-lobes-trade.md#main) · [新接收端的必要条件](chapters/3-12-recursive-lobes-limits.md#next)

**给孤立的空间模找到同频伙伴，能突破四次根吗？** 新增筛孔扩大周期后，按相同比例提高角阶、降低绕数，可以保留两个频率。三叉平移能压低原来整片检测区，约三倍位置又出现窄峰。任意预定的整表平移仍受下界约束。若允许逐列改写相位，保持旧表时仅让完整归一化方差有界，新增接收质量就至少要按 $\log S$ 增长。[图 11.59.1](chapters/3-11-shared-denominator.md#figure) · [跨层复用](chapters/3-12-shared-denominator-rule.md#main) · [平移下界](chapters/3-12-shared-denominator-fejer.md#main) · [新增质量](chapters/3-12-shared-denominator-cost.md#main) · [下一步](chapters/3-12-shared-denominator-limits.md#main)

**达到对数级新增质量后，逐列返回能突破四次根吗？** 同一批模三、模五的筛除记录能给不同列安排不同的接收尺度，并在一段角阶上产生负相关。保留旧表时，完整归一化方差要有界，新增质量至少要与 $S$ 同阶。只测原有的一段斜率，允许连续分配质量 $T$，则最小剩余能量与 $S/T$ 同阶。独立排入真实列会放大新增角阶。[图 11.60.1](chapters/3-11-column-scales.md#figure) · [逐列返回](chapters/3-12-column-scales-rule.md#main) · [线性门槛](chapters/3-12-column-scales-bound.md#main) · [同阶界](chapters/3-12-column-scales-tail.md#main) · [新增角阶](chapters/3-12-column-scales-leak.md#main) · [下一步](chapters/3-12-column-scales-limits.md#main)

**让一整组根联合分层，能把新角阶也消掉吗？** 模三和模五的重数可给每个根分配不同分位层。旧锥能量可降到 $O(1/S)$，但这套直接抽样的原权重无界。若要求逐块原权重有界，在保留旧表、每个指定分母最多接入 $d$ 个同分母后层的模型中，即使所有根和后层任意相关，完整归一化方差仍有 $V_*\gg S/(1+d^2)$。原日程 $d=O(\sqrt S)$ 下不能突破四次根。[图 11.61.1](chapters/3-11-root-strata.md#figure) · [定理](chapters/3-12-root-strata-rule.md#main) · [分位层分配](chapters/3-12-root-strata-sample.md#main) · [原权重](chapters/3-12-root-strata-kernel.md#main) · [完整谱下界](chapters/3-12-root-strata-bound.md#main) · [角带密度与下一步](chapters/3-12-root-strata-limits.md#main)

**把后层数增加到 $(\log b)^\beta$，跨过 $1/3$ 后会怎样？** 同时调整旧表规模，三叉平移可以把指定矩形里的波几乎完全抵消。保留物理表的分数空间模后，指定分母的能量下界提高到 $S/[d\log^2(2d)]$ 的常数倍，$d\ge1$。用满后层时，$\beta<1/2$ 仍然发散。完整模型还要处理目标倍角，保留目标且整数端总量有界时，所有 $0<\beta<1$ 都有四次根下界。[图 11.62.1](chapters/3-11-growth-exponent.md#figure) · [增长指数](chapters/3-12-growth-exponent-rule.md#main) · [目标倍角](chapters/3-12-growth-exponent-target.md#main) · [双坐标取根](chapters/3-12-growth-exponent-lift.md#main) · [合并下界](chapters/3-12-growth-exponent-bound.md#main) · [端点问题](chapters/3-12-growth-exponent-limits.md#main)

**让目标和整数端一起变，能消去多少个倍角？** 按 $1$、$2$ 至 $3$、$4$ 至 $7$ 阶依次校正，能把整条倍角射线的能量降到活动质量平方的倒数。若一个共同相位目标的第三倍角被压低固定比例，附近的旁瓣就至少付出 $(b/\log b)^2$ 量级的归一化方差。构造达到同阶。允许目标逐列改变时，第二和第四角阶的整组空间模仍给出四次根下界。结论覆盖所有整数商和原有三叉复制表。[图 11.63.1](chapters/3-11-integer-growth.md#figure) · [结论与范围](chapters/3-12-integer-growth-rule.md#main) · [旁瓣代价](chapters/3-12-integer-growth-cost.md#main) · [目标变化](chapters/3-12-integer-growth-moving.md#main) · [分组构造](chapters/3-12-integer-growth-packet.md#main) · [完整方差](chapters/3-12-integer-growth-full.md#main) · [联合日程](chapters/3-12-integer-growth-limits.md#main)

**同一接收端能接走第一和第三倍角的旁瓣吗？** 同一列只取一个角，按相同的相对偏移处理 $C$ 与 $3C$，两条邻带可同时趋零。成对推广后，所有倍角邻带的能量之和也能趋零，但分层抽样在分数空间模上留下增长的方差。即使自由重排，只要非整数商仍按自身绕数比匹配原层对，提前观测也给出完整谱的四次根下界。[图 11.64.1](chapters/3-11-joint-modes.md#figure) · [联合返回](chapters/3-12-joint-modes-rule.md#main) · [四类表](chapters/3-12-joint-modes-table.md#main) · [分数模](chapters/3-12-joint-modes-fraction.md#main) · [全部倍角](chapters/3-12-joint-modes-ladder.md#main) · [提前观测](chapters/3-12-joint-modes-guard.md#main) · [位置与质量](chapters/3-12-joint-modes-mass.md#main) · [下一步](chapters/3-12-joint-modes-limits.md#main)

**跟随不同早层的两端能否消去分数模？** 提前三层与六层，主绕数相差八倍，共有筛孔与各自的筛孔一起确定同频指标。固定每块分布，改变两端符号的相关性，新增分数能量可趋零，完整归一化方差从 $\asymp\log b$ 降到 $\asymp1$。在早层绕数整除 $f$ 时，若后层非整数商只占固定个数的固定倍率层距区间，任意重排仍有四次根下界。[图 11.65.1](chapters/3-11-moving-receivers.md#figure) · [主定理](chapters/3-12-moving-receivers-rule.md#main) · [地址与频率](chapters/3-12-moving-receivers-match.md#main) · [相消](chapters/3-12-moving-receivers-energy.md#main) · [旧表限制](chapters/3-12-moving-receivers-thin.md#main) · [位置权重](chapters/3-12-moving-receivers-weight.md#main) · [多窗下界](chapters/3-12-moving-receivers-guard.md#main) · [分母尺度](chapters/3-12-moving-receivers-scales.md#main) · [下一步](chapters/3-12-moving-receivers-limits.md#main)

**让层距和奇分母一起增长，能消去哪些波？** 让整数端同时补偿越来越多的角阶与空间指标，再用奇分母接走已有旁瓣。全部整数空间行的能量可以趋零，但在指定块内抽样律下，共享同一分母仍留下 $\asymp\log b$ 的分数能量。双 Fejér 核检验则取消了早层绕数限制，给出适用于任意固定对数幂记忆的下降速度下界。[图 11.66.1](chapters/3-11-odd-scale.md#figure) · [主结论](chapters/3-12-odd-scale-rule.md#main) · [全部整数行](chapters/3-12-odd-scale-integer.md#main) · [分数模](chapters/3-12-odd-scale-fraction.md#main) · [共有素因子](chapters/3-12-odd-scale-filter.md#main) · [普遍下界](chapters/3-12-odd-scale-positive.md#main) · [任意高度与下一步](chapters/3-12-odd-scale-limits.md#main)

**筛除重数能直接给每个根编号吗？** 按真实物理列的多重筛除记录递归分根，用条件均值控制每次选择。均衡分列时，每包 $H$ 个根、活动列比例 $p$ 的非倍数角阶最小费用为 $\asymp\sqrt p\log H$。十二份跨层平移可消去一片原有分数涨落，也会放大另一片。在保留指定旧列及同分母绕数系列的条件下，任意重排新增列仍有分数谱下界。[图 11.67.1](chapters/3-11-root-order.md#figure) · [主结论](chapters/3-12-root-order-rule.md#main) · [不可省的费用](chapters/3-12-root-order-lower.md#main) · [确定选择](chapters/3-12-root-order-budget.md#main) · [抵消与放大](chapters/3-12-root-order-return.md#main) · [分数谱下界](chapters/3-12-root-order-floor.md#main) · [下一步](chapters/3-12-root-order-limits.md#main)

**从第一张表起同时改变基础角和物理位置，会发生什么？** 用筛除记录选择共用组、根编号和配位顺序，同色扇区在远处复用相同的基础角。按乘积选取整数标签后，整数能量趋零，分数能量低于保留指定旧列时的条件下界。给定本次整数精度，异色独立抽样的任意分组都有同阶的完整谱下界，仍未突破四次根。[图 11.68.1](chapters/3-11-sector-joint.md#figure) · [主结论](chapters/3-12-sector-joint-rule.md#main) · [共同生成](chapters/3-12-sector-joint-table.md#main) · [弧段恒等式](chapters/3-12-sector-joint-arc.md#main) · [两部分能量](chapters/3-12-sector-joint-balance.md#main) · [分组下界](chapters/3-12-sector-joint-optimal.md#main) · [同一标签的对照](chapters/3-12-sector-joint-geometry.md#main) · [聚集条件](chapters/3-12-sector-joint-crowd.md#main) · [下一步](chapters/3-12-sector-joint-limits.md#main)

**先读[全书主线与核心假设](framework.md)。** 其中用同一个模 30 的例子串起筛词、层间更新和谱读数，并列出把模型用于真实素数所需的额外估计。各章内容、原论文出处和图表另有索引。[全书大纲](outline.md) · [原论文对照](source-audit.md) · [图录与绘图代码](figures/README.md)

| 篇 | 章节 | 从这里读各章 |
|---|---|---|
| 第一篇　素数筛词与符号动力学 | 1–3 | [第一章　素数筛词与逐位 AND](chapters/1-1-foundations.md) · [第二章　从一个周期到一个自然窗口](chapters/1-2-wheel-and-window.md) · [第三章　奇偶字典序、可允许性与反例](chapters/1-3-admissibility.md) |
| 第二篇　从符号编码到自治与非自治动力系统 | 4–8 | [第四章　自治二次映射与筛词的实现](chapters/2-4-quadratic-realization.md) · [第五章　筛层时间与位置时间](chapters/2-5-nonautonomous.md) · [第六章　参数和函数如何受筛驱动](chapters/2-6-parameter-driving.md) · [第七章　返回、记忆与尺度变化](chapters/2-7-return-memory.md) · [第八章　非自治符号语言与自然起点](chapters/2-8-history-language.md) |
| 第三篇　非自治筛系统的谱分析 | 9–12 | [第九章　单层算子能读出什么](chapters/3-9-single-layer-spectrum.md) · [第十章　筛层之间的算子与有限时间谱](chapters/3-10-spectral-model.md) · [第十一章　数值谱的构造、复算与误差](chapters/3-11-numerical-observables.md) · [第十二章　谱的可辨识性与长期问题](chapters/3-12-spectral-identifiability.md) |

原论文的两条线可以从不同章节读起。周期筛词、极限词、奇偶字典序和可允许性在第一篇内即可推导或检验。到第四章才给实区间选定映射、初值和分区，证明极限词也能由一条明确的三点轨道读出。一个是关于筛词的算术定理，一个是关于该词的动力学实现，各有自己的证明。[第一章](chapters/1-1-foundations.md) · [第四章](chapters/2-4-quadratic-realization.md) · [原论文与本书逐项对照](source-audit.md)

研究相邻素数间距可从间距 6 读起。第二篇先把其频数拆成端点计数与两个三点计数，再用同一分解比较变参数二次映射、算术筛和真实素数。第 6.9 节给出能通过无穷多个端点检验、却漏掉三点修正的严格反例。[间距 6 的四项分解](chapters/2-6-first-return-laws.md#driven-six-ratio) · [变参数反例](chapters/2-6-driven-band-clock.md#eight-phase-counterexample) · [留出窗数据](chapters/2-6-driven-band-clock.md#held-out-four-counts)

间距 12 多出五个可能的中间位置。第 6.10 节算出它们在完整筛轮上的比例 $3:2:4:2:3$，用二次映射的逆支分开区间长度与轨道访问频率，并构造两条参数相同、两点谱相同、两端三点修正却反号的周期轨道。[五个位置与真实素数](chapters/2-6-gap12-conditional-returns.md#gap12-arithmetic) · [同谱周期轨道](chapters/2-6-gap12-conditional-returns.md#homometric-periodic) · [同参数的两窗对照](chapters/2-6-gap12-conditional-returns.md#matched-freeze)

过去的符号能预告哪一步不会返回？第 6.11 节证明，在第二窗参数带内，给定当前和两步后都为负，再看过去四个偶步的正号，就能排除第六步负返回。沿轻漂移日程，两个十一位词分别从 $n=4\,250\,736$ 和 $n=4\,672\,435$ 起拥有正长度的初值区间，区间半宽服从平方根律。[四个正号的判据](chapters/2-6-gap12-critical-word.md#four-positive) · [两个词如何出现](chapters/2-6-gap12-critical-word.md#two-words) · [原始轨道的分组计数](chapters/2-6-gap12-critical-word.md#branch-counts)

禁词变成允许词时，平方根律有多普遍？第 6.12 节证明，单次横截的二次临界回访使所有由此新增的词都按平方根增长，漏读若干位也不改变可见新词的指数。多次回访则能产生四次根、八次根。第 6.13 节查遍第二窗的 2048 种十一位词，找到三个新词，并确定每次至少要读哪七位才能看到变化。[一般定理](chapters/2-6-word-opening-laws.md#return-theorem) · [全部可能的指数](chapters/2-6-word-opening-laws.md#exact-exponents) · [全窗计数](chapters/2-6-word-opening-census.md#census) · [最少读出位置](chapters/2-6-word-opening-census.md#minimum-readout)

当词长趋于无穷，最大熵能否保证多数词都允许？在本书从下方单调趋向带合并点的二次日程中，非自治拓扑熵每两步为 $\log2$。若参数缺口按 $t^{-\alpha}$ 衰减，允许词比例却只在 $\alpha>1.494471\ldots$ 时保持正值。第 6.14–6.16 节从临界参数的聚集推出这一分界，再给出冻结熵和非自治计数共享的对数周期函数。[临界参数与熵](chapters/2-6-language-entropy.md#accumulation) · [语言相变](chapters/2-6-driven-language-phase.md#phase-examples) · [重整化轮廓](chapters/2-6-entropy-profile.md#renormalization) · [原日程的词数](chapters/2-6-entropy-profile.md#log-drift)

怎样从谱中认出这次相变？把端点符号写成上三角矩阵，各条日程的有限特征值都等于 $1$，无限算子的谱也完全相同。第 10.6–10.8 节用奇异值判别允许词能否保持正比例，并从不同尺寸的逆平方谱和恢复临界速度下的周期起伏。第 11.7 节将反演结果与极限映射直接给出的曲线逐点比较。[端点算子的谱](chapters/3-10-endpoint-spectrum.md#same-spectrum) · [正比例判据](chapters/3-10-language-schatten.md#trace-test) · [轮廓反演](chapters/3-10-entropy-recovery.md#profile-inverse) · [稀疏取样与复算](chapters/3-11-endpoint-experiment.md#mean)

参数可以偶尔回落时，语言损失还能集中到某一个尺度上。第 10.9–10.10 节给出极限损失测度的反演和实现定理，第 11.8 节在原二次映射中复算一个有折角的例子。[一般反演](chapters/3-10-loss-measure.md#recover) · [单调与非单调日程的分类](chapters/3-10-quadratic-realization.md#classification) · [左右斜率的复算](chapters/3-11-atomic-profile.md#data)

章节文件统一按 `篇号-章号-原文件名.md` 命名，章号沿用全书的 1–12，专题和附记随所属章节编号。目录链接指向带编号的当前稿，原文件名下保留此次整理前的版本。

十二章均可阅读。第 1–8、10–12 章已展开，第 9 章是短章，给出定义、核心命题和仍需研究的问题。各章书面证明与独立 Lean 文件的对应见[形式化说明](lean/README.md)。

<details>
<summary>贯穿三篇的算例：间隔 6 与间隔 2</summary>

间隔 6 的点对为什么会比间隔 2 的点对多一倍？取同一批整数起点，令 $N_h$ 数两端 $n,n+h$ 都幸存的起点，中间可以有其他幸存点。第一篇算出筛过 2、3 的完整轮上 $N_6=2N_2$。第二篇用这个比值检验固定参数的二次映射，并沿筛层追踪 $N_6-2N_2$ 的变化。第三篇给窗口中的幸存词加上平移算子，使同一对端点能在矩阵元里被数出来。[第二章](chapters/1-2-wheel-and-window.md) · [第五章](chapters/2-5-nonautonomous.md) · [第六章](chapters/2-6-parameter-driving.md) · [第十章 §10.5](chapters/3-10-spectral-model.md)

| 在哪里计数 | 间隔 6 和间隔 2 的比较 |
|---|---|
| 完整筛轮，已筛入 2、3 | 模 3 给间隔 6 留下两个起点类，给间隔 2 留下一个。以后每道素数筛都保持两倍关系。若按第三个位置首次被筛掉的素数分组，每个 $q\ge5$ 上两个方向的人数也精确相等。[专题 A](chapters/2-5-prime-layer-update.md) · [专题 D.2](chapters/2-5-exclusive-pair-history.md) |
| 从 0 起读半轮，模数平方自由且为 30 的倍数 | 前半轮的差恰为 $+2$，后半轮恰为 $-2$。逐格移动半轮，在指定平方窗的奇起点上，差的跳幅还能分辨只出现一种点对和两种同时出现。[专题 C](chapters/2-5-pair-cancellation.md) · [移动半轮附记](chapters/2-5-moving-half-wheel.md) |
| 任意长为 $L$ 的连续起点窗，筛去小于 $y$ 的素数 | 若 $y\to\infty$ 且 $\log y=o(\log L)$，则 $N_6/N_2\to2$，对窗口左端一致。这里的端点仍可含有大于等于 $y$ 的素因子。[专题 B](chapters/2-5-natural-window-update.md) · [定理 5.C.4](chapters/2-5-pair-cancellation.md) |
| 素数 $p\ge11$，共同起点窗 $I_p=[p,p^2-6)$，筛去小于 $p$ 的素数 | 幸存点对恰是真素数对。按首次筛除素数分组，令 $L=\lvert I_p\rvert$，所有 $q\ge z$ 的分组在两种间隔中的总人数为 $O(L/((\log L)^2\log z))$，其中 $5\le z\le p$。小素数分组的有符号差仍待估计。[专题 D.4](chapters/2-5-exclusive-pair-history.md) |

若专门研究模 3 分支，可以固定一个 $1\bmod6$ 的幸存右端点 $t$，比较左边的 $t-6$ 和 $t-2$。这把一个筛层问题变成同一个词上两次平移之差，也给第六章的动力学模型提供了一个保留模 3 信息的检验。[同一右端点的精确公式](chapters/2-5-exclusive-pair-history.md#mod3-endpoint) · [第六章的模型检验](chapters/2-6-parameter-driving.md)

</details>

**全书的记号。** $n$ 是整数位置，$k$ 是已经加入的素数个数。$Q_k$ 筛到第 $k$ 个素数为止；$W_{<p}$ 只筛严格小于 $p$ 的素数，故 $W_{<p_{k+1}}=Q_k$。自然起点取 $0$，自然平方窗取 $[0,p^2)$。筛词的 $L$ 表示幸存，$R$ 表示筛除。二次映射的 $L,R,C$ 分别表示坐标为负、正、零，从临界值 $1$ 开始记时。

各章按命题给出处。写明“书面证明”的条目有推导；已形式化的部分列出 Lean 声明；有限数值例写出取样空间及复算方法；模型假设写出可检验的条件。扩展材料中标有“本地伴读”的条目给出相邻项目的文件位置，另见[既有十八讲与平方窗手稿的路径索引](source-audit.md#local-companions)。
