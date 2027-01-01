# 第十二章 §12.313　只用七个筛孔让能量集中到单个角阶

<a id="model"></a>

## 一　在稀疏列上改变相位

用 $p_i$ 表示第 $i$ 个素数，写 $p=p_r$。令
$$
 P=p_rp_{r-1},\qquad b=\prod_{i=2}^{6}p_{r-i},\qquad
 m=bP,\qquad K=\operatorname{round}(P/b^{1/3}).
\tag{1}
$$
充分大层上 $m\mid M_r$，$P\sim p^2,\ b\sim p^5,\ K\sim p^{1/3}$，故 $(K,P)=1$。取 $aK\equiv1\bmod P$。把长度 $m$ 的表重复到 $M_r$。以 $s$ 表示模 $m$ 的标准代表元，取
$$
 q_s=1,\qquad
 \phi_s=
 \begin{cases}
 at/P+\eta_t/K,&s=bt,\quad 0\le t<P,\\
 0,&b\nmid s .
 \end{cases}
\tag{2}
$$
各 $\eta_t$ 用独立预留输入，密度为 $1+\cos(2\pi y)$，支撑在 $[-1/2,1/2]$。各块再加一份独立均匀平移，不改变块内能量。可以给所有列同时加相同的二次剪切。初始有限块沿用旧规则。表在观测前确定，不读高度。给定表和 $V$，每行角仍然均匀。[原保面积返回与自伴接合](3-12-wind-return.md#read)以及紧预解式均保持不变。

<a id="main"></a>

## 二　一条波占据全部极限质量

**定理 12.592（真实角度表的单阶集中）。** 对 (2)，记 $W_{k,j}$ 为[式 (1)](3-12-critical-rule.md#model)中角阶 $k$、空间频率 $j/m$ 的加权贡献，$1\le j\le m/2$。在整周期上的指标实际是 $jM_r/m$。则
$$
 W_{K,1}=\frac{(P/K)^{3/2}}{4\sqrt b}
              \left(\frac14+\frac{3}{2P}\right)\longrightarrow\frac1{16},
 \qquad
 \sum_{(k,j)\ne(K,1)} W_{k,j}=O(p^{-1/2}).
\tag{3}
$$
特别地，$K^{-3/2}\sum_{k\le K}E_{B,k}\to1/16$，原权重有界并不推出[旧证明所需的衰减](3-12-cross-chain-edge.md#main)。也存在逐块固定的相位表，使首项仍趋于 $1/16$，余项总和仍为 $O(p^{-1/2})$。

<a id="proof"></a>

## 三　把长表压到短表

**证明。** 定义
$$
 Z_k(l)=P^{-1}\sum_{t=0}^{P-1}e(k\phi_{bt}-lt/P),\qquad
 \chi(y)=\int_{-1/2}^{1/2}e(yv)(1+\cos(2\pi v))\,dv .
$$
在非零空间指标 $j\bmod m$ 上，$e(k\phi_s)$ 的归一化变换为 $b^{-1}(Z_k(j)-\mathbf1_{P\mid j})$。余弦取模方并对 $U$ 积分时，要把正负两个空间指标各乘 $1/4$。由独立性，
$$
 \mathbb E Z_k(l)=\chi(k/K)\mathbf1_{l\equiv ak\bmod P},\qquad
 \mathbb E|Z_k(l)-\mathbb E Z_k(l)|^2=(1-|\chi(k/K)|^2)/P .
\tag{4}
$$
$\chi(1)=1/2$，$\chi(n)=0$ 对整数 $n\ge2$ 成立。故 $k=K$ 的相干项落在 $j=1\bmod P$。正负两侧的方差均为 $3/(4P)$，得 (3) 第一式。

<a id="tail"></a>

## 四　其余能量去哪了

对每个模 $P$ 的类，保留距零最近的有符号代表 $l$。其余 $j=l+nP$ 满足 $|j|\ge(|n|-1/2)P$。故在乘角权重前，这些平移的总贡献由 Parseval 控制为
$$
 \ll b^{-1/2}\sum_{l\bmod P}\mathbb E|Z_k(l)-\mathbf1_{l=0}|^2
 \ll b^{-1/2}.
$$
空间零点本身不在和内。最近代表中，(4) 的方差项总计 $\ll b^{-1/2}\sqrt P$，仍可乘 $k^{-3/2}$ 求和。

若 $k\le P/2$ 且 $K\nmid k$，相干代表满足 $Kl\equiv k\bmod P$，不可能 $Kl=k$，故 $|Kl|\ge P/2$。这部分总计 $\ll b^{-1/2}K^{3/2}$。若 $K\mid k$，除目标外相干项由 $\chi$ 的整数零点消去。最后 $k>P/2$ 时用单项最大权重和 Parseval，合计
$$
 \ll b^{-1/2}P^{3/2}\sum_{k>P/2}k^{-3/2}
 \ll b^{-1/2}P=O(p^{-1/2}).
$$
由非负性即得余项结论。对固定表的存在性，先用 Markov 不等式让余项不超过期望的四倍。再由 (4) 同时要求 $Z_K(\pm1)$ 距各自均值至多 $P^{-1/4}$，失败概率为 $O(P^{-1/2})$。两事件有正概率相交，逐块预选即可。$\square$

这里的集中比例以非零低空间频率的加权和为分母。整数平移的能量仍在完整计数内。

[§12.312　临界问题](3-12-critical-rule.md#main) · [§12.314　完整方差](3-12-critical-transfer.md#main) · [§11.50　有限检验](3-11-critical-focus.md#data)
