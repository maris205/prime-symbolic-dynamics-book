# 第十二章 §12.343　把所有接力安排在同一高度窗

<a id="main"></a>

## 一　预定嵌套素数乘积

**引理 12.625（接收层和原权重）。** 下面的日程实现[定理 12.622](3-12-relay-rule.md#main)所需的链长、地址和逐块能量预算。各块先以期望计能量，下一节固定各表。

对充分大的 $r=4^j$ 记 $B_0=\log_2 r$，以下简写 $b=B_0$。取
$$
 D=b,\quad P_0=b^{14},\quad a=4D/P_0,\quad w_0=b^{-26},
 \qquad W=\lfloor1/(4096w_0)\rfloor .
\tag{1}
$$
把 $i=b^{15},\ldots,b^{15}+(b+1)P_0-1$ 依次分成 $P_0$ 条连续的链，每条有 $b+1$ 个节点。令
$$
 K_i=\prod_{v=0}^{i-1}p_{r-v},\quad
 h_i=\lfloor\log_2 K_i\rfloor,\qquad
 L_m=\min\{m,\lceil 32(\log_2(2m))^{16}\rceil\}.
\tag{2}
$$
在每个 $r+h_i,r+h_i+1$ 层各取一个物理块。因 $\log_2 p_r\sim b$，$h_i+i+1\le L_{r+h_i}$ 对大 $r$ 成立。故两层周期都含 $K_i$。相邻 $h_i$ 至少相差二。所有层距均为 $O(b^{16})$，不同目标组互不重叠。记 $K_{\max}$ 为最后一个周期，取 $f=2^rK_{\max}$。目标层取一块，所有列绕数 $f$、相位零。

<a id="tables"></a>

## 二　一个节点的两种输出

在同一节点的两层使用同一张模 $K=K_i$ 的表。活动列共用绕数 $f/K$。下面的 $P,d,F,\sigma$ 使用[上一节的定义](3-12-relay-energy.md#setup)。

- 每个节点用正表，取 $P=K,d=1,\sigma=+1$。链首 $F_i=\lfloor w_0 K_i\rfloor$。其余节点取 $F_i=K_{i-1}\lfloor w_0 K_i/K_{i-1}\rfloor$。令 $F=F_i$。
- 每个非链首节点还用负表，取 $P=K_{i-1},d=K_i/K_{i-1},F=F_{i-1},\sigma=-1$。它复制的是上一节点的正表分布。
- 单表时取 $\lfloor(s+1)a\rfloor-\lfloor sa\rfloor=1$ 的列。双表时改用 $2a$，把命中的列按出现次序交替分给两表。每种表的区间计数偏差均为 $O(1)$。其余列及未选块一律绕数一、相位零。

因为 $w_0p_{r-i}\to\infty$ 一致成立，故 $F/P\sim w_0$。$\log(2K)\ll b^{16}$，$\log(2d)\ll b$。由[能量引理](3-12-relay-energy.md#main)，每张表的期望代价为
$$
 O\left(b^2\left[b^{-13/2} b+b^{-39/2}b^{16}\right]+1\right)=O(1).
$$
非活动部分由[短和偏差](3-12-sync-budget.md#window)控制。表的相位与位置、$V$ 无关，绕数为正整数。给定表后仍按[保面积双射](3-12-wind-return.md#map)读取均匀角，沿用[自伴接合与紧预解式](3-12-merge-return.md#operator)。绕数的素因子下标均不超过目标层号。

<a id="address"></a>

## 三　检查每个倍角的地址

取 $R=5\cdot4^r/(4c)$。对 $\lambda=1$ 或任一 $\lambda\in\Lambda_{K_i}$，考虑角频率 $\pm nf\lambda$ 和合成频率 $n^2\lambda$。节点 $K_j$ 的唯一候选为
$$
 k=n\lambda K_j,\qquad j'/M'=n/K_j,\qquad
 w_k=2^r K_j\sqrt{5t\lambda/4}.
\tag{3}
$$
$1<\sqrt{5t\lambda/4}<2$ 一致成立，故一对接收层恰有一层活跃。只要 $k$ 是整数且 $n\le b^{40}$，各指标都在[截断](3-12-long-memory-rule.md#formula)内，因为 $\log K_j=O(b^{16})$，而 $\log M'=O(b^{17})$，二者都远小于 $\sqrt r$。其他目标组在层截断外。绕数一需要 $k=n\lambda f$，超过角阶截断，因 $f\ge2^r$。这些结论对正负两侧同时成立。$\square$

[§12.342　能量](3-12-relay-energy.md#main) · [§12.344　固定相位表](3-12-relay-samples.md#main)
