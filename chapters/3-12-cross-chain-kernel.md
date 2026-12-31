# 第十二章 §12.309　让稀少绕数按列比例付出代价

<a id="main"></a>

## 一　把频率求和换回地址求和

[上一节](3-12-cross-chain-test.md#main)用 Parseval 得到 $\sqrt{\mu_{B'}(f/k)}$。对很少出现的绕数，需要将这个平方根改成比例本身。这里必须先合计一批检测频率的复内积，再取绝对值。

**引理 12.588（稀少列的内积）。** 固定记录、$u,V$、后层块 $B'$ 和准许的角阶 $k$。记目标与这一个候选项在正频率 $f$ 上的系数为 $F_\delta,G_\delta$，包含半格因子。则
$$
 \left|\sum_\delta w(\delta)\overline{F_\delta}G_\delta\right|
 \ll_{Q,W} A\,\mu_{B'}(f/k).
\tag{1}
$$
常数与两周期、公因子、角阶及列相位无关。

**证明。** 取 $L=\operatorname{lcm}(M,M')$。把目标的列值
$$
 a_n=\tfrac12\mathbf1_{q_{B,n}=f}\,e(f_{B,n}(u,V))
$$
重复到周期 $L$，把候选列值
$$
 g_v=\tfrac12\mathbf1_{q_{B',v}=f/k}\,e(k f_{B',v}(kuX/X',V))
$$
重复到周期 $kL$。在 $\delta=l/L$ 上，两系数去掉半格相位后分别为 $\widehat a_L(l)$ 和 $\widehat g_{kL}(l)$。这是因为重复后的变换在非原格点上自动为零。候选块是否活跃只依赖 $k,u,X'$，与 $l$ 无关。对固定 $A_0$，支撑内的正空间指标至多 $AM'$，充分大 $N$ 时都在截断内。

在目标的非零格点上 $M\delta$ 是整数。将互素指示函数在模 $P$ 上作有限 Fourier 展开，系数绝对值之和至多 $P$。每一项与两个半格相位合并为 $e(\xi l/L)$，其中 $\xi$ 为实数。因而只须估计
$$
 \frac1{kL}\sum_{v<kL}|g_v|\,
 \frac1L\sum_{n<L}|a_n|\,
 \left|\mathcal K\left(\frac{n+\xi-v/k}{L}\right)\right|,
\quad
 \mathcal K(y)=\sum_{l\in\mathbb Z} W(l/(LA))e(ly).
\tag{2}
$$

<a id="kernel"></a>

## 二　平移不影响核的界

直接计数给出 $|\mathcal K|\ll LA$。在 $l$ 上取两次差分，二阶差分的绝对值和为 $O((LA)^{-1})$，于是
$$
 |\mathcal K(y)|\ll_W LA(1+LA\|y\|_{\mathbb R/\mathbb Z})^{-2}.
$$
对任意实数 $v_0$，将 $n+v_0$ 到 $L\mathbb Z$ 的距离按单位区间分组，每组至多常数个 $n$。故
$$
 \frac1L\sum_{n<L}|\mathcal K((n+v_0)/L)|
 \ll_W A\sum_{d\ge0}(1+Ad)^{-2}\ll_W A .
\tag{3}
$$
又 $|a_n|\le1/2$，而 $|g_v|$ 的周期平均为 $\mu_{B'}(f/k)/2$。代回 (2)，再对有限个平移求和即得 (1)。$\square$

<a id="rare"></a>

## 三　一次控制一整组小比例列

在 $K\le k<2K$ 内，只取 $\mu_{B'}(f/k)\le\tau$ 的项，按记录逐项选择。每块内不同 $k$ 给不同正整数商，且候选块数有统一上界。由 (1) 与[稀少绕数估计](3-12-cross-chain-mass.md#main)，这部分交叉内积的绝对值至多为
$$
 C_{Q,W} A\tau^\sigma.
\tag{4}
$$
$Q$ 在选 $A_0$ 以前已经固定。这使 (4) 中允许出现只依赖 $Q$ 的大常数。

[§12.308　检测带](3-12-cross-chain-test.md#main) · [§12.310　高角阶](3-12-cross-chain-floor.md#main)
