# 第十二章 §12.335　越来越多的后层同时抵消第一对波

<a id="main"></a>

## 一　可以消去一对，下一对仍在

**定理 12.615（同窗同步抵消的实例）。** 取 $0<\alpha<1/3$。存在预先固定的返回，$L_m=O((\log m)^2)$，满足[逐块原权重条件](3-12-sync-rule.md#model)、单行角度均匀及原自伴接合。在一列越来越稀疏的高度窗内，取目标绕数 $f$，对 $\varepsilon=\pm1$ 记
$$
 Z_{\varepsilon,n}(t)=2\int_0^1
          A_{n^2}(t)e(-\varepsilon nfU)\,dU ,
$$
其中 $A_\delta$ 用[完整谱公式](3-12-long-memory-rule.md#formula)。沿这些窗有
$$
 \boxed{\displaystyle
 Z_{\varepsilon,1}\longrightarrow0,\qquad
 Z_{\varepsilon,2}\longrightarrow1\quad\text{于 }L^2[1,2].}
\tag{1}
$$
第一对频率的目标振幅原为 $-1$。对窗中每个 $t$，有 $H_r\asymp(\log r)^2$ 个不同的后层同时参与，每层提供 $1/H_r+o(1/H_r)$。同时[跨层能量](3-12-sync-energy.md#setup)满足 $\mathcal B(z)\asymp H_r$。

<a id="schedule"></a>

## 二　按层号制表，再选观察高度

**证明。** 取充分大的 $r=4^j$ 作目标层，令
$$
 H_r=\lceil(\log_2 r)^2\rceil,\qquad
 L_m=\min(m,4\lceil(\log_2(2m))^2\rceil).
$$
对 $H_r\le i<2H_r$ 定义
$$
 K_i(h)=\prod_{v=0}^{i-1}p_{r+h-v},\qquad
 h_i=\lfloor\log_2 K_i(h_i)\rfloor,\qquad
 K_i=K_i(h_i),\quad m_{i,e}=r+h_i+e,\quad e=0,1 .
\tag{2}
$$
这里取最小非负不动点。从 $h=0$ 反复取 $\lfloor\log_2 K_i(h)\rfloor$，得到不减整数列。对 $0\le h\le r$，每一步输出至多 $i\log_2 p_{2r}=O((\log r)^3)<r$，故有限步停止。由单调性，迭代不超过任何非负不动点。每多用一个素因子，同一输入下的输出至少增加二，比较两列迭代得 $h_{i+1}\ge h_i+2$。因此所有所选层互异，不同目标的安排亦互不相交。

同一 $i$ 的相邻两层共用 $K_i$，它们的记忆都含有这 $i$ 个素数，因为 $L_m\ge i+1$。取 $f=8\prod_i K_i$。在目标层挑一块，所有列绕数 $f$、相位零。每个 $m_{i,e}$ 挑一块，用[反相表](3-12-sync-table.md#main)，其参数为
$$
 K=K_i,\qquad q'=f/K,\qquad
 m_{\rm act}=\operatorname{round}(\pi K/(2H_r)),\qquad
 F=\lfloor K/H_r^2\rfloor .
$$
$m_{\rm act}$ 是短周期的活动列数。其余所有列和未选块均用绕数一、相位零。因为 $\log K\ll H_r\log r\ll H_r^{3/2}$，由[全角阶上界](3-12-sync-budget.md#main)逐块选定 $j_t$，使原权重界一致成立。所有选择只使用预定层号及素数表。相位与位置无关，按[逐行保面积实现](3-12-wind-return.md#map)和[原接合](3-12-merge-return.md#operator)仍有单行均匀、自伴及紧预解式。

这里的绕数使用了目标层之后的素数。原模型允许预定整数表，下节单独处理只使用已进入筛孔的限制。

<a id="window"></a>

## 三　同一个窗的每个位置都对齐

最后才取 $R=5\cdot4^r/(4c)$，于是 $u=\sqrt{5t/4}\in[\sqrt{5/4},\sqrt{5/2}]$。目标在 $\delta=n^2$ 处的角阶 $n$ 整窗活跃，给出 $(-1)^n$。考虑 $n=1,2$。

- 其他目标组距本层 $\gg r$，均在截断外。绕数一需要 $k=nf,\ j'=nM'/f$，因 $M'$ 为奇数且 $8\mid f$，无整数解。
- 每个所选后层的活动绕数必须用 $k=nK,\ j'=nM'/K$，故它贡献的正是[两侧读数](3-12-sync-table.md#main)。各项都在截断内。舍弃真实宽度相位的误差在这些投影中也为 $o(1)$，因为单项误差为 $N^{2\alpha/(1-\alpha)-1}H^{O(1)}$，这里 $H$ 是原截断参数。

由不动点等式，$1\le K_i/2^{h_i}<2$。两层读取相同的物理地址 $uK_i 2^r$，而 $1<u<2$，故
$$
 1< uK_i/2^{h_i}<4 .
$$
以二为界，前半落在 $m_{i,0}$，后半落在 $m_{i,1}$，等号按左闭右开归后一层。这对每个 $i$、每个 $t$ 同时成立。第一对读数每块为 $1/H_r+O(K_i^{-1})$，第二对为 $O(K_i^{-1})$。因 $\sum_i K_i^{-1}=o(1)$，相加即得 (1)。

<a id="leak"></a>

## 四　合并前的能量留在邻近角阶

对每个所选后层，若 $0\le l-K\le c_2 H_r^2$，则活动列上
$$
 |e(l\phi_s)-e(K\phi_s)|\le 2\pi |l-K|F/K\le2\pi c_2 .
$$
取充分小的固定 $c_2$，由第一对读数得到空间 $1/K$ 上的正角频率系数模 $\gg1/H_r$，因为上述误差还要乘活动比例。$(l/K)^{-3/2}\asymp1$，故这段角阶的原能量至少为正常数。$l$ 所在的二进段只可能是 $[2^{m-r+j},2^{m-r+j+1})$ 中有界多个 $j$，由 (2) 可取 $j=-1,0,1$。按 $s=r-j$ 在 $\mathcal B(z)$ 中取最大值，得到 $\mathcal B(z)\gg H_r$。反向界来自窗口附近只有这 $2H_r$ 个块具有非零空间模，各块能量均为 $O(1)$。$\square$

第二对波本身已给出显式完整方差下界。由 $\delta=4$ 的两个正交投影和 (1)，
$$
 \liminf V_*(z)\ge
 \frac{\sqrt c}{16\pi^2}\int_1^2\sqrt t\,dt>0
$$
沿所选窗成立。这里没有把尚未合并的邻近角阶能量当成完整方差。即使那些邻近项另有伙伴，第二对仍然留下。 [§12.340](3-12-relay-original.md#main)在同频合并后直接计算这些邻阶，给出更强的下界。

[§12.334　能量证明](3-12-sync-budget.md#main) · [§12.336　边界](3-12-sync-limits.md#main) · [§11.51　实验](3-11-sync-focus.md#figure)
