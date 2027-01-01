# 第十一章 §11.56　两个平移取值能筛去多少实际波

<a id="figure"></a>

## 一　先分清楚两次运算

图中左侧是两条物理支路在同一频率上的相消。中图和右图单独取其中一条支路，检验只用两个角度取值能否将它滤掉。后一个操作用于证明下界，不改变模型。

![图 11.56.1　不同素数分母下的相消和近似筛选](../figures/henon-actual-frequency.png)

**图 11.56.1**　左图取 $h=9$，画出[两端理想读数](3-12-actual-frequency-waves.md#main)乘以三角权后的实部，虚部也逐点反相。中图累加大分母一端的能量。右图对每一层分别计算剩余比例，纵轴取对数。灰线和绿线用同样多的平移取值，都保留中心。

<a id="data"></a>

## 二　八个分母的有限例子

设 $9\le h\le16$，$\rho=1/64$，$L=2^{16}+2/5$。各 $G_h$ 取一组公共前缀素数乘一个私有素数。取不超过 $G_h2^{16-h}/L$ 的最大素数 $C_h$。令 $a_h=G_h/C_h$，逐个检查 $|y-1|<\rho$ 的 $y=k/a_h$。单端的理想读数为
$$
 Z_y=(e(y/2)-1)/(4\sqrt{a_h}).
$$
这是[素数日程](3-12-actual-frequency-plan.md#main)的有限算术例子。使用连续的八个层距，省去了物理层对的排布，只试第一阶，所以 $\theta$ 可取有理数 $2/5$。正式构造使用偶数层距和固定无理数。

| 操作 | 第一阶单端加权能量 |
|---|---:|
| 未平移 | $0.02085845371$ |
| 用 $L=1/2$ 的两点滤子 | $0.02085719905$ |
| 针对该组分母取 $L=2^{16}+2/5$ | $1.28235321\times10^{-9}$ |

八层共有 4 080 个互异频率。第三行约为第一行的 $6.15\times10^{-8}$，并小于按[近整数误差](3-12-actual-frequency-sieve.md#main)计算的上界 $1.323\times10^{-9}$。表内数字不代表整个计数方差的下降比例。

<a id="run"></a>

## 三　复算范围

~~~text
python examples/actual_frequency.py
python examples/actual_filter_checks.py
python figures/henon-actual-frequency.py
cd lean
lean ActualFrequency.lean
~~~

- [频率脚本](../examples/actual_frequency.py)用试除检验素数，以有理数约去整数相位，再交叉比较复指数与正弦两种计算方式。[绘图脚本](../figures/henon-actual-frequency.py)使用同一组读数。
- [补充核验](../examples/actual_filter_checks.py)另取 $G=1009\cdot1013,C=193$，实际执行两端的最大欠额列分类。在 165 个共同频率上，大分母一端最大振幅约 $0.006875$，相加后最大残差约 $0.000141$。这一步保留了确定舍入误差。脚本还检查九组约束舍入、72 组秩下界、100 组两点拟合、90 组乘积核和 16 组同余选择。
- [Lean 文件](../lean/ActualFrequency.lean)检查 18 条整数命题，包括辅助分母的互素性、偏移剩余类和近整数误差界。[完整方差](3-12-actual-frequency-total.md#main)与[精确支撑下界](3-12-actual-frequency-exact.md#main)由第十二章的分析证明给出。

[§11.55　四张网格](3-11-shared-grid.md#figure) · [§12.397　加权残差](3-12-actual-frequency-rule.md#main) · [§12.412　结论](3-12-actual-frequency-limits.md#main) · [§11.57　中心旁瓣](3-11-difference-network.md#figure)
