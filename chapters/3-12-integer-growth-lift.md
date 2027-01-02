# 第十二章 §12.489　把整数端提升到同一角频率网格

<a id="main"></a>

## 一　每列的两组根

固定[共同位置](3-12-integer-growth-grid.md#main) $w$ 和输入，选一个固定正整数 $n$，测
$$
 y=n+v/K,\qquad z=j/M,\qquad v\in\mathbb Z,\quad |v|\le\epsilon K,\quad j\ {\rm 奇}.
\tag{1}
$$
$\epsilon<1/10$ 为固定常数，所取 $j,w$ 须使全段落在高度窗内。只考虑整数商，其他支路留到[第 12.493 节](3-12-integer-growth-legacy.md#main)。设物理周期为 $M'$，原列号 $s$，相位 $\phi_s$，均在本端被读取的位置计算。令
$$
 A=K/a,\qquad B=\frac{aM}{\gcd(aM,M')}.
$$
把每个绕数 $q=f/a$ 的列的质量 $1/M'$ 平均放到
$$
 (\eta,x)=\left(\frac{\phi_s+h}{A},\
          \frac{s+1/2}{aM}+\frac lB\right)\pmod1 ,
 \qquad 0\le h<A,\quad 0\le l<B .
\tag{2}
$$
目标取 $a=1$。合计目标测度 $\mu_0$ 和所有读取的非目标整数端测度 $\mu_1$。

**引理 12.767（提升后的真实振幅）。** 写 $e(x)=\exp(2\pi\mathrm i x)$。去掉余弦因子 $1/2$ 后，正角侧合并振幅为
$$
 Z_{v,j}=\int e((nK+v)\eta-jx)\,d(\mu_0+\mu_1).
\tag{3}
$$
目标只在 $v=0$ 出现，其读数记为 $T_j$。

**证明。** 角根要求 $A\mid v$，余下角阶为 $na+v/A=ay$。空间根要求 $B\mid j$，等价于 $j'=jM'/(aM)$ 为整数。此时 $jx$ 中原列部分恰为 $j'(s+1/2)/M'$，包括半格相移。对目标 $A=K$，在 (1) 中只有零偏移可见。反过来，(1) 确定的全部实际指标都满足这些条件。$\square$

[有限证明](../lean/IntegerGrowth.lean)在抽象旋转的代数条件下验证了角根筛选及两次筛选的复合。这里允许 $B$ 随实际物理块改变。

## 二　为何相邻的线可以逐条计费

不同 $(v,j)$ 给出不同的 $(\omega,\delta)$。若 $\delta$ 重复，仍在 $U$ 上正交。所有参与的物理指标对数都是 $O(b^{46})$，在[完整截断](3-12-long-memory-rule.md#formula)内。由[去宽度估计](3-12-sync-test.md#setup)，全谱误差为 $O(b^{-\infty})$。代入 $t=4zw^2/(5y)$，有
$$
 (yz)^{-3/2}\sqrt t\,dt
   =2(4/5)^{3/2} y^{-3} w^2\,dw .
\tag{4}
$$
所以在固定的检验窗中，$\mathbb E\sum_{v,j}|Z_{v,j}|^2$ 至多为 $O(V_*)+O(b^{-\infty})$。这里期望含固定区间上 $w$ 的均匀平均和角输入之外的模型平均。若有额外支路，(4) 先用于完整振幅，再扣除已知的小范数。下面的覆盖只对 $\mu_1$ 做，不需要目标相位具有任何聚集性。

[§12.488　整数商](3-12-integer-growth-grid.md#main) · [§12.490　角带覆盖](3-12-integer-growth-cover.md#main)
