# 第十一章 §11.50　单个高角阶能占多少低频能量

<a id="figure"></a>

## 一　稀疏列改变相位

用[七个连续筛孔](3-12-critical-focus.md#model)。最近两个素数乘积为 $P$，其余五个乘积为 $b$。周期为 $m=bP$。只在 $s=bt$ 的列上施加特定相位，其余列仍用同一角度。角阶 $K$ 取最接近 $P/b^{1/3}$ 的整数。图中使用独立预留表的期望，比较块内所有正角阶在 $0<j/m\le1/2$ 的能量。

![图 11.50.1　原权重下的总量、单项以外的比例与各角阶贡献](../figures/henon-critical-focus.png)

**图 11.50.1**　左图的两条曲线很快重合，中图改画其余项占比，右图固定末个素数 $p_r=4093$。单项指角阶 $K$、空间指标一。这里不含整数平移，也不对不同块作同频合并。[完整方差](3-12-critical-transfer.md#main)另行计算。

<a id="data"></a>

## 二　单项占比与合成频率

| $p_r$ | $K$ | 加权总量 | 单项 $W_{K,1}$ | 单项占比 | 合成频率 $K/m$ |
|---:|---:|---:|---:|---:|---:|
| 31 | 9 | 0.10721670 | 0.06094127 | 56.83934% | $9.42\times10^{-9}$ |
| 179 | 7 | 0.06007680 | 0.05931743 | 98.73601% | $2.35\times10^{-15}$ |
| 997 | 10 | 0.06624965 | 0.06621289 | 99.94451% | $1.18\times10^{-20}$ |
| 4093 | 16 | 0.06364119 | 0.06363784 | 99.99474% | $8.64\times10^{-25}$ |
| 32749 | 32 | 0.06261389 | 0.06261378 | 99.99984% | $7.98\times10^{-31}$ |
| 2097143 | 128 | 0.06250338283 | 0.06250338273 | 99.99999984% | $7.18\times10^{-43}$ |

最后一列说明为何集中可以发生。虽然 $K$ 增长，空间频率 $1/m$ 降得更快。若额外要求合成频率始终位于固定正区间，[单阶贡献反而趋零](3-12-critical-band.md#main)。表中的极限值 $1/16$ 和占比趋一均有[独立推导](3-12-critical-focus.md#proof)。

<a id="run"></a>

## 三　复算与误差

在书稿根目录运行前三行，最后进入 lean 目录使用该目录指定的版本。

~~~text
python examples/henon_critical_focus.py --check
python examples/critical_scale_checks.py
python figures/henon-critical-focus.py
cd lean
lean CriticalFocus.lean
~~~

[集中实验](../examples/henon_critical_focus.py)在大周期上按模 $P$ 的代表聚合同类项，使用[求和程序](../examples/henon_memory_overlap.py)中的 Euler–Maclaurin 计算。$y>1$ 时相位特征函数为 $\chi(y)=\operatorname{sinc}(y)/(1-y^2)$，其中 $\operatorname{sinc}(y)=\sin(\pi y)/(\pi y)$。角阶超过 $128K$ 后，常数尾单独求和，用 $|\chi(y)|\le y^{-3}$ 控制剩余项。各行截断误差的最大解析上界约为 $1.02\times10^{-11}$，不含浮点和特殊函数计算误差。将截止角阶加倍后，读数最大变化约 $8.47\times10^{-16}$。小周期直接 FFT 与压缩公式的最大绝对差约为 $1.95\times10^{-13}$。

[分箱与网格检查](../examples/critical_scale_checks.py)在 54 组角度表与尺度上核对相位权重、细分单调性、去角阶零、滑动窗口方差、密箱的角移位和疏箱 Parseval 界。复算恒等式最大绝对差约 $2.06\times10^{-14}$。另对 508 组周期与角阶检查重复网格。[Lean 文件](../lean/CriticalFocus.lean)验证同余、网格周期和集中角阶的整数分离。有限检查不涉及[高度分布定理](3-12-critical-density.md#density)的极限证明。

[§11.49　双链](3-11-cross-chain.md#figure) · [§12.312　临界条件](3-12-critical-rule.md#main) · [绘图脚本](../figures/henon-critical-focus.py) · [§11.51　同步抵消](3-11-sync-focus.md#figure)
