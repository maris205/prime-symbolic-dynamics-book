# 第十二章 §12.381　把全部整除条件放到同一个角度圆上

<a id="main"></a>

## 一　平移可以任意选择

**定理 12.663（不同相位区间仍有剩余能量）。** 对[逐支路选宽度和平移的模型](3-12-mixed-network-shifts.md#setup)，若
$$
 \left|P^{-1}\sum_i\lambda_{i,1,1}\right|\ge c_0>0,
$$
则 $V_*\gg_{c_0}D^3 b^2$。因而即使不要求各支路共享宽度，也不能在该模型中实现 $V_*\to0$。

**证明。** 固定基点 $K=K_i$，写 $\lambda_C=\lambda_{i,C,1}$，简记各自的整数长度和平移为 $F_C,t_C$。取第一阶 $y=1+s/K$，$|s|\le S=b^{60}$。去掉共同的 $B_1(y)/P$ 后，正侧主项为
$$
 H_i(s)=\sum_{C\le D}\lambda_C\mathbf1_{C\mid K+s}
                    e(st_C/K)\beta_{F_C}(s/K).
\tag{1}
$$
这仍由[整数提升](3-12-mixed-network-envelope.md#main)给出，因为 $t_C$ 为整数。$s\ne0$ 时，其他基点照旧由最简分母和整周期零点排除。

<a id="measure"></a>

## 二　所有支路的支撑总长度

在圆上定义有限复测度
$$
 \nu_i=\sum_{C\le D}\frac{\lambda_C}{C F_C}
     \sum_{a=0}^{C-1}e(aK/C)
     \sum_{l=0}^{F_C-1}\delta_{\,a/C+(t_C+l)/K}.
\tag{2}
$$
以正号取 Fourier 矩，根单位平均恰好给出 $\int e(sx)\,d\nu_i(x)=H_i(s)$。特别地
$$
 \nu_i(\mathbb T)=\lambda_1,\qquad \|\nu_i\|_{\rm TV}\le D^2 .
$$
每个 $C$ 提供 $C$ 个区间，各长 $F_C/K$。由[宽度上限](3-12-mixed-network-shifts.md#main)，所有区间的并长至多 $O(D\sigma)$，区间总数 $O(D^2)$。各区间的位置完全任意。把它们向两端各扩大 $\sigma/D$，得集合 $E_i$，仍有 $|E_i|\ll D\sigma$。

用次数小于 $S$ 的 Fejér 核 $\Phi_S$ 卷积，令 $h_i=\Phi_S*\nu_i$。核积分为一，且 $\int_{\|x\|\ge t}\Phi_S(x)\,dx\ll1/(St)$，由几何和直接得到。因此
$$
 \int_{E_i^c}|h_i|\le C_2 D^3/(S\sigma)=:\epsilon_b
$$
其中 $C_2$ 为固定常数，由 $D\le b$ 得 $\epsilon_b=o(1)$。于是 $|\int_{E_i}h_i|\ge(|\lambda_1|-\epsilon_b)_+$。由 Parseval 恒等式，
$$
 \|h_i\|_2^2=\sum_{|s|<S}(1-|s|/S)^2 |H_i(s)|^2 .
$$
左侧至少为 $|\int_{E_i}h_i|^2/|E_i|$，右侧的权重均不超过一。扣除 $s=0$ 后得到
$$
 \sum_{0<|s|< S}|H_i(s)|^2
 \ge\frac{(|\lambda_1|-\epsilon_b)_+^2}{C_1 D\sigma}
      -|\lambda_1|^2 .
\tag{3}
$$
减去的正是中心本身。这里对不同分母之间所有可能的相长和相消同时作了估计。

<a id="sum"></a>

## 三　合并读数与模型下界

对非零 $s$，$|B_1(y)|\ge1/2$ 且频率权重有统一正下界。逐投影先对 $V$ 取均值，按[不同基点的下界证明](3-12-mixed-network-width.md#survive)扣去舍入与宽度误差。这些误差与 $t_C$ 无关。由 (3) 和中心条件，
$$
 V_*\gg\frac1{P D\sigma}-O(D^2/P)-o(1)
 \gg D^3 b^2 .
$$
第一步使用 $\sum_i(|\lambda_{i,1,1}|-\epsilon_b)_+^2\ge P(c_0-\epsilon_b)^2$。若平均的模小于 $1/2$，第一阶中心自身给出固定正下界。合并两种情形完成证明。$\square$

式 (3) 解释了为什么绕开单独的末节点仍不够。这些支路即使错开平移，全部支撑的并仍很短。在均值不能消失时，短支撑会迫使大量非零 Fourier 矩出现。

[§12.380　每条支路的宽度](3-12-mixed-network-shifts.md#main) · [§12.382　结论与后续](3-12-mixed-network-limits.md#main)
