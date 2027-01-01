# 第十二章 §12.412　近似筛选能做到什么

<a id="main"></a>

## 一　精确支撑与完整方差分开看

| 问题 | 结论 |
|---|---|
| 只看实际频率，能否避开指数个平移 | 可以。在[同一组实际频率](3-12-actual-frequency-exact.md#main)上精确消零需要 $2^{(1-o(1))s}$ 个取值，近似消零只需两个，绝对残差趋零 |
| 两侧都有足够大的能量吗 | [稠密网络](3-12-actual-frequency-plan.md#main)使用 $s$ 个互异的素数分母。两端单独开启时，完整归一化方差各增加 $\mathfrak c s+o(1)$。同时开启时增量为 $o(1)$ |
| 因此能突破四次根吗 | [完整谱公式](3-12-actual-frequency-total.md#main)给出 $V_{\rm pair}=V_0+o(1)$，其中 $V_0\asymp1$。抵消消除了新增能量，但目标中心仍在。甚至[重新分配这些绕数的相位](3-12-actual-frequency-sieve.md#main)也不能突破 |
| 两个取值能否解决任意网络 | [连续偏移例](3-12-actual-frequency-hard.md#main)给出真实的 $1/m$ 相对残差下界。它的绝对能量太小，无法承担中心补偿 |

所有构造均在原有单行角度均匀、逐块原权重平均有界、可逆保面积与自伴接合的框架中。整数端的复制使用第二面积坐标 $V$，完整方差按模型平均。在[主构造](3-12-actual-frequency-plan.md#primes)中，新增的大素数是设计的绕数比分母，物理周期仍由最近的筛孔组成。未证明自然筛除记录本身会选出这些大素数。

<a id="next"></a>

## 二　可以同时检验的新目标

若在本文记忆范围内有 $V_*\to0$，则在固定正概率的输入上，至少有一个检测阶数需要同时满足以下条件。

1. [去掉强偏移后](3-12-actual-frequency-tail.md#main)仍有足够能量。去掉常数乘 $\epsilon_z^{-2}$ 个最强偏移后，剩余能量仍须为 $\gtrsim\epsilon_z^{-2}$。
2. [实际绕数之间](3-12-actual-frequency-relation.md#necessary)存在由能量限制系数大小的整数关系，才能抵抗两点筛选。若每个网格拥有过多[独有因子](3-12-actual-frequency-crt.md#main)，这些关系会被逐个排除。
3. [中心读数](3-12-shared-grid-cover.md#near)必须同时被补回。在稠密例子里，大分母端与整数端只有邻波强烈相消，它们的共同频率不含中心。

**下一步可研究共用大部分筛孔的短周期族。** 尝试让相邻网格只有少量独有因子，构造一批有足够能量的成对差频。先按[差集秩检验](3-12-actual-frequency-rank.md#main)判断它们是否真的抵抗少数平移，再让同一批整数端承担非零中心补偿。还需要逐块预算和完整谱估计，满足上述必要条件本身并不推出突破。

一般网络沿稀疏窗能否使归一化方差趋零仍开放。本书返回谱与黎曼零点的对应也仍待建立。

[§11.56　复算](3-11-actual-frequency.md#run) · [§12.398　必要代价](3-12-actual-frequency-cost.md#main) · [§12.407　精确与近似](3-12-actual-frequency-exact.md#main) · [§12.409　整数关系](3-12-actual-frequency-relation.md#main) · [§12.413　联合补偿](3-12-difference-network-rule.md#main)
