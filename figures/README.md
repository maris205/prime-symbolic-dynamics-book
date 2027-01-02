# 首篇论文的十幅原图与书稿复算

本书沿用 Liang Wang 的 *The emergence of prime distribution from low-dimensional deterministic chaos*（*Research in Mathematics* 13，2026，文章号 2684334）。下表按期刊原图号索引。页码按印刷页计算，PDF 前有一页封面。十幅原图直接提取自正式 PDF，保留原始 JPEG 图像数据、英文标签和原来的刻度。各章在图下另写中文说明；书稿重新计算的两幅图另有图号。[期刊 DOI](https://doi.org/10.1080/27684830.2026.2684334) · [正式版 PDF](https://github.com/maris205/hilbert-polya-structure/blob/133fba92087107b7251a1ef4706f3c683afa10e6/symplectic_map/docs/prior_work/papers/1-The%20emergence%20of%20prime%20distribution%20from%20low-dimensional%20deterministic%20chaos.pdf) · [首篇校读](../source-audit.md)

按书稿顺序，第一篇先读图 2，逐列合成筛词。第二篇从图 1 的轨道实现问题进入自治模型，用图 3、4 检查临界轨道，再用图 8、9 区分固定参数的事件频率与时间加权的计数。第三篇读图 5、6、7、10，把原研究的经验统计量与书中可直接计算的算子谱对照。[三篇大纲](../outline.md)

| 原图 | 印刷页 | 在本书中读什么 | 原始程序或来源 |
|---|---:|---|---|
| [1](originals/fig-01.jpg) | 2 | [第四章](../chapters/2-4-quadratic-realization.md)的研究路线，筛词合成与轨道实现各需哪些定义 | 正式版的概念图 |
| [2](originals/fig-02.jpg) | 5 | [第一章](../chapters/1-1-foundations.md)的模 2、3 两道筛，可逐格验算 | 正式版的算术示意图 |
| [3](originals/fig-03.jpg) | 7 | [第四章](../chapters/2-4-quadratic-realization.md)的正负分区、初值与浮点边界 | [分岔图 notebook](notebooks/fig3-logistic_map.ipynb) · [书稿复算](bifurcation.py) |
| [4](originals/fig-04.jpg) | 11 | [第四章](../chapters/2-4-quadratic-realization.md)的参数定位，对原表 2 的两个示例给出区间证明 | [参数线与局部放大](notebooks/fig4-logistic_map_line.ipynb) |
| [5](originals/fig-05.jpg) | 16 | [第十一章](../chapters/3-11-numerical-observables.md)的素数间隙及负返回间隙经验频数 | [离散间隙频数](notebooks/fig5-discrete_gap_spectrum.ipynb) |
| [6](originals/fig-06.jpg) | 17 | [第十一章](../chapters/3-11-numerical-observables.md)的近邻分离曲线及回归区间 | [延迟向量与斜率](notebooks/fig6-max_lyapunov_exponent.ipynb) |
| [7](originals/fig-07.jpg) | 17 | [第十一章](../chapters/3-11-numerical-observables.md)的二值化间隙、有限块熵及熵差 | [块熵](notebooks/fig7-block_entropy.ipynb) |
| [8](originals/fig-08.jpg) | 18 | [第六章](../chapters/2-6-parameter-driving.md)的冻结参数与 $LRL$ 柱集频率 | [原始计数](notebooks/fig8-twin_prime_density_logistic.ipynb) · [书稿复算](lrl-frequency.py) |
| [9](originals/fig-09.jpg) | 19 | [第六章](../chapters/2-6-parameter-driving.md)的时间加权、积分分母与常数校准 | [加权估计](notebooks/fig9-twin_prime_constant.ipynb) |
| [10](originals/fig-10.jpg) | 20 | [第十一章](../chapters/3-11-numerical-observables.md)的时间抽稀、局部均值与指数密度对照 | [归一化间隙](notebooks/fig10-cramer_test.ipynb) |

## 复算与阅读约定

第 6.10 节另有一幅书稿新增的研究图。它按逆支区间端点绘制两个冻结参数下的负返回，把只在十二步或只在六步命中的起点画在同一归一化横轴上。在书稿根目录运行 <code>python figures/gap12-conditional-returns.py</code> 即可再生成。[图 6.10.1](gap12-conditional-returns.png) · [绘图程序](gap12-conditional-returns.py) · [区间和证明](../chapters/2-6-gap12-conditional-returns.md#conditional-branches)

第 6.11 节把时间作为横轴。上图跟踪临界轨道与十二步变号边界的交点，下图比较均匀初值前推十二步、剔除四正号分支及条件均匀取样的概率差。在书稿根目录运行 <code>python figures/gap12-critical-word.py</code> 即可再生成。[图 6.11.1](gap12-critical-word.png) · [绘图程序](gap12-critical-word.py) · [交点与平方根律](../chapters/2-6-gap12-critical-word.md#critical-opening)

第 6.12 节画出重复经过二次临界点时，从禁止到允许的词所占的单侧初值宽度。曲线由逆支逐次计算，并从正向核对。三种斜率由式 (9) 给出。在书稿根目录运行 <code>python figures/word-opening-powers.py</code> 即可再生成。[图 6.12.1](word-opening-powers.png) · [绘图程序](word-opening-powers.py) · [分母上界与构造](../chapters/2-6-word-opening-laws.md#sharpness)

第 6.14 节并列临界参数聚集与两步熵缺口，再消去层级观察幂律。在书稿根目录运行 <code>python figures/critical-entropy.py</code>，所需的根由随书整数区间程序重新包围。[图 6.14.1](critical-entropy.png) · [绘图程序](critical-entropy.py) · [参数聚集定理](../chapters/2-6-language-entropy.md#accumulation)

第 6.16 节画出除去主幂后的一个对数周期。绘图程序直接迭代极限映射的正逆支和符号方向序列，并改变截断深度复核采样值。运行 <code>python figures/entropy-profile.py</code> 可再生成。[图 6.16.1](entropy-profile.png) · [绘图程序](entropy-profile.py) · [重整化方程](../chapters/2-6-entropy-profile.md#renormalization)

第 11.7 节先比较三条日程的最小奇异值与逆平方谱和，再由相邻尺寸的读数反演临界轮廓。运行 <code>python figures/endpoint-spectrum.py</code> 和 <code>python figures/spectral-recovery.py</code> 可再生成。第二个程序会计算到 $2^{18}$ 维，并打印稀疏取样与差分误差。[图 11.7.1](endpoint-spectrum.png) · [绘图程序](endpoint-spectrum.py) · [图 11.7.2](spectral-recovery.png) · [反演程序](spectral-recovery.py) · [复算说明](../chapters/3-11-endpoint-experiment.md)

第 11.8 节把相同质量的脉冲放在 $2^k$ 两侧，比较谱和与相邻读数。运行 <code>python figures/atomic-spectral-profile.py</code> 可再生成。[图 11.8.1](atomic-spectral-profile.png) · [绘图程序](atomic-spectral-profile.py) · [整数符号与 Gram 递推](../examples/atomic_spectral_profile.py) · [折角的两侧极限](../chapters/3-11-atomic-profile.md#placement)

第 11.9 节比较一次删除与连续两次删除在相对相位上的差别。两幅图都从整数剩余类重算。运行 <code>python figures/henon-sieve-phases.py</code> 可再生成。[图 11.9.1](henon-sieve-phases.png) · [绘图程序](henon-sieve-phases.py) · [连删构造](../examples/henon_sieve_recovery.py) · [翻转率反演](../chapters/3-12-henon-phase-recovery.md#decode)

第 11.10 节按平均幸存间距缩放相位，给出三层筛轮的整格自相关和绝对频率累积分布。运行 <code>python figures/primorial-phase.py</code> 可再生成。[图 11.10.1](primorial-phase.png) · [绘图程序](primorial-phase.py) · [相位与频谱](../examples/primorial_phase.py) · [极限证明](../chapters/3-10-primorial-spectrum.md#spectrum)

第 11.11 节比较四层递增筛的临界窗。图中给出两相位扩张差的特征函数实部、直接迭代和八项间隙和的二阶矩。运行 <code>python figures/henon-pair-scaling.py</code> 可用固定种子再生成。[图 11.11.1](henon-pair-scaling.png) · [绘图程序](henon-pair-scaling.py) · [同批样本的窗端修正](../chapters/3-11-pair-scaling.md#sampling) · [跳跃分布](../chapters/3-12-pair-limit.md#law)

第 11.12 节对齐窗口入口，示意一次删除使右侧点对的符号翻转，并按谱测度公式绘出扩张差与平方读数的时间相关。运行 <code>python figures/henon-sieve-time.py</code> 可再生成。[图 11.12.1](henon-sieve-time.png) · [绘图程序](henon-sieve-time.py) · [参数与读图](../chapters/3-11-phase-joint.md#figure) · [谱测度](../chapters/3-12-sieve-generator.md#measures)

第 11.13 节以 Hénon 邻对日程的前八种距离为权重，绘制耦合趋零时的离散累计谱质量，并比较交换标记与原样返回下相关缺口的平方根首项。运行 <code>python figures/henon-return-spectrum.py</code> 可再生成。[图 11.13.1](henon-return-spectrum.png) · [绘图程序](henon-return-spectrum.py) · [矩阵与加密误差](../chapters/3-11-return-spectrum.md#heat) · [边界公式](../chapters/3-12-return-heat.md#periodic)

第 11.14 节比较耦合前后同一乘积的九条频率、整数单位窗的计数分布与独立提升环境中的累计计数标准差。运行 <code>python figures/henon-crt-coupling.py</code> 可再生成。[图 11.14.1](henon-crt-coupling.png) · [绘图程序](henon-crt-coupling.py) · [频率计算](../examples/henon_crt_coupling.py) · [方差积分](../examples/henon_crt_variance.py) · [参数及读图](../chapters/3-11-crt-coupling.md#figure)

第 11.15 节在六个频率上限、五个筛深上比较前缀方差与各行贡献之和。运行 <code>python figures/henon-shared-holes.py</code> 可再生成。[图 11.15.1](henon-shared-holes.png) · [绘图程序](henon-shared-holes.py) · [整轮枚举](../examples/henon_shared_holes.py) · [图解](../chapters/3-11-shared-holes.md#figure)

第 11.16 节比较距离 45、759 的两端归属及三点权重，并标出两组参数下进入旧窄窗的第二支编号。运行 <code>python figures/henon-origin.py</code> 可再生成。[图 11.16.1](henon-origin.png) · [绘图程序](henon-origin.py) · [区间核验](../examples/henon_origin_windows.py) · [图解](../chapters/3-11-origin.md#window)

第 11.17 节画出 $3,5$ 两条链的交汇，比较等权时的四阶位移和逐边调权时的四个复数之和。运行 <code>python figures/henon-graph.py</code> 可再生成。[图 11.17.1](henon-graph.png) · [绘图程序](henon-graph.py) · [谱计算](../examples/henon_graph.py) · [有理误差界](../examples/henon_graph_cancel.py) · [图解](../chapters/3-11-graph.md#figure)

第 11.18 节在复平面上画出十五种交汇位置的方向，并比较独立抽取返回角时均值误差与计数标准差。运行 <code>python figures/henon-mixed.py</code> 可再生成。[图 11.18.1](henon-mixed.png) · [绘图程序](henon-mixed.py) · [传递与孔位](../examples/henon_mixed.py) · [角度积分](../examples/henon_mixed_average.py) · [图解](../chapters/3-11-mixed.md#figure)

第 11.19 节比较十五个中点的两种排列，右图给出 $50\,625$ 个阈值中偏差达到各档的次数。运行 <code>python figures/henon-deterministic.py</code> 可再生成。[图 11.19.1](henon-deterministic.png) · [绘图程序](henon-deterministic.py) · [整数复算](../examples/henon_deterministic.py) · [图解](../chapters/3-11-deterministic.md#figure)

第 11.20 节左图显示自然原点的两种组内排序，右图展示平方差在两个阈值上如何产生相反的变化。运行 <code>python figures/henon-anticorrelation.py</code> 可再生成。[图 11.20.1](henon-anticorrelation.png) · [绘图程序](henon-anticorrelation.py) · [枚举与方差](../examples/henon_anticorrelation.py) · [图解](../chapters/3-11-anticorrelation.md#figure)

第 11.21 节对照立方端点与内部计数，再画出协方差核的唯一变号及长窗积分的方差极限。运行 <code>python figures/henon-interval.py</code> 和 <code>python figures/henon-interval-kernel.py</code> 可分别再生成。[图 11.21.1](henon-interval.png) · [计数绘图](henon-interval.py) · [图 11.21.2](henon-interval-kernel.png) · [相关核绘图](henon-interval-kernel.py) · [图解与复算](../chapters/3-11-interval.md#run)

第 11.22 节左图把十六种共享方向按两项方差首项的降幅合并成九类，右图比较两位历史与三十二格规则。运行 <code>python figures/henon-sharing.py</code> 可再生成。[图 11.22.1](henon-sharing.png) · [绘图程序](henon-sharing.py) · [图解](../chapters/3-11-sharing.md#figure) · [最优表证书](../examples/henon_sharing_certificate.py)

第 11.23 节展示相邻位置块的两层修正与相邻角格的核恒等式。运行 <code>python figures/henon-adjacent.py</code> 可再生成。[图 11.23.1](henon-adjacent.png) · [绘图程序](henon-adjacent.py) · [数值误差](../chapters/3-11-adjacent.md#figure) · [解析证明](../chapters/3-12-adjacent-kernel.md#dual)

第 11.24 节给出四块剪切的轨迹及改变顶层块比例时的两个方差降幅。运行 <code>python figures/henon-shear.py</code> 可再生成。[图 11.24.1](henon-shear.png) · [绘图程序](henon-shear.py) · [图解](../chapters/3-11-shear.md#figure) · [区间复算](../examples/henon_shear_certificate.py)

第 11.25 节用两张筛轮和全部切口的方向差比较两个同密度日程。运行 <code>python figures/henon-tiles.py</code> 可再生成。[图 11.25.1](henon-tiles.png) · [绘图程序](henon-tiles.py) · [图解](../chapters/3-11-henon-tiles.md#drive) · [整数证书](../examples/henon_drive.py)

第 11.26 节左图逐行展示四种角秩排列和相反的两层增量，右图比较两种借位规则混用时的单点与长窗积分方差降幅。运行 <code>python figures/cross-layer.py</code> 可再生成。[图 11.26.1](cross-layer.png) · [绘图程序](cross-layer.py) · [图解](../chapters/3-11-cross.md#figure) · [有理区间](../examples/henon_cross_certificate.py)

第 11.27 节左图用位置号给出每个源位的等待层数，右图展示前块反向复用在不同延迟下的方差降幅。运行 <code>python figures/delayed-returns.py</code> 可再生成。[图 11.27.1](delayed-returns.png) · [绘图程序](delayed-returns.py) · [图解](../chapters/3-11-memory.md#figure) · [无穷和区间](../examples/henon_memory_certificate.py)

第 11.28 节左图给出一次交汇沿两步 Hénon 映射造成的相反变化，右图按方块边长统计同时触及的比例。运行 <code>python figures/henon-fold.py</code> 可再生成。[图 11.28.1](henon-fold.png) · [绘图程序](henon-fold.py) · [相消例](../chapters/3-11-fold.md#witness) · [整数触及表](../examples/henon_fold_contact.py)

第 11.29 节展示筛轮双命中选出的三个角格及两项总方差同时下降的规则。运行 <code>python figures/henon-align.py</code> 可再生成。[图 11.29.1](henon-align.png) · [绘图程序](henon-align.py) · [逐行读数](../chapters/3-11-align.md#figure) · [区间证书](../examples/henon_align_certificate.py)

第 11.30 节展示八行路径互解、首层掩码的离散 Fourier 峰值及整数高度窗的方差分解。运行 <code>python figures/henon-full.py</code> 生成。[图 11.30.1](henon-full.png) · [绘图程序](henon-full.py) · [图解](../chapters/3-11-full.md#figure) · [精确方差](../examples/henon_full_energy.py)

第 11.31 节比较三种首位读法、任意两位置换的投影证书与首组方差。运行 <code>python figures/henon-grouped.py</code> 生成。[图 11.31.1](henon-grouped.png) · [绘图程序](henon-grouped.py) · [投影证书](../examples/henon_grouped_certificate.py) · [读数说明](../chapters/3-11-grouped.md#figure)

第 11.32 节比较同源与独立重配的局部变化、三个连续倍增窗及渐近振幅界。运行 <code>python figures/henon-common.py</code> 生成。[图 11.32.1](henon-common.png) · [绘图程序](henon-common.py) · [整窗积分](../examples/henon_common_window.py) · [读数说明](../chapters/3-11-common.md#figure)

第 11.33 节展示临界偏移的同频符号，四种速度分配的均方误差及混合方差。运行 <code>python figures/henon-twoway.py</code> 生成。[图 11.33.1](henon-twoway.png) · [绘图程序](henon-twoway.py) · [读数说明](../chapters/3-11-twoway.md#controls)

第 11.34 节比较三种组长的均方根指数，并展示主部偏差的周期极限和临界系数优化。运行 <code>python figures/henon-merge.py</code> 生成。[图 11.34.1](henon-merge.png) · [绘图程序](henon-merge.py) · [读数说明](../chapters/3-11-merge.md#figure)

第 11.35 节比较共享相位的方差降幅、主导角格深度及两块协方差随高度窗的变号。运行 <code>python figures/henon-phase-memory.py</code> 生成。[图 11.35.1](henon-phase-memory.png) · [绘图程序](henon-phase-memory.py) · [读数说明](../chapters/3-11-phase-memory.md#figure)

第 11.36 节比较六组共振的平移极值、实际速度下的窗方差及三阶筛轮乘积。运行 <code>python figures/henon-winding.py</code> 生成。[图 11.36.1](henon-winding.png) · [绘图程序](henon-winding.py) · [读数说明](../chapters/3-11-winding.md#figure)

第 11.37 节比较四包窗方差、长链极限和入口附近的协方差上界。运行 <code>python figures/henon-chain.py</code> 生成。[图 11.37.1](henon-chain.png) · [绘图程序](henon-chain.py) · [读数说明](../chapters/3-11-chain.md#figure)

第 11.38 节比较全包分散的层积分和端部平滑在三个高度窗里的方差。运行 <code>python figures/henon-nearby.py</code> 生成。[图 11.38.1](henon-nearby.png) · [绘图程序](henon-nearby.py) · [读数说明](../chapters/3-11-nearby.md#figure)

第 11.39 节比较相邻块同频投影、两阶方差比与全谱首项降幅。运行 <code>python figures/henon-joint.py</code> 生成。[图 11.39.1](henon-joint.png) · [绘图程序](henon-joint.py) · [读数说明](../chapters/3-11-joint.md#figure)

第 11.40 节比较局部倍角偏差与更低高度窗内零阶驻点的能量。运行 <code>python figures/henon-stationary-shear.py</code> 生成。[图 11.40.1](henon-stationary-shear.png) · [绘图程序](henon-stationary-shear.py) · [读数说明](../chapters/3-11-stationary-shear.md#figure)

第 11.41 节对照变频波的高度分布与相邻两阶的方差比。运行 <code>python figures/henon-chirp.py</code> 生成。[图 11.41.1](henon-chirp.png) · [绘图程序](henon-chirp.py) · [读数说明](../chapters/3-11-chirp.md#figure)

第 11.42 节并列四列相位、有限块格点求和与固定组宽指数下的驻相模板。运行 <code>python figures/henon-repeat.py</code> 生成。[图 11.42.1](henon-repeat.png) · [绘图脚本](henon-repeat.py) · [量纲及分母](../chapters/3-11-repeat.md#ratios)

第 11.43 节并列单支零点与反向系数、三项合计的理论指数及八点采样的振幅范围。运行 <code>python figures/henon-dual.py</code> 生成。[图 11.43.1](henon-dual.png) · [绘图脚本](henon-dual.py) · [参数与实算](../chapters/3-11-dual.md#figure)

第 11.44 节比较变周期与同周期的相邻角阶相关模，并列出临界振幅指数与重整化极限的积分曲线。运行 <code>python figures/henon-mobile.py</code> 生成。[图 11.44.1](henon-mobile.png) · [绘图脚本](henon-mobile.py) · [计算范围](../chapters/3-11-mobile.md#limit)

第 11.45 节比较两种共享筛孔规则，分别展示乘积周期的驻相模板、奇偶分读的格点相关和共享频带的极限收益。运行 <code>python figures/henon-shared.py</code> 生成。[图 11.45.1](henon-shared.png) · [绘图脚本](henon-shared.py) · [复算范围](../chapters/3-11-shared.md#run)

第 11.46 节画出四层同频符号、两层普通项积分及和差互补曲线。运行 <code>python figures/henon-joint-winding.py</code> 生成。[图 11.46.1](henon-joint-winding.png) · [绘图脚本](henon-joint-winding.py) · [计算范围](../chapters/3-11-joint-winding.md#data)

第 11.47 节比较三种余数标签的加权能量，计算完整方差降幅在一个对数周期上的变化。运行 <code>python figures/henon-growing-classes.py</code> 生成。[图 11.47.1](henon-growing-classes.png) · [绘图脚本](henon-growing-classes.py) · [两种计算的范围](../chapters/3-11-growing-classes.md#run)

第 11.48 节比较共用筛孔的两种平移，分解整数、非整数以及六组空间频率的收益。运行 <code>python figures/henon-memory-overlap.py</code> 生成。[图 11.48.1](henon-memory-overlap.png) · [绘图脚本](henon-memory-overlap.py) · [实验范围](../chapters/3-11-memory-overlap.md#run)

第 11.49 节比较两条链各自运行和接通后的末层波、空间和与完整方差均值。运行 <code>python figures/henon-cross-chain.py</code> 生成。[图 11.49.1](henon-cross-chain.png) · [绘图脚本](henon-cross-chain.py) · [实验范围](../chapters/3-11-cross-chain.md#run)

第 11.50 节显示原权重下七孔表的总能量、单项占比及固定块的角阶分布。运行 <code>python figures/henon-critical-focus.py</code> 生成。[图 11.50.1](henon-critical-focus.png) · [绘图脚本](henon-critical-focus.py) · [误差及复算](../chapters/3-11-critical-focus.md#run)

第 11.51 节比较实际接收层数、两对投影偏差和邻近角阶能量。运行 <code>python figures/henon-sync-focus.py</code> 生成。[图 11.51.1](henon-sync-focus.png) · [绘图脚本](henon-sync-focus.py) · [复算](../chapters/3-11-sync-focus.md#run)

第 11.52 节展示六节点接力、前四个倍角和末节点残差。运行 <code>python figures/henon-relay.py</code> 生成。[图 11.52.1](henon-relay.png) · [绘图脚本](henon-relay.py) · [复算](../chapters/3-11-relay.md#run)

第 11.53 节展示绕数比的分母、命中间距和两侧合并残差。运行 <code>python figures/henon-offcenter.py</code> 生成。[图 11.53.1](henon-offcenter.png) · [绘图脚本](henon-offcenter.py) · [复算](../chapters/3-11-offcenter.md#run)

第 11.54 节展示整除回路、分谐波的最优权重和删项后重新拟合的代价。运行 <code>python figures/henon-mixed-network.py</code> 生成。[图 11.54.1](henon-mixed-network.png) · [绘图脚本](henon-mixed-network.py) · [复算](../chapters/3-11-mixed-network.md#run)

第 11.55 节展示每条边有独立公共网格时的最优分配与邻波抵消。运行 <code>python figures/henon-shared-grid.py</code> 生成。[图 11.55.1](henon-shared-grid.png) · [绘图脚本](henon-shared-grid.py) · [复算](../chapters/3-11-shared-grid.md#run)

第 11.56 节展示不同素数分母上的反相读数和两点近似筛选。运行 <code>python figures/henon-actual-frequency.py</code> 生成。[图 11.56.1](henon-actual-frequency.png) · [绘图脚本](henon-actual-frequency.py) · [复算](../chapters/3-11-actual-frequency.md#run)

第 11.57 节展示共用筛孔的差频关系与中心旁瓣。运行 <code>python figures/henon-difference-network.py</code> 生成。[图 11.57.1](henon-difference-network.png) · [读图与复算](../chapters/3-11-difference-network.md#run)

第 11.58 节展示两支波逐轮接收旁瓣，比较单组含中心能量和多组抵消后的剩余能量。用 <code>python figures/henon-recursive-lobes.py</code> 生成。[图 11.58.1](henon-recursive-lobes.png) · [读图与复算](../chapters/3-11-recursive-lobes.md#run)

第 11.59 节比较同分母复制在目标段与低频段的振幅倍率，核对三角权和。用 <code>python figures/henon-shared-denominator.py</code> 生成。[图 11.59.1](henon-shared-denominator.png) · [读图与复算](../chapters/3-11-shared-denominator.md#run)

第 11.60 节画出逐列的筛除重数和两种中心排法的条件交叉项。用 <code>python figures/henon-column-scales.py</code> 生成。[图 11.60.1](henon-column-scales.png) · [读图与复算](../chapters/3-11-column-scales.md#run)

第 11.61 节以 17 个根和 240 包比较两类角阶的方差。用 <code>python figures/henon-root-strata.py</code> 生成。[图 11.61.1](henon-root-strata.png) · [读图与复算](../chapters/3-11-root-strata.md#run)

第 11.62 节用三层有限表检验空间与角度的双重整除条件。用 <code>python figures/henon-growth-exponent.py</code> 生成。[图 11.62.1](henon-growth-exponent.png) · [读图与复算](../chapters/3-11-growth-exponent.md#run)

第 11.63 节用 56 个整数标签比较中心抵消与两侧的邻频。用 <code>python figures/henon-integer-growth.py</code> 生成。[图 11.63.1](henon-integer-growth.png) · [读图与复算](../chapters/3-11-integer-growth.md#run)

第 11.64 节用四类联合表比较两个空间模和独立列抽样的分数模方差。用 <code>python figures/henon-joint-modes.py</code> 生成。[图 11.64.1](henon-joint-modes.png) · [读图与复算](../chapters/3-11-joint-modes.md#run)

第 11.65 节比较两个移动接收端的共同地址、反号振幅和相对能量。用 <code>python figures/henon-moving-receivers.py</code> 生成。[图 11.65.1](henon-moving-receivers.png) · [读图与复算](../chapters/3-11-moving-receivers.md#run)

第 11.66 节显示两轮奇分母接收消去已有旁瓣的效果。用 <code>python figures/henon-odd-scale.py</code> 生成。[图 11.66.1](henon-odd-scale.png) · [读图与复算](../chapters/3-11-odd-scale.md#run)

第 11.67 节比较根的物理次序、非倍数角阶的有限费用和十二份平移的频率响应。用 <code>python figures/henon-root-order.py</code> 生成。[图 11.67.1](henon-root-order.png) · [读图与复算](../chapters/3-11-root-order.md#run)

第 11.68 节比较扇区轮排与同色连排在全部空间指标上的权重。用 <code>python figures/henon-sector-joint.py</code> 生成。[图 11.68.1](henon-sector-joint.png) · [读图与复算](../chapters/3-11-sector-joint.md#run)

在书稿根目录运行以下命令可生成两张中文图。脚本使用 Python 3、NumPy、Matplotlib，图 8 的程序会输出实际计数。重算图 9 的原始 notebook 还使用 SciPy。八份 notebook 保留归档的输入、输出及内核元数据，可直接在书稿目录中打开。

~~~sh
python figures/bifurcation.py
python figures/lrl-frequency.py
~~~

本版复核了图 3 的完整参数网格、图 7 的末端块熵数值、图 8 的五百万步累计频率、图 9 的一千万步加权估计。后两项把本机结果与出版图或归档输出并列。图 4 的两条参考参数另用区间包围给出数学验证。图 5、6、10 采用出版图像与归档计算说明，其中图 6、10 的随机分支未在原程序中固定种子。原图和复算图之间的差异可在相应章节查阅。

若需重新提取期刊图，将表前链接中的正式版 PDF 下载到书稿根目录并命名为 original-article.pdf。安装 PyMuPDF 后，在书稿根目录运行下列命令，图像默认写入 figures/originals。[提取脚本](extract-originals.py)

~~~sh
python figures/extract-originals.py original-article.pdf
~~~

**署名与版本。** 期刊原图署名 Liang Wang（2026），出版页标注 © The Author(s)，采用 CC BY 4.0。随书的原始 notebook 与作者归档逐文件一致，保留归档所附 Apache License 2.0 文本。两张中文改绘在对应章节写明了数据来源、运算口径与版面变更。[论文图像许可](https://creativecommons.org/licenses/by/4.0/) · [随代码的 LICENSE](notebooks/LICENSE) · [作者原始代码目录](https://github.com/maris205/hilbert-polya-structure/tree/133fba92087107b7251a1ef4706f3c683afa10e6/symplectic_map/docs/prior_work/legacy/1-prime_logistic)
