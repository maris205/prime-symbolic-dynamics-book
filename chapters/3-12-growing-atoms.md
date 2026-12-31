# 第十二章 §12.285　筛除深度留下的离散空间频率

<a id="main"></a>

## 一　一个固定深度的谱

[上一节](3-12-growing-depth.md#model)给出了防止低频放大的条件。要计算跨层配对究竟能减少多少方差，还需知道能量集中在哪些频率。固定深度 $d$，缩写
$$
 p=p_{d+1},\qquad A=P_{d+1}=pP_d,\qquad
 \omega_{d,\ell}=\frac{(p\mathbf1_{p\mid\ell}-1)^2}{A^2}.
$$

**引理 12.564（空间谱的离散极限）。** 对任意支撑在 $(0,\infty)$ 内的连续紧支函数 $\varphi$，
$$
 \lim_{M\to\infty}
 \sum_{j\ge1}|\widehat H_{M,d}(j)|^2\varphi(j/M)
 =\sum_{\ell\ge1}\omega_{d,\ell}\varphi(\ell/A).
\tag{1}
$$
不要求 $A\mid M$。若测试函数在固定紧集内一致有界且等度连续，收敛对该族一致。

**证明。** 先用长度 $A$ 的真正周期。$P_d\mid s+1$ 的位置共 $p$ 个，$A\mid s+1$ 的位置只有末项。按两个等差数列求和，第 $\ell$ 个 Fourier 系数为
$$
 e(\ell/A)\,(p\mathbf1_{p\mid\ell}-1)/A .
$$
再看长度 $M$ 的截断。其离散谱在单位圆上的第 $h$ 个矩为
$$
 \sum_{j=0}^{M-1}|\widehat H_{M,d}(j)|^2 e(hj/M)
 =\frac1M\sum_{s=0}^{M-1}H_d(s)H_d((s+h)\bmod M).
$$
固定整数 $h$，绕回边界只改动至多 $|h|$ 个位置。右边趋于原周期的同移相关，恰是上述离散极限测度的第 $h$ 个矩。三角多项式一致逼近及总质量有界给出圆上的弱收敛。把 $\varphi$ 以整平移求和变成圆上的连续函数，便得 (1)。等度连续族可取有限的一致逼近网，故有最后的断言。$\square$

<a id="period"></a>

## 二　首个周期的加权极限

取角阶一，绕数 $q_d=p_{d+1}$，同一深度共享任意常相位。不同深度对 $U$ 正交，故
$$
 E(M)=\sum_{j=1}^M (M/j)^{3/2}\mathbb E_U|D_{B,1,j}|^2
 =\tfrac12\sum_d\sum_{j=1}^M (M/j)^{3/2}|\widehat H_{M,d}(j)|^2.
$$
记 $H_n^{(3/2)}=\sum_{\ell=1}^n\ell^{-3/2}$，则
$$
 \lim_{M\to\infty}E(M)=
 \frac12\sum_{d\ge0}\frac{
 H_A^{(3/2)}+(p^2-2p)p^{-3/2} H_{P_d}^{(3/2)}}{\sqrt A}
 \approx1.8106018420 .
\tag{2}
$$
这里 $A,p$ 随 $d$ 变化。对每个固定深度，$j=M$ 的质量恰为 $\mu_{M,d}^2\to\pi_d^2$，已经取尽圆上零频率的极限质量。因而用半开周期 $(0,1]$ 不会在右端另留一份。靠近零的奇异权重和深度尾部由[前缀误差界](3-12-growing-depth.md#main)控制。具体地，对 $z<1$，一个二进段的加权质量至多为 $C z^{-3/2}\min(P_d^{-1},z^2)$，两参数可和。固定有限深度和远离零的一段后用 (1)，再放开截断。按 $p\mid\ell$ 分开求和即得 (2)。图表见[§11.47](3-11-growing-classes.md#data)。

<a id="infinite"></a>

## 三　所有正频率的常数

令 $Z=\sum_{\ell\ge1}\ell^{-3/2}$。将 (2) 中每一深度的空间指标延长到全部正整数，得到
$$
 \sum_{d\ge0}\sum_{\ell\ge1}(\ell/P_{d+1})^{-3/2}\omega_{d,\ell}
 = Z\,\mathcal B,\qquad
 \mathcal B=\sum_{d\ge0}\frac{1+p_{d+1}^{-1/2}-2/p_{d+1}}{\sqrt{P_d}}.
\tag{3}
$$
这一步还没有对角阶和高度求和。另记
$$
 S=\sum_{d\ge0}\pi_d^2.
$$
它是两份独立的均匀长地址具有相同筛除深度的极限概率。下面会看到，$\mathcal B$ 控制独立平移的完整方差，而 $S$ 控制相邻层共享相位的收益。

[§12.284　前缀误差](3-12-growing-depth.md#sum) · [§12.286　独立平移基准](3-12-growing-baseline.md#main)
