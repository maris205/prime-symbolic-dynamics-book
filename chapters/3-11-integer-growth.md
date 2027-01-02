# 第十一章 §11.63　前七个倍角消去后，第一组留下多少旁瓣

<a id="figure"></a>

## 一　把一次校正分成两种方向

![图 11.63.1　中心递归抵消、非中心线及第一组的加权代价](../figures/henon-integer-growth.png)

**图 11.63.1**　左图依次加入校正第 1、2–3、4–7 阶的三组列，最后两阶留作对照。中图只放大第一组正角侧的 $z=1$ 频带，八个接收端在中心重合，偏移后有 128 条不同的线。右图比较保留相位倾斜的半格读数与忽略微小倾斜误差的包络公式。

这是[第 12.494 节](3-12-integer-growth-packet.md#main)的连续概率表实验。取从 257 到 601 的连续 56 个素数为标签 $a$，依次给第 $N=1,2,4$ 组各 $8N$ 个。所有端取 $p=1/2$，故组质量恰好为 $4N$。取共同相位 $\theta=2/13$，默认 $m=5$。每个标签用 $x_s=(s+1/2)/a$，在两个方向 $\sigma=\pm1$ 各放概率 $p/2$。按正文的非负密度 $\rho$ 积分，相位为 $\eta+(\theta+\sigma x_s)/a$。

## 二　先算半格和，再独立积分

记 $\operatorname{sinc}(x)=\sin(\pi x)/(\pi x)$，在零处取一。令
$$
 A_a(u)=\frac1a\sum_{s=0}^{a-1}e(ux_s)
       =e(u/2)\frac{\operatorname{sinc}(u)}{\operatorname{sinc}(u/a)}
$$
并在可去奇点取连续值。于 $k=na+h,\ j=n$，$N\le n<2N$，$|h|\le2m-2$，去掉余弦因子的单端振幅为
$$
 -(-1)^n\frac{p}{4N}\widehat J_m(h)e(\tau k\theta/a)
      \sum_{\sigma=\pm1} A_a(\tau\sigma k/a-n),\qquad \tau=\pm1 .
$$
$h=0$ 时两项恰为一和零，合计抵消目标。非零偏移保留了 $h/a$，由此可以检查[完整方差计算](3-12-integer-growth-full.md#main)所作的近似。

用 16384 点等距积分和直接列求和，核对双侧 5712 个带内读数及密度归一化，最大绝对误差小于 $4.30\times10^{-14}$。全部三组加入后前七阶双侧中心残差小于 $4\times10^{-13}$。

| 已校正至 | 第 1 至 9 阶单侧中心加权和 $\sum n^{-3}|Z_n|^2$ |
|---|---:|
| 初始 | 1.19653199 |
| 第 1 阶 | 0.19653199 |
| 第 3 阶 | 0.03449495 |
| 第 7 阶 | 0.00332487 |

第一组的正侧非中心线按 $(1+h/a)^{-3/2}$ 加权，$m=5$ 时总和为 $0.535173$，包络给出 $0.535294$。这两项都省去余弦因子和高度积分。它们只计入指定的旁瓣，不能与上表相加当作完整方差。小素数标签用于分离有限读数，实验未实施真实筛层日程、掩码舍入和分层抽样。$m=1$ 时有限表没有旁瓣，不能据此推出增长日程仍满足逐块预算。

## 三　另验下界用的有限恒等式

再取 $K=M=105$，用物理周期 $105,315,525$ 的有限表。整数商取 $1,3,5,7,15,35,105$，另用 $10$ 检验偶商被排除。对奇数空间指标 $j=3M-2,3M,3M+2$ 及 $-6\le v\le6$，比较[直接读数与取根读数](3-12-integer-growth-lift.md#main)，共 351 项。另取 $h(\eta)=(1-\cos(6\pi\eta))/2$，核对乘窗等于合并偏移 $0,\pm3$ 的读数。对两张逐列变化的目标表，在第二和第四角阶以每类一个奇代表核对 Parseval 等式。

以上三项的最大绝对误差小于 $2.30\times10^{-14}$。这里核对的是有限 Fourier 恒等式。固定的 $h$ 不承担[渐近角窗](3-12-integer-growth-cover.md#main)的覆盖任务。

<a id="run"></a>

## 四　复算

~~~text
python -B examples/integer_growth.py --check
python -B figures/henon-integer-growth.py
~~~

[频率核验](../examples/integer_growth.py) · [绘图程序](../figures/henon-integer-growth.py) · [交互实验](../roadmap.html#research) · [§11.62　双坐标](3-11-growth-exponent.md#figure) · [§12.487　主定理](3-12-integer-growth-rule.md#main) · [§12.496　中心公式](3-12-integer-growth-ray.md#main) · [§11.64　联合空间模](3-11-joint-modes.md#figure)
