# 算术筛、筛层更新与轨道编码的 Lean 证明

以下文件各自只导入 Lean 自带的 `Init`，声明位于命名空间 `PrimeSieve` 中。在此目录执行以下命令即可分别检查。实测为 Lean 4.8.0（官方发布的 Windows x86-64 版本，提交 `df668f00e6c0`）。目录内的 `lean-toolchain` 为使用 elan 的读者选定同一版本。[Lean 4.8.0 发布页](https://github.com/leanprover/lean4/releases/tag/v4.8.0)

第一篇使用的证书包括筛词的布尔运算、平方窗、极限词和移位反例。第二篇第五章及其专题使用有限筛层的计数与历史分解。对于两篇共同出现的极限词 $RLR^\infty$，Lean 证明了逐坐标及逐前缀稳定。实现这个词的自治三点轨道及其与三个后缀的共轭在第四章给出书面证明。[第一章](../chapters/1-1-foundations.md) · [第四章](../chapters/2-4-quadratic-realization.md) · [第五章](../chapters/2-5-nonautonomous.md)

间隙合并（7.1）、整段历史的提升数（8.2）、加权首返行列式（9.1）和窗口谱的可辨识性反例（12.1）均在相应章节给出书面证明。[第七章](../chapters/2-7-return-memory.md) · [第八章](../chapters/2-8-history-language.md) · [第九章](../chapters/3-9-single-layer-spectrum.md) · [第十二章](../chapters/3-12-spectral-identifiability.md)

~~~sh
lean --version
lean SieveFoundations.lean
lean Euclid.lean
lean PrimeLayerUpdate.lean
lean SieveCountInformation.lean
lean PairContrast.lean
lean ShiftedHalfWheel.lean
lean ExclusivePairHistory.lean
lean QuadraticReset.lean
lean OrderedWindowReturns.lean
lean TwoSieveMemory.lean
lean RefreshFrequency.lean
lean InteriorRefresh.lean
lean LocalRefill.lean
lean RefillRank.lean
lean NaturalRefillBasin.lean
lean RefillRankInterval.lean
lean RefillGram.lean
lean RefillAutocorrelation.lean
lean RefillBorderMoment.lean
lean RefillWeightedReadout.lean
lean RefillBitBudget.lean
lean RefillTwoColumn.lean
lean DriftingGapSupport.lean
lean PrimeGapSix.lean
lean DrivenBandClock.lean
lean ConditionalGapTwelve.lean
lean HomometricReturns.lean
lean DrivenConditionalMass.lean
lean WordOpening.lean
lean RunEntropy.lean
lean HenonPhase.lean
lean HenonSieve.lean
lean PrimorialPhase.lean
lean PhaseWindow.lean
lean PhaseSemigroup.lean
lean ReturnCounting.lean
lean CenteredLifts.lean
lean SharedHole.lean
lean OriginCode.lean
lean SharedGraph.lean
lean MixedReturn.lean
lean DeterministicReturn.lean
lean HitAnticorrelation.lean
lean WindowIncrements.lean
lean SharedIntersections.lean
lean AdjacentIntersections.lean
lean ShearedIntersections.lean
lean SieveReversal.lean
lean HenonTiles.lean
lean CrossLayer.lean
lean DelayMatching.lean
lean HenonFold.lean
lean SieveAlignment.lean
lean FullCoupling.lean
lean TriangularReturn.lean
lean GroupedReturn.lean
lean CommonSource.lean
lean TwoWayReturn.lean
lean ScaleMerge.lean
lean PhaseMemory.lean
lean SieveWinding.lean
lean ResonanceChain.lean
lean NearbyPhase.lean
lean JointReturn.lean
lean StationaryShear.lean
lean ChirpResonance.lean
lean RepeatedLayer.lean
lean DualShear.lean
lean MobilePeriod.lean
lean SharedHoles.lean
lean JointWinding.lean
lean GrowingClasses.lean
lean MemoryOverlap.lean
lean CrossChain.lean
lean CriticalFocus.lean
lean SynchronousFocus.lean
lean NeighborRelay.lean
lean OffCenter.lean
lean MixedNetwork.lean
lean SharedGrid.lean
lean ActualFrequency.lean
lean DifferenceNetwork.lean
lean RecursiveLobes.lean
lean EndpointSpectrum.lean
~~~

| 正文位置 | Lean 声明 | 已检查的数学命题 |
|---|---|---|
| 第 12.426–12.427 节 | <code>unique_frequency</code>、<code>restore_all</code>、<code>side_plus_hits</code>、<code>side_minus_hits</code>、<code>energy_ratio</code> 等 | [同余、频率唯一性与递归能量的整数恒等式](RecursiveLobes.lean)。[相位密度](../chapters/3-12-recursive-lobes-table.md#main)、[抽样](../chapters/3-12-recursive-lobes-sampling.md#main)和[完整谱权衡](../chapters/3-12-recursive-lobes-trade.md#main)见正文。 |
| 第 12.438–12.441 节 | <code>hit_iff</code>、<code>positive_coeff</code>、<code>at_neg_one</code>、<code>at_cubic</code> 等 | [跨层命中与三叉递归的整数恒等式](SharedDenominator.lean)。[原权重](../chapters/3-12-shared-denominator-budget.md#main)与[多尺度下界](../chapters/3-12-shared-denominator-cost.md#main)见正文。 |
| 第 12.449–12.455 节 | <code>example_counts</code>、<code>cycle_sum</code>、<code>far_plateau</code>、<code>low_response</code>、<code>slope_span</code> 等 | [筛除重数、循环置换、三角权与斜率跨度](ColumnScales.lean)。[完整谱下界](../chapters/3-12-column-scales-bound.md#main)与[旧锥同阶界](../chapters/3-12-column-scales-tail.md#main)为书面证明。 |
| 第 12.467–12.473 节 | <code>diagonal_bound</code>、<code>remove_axes</code>、<code>light_mass</code>、<code>quadratic_budget</code> 等 | [非负核对角、两轴扣除与清分母的层数估计](RootStrata.lean)。核的 Fourier 表示、角带分析及[完整下界](../chapters/3-12-root-strata-bound.md#main)为书面证明。 |
| 第 12.475–12.486 节 | <code>mass_identity</code>、<code>recover</code>、<code>isolate</code>、<code>exponent_range</code>、<code>overlap_scaled</code> 等 | [等权原子、两种频率、指数算术和分档重叠](GrowthExponent.lean)。[连续核估计](../chapters/3-12-growth-exponent-kernel.md#main)和[渐近下界](../chapters/3-12-growth-exponent-bound.md#main)由正文证明。 |
| 第 12.487–12.498 节 | <code>offset_iff</code>、<code>hit_iff</code>、<code>two_stages</code>、<code>Rotation.selector</code>、<code>cubic_cost</code> 等 | [有符号整除、抽象旋转的根和及去分母的三次不等式](IntegerGrowth.lean)。[角带覆盖](../chapters/3-12-integer-growth-cover.md#main)与[完整方差](../chapters/3-12-integer-growth-full.md#main)由正文证明。 |
| 第 12.499–12.511 节 | <code>scaled_hit</code>、<code>fixed_offset</code>、<code>isolated_row</code>、<code>product_mask</code>、<code>odd_factor_forced</code>、<code>disjoint_windows</code> 等 | [同余、乘积掩码、奇偶与区间分离](JointModes.lean)。[分层方差](../chapters/3-12-joint-modes-fraction.md#main)和[多位置渐近估计](../chapters/3-12-joint-modes-mass.md#main)由正文证明。 |
| 第 12.512–12.523 节 | <code>frequency_iff</code>、<code>match_iff</code>、<code>fractional_iff</code>、<code>separated</code>、<code>aligned_bases</code> 等 | [同频、分数模与归一化地址](MovingReceivers.lean)。[完整方差](../chapters/3-12-moving-receivers-energy.md#main)和[多窗下界](../chapters/3-12-moving-receivers-guard.md#main)由正文证明。 |
| 第 12.524–12.535 节 | <code>hit_iff</code>、<code>center_iff</code>、<code>extra_power</code>、<code>offset_power</code>、<code>partner_iff</code> 等 | [奇分母、额外素因子幂和跨尺度同频](OddScale.lean)。[整数谱估计](../chapters/3-12-odd-scale-integer.md#main)和[双正核下界](../chapters/3-12-odd-scale-positive.md#main)由正文证明。 |
| 第 12.536–12.548 节 | <code>multiple_phase</code>、<code>selector</code>、<code>primitive_response</code>、<code>half_response</code>、<code>zero_response</code> 等 | [根编号、整包和十二项平移](RootOrder.lean)。在抽象旋转条件下核验有限恒等式。[递归分根的费用](../chapters/3-12-root-order-budget.md#main)及[分数谱下界](../chapters/3-12-root-order-floor.md#main)由正文证明。 |
| 第 12.549–12.564 节 | <code>histogram</code>、<code>second_moment</code>、<code>discrepancy</code>、<code>remainder_sum</code> 等 | [扇区颜色计数与弧段平方偏差](SectorJoint.lean)。证明连续轮排的有限组合恒等式。[接缝与频谱](../chapters/3-12-sector-joint-arc.md#main)和[完整方差](../chapters/3-12-sector-joint-balance.md#main)由正文论证。 |
| 第 12.415、12.418–12.419 节 | <code>scaled_triangle_iff</code>、<code>paired_order</code>、<code>one_large_error</code>、<code>half_support_cost</code> 等 | [差频、相位误差和清分母后的推论](DifferenceNetwork.lean)。[秩下界](../chapters/3-12-actual-frequency-rank.md#main)、[核估计](../chapters/3-12-difference-network-resistance.md#main)与[完整方差](../chapters/3-12-difference-network-total.md#main)见正文。 |
| 第 12.402–12.403、12.408 节 | <code>pairwise_coprime</code>、<code>half_turn</code>、<code>offset_residue</code>、<code>near_integer</code>、<code>frequency_bound</code> 等 | [辅助分母和误差的整数算术](ActualFrequency.lean)。[两点筛选](../chapters/3-12-actual-frequency-sieve.md#main)和[完整谱证明](../chapters/3-12-actual-frequency-total.md#main)见正文。 |
| 第 12.385、12.388 节 | <code>shared_iff</code>、<code>no_small_left</code>、<code>branch_hits</code>、<code>replica_step_iff</code>、<code>replica_coincidence</code> 等 | [交点与相位复制](SharedGrid.lean)。[中心下界](../chapters/3-12-shared-grid-rule.md#main)和[平移筛选](../chapters/3-12-shared-grid-cover.md#main)见正文。 |
| 第 12.367、12.371、12.375、12.377 节 | <code>common_grid_iff</code>、<code>lifted_hit</code>、<code>diamond_eq_survivor</code>、<code>missing_six</code>、<code>harmonic_multiplier</code> 等 | [混合回路的整数恒等式](MixedNetwork.lean)。[完整谱渐近](../chapters/3-12-mixed-network-total.md#main)和[平移后下界](../chapters/3-12-mixed-network-comb.md#main)见正文。 |
| 第 12.354、12.357、12.359–12.360 节 | <code>lifted_mask_iff</code>、<code>center_missed</code>、<code>rough_hit</code>、<code>hit_count</code> 等 | [非整倍数的共振与计数](OffCenter.lean)。[原权重](../chapters/3-12-offcenter-energy.md#main)及[完整下界](../chapters/3-12-offcenter-lower.md#main)见正文。 |
| 第 12.339、12.345 节 | <code>resonance_iff</code>、<code>consecutive_hits</code>、<code>parent_hit_iff</code>、<code>iterated_lift</code> 等 | [邻阶整数命中与网格提升](NeighborRelay.lean)。[逐链相消](../chapters/3-12-relay-telescope.md#main)和[一般下界](../chapters/3-12-relay-lower.md#main)的分析证明见正文。 |
| 第 12.326–12.328 节 | <code>spacing_dvd_iff</code>、<code>alias_period</code>、<code>match_divisors</code>、<code>shared_dvd</code> 等 | [同频命中及共同因子](SynchronousFocus.lean)。取目标整数为角阶的平方。[逐窗下界](../chapters/3-12-sync-floor.md#main)和[同步构造](../chapters/3-12-sync-construction.md#main)的分析证明见正文。 |
| 第 12.313、12.318、12.320 节 | <code>focused_order</code>、<code>off_multiple_gap</code>、<code>same_remainder</code>、<code>grid_iff</code>、<code>grid_cover</code> 等 | [集中角阶、检测同余及重复网格](CriticalFocus.lean)。[跨尺度界](../chapters/3-12-critical-scale.md#main)和[高度分布](../chapters/3-12-critical-density.md#density)的分析证明见正文。 |
| 第 12.302 节 | <code>path_product</code>、<code>denominator_survives</code>、<code>no_cycle</code>、<code>path_length</code>、<code>partner_budget</code> 等 | [跨链匹配路径与整数平方和](CrossChain.lean)。[交叉收益](../chapters/3-12-cross-chain-mean.md#main)和[完整谱下界](../chapters/3-12-cross-chain-floor.md#finish)的分析证明见正文。 |
| 第 12.291 节 | <code>cancel_memory</code>、<code>shared_index</code>、<code>spatial_dvd</code>、<code>winding_descent</code>、<code>finite_reach</code> 等 | [共享分母、整除和可达层距](MemoryOverlap.lean)。[完整方差估计](../chapters/3-12-long-memory-rule.md#main)和[连续长链](../chapters/3-12-long-memory-chain.md#main)的分析证明见正文。 |
| 第 12.281–12.283 节 | <code>first_order_isolated</code>、<code>representative_cover</code>、<code>unit_order_collision</code>、<code>scaled_mod_injective</code> 等 | [余数隔离、代表与角阶](GrowingClasses.lean)。[空间零阶的累计估计](../chapters/3-12-growing-floor.md#main)及[完整下界](../chapters/3-12-growing-rule.md#main)见正文。 |
| 第 12.273–12.275、12.278 节 | <code>half_band</code>、<code>unique_period</code>、<code>four_layer_table</code>、<code>second_addresses</code> 等 | [同频分解、四分之一圈符号及早层伙伴](JointWinding.lean)。[和差下界](../chapters/3-12-joint-projection.md#main)与[振幅比较](../chapters/3-12-joint-partners.md#size)的分析部分见正文。 |
| 第 12.263、12.267 节 | <code>shared_index</code>、<code>order_range</code>、<code>winding_descent</code>、<code>double_address</code>、<code>no_earlier_partner</code> 等 | [相邻层的共享指标与两倍地址](SharedHoles.lean)。[分读下界](../chapters/3-12-shared-parity.md#floor)和[完整方差比较](../chapters/3-12-shared-law.md#main)的分析部分见正文。 |
| 第 12.257、12.259 节 | <code>cross_gap</code>、<code>prime_nonmultiple_gap</code>、<code>address_separation</code>、<code>double_address_range</code>、<code>fourfold_divisor</code> 等 | [移动频带的素数分母与同址倍角](MobilePeriod.lean)。[有理频带展开](../chapters/3-12-mobile-rational.md#main)、[振幅判据](../chapters/3-12-mobile-threshold.md#main)与[重整化极限](../chapters/3-12-mobile-limit.md#main)见正文。 |
| 第 12.254 节 | <code>first_two_residues</code>、<code>second_band_pairs</code>、<code>double_address</code> | [第二带的余数、因数分解与整数地址](DualShear.lean)。[解析分离](../chapters/3-12-dual-separation.md#main)和[全窗下界](../chapters/3-12-dual-period.md#main)见正文。 |
| 第 11.43、12.244、12.245 节 | <code>three_blocks</code>、<code>three_sum</code>、<code>first_two</code>、<code>width_residual</code>、<code>below_quarter</code> 等 | [双谐波的三块日程、三次单位根、余量系数与指数门槛](DualShear.lean)。[渐近余量](../chapters/3-12-dual-rate.md#main)和[完整计数](../chapters/3-12-dual-cycle.md#main)的分析证明见正文。 |
| 第 11.42、12.234、12.235、12.237 节 | <code>rational_schedule</code>、<code>separation</code>、<code>forward_blocks</code>、<code>forward_disjoint</code>、<code>quarter_sum</code>、<code>strict_margin</code> 等 | [重复层的离散日程、四相位与有理数界](RepeatedLayer.lean)。[Bessel 振幅](../chapters/3-12-repeat-bessel.md#main)、[全谱下界](../chapters/3-12-repeat-minimum.md#main)与[端部衰减律](../chapters/3-12-repeat-rate.md#statement)见正文。 |
| 第 11.41、12.228 节的变频驻点 | <code>twice_square_ne_square</code>、<code>no_twice_square</code>、<code>order_bound</code>、<code>scale_bounds</code>、<code>no_fourfold</code>、<code>same_scale</code>、<code>isolated</code> | [二进尺度与相遇整数条件](ChirpResonance.lean)。[交点积分](../chapters/3-12-chirp-overlap.md#integral)与[全谱下界](../chapters/3-12-chirp-chain.md#main)见正文。 |
| 第 11.40、12.213–12.221 节的零阶驻点 | <code>no_adjacent</code>、<code>square_ratio</code>、<code>scale_sixteen_match</code>、<code>disjoint_or_distinct</code>、<code>periodic_first_overlap</code> 等 | [频率碰撞与区间相交的整数条件](StationaryShear.lean)。[驻相](../chapters/3-12-shear-zero.md#main)、[全谱结论](../chapters/3-12-shear-floor.md#main)及[缩幅门槛](../chapters/3-12-shear-decay.md#main)见正文。 |
| 第 11.39、12.206–12.212 节的跨阶相遇 | <code>product_two_sign</code>、<code>cancel_two_iff</code>、<code>rational_schedule</code>、<code>repeated_pair</code>、<code>lower_neighbor</code>、<code>upper_neighbor</code>、<code>dyadic_step_two</code>、<code>dyadic_step_four</code> 等 | [有限频率、邻层和整数比较](JointReturn.lean)。[全谱公式](../chapters/3-12-joint-energy.md#main)、[全周期证明](../chapters/3-12-joint-gain.md#main)及[四带范数递推](../chapters/3-12-joint-finite.md#four)见正文。 |
| 第 11.38、12.198 节的近邻角格 | <code>complementary</code>、<code>code_bound</code>、<code>code_injective</code>、<code>code_surjective</code>、<code>code_bijection</code>、<code>unshift</code>、<code>shifted_injective</code>、<code>shifted_bijection</code> | [前缀覆盖、互补和循环平移](NearbyPhase.lean)。[连续余项](../chapters/3-12-near-taper.md#noise)及[全谱定理](../chapters/3-12-near-floor.md#main)见书面证明。 |
| 第 11.37、12.191、12.195 节的共振链与重数 | <code>chain_bound</code>、<code>length_bound</code>、<code>no_infinite_descent</code>、<code>doubling_sharp</code>、<code>product_invariant</code>、<code>power_alias</code>、<code>power_edges</code>、<code>support_once</code>、<code>collision_identity</code> | [严格链长、幂次标号和有限计数](ResonanceChain.lean)。[方差下界](../chapters/3-12-chain-bound.md#main)和[全谱首项](../chapters/3-12-chain-total.md#main)见书面证明。 |
| 第 11.36、12.184、12.187 节的无界绕数 | <code>unbaker_baker</code>、<code>baker_unbaker</code>、<code>angle_alias</code>、<code>height_alias</code>、<code>joint_alias</code>、<code>factor_alias</code>、<code>phase_alias</code> | [有限条带双射、频率相遇与模平移](SieveWinding.lean)。[连续面积](../chapters/3-12-wind-return.md#map)、[实谱误差](../chapters/3-12-wind-product.md#product)与[渐近下界](../chapters/3-12-wind-escape.md#total)见书面证明。 |
| 第 11.35、12.176–12.177 节的共享相位 | <code>walsh_diag</code>、<code>walsh_off</code>、<code>mean_zero</code>、<code>layer_energy</code>、<code>opposite_cost</code>、<code>opposite_pair</code> | [有限公共方向的正交性与反号配对能量](PhaseMemory.lean)。[连续角度协方差](../chapters/3-12-phase-energy.md#pair)与[跨块渐近](../chapters/3-12-phase-gain.md#main)见书面证明。 |
| 第 11.34、12.168 节的多尺度合并 | <code>decode_encode</code>、<code>encode_decode</code>、<code>folded_threshold</code>、<code>unique_preimage</code>、<code>merge_mass</code> | [标号双射、有理门槛及倒速度总量](ScaleMerge.lean)。[实角折叠](../chapters/3-12-merge-fold.md#fold)与[临界指数](../chapters/3-12-merge-balance.md#main)见书面证明。 |
| 第 11.33、12.160–12.165 节的反馈 | <code>input_roundtrip</code>、<code>paired_balance</code>、<code>mixed_probe</code>、<code>forced_reinforcement</code> | [八行双射、配对守恒、零投影与同频符号](TwoWayReturn.lean)。[自伴性](../chapters/3-12-twoway-operator.md#operator)与[混合方差下界](../chapters/3-12-twoway-bound.md#main)见书面证明。 |
| 第 11.32 节的同源对照 | <code>walsh_energy</code>、<code>polarization</code>、<code>window_reduction_iff</code>、<code>binary_product_gap</code> | [四字均值表与有限窗](CommonSource.lean)的整数恒等式和抵消判据。[谱下界](../chapters/3-12-common-window.md#main)为书面证明。 |
| 第 11.31、12.148 节的分组读取 | <code>rotate_cycle</code>、<code>four_rows</code>、<code>no_common_bit</code>、<code>transfer_prefix</code>、<code>odd_different</code> | [两位字的循环与反解](GroupedReturn.lean)、四行排列、不同重数下半组的两种选择。条件熵和谱下界见[书面证明](../chapters/3-12-grouped-rule.md#rule)。 |
| 第 11.30、12.137–12.138 节的共同输入 | <code>four_prefixes</code>、<code>block_permutation</code>、<code>decode_encode</code>、<code>prefix_determined</code>、<code>sibling_previous</code> | [相位圆](FullCoupling.lean)的格点与排列，[三角递推](TriangularReturn.lean)的逐位互逆、前缀传递和兄弟方向。概率和谱估计见[正文](../chapters/3-12-full-path.md#entropy)。 |
| 第 11.29、12.131–12.136 节的几何对齐 | <code>SieveAlignment.wheel</code>、<code>baker_inverse</code>、<code>destination_unique</code>、<code>contact_unique</code>、<code>free_address</code> | 筛轮频数、离散对合、角字分岔与独用地址。渐近方差及概率界为书面证明。[Lean 文件](SieveAlignment.lean) · [映射](../chapters/3-12-align-rule.md#baker) · [独用位](../chapters/3-12-align-isolation.md#bits) |
| 第 11.28、12.125 节的非局部返回 | <code>HenonFold.target_parent</code>、<code>target_unique</code>、<code>drive_inverse</code>、<code>orbit4</code>、<code>row_counts</code>、<code>cancellation</code> | 祖格、延迟、任意有限步可逆及给定方向下的四行计数与完全相消。[Lean 文件](HenonFold.lean) · [地址](../chapters/3-12-fold-rule.md#match) · [算例](../chapters/3-11-fold.md#witness) |
| 第 12.119–12.120 节的错开复用 | <code>DelayMatching.target_unique</code>、<code>link_unique</code>、<code>path_distinct</code>、<code>uniform_rank</code>、<code>distance_sum</code> | 角格字、单路径输入、两路径的连接限制、等概率计数与整数距离求和。[Lean 文件](DelayMatching.lean) · [匹配](../chapters/3-12-memory-rule.md#match) · [距离](../chapters/3-12-memory-kernel.md#kernel) |
| 第 12.114–12.115 节的两层共用 | <code>CrossLayer.checkerboard</code>、<code>rank_permutation</code>、<code>mixed_uniform</code>、<code>packet_energy</code>、<code>negative_example</code> | 四行置换、平衡条件、邻格供位的均匀性、整数能量等式与相消例。渐近常数及下界见书面证明。[Lean 文件](CrossLayer.lean) · [四行](../chapters/3-12-cross-fair.md#example) · [借位](../chapters/3-12-cross-rule.md#borrow) |
| 第 6.21 节的两种筛词 | <code>SieveReversal.same_counts</code>、<code>support_plus</code>、<code>support_minus</code>、<code>cuts_plus</code>、<code>cuts_minus</code> | 模 3、5、7 局部计数，整轮 105 的脉冲与反射切口。[Lean 文件](SieveReversal.lean) · [筛词](../chapters/2-6-henon-reversal.md#pair) |
| 第 12.110、12.112 节的二维返回 | <code>HenonTiles.henon_inverse</code>、<code>cat_inverse</code>、<code>lifted_area</code>、<code>unique_at</code>、<code>sharing_window</code>、<code>isolated_row</code> | 格点可逆、前缀、共用方向的层次与近邻排斥。极限及算子结论另见书面证明。[Lean 文件](HenonTiles.lean) · [网格](../chapters/3-12-henon-tiles.md#grid) · [前缀](../chapters/3-12-tile-isolation.md#prefix) |
| 第 12.103–12.104 节的剪切 | <code>ShearedIntersections.lifted_area</code>、<code>shear_inverse</code>、<code>source_collision</code>、<code>same_parent_independent</code>、<code>shifted_energy</code>、<code>gains_iff_opposite</code> | 整数提升的面积式、模剪切、有限方向与给定权重下的判号。积分权重与谱的渐近结论见正文。[Lean 文件](ShearedIntersections.lean) · [构造](../chapters/3-12-shear-map.md#rule) · [距离乘积](../chapters/3-12-shear-kernel.md#gain) |
| 第 12.97 节的相邻位置块 | <code>AdjacentIntersections.next_pairs</code>、<code>two_layer_change</code>、<code>combined_factor</code>、<code>concave_delta</code>、<code>convex_delta</code> | 两层交换的整数平方恒等式及离散凹凸判号。协方差核与反集中使用书面证明。[Lean 文件](AdjacentIntersections.lean) · [两层代价](../chapters/3-12-adjacent-rule.md#change) · [核恒等式](../chapters/3-12-adjacent-kernel.md#dual) |
| 第 12.89–12.92 节的共享方向 | <code>SharedIntersections.paired_difference</code>、<code>history_reversal</code>、<code>mixed_products</code>、<code>unique_rule</code> | 有限方差与历史树，整数权重下十六种符号规则的分类。核、实数权重与最优性证书另见正文。[Lean 文件](SharedIntersections.lean) · [规则](../chapters/3-12-sharing-rule.md#rule) · [两项增益](../chapters/3-12-sharing-area.md#unique) |
| 第 12.79–12.80 节的区间计数和二次式 | <code>WindowIncrements.shell_eq_sub</code>、<code>grid_shell_error</code>、<code>potential_steps</code>、<code>four_row_scaled</code>、<code>combined_sq</code> | 半开区间计数、整数中点误差、共用符号的有限平方界。指数舍入、极限分布和谱比较由正文证明。[Lean 文件](WindowIncrements.lean) · [区间表](../chapters/3-12-interval-feedback.md#drop) |
| 第 12.73 节的多重命中与负相关 | <code>HitAnticorrelation.wheel_table</code>、<code>covariance_numerator</code>、<code>union_table_det</code>、<code>opposite_pair</code>、<code>regroup</code>、<code>suppression_iff</code>、<code>negative_needed</code> | 从模逆恢复两孔整轮表，删去全未命中格后的行列式，有限整数贡献的平方和与正负交叉项。未形式化谱估计与反馈舍入。[Lean 文件](HitAnticorrelation.lean) · [命中与条件协方差](../chapters/3-12-anticorrelation-sieve.md#conditioning) |
| 第 12.66 节的有限筛轮 | <code>DeterministicReturn.cell_append</code>、<code>prefix_cell</code>、<code>cell_eq_iff</code>、<code>one_visit</code>、<code>visits_exact</code>、<code>visits_bound</code> 及相应的 CRT 声明、<code>layers_3_5_7</code> | 两种有限编码的细分、余类唯一性、整轮与任意连续窗的单格计数。直接读取余类时要求逆元证书。未涉及后续按表选角和谱估计。[Lean 文件](DeterministicReturn.lean) · [角格与筛轮](../chapters/3-12-deterministic-wheel.md#digits) |
| 第 12.58–12.59 节的交换返回 | <code>MixedReturn.twist_twice</code>、<code>twist_commutes_iff</code>、<code>twist_green</code>、<code>two_segments</code>、<code>preserves_inner</code>、<code>green_cancel</code>、<code>det_mul</code>、<code>det_segment</code>、<code>trace_two</code>、<code>trace_correction</code>、<code>quarter_solution</code> 等 | 保内积接合、两段消元与整数矩阵恒等式。四分之一圈取整数复坐标，通用代数适用于保内积变换。算子域、极限和谱计数见正文。[Lean 文件](MixedReturn.lean) · [交换返回](../chapters/3-12-mixed-boundary.md#boundary) · [特征方程](../chapters/3-12-mixed-transfer.md#equation) |
| 第 12.51 节的共孔距离图 | <code>SharedGraph.same_hole</code>、<code>parity_flip</code>、<code>chain</code>、<code>overlap</code>、<code>to_one</code>、<code>connected</code>、<code>gap_sub</code>、<code>gap_add</code>、<code>form_bound</code>、<code>regroup</code>、<code>row_bound</code> | 原点图的游走长度界、奇偶二分及非负整数边权下的有限二次型界。孤点分类、算子极限和谱计数由正文证明。[Lean 文件](SharedGraph.lean) · [距离图](../chapters/3-12-graph-operator.md#graph) |
| 第 12.45 节的原点编码 | <code>OriginCode.hit_classes</code>、<code>split_cell</code>、<code>ordered</code>、<code>same_code_iff</code>、<code>origin_tail</code>、<code>periodic</code>、<code>collision_prefix</code>、<code>collision_tail</code> | 两类整除、有限字的区间次序和碰撞。大于 31 的层由素数的乘积整除性质排除。无穷极限、三点权重和谱估计由正文证明。[Lean 文件](OriginCode.lean) · [原点编码](../chapters/3-12-origin-code.md#code) |
| 第 12.40 节的筛孔方差 | <code>SharedHole.covariance</code>、<code>variance</code>、<code>hit_total</code>、<code>exclusive</code>、<code>hole_covariance</code> | 整数列表清分母后的协方差、平方差公式与单余类命中。条件概率、无穷筛层和谱渐近由正文证明。[Lean 文件](SharedHole.lean) · [逐层分解](../chapters/3-12-shared-hole.md#variance) |
| 第 12.36 节的居中提升 | <code>CenteredLifts.decode_encode</code>、<code>encode_decode</code>、<code>prefix_mod</code>、<code>midpoint</code>、<code>centered_lift</code>、<code>signed_decode</code> | 有限混合进位数码的双向恢复、前缀取模及奇基数的居中展开。无穷展开的分布及谱估计由正文证明。[Lean 文件](CenteredLifts.lean) · [提升数码](../chapters/3-12-crt-coupling.md#digits) |
| 第 12.34 节的有限双曲线分割 | <code>ReturnCounting.split_count</code>、<code>full_rectangle</code>、<code>product_split</code>、<code>hyperbola</code> | 任意有限列表按重数计入，验证两支覆盖和交叠项的容斥公式及自然数乘积的平方根截断。实数频率比较、无限维算子和渐近律在正文证明。[Lean 文件](ReturnCounting.lean) · [计数公式](../chapters/3-12-return-counting.md#count) |
| 第 12.25、12.29 节的有限符号串 | <code>PhaseSemigroup.steps_states</code>、<code>states_steps</code>、<code>steps_as_products</code>、<code>states_append</code>、<code>even_product</code>、<code>odd_cancel</code> | 给定初相，层间换号与各层相位相互恢复。偶数个相位的乘积只读交替区间中的删除奇偶，奇数个相位的乘积在两种相反入口下相消。联合独立性及极限谱另有书面证明。[Lean 文件](PhaseSemigroup.lean) · [有限展开](../chapters/3-12-joint-entrances.md#walsh) · [谱方向](../chapters/3-12-sieve-generator.md#spectrum) |
| 第 12.24 节的同掩码窗口 | <code>PhaseWindow.phase_transport</code>、<code>ratio_constant</code>、<code>weighted_transport</code>、<code>even_eq</code>、<code>square_eq</code>、<code>symm_twice</code> | 从两个任意入口证明相同掩码下的相位比保持，带符号和只差一个入口符号，偶函数读数相同。另验整数对称化 $Q^2=2Q$。渐近独立和几何近似由正文论证。[Lean 文件](PhaseWindow.lean) · [定理 12.74](../chapters/3-12-next-prime-limit.md#transfer) |
| 第 6.19 节的相位重整化 | <code>PrimorialPhase.site_identity</code>、<code>dvd_iff_site</code>、<code>phase_on_block</code>、<code>phase_renormalization</code>、<code>phase_after_sieving</code> | 对满足继承条件的掩码，证明候选删点的整除判据和任意位置的整商递推。互素性、连续圆上的表示和渐近估计见正文。[Lean 文件](PrimorialPhase.lean) · [定理 6.52](../chapters/2-6-primorial-phase.md#step) |
| 第 12.11 节的相位与删除 | <code>HenonSieve.run_append</code>、<code>changed_eq</code>、<code>split_pairs</code>、<code>pairs_bounds</code>、<code>phase_change_iff</code>、<code>deleted_append</code>、<code>deletion_balance</code>、<code>deletion_bounds</code>、<code>exact_iff</code> | 对嵌套词的相对相位，证明连续删除的奇偶判据、分块漏计公式、上下界与无漏计条件。整轮的数论估计与几何乘子另有书面证明。[Lean 文件](HenonSieve.lean) · [引理 12.24](../chapters/3-12-henon-phase-recovery.md#flip) |
| 第 6.17、12.9 节的两种相位编码 | <code>HenonPhase.decode_encode</code>、<code>legal_encode</code>、<code>same_word_iff</code>、<code>closes_every</code>、<code>closes_onOne</code>、<code>encode_append</code>、<code>repeat_iff</code> | 对任意有限比特词验证解码、禁相邻同号组、两相位重合条件、相位闭合与重复词条件。四盒的几何实现和熵由正文证明，禁词与乘子另用整数区间核验。[Lean 文件](HenonPhase.lean) · [定理 6.48](../chapters/2-6-henon-lift.md#two-lifts) · [周期计数](../chapters/3-12-henon-periodic-trace.md#zeta) |
| 第 10.7 节的端点矩阵 | <code>EndpointSpectrum.weight_lt</code>、<code>last_mark</code>、<code>marked_bounds</code>、<code>column_bounds</code>、<code>row_bounds</code> | 清分母后证明每行首项与同列首项组的有限几何求和界。迹范数、无限维谱及相位反演由正文证明。[Lean 文件](EndpointSpectrum.lean) · [引理 10.7](../chapters/3-10-language-schatten.md#entry-weight) |
| 第 6.14 节的禁串计数 | <code>RunEntropy.accept_bit</code>、<code>accept_iff</code>、<code>count_short</code>、<code>count_recurrence</code>、<code>count_step_sum</code>、<code>count_block_bounds</code>、<code>count_step_bounds</code>、<code>free_first</code> | 在布尔词上验证禁连续正号的判据、计数递推、增长比界以及首位自由时的计数。区间映射的符号实现、熵极限与非自治相变由正文证明。[Lean 文件](RunEntropy.lean) · [命题 6.30](../chapters/2-6-language-entropy.md#run-entropy) |
| 第 6.13 节的最少读出 | <code>WordOpening.mandatory_required</code>、<code>separates_iff_contains_mandatory</code> | 若某旧词仅在一个位置与新词不同，该位置必读。若所有必读位置合起来足以区分，能区分的观测集合恰为其超集。实际语言及其位置表由 Python 另行计算。[Lean 文件](WordOpening.lean) · [命题 6.28](../chapters/2-6-word-opening-census.md#minimum-readout) |
| 第 6.12 节的多次临界回访 | <code>WordOpening.orbit_inside</code>、<code>iterated_power_bounds</code>、<code>opens_iff</code>、<code>opening_sandwich</code>、<code>exists_open_iff</code> | 对任意词长参数 $r\ge1$，在有理初值和非负有理增量上验证正前缀、末位变号的充要条件、幂界和允许词的存在性。一般解析定理和实数渐近系数见书面证明。[Lean 文件](WordOpening.lean) · [式 (9)](../chapters/2-6-word-opening-laws.md#sharpness) |
| 第 6.11 节的四正号判据 | <code>DrivenConditionalMass.FourPositive.first_pair_negative</code>、<code>outer_exclusion</code>、<code>inner_support</code>、<code>conditioning_core</code>、<code>three_positive_counterexample</code> | 在第二窗的整个参数带上，核验输入、符号截断和前向像的整数包围。由此得到四正号下的两侧包含、六步禁制及三正号反例。[Lean 文件](DrivenConditionalMass.lean) · [定理 6.19](../chapters/2-6-gap12-critical-word.md#four-positive) |
| 第 6.11 节的短历史推送 | <code>DrivenConditionalMass.fresh_cells</code>、<code>two_step_cells</code>、<code>four_step_cells</code> | 对参数子带 $[1.539425,1.539431]$ 的零、二、四步历史，核验有序初值区间、各事件前向包围和未判定余量的最坏界。全窗二十四步历史及平方根系数另由 Python 整数区间程序复核。[前向细分](DrivenConditionalMass.lean) · [定理 6.22](../chapters/2-6-gap12-critical-word.md#finite-history) |
| 第 6.10 节的条件长度 | <code>ConditionalGapTwelve.conditional_edge</code>、<code>positive_length_difference</code> | 独立用前向区间细分核验整个参数带上的两个边界值及加权和，给出未归一化长度差的正下界。实区间解释与更精细的逆支包围见正文。[Lean 证书](ConditionalGapTwelve.lean) · [定理 6.16](../chapters/2-6-gap12-conditional-returns.md#conditional-branches) |
| 第 6.10 节的同谱轨道 | <code>HomometricReturns.TwoSided.covering_boxes</code>、<code>primitive_words</code>、<code>homometric_all_lags</code>、<code>conditional_starts</code> | 对两组 28 个区间核验严格覆盖、负相位、最小词周期、非旋转反射等价、全滞后点对计数和左右三点。实周期轨道的存在由正文的逆支不动点论证给出。文件还核验一对十六步单向反例。[Lean 证书](HomometricReturns.lean) · [定理 6.17](../chapters/2-6-gap12-conditional-returns.md#homometric-periodic) |
| 第 6.9 节的变参区间与两种三点构型 | <code>DrivenBandClock.no_odd_return</code>、<code>five_step_return</code>、<code>eight_phase_boxes</code>、<code>eight_step_derivative_bound</code>、<code>one_pair_per_eight</code>、<code>no_six_triples</code> | 证明两步归纳排除奇滞后，精确计算一个五步反例、九个相位区间和八步导数乘积界。另验证原强漂移参数带的端点平移恒等式及十六周期存在性用到的有限区间数据。实数上的包含关系及介值论证见正文。[Lean 证明](DrivenBandClock.lean) · [第六章 §6.9](../chapters/2-6-driven-band-clock.md) |
| 第 6.8 节的真实素数计数 | <code>PrimeGapSix.prime_support</code>、<code>pair_partition</code> | 对所有 $p>3$，证明间距 6 的端点指示等于相邻命中指示与两个互斥三点指示之和。该分解也适用于任何避开模 2、3 零类的候选集。[Lean 证明](PrimeGapSix.lean) · [正文](../chapters/2-6-first-return-laws.md#prime-gap-six) |
| 第 6.8 节的八步区间 | <code>DriftingGapSupport.checked_cells</code>、<code>forbidden_lag</code> | 在 625 个参数格逐格核验轨道整数包围盒的符号与第八步回到起始区间的余量，并证明两个允许相位的差无法是 $4\bmod 8$。实区间的包含关系、变参数归纳及筛轮渐近式见书面证明。[Lean 证明](DriftingGapSupport.lean) · [正文](../chapters/2-6-first-return-laws.md#eight-step-obstruction) |
| 第 12.8 节的两列约束 | <code>RefillTwoColumn.pair_energy</code>、<code>pair_lag</code>、<code>four_group_product</code> | 验证相邻组变换中的平方和、相邻乘积和以及四组时的因子分解。候选数和位数估计采用正文书面证明。[Lean 证明](RefillTwoColumn.lean) · [正文](../chapters/3-12-spectral-identifiability.md#refill-two-column-bit-budget) |
| 第 12.7 节的一位比较 | <code>RefillBitBudget.leaves_bound</code> | 验证自适应二叉判别树在给定回答位数下的叶数上界。匹配的谱阈值算法和筛轮上的候选数见正文。[Lean 证明](RefillBitBudget.lean) · [正文](../chapters/3-12-spectral-identifiability.md#refill-exact-bit-budget) |
| 第 12.6 节的读数精度 | <code>RefillWeightedReadout.peel</code>、<code>swap_first_lag</code> | 验证加权整数的逐位反解，以及交换两个相邻组长时保持一阶自相关的局部恒等式。筛轮实现和位数下界见正文。[Lean 证明](RefillWeightedReadout.lean) · [正文](../chapters/3-12-spectral-identifiability.md#refill-many-lags) |
| 第 12.5 节的额外谱读数 | <code>RefillBorderMoment.border_moment</code>、<code>isolate_corner</code>、<code>projected_row</code> | 验证对称增广后的平方和、从中分离角元平方，以及第 $2d$ 行只剩最后一列的下标结论。与筛轮和谱的对应见正文。[Lean 证明](RefillBorderMoment.lean) · [正文](../chapters/3-12-spectral-identifiability.md#refill-extra-spectrum) |
| 第 12.4 节的自相关反演 | <code>RefillAutocorrelation.correction_bit</code> | 验证首项奇、其余项偶时，正滞后自相关的线性修正项只留下对应下标的求解位。完整提升算法与窗口反演见正文。[Lean 证明](RefillAutocorrelation.lean) · [正文](../chapters/3-12-spectral-identifiability.md#refill-column-gram) |
| 第 12.3 节的行对角反演 | <code>RefillGram.recover</code> | 对任意非负整数系数证明相邻两个滑动和所给出的反推恒等式。算术窗口与 Gram 矩阵的对应见正文和复算程序。[Lean 证明](RefillGram.lean) · [正文](../chapters/3-12-spectral-identifiability.md#refill-gram-diagonals) |
| 第 8.4 节的全窗反演 | <code>RefillRankInterval.first_right_iff</code>、<code>total_rank_identity</code> | 对有限起点列证明首个右侧素数出现时的排名条件，以及全部正查询长度的总计数恒等式。[Lean 证明](RefillRankInterval.lean) · [正文](../chapters/2-8-history-language.md#square-full-inverse) |
| 第 8.3 节的补点排名与计数 | <code>RefillRankInterval.pulse_iff</code>、<code>cumulative_step</code>、<code>cumulative_parity</code> | 验证删除目标后须补位的排名范围，以及累加各起点组时的跳幅与奇偶公式。组长的算术解释、反演和大筛层容量见书面证明。[Lean 证明](RefillRankInterval.lean) · [正文](../chapters/2-8-history-language.md#square-jump-inverse) |
| 第 8.2 节的整数起点区间 | <code>NaturalRefillBasin.basin_iff</code>、<code>clipped_basin_count</code> | 证明给定幸存点在读窗中排进头几名的起点条件，以及与取样区间相交后的整数个数。平方端的素数间隙估计见书面证明。[Lean 证明](NaturalRefillBasin.lean) · [正文](../chapters/2-8-history-language.md#natural-square-refill) |
| 命题 7.14 的五点前缀 | <code>TypicalRefill.five_point_refill</code> | 对前三点查询和任意后缀，验证第一孔击中头四点时恰须补入第五点。一般查询长度、整轮概率与跨层极限见书面证明。[Lean 证明](TypicalRefill.lean) · [第七章 §7.10](../chapters/2-7-return-memory.md#typical-refill) |
| 第 7.9 节的七点窗口 | <code>SharpRefillTemplate.four_residues</code>、<code>first_hole</code>、<code>interleaved</code>、<code>three_new_positions</code> | 对满足给定余数条件的有序位置，证明旧记录恰有四点、第一孔只删去辅助点、第二层恰需补存三个位置。大筛层上的窗口存在性见书面证明。[独立 Lean 证明](SharpRefillTemplate.lean) · [第七章 §7.9](../chapters/2-7-return-memory.md#sharp-increasing-refill) |
| 第 7.8 节的排名与筛序 | <code>RefillRank.required_iff_rank_bound</code>、<code>three_refills_on_reordered_wheel</code>、<code>two_refills_one_hole_43_47</code> | 对任意 $k$ 验证必要位置的排名充要条件。以最大公因数核验 45 格窗的两种筛序、不同补点和相同终态，再核验递增筛层 $43\to47$ 的同孔双补点。三补点的窗长下界见书面证明，各递增轮的排除界另有复算程序。[Lean 证明](RefillRank.lean) · [正文](../chapters/2-7-return-memory.md#refill-rank) · [局部下界](../examples/triple_refill_bound.py) |
| 命题 7.9 的五点判据 | <code>LocalRefill.local_answers</code>、<code>required_iff</code>、<code>transfer_41_43</code> | 对任意后缀逐类求出各孔的前三点，并证明在给定余数条件下读数的并集恰为最先五点。在 $41\to43$ 的 91 格整数窗中核验须补偏移 86、90。命题 7.8 的模板完备性由局部有限枚举核验。[独立 Lean 证明](LocalRefill.lean) · [局部枚举](../examples/local_refill_cover.py) · [第七章 §7.7](../chapters/2-7-return-memory.md#local-refill-cover) |
| 命题 7.7 的内部整数窗 | <code>InteriorRefresh.two_interior_refills</code> | 用最大公因数枚举从 185762051 起的 67 格窗口。核对筛 29 后留下的记录和模 31 的全部查询，并验证须补偏移 62、66。首个筛层及整轮频数由正文的有限枚举确定。[单窗证明](InteriorRefresh.lean) · [整轮程序](../examples/interior_refresh.py) · [第七章 §7.6](../chapters/2-7-return-memory.md#interior-refill) |
| 第 7.5 节的补点上界 | <code>RefreshFrequency.distinct_first_three</code>、<code>tailRecord_length</code>、<code>distinct_first_four</code> | 若中间窗前三点的模类互异，至多两个尾点足以处理所有第二孔。若前四点的模类互异，则前四点已经足够。四个轮上的类重复情况与频数由整轮枚举核验。[通用 Lean 证明](RefreshFrequency.lean) · [频数与算术解释](../chapters/2-7-return-memory.md#refresh-frequency) |
| 第七章两道筛的有序返回 | <code>TwoSieveMemory.common_subsequence</code>、<code>TwoSieveExample.refresh_collision</code> | 对任意有限输入和 $k$，存在一条至多含 $4k$ 个旧位置的子序列，为所有孔位对保留与全窗相同的前 $k$ 个幸存位置。另以最大公因数枚举起点 7、1393 的 19 格窗，核对相同的一道筛记录与不同的补点。一般刷新开销及界的尖例在正文给出书面证明。[独立证明](TwoSieveMemory.lean) · [命题 7.4 与定理 7.5](../chapters/2-7-return-memory.md#two-sieve-memory) |
| 命题 7.3 的偏移唯一性 | <code>OrderedWindowReturns.parity_residue_injective</code> | 对任意正奇数 $q$，若 $0\le j,k<H\le2q$，模 $q$ 余数相同且奇偶性相同就推出 $j=k$。这使各类人数能够逐点还原旧窗。[独立证明](OrderedWindowReturns.lean) · [短窗恢复](../chapters/2-7-return-memory.md#parity-recovery) |
| 命题 7.2 与前 $k$ 点的推广 | <code>OrderedWindowReturns.common_subsequence</code>、<code>first_three_preserved_iff</code>、<code>gap_answer_correct</code>、<code>parity_profile_collision</code> | 对任意有限偏移序列，存在同一条长度至多 $2k$ 的子序列，使每个孔位过滤后的前 $k$ 项都与原序列相同。另证前三点原位保留的判据，以最大公因数核验窗长 15 的反例。正文还给出保留原偏移时的最小子集。[独立证明](OrderedWindowReturns.lean) · [第七章](../chapters/2-7-return-memory.md#ordered-window) |
| 命题 5.7 的逐孔恢复与算例 | <code>CountInformation.recover_total</code>、<code>recover_profile</code>、<code>wheel_label_collision</code> | 类数至少为二时，由按孔位排列的新计数表恢复旧总数与全部带标签的类人数。模 6 的旧相位 3 和 4 在模 5 的五个孔位上的实际新计数分别为 $(3,4,3,3,3)$ 和 $(4,3,3,3,3)$。均值与直方图的等价由正文证明。[独立证明](SieveCountInformation.lean) · [第五章命题 5.7](../chapters/2-5-nonautonomous.md#count-information) |
| 第六章 §6.4 的复位构造 | `QuadraticReset.reset_realizes_sieve` | 对任意没有相邻旧 $L$ 的有限词和任意孔位标记，从 $x_0=1$ 开始，用整数 $2x_j$ 精确核对每步二次更新。每一位的输出等于旧位与孔位补集的 AND。[独立证明](QuadraticReset.lean) · [正文与反例](../chapters/2-6-parameter-driving.md#empty-hole) |
| 命题 5.6 的两个窗口 | <code>PrimeLayer.window_count_frequencies</code> | 用最大公因数直接枚举模 6 的两个旧相位在模 30 的各五个提升。每个旧窗有四个幸存点，新计数为 2、3、4 的频数分别是 $(1,2,2)$ 和 $(0,4,1)$。一般分布与方差公式见书面证明。[Lean 算例](PrimeLayerUpdate.lean) · [第五章 §5.3](../chapters/2-5-nonautonomous.md#one-step-count) |
| 平方窗中大素数的命中上限 | `ExclusivePairHistory.no_four_large_factors`、`no_four_large_coprime_hits` | 当 $0<m<p^2$、$p\le s^2$ 时，任意四个至少为 $s$ 的整数，其乘积都不能整除 $m$。若四个数分别整除 $m$，第二个声明以三条明确的最大公因数为 1 的条件，利用最小公倍数推出乘积整除并导出矛盾。四个互异素数满足这三条互素条件，沿用初等数论的书面论证。[大小与整除界](ExclusivePairHistory.lean) |
| 终态点对与首次分离 | `ExclusivePairHistory.terminal_partition`、`firstKill_some_iff` | 对任意有限有序筛层，给定一对全程幸存的端点，第三点要么通过全部层，要么存在唯一的层序号使它在该层首次失败。首次失败的下标从 0 起，允许第三点被以后的筛再次命中。[首次失败的存在性与唯一性](ExclusivePairHistory.lean) |
| 由三点共现分成两个独有点对 | `ExclusivePairHistory.exclusive_lifts`、`mod_three_and_five` | 对每个 $q\ge7$，穷尽所有 $0\le r<q$，只保留间隔 2 的相位恰为 $q-6$，只保留间隔 6 的相位恰为 $q-2$。另用实际取模运算核验模 5 的两种独有转移各占一个相位，模 3 的独有转移只通向间隔 6。这里的输入是三个位置在旧层都幸存的起点；自然整数窗口中各类的实际人数须另外估计。 |
| 奇数起点的增量解码 | `ShiftedHalfWheel.decode_oddStep`、`recover_counts` | 对任意一对布尔命中证明步长 $2b_2-b_6$ 能恢复两个标记。对任意有限观测序列，令 $J_j$ 为取值 $j$ 的次数，则间隔 2 的计数为 $J_1+J_2$，间隔 6 的计数为 $J_{-1}+J_1$，同一起点两者兼中的次数为 $J_1$。步长与整数筛词的对应由正文说明。[逐点解码和计数定理](ShiftedHalfWheel.lean) |
| 半轮起点平移 | `ShiftedHalfWheel.sliding_sum`、`sliding_steps` | 对自然数位置上的任意整数值观测、任意左端、宽度和非负移动量，证明移窗差等于进入、离开的两段边界之差，亦等于逐步边界差的总和。[通用恒等式](ShiftedHalfWheel.lean) |
| 移动半轮的二幂条件与有限核验 | `ShiftedHalfWheel.two_power_pairs`、`wheel210_plateau`、`wheel2310_plateau` | 当间隔为 2 或 6 时，两端都是 2 的非负整数次幂当且仅当起点是 2。模 210 逐一核验移位 0 至 12 的差额，模 2310 核验移位 0 至 14。两个算例均通过通用边界恒等式从实际最大公因数计数求值。随筛层增长的平台定理见正文中的书面证明。[算术引理与算例](ShiftedHalfWheel.lean) |
| 筛层更新的计数公式 | `PrimeLayer.layer_count` | 给定任意旧相位判定、任意有限偏移表，在全部 $M q$ 个直积相位上直接计数，得旧幸存数乘以 $q-\nu_q$。这里 $\nu_q$ 数有至少一个偏移被击中的坏相位，重复击中只数一次。整数轮与直积坐标间的 CRT 双射见正文。[筛层计数](PrimeLayerUpdate.lean) · [旧相位与均匀提升](../chapters/2-5-nonautonomous.md) |
| 指定窗口中间隔 6 与 2 的差 | `PairContrast.four_class_bound`、`PairContrast.shared_class_bound`、`PairContrast.five_shared_holes` | 若所用的各剩余类人数均在整数 $b$ 和 $b+1$ 之间，两正两负的计数差介于 $-2$ 和 $2$ 之间。若一正一负共用同一类，界缩为 $[-1,1]$。在 $[0,6)$ 先筛 2、3，再让两个间隔共用一道模 5 筛，直接计算五个孔位的 $N_6-2N_2$ 依次为 $1,-2,1,0,0$。整数 CRT 对应、各剩余类人数的窗口解释和渐近估计由正文论证。[有限界与例子](PairContrast.lean) |
| 半轮上的间隔 2 与 6 | `PairContrast.half_wheel_examples` | 用最大公因数对每个起点直接计数。前、后半轮按 $(N_2,N_6)$ 记录，模 30 得 $(1,4),(2,2)$，模 210 得 $(7,16),(8,14)$。允许右端点越过半轮边界。两例的 $N_6-2N_2$ 分别在前半轮为 $2$、后半轮为 $-2$。一般模数的反射论证见正文。[半轮有限证书](PairContrast.lean) |
| 两点与混合符号的例子 | `PrimeLayer.pair_local_counts`、`PrimeLayer.mixed_triple` | 在 $h=2,6,10,30$ 时，模 3 的好相位数依次为 $1,2,1,2$，模 5 为 $3,3,4,4$。在模 2 的幸存起点上记录偏移 $0,2,6$，筛去 3 的倍数后，三个新相位依序给出 $RLR,LRL,LLL$。 |
| 第二章与第六章的两点检验 | `wheel30_pair_counts` | 在模 30 的全体起点上，滞后 2、6、10、30 的两点同时幸存数分别为 3、6、4、8；完整声明还检查了另外五个滞后。计数允许两端之间有其他幸存点。[算术基准](../chapters/1-2-wheel-and-window.md) · [模型检验](../chapters/2-6-parameter-driving.md) |
| 命题 1.3 | `survives_iff`、`survives_append`、`survives_same_holes` | 幸存等价于表中每个数都不整除当前位置；拼接两表等于逐位 AND；具有相同成员的表定义同一个词，允许重排和重复。见[有限筛词](SieveFoundations.lean)。 |
| 定理 1.5 | `prime_divisor`、`primes_unbounded` | 每个至少为 2 的整数有素因子。对每个自然数上界 $N$，都有素数 $p>N$。程序对 $N!+1$ 取素因子，正文对有限表中元素的乘积加一取素因子。见[初等素数论](Euclid.lean)。 |
| 定理 1.6 | `square_window`、`natural_square_window` | 已加入严格小于 $b$ 的全部素数时，对 $b\ge3$、$0\le n<b^2$，幸存精确等价于 $n=1$ 或 $n$ 为至少 $b$ 的素数。前一声明单独给出 $n\ge2$ 的情形；截止值 $b$ 可为合数。 |
| 定理 1.7 | `stage_eventually_iff_one`、`prefix_stabilizes` | 每一坐标最终稳定，且每个有限前缀有一个公共的稳定截止值。极限的唯一幸存位置为 1。声明使用整数截止值与有限前缀；正文解释这些量词与按全部素数取层的乘积拓扑收敛之间的对应。 |
| 第三章准备，原论文假设 3.3 | `cutoff_seven_shift_twenty_two` | 筛过 $2,3,5$，从 0 和 22 读取的前九个字母相等，公共前缀有七个 $R$。接下来原词在 9 为 $R$，平移词在 31 为 $L$。奇数个 $R$ 反转顺序，故平移词严格更大。Lean 检查判序所需的完整有限数据；顺序规则见[原文对照](../source-audit.md)。 |

`survives` 用 `true` 编码 $L$，用 `false` 编码 $R$。`IsPrime p` 的定义是 $2\le p$ 且没有 $[2,p)$ 内的因数。`Stage b n` 表示所有严格小于 $b$ 的素数均不整除 $n$。命题 1.3 的最大公因数表达、平移律以及定理 1.7 的拓扑术语在[第一章](../chapters/1-1-foundations.md)中给出书面论证。

文件末尾用 `#print axioms` 列出主要定理的逻辑依赖。在指定版本中，各文件使用的公理合计为 Lean 标准的 `propext`、`Quot.sound`、`Classical.choice`。`pair_local_counts`、`mixed_triple`、`five_shared_holes` 和 `mod_three_and_five` 这些有限计算均不依赖公理。
