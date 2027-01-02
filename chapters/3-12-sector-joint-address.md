# 第十二章 §12.556　扇区权重在真实高度窗中的价格

<a id="main"></a>

## 一　一行会读多少个角阶

以下用 $\mathcal E_l(J')$ 表示某一支、一个细类的虚表中心化能量，只计正空间指标 $j\in J'$ 且 $j<G/2$，按[完整展开](3-12-long-memory-rule.md#formula)取实际地址、两角侧、高度积分和期望。记 $\Lambda=ad,\ x=j/H,\ m_0=G/H=m/\theta$。

**引理 12.835（真实地址的上界）。** 该细类满足
$$
 \mathcal E_l(J')\ll \frac{A_i}{\sqrt\Lambda}
       \sum_{j\in J'} w_j(H/j)^2 .
\tag{1}
$$
若 $L=1$，则只有整数空间行，且另有
$$
 \mathcal E_l(\mathbb N_{>0})\ll H_i^{-1}\beta^{l-1}+O(b^{-\infty}),
 \qquad \beta=23/24 .
\tag{2}
$$
$O(b^{-\infty})$ 表示比 $b$ 的任何固定负幂小。

**证明。** 对给定 $j$，将角阶写成 $k=m_0\Lambda x\,v$。驻相地址与该支参考位置 $2^r(G/C)\sqrt{5a/(4d)}$ 的比值正是 $\sqrt{tv}$。因此读到三个指定层时 $v\asymp1$，且
$$
 k\asymp m_0\Lambda x,\qquad \delta=kj/G\asymp\Lambda x^2 .
\tag{3}
$$
即使 $j=1$，角阶尺度也至少为 $G/H^2\gg1$。用[单项方差](3-12-sector-joint-spectrum.md#main)，对 $O(m_0\Lambda x)$ 个角阶求和，每行至多
$$
 O\left(m_0\Lambda x\cdot(\Lambda x^2)^{-3/2}
                  \frac{A_i}{m} w_j\right)
 \ll \frac{A_i}{\sqrt\Lambda}\frac{w_j}{x^2}.
$$
同一时刻只读到这条支路的一个指定块。相位补偿对该细类只乘单位复数。得 (1)。

当 $L=1$ 时，$j=Hv$ 才有读数，此处 $v$ 改指正整数。约去扇区重复后是单表模 $m$ 的读数乘 $\theta$。由 (3) 有 $k/(v/m)\asymp m^2\Lambda/\theta$。在[驻相抽样估计](3-12-recursive-lobes-energy.md#proof)中把地址尺度取为 $m\sqrt{\Lambda/\theta}$，谱权的归一化只差常数。该证明使用 $Y\asymp m/v$ 的短和，故在 $1\le v<m/2$ 一致成立。平方根积分项为 $O(\sqrt{A_i/M_i'}\,\beta^{l-1})$。分段误差至多 $G^{-1+o(1)}$，因为分段数的对数为 $O(b^2)$。$v\ge m/2$ 的尾项由[高空间估计](3-12-sector-joint-budget.md#main)吸收。这就给出 (2)。$\square$

## 二　为什么只在前面几轮分色

每个标签下 $\sum A_i=1$。只用 (1) 会按所有 $s$ 轮收费。让 $l>l_0$ 的支路都复用单色表，按 (2) 和各支独立性，深轮能量合计
$$
 \ll S\beta^{l_0}+O(b^{-\infty})=O(S^{-4}) .
$$
因为 $120\log(24/23)>5$。所以只需对 $O(\log S)$ 轮控制整数和分数两笔费用。这里独立性限于不同支路的抽样。每一色内部已经先做了完整的同频相加。

[§12.555　弧段偏差](3-12-sector-joint-arc.md#main) · [§12.557　单行下界](3-12-sector-joint-variance.md#main)
