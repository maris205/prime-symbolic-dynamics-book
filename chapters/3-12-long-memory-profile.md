# 第十二章 §12.299　从绝对收益到相对降幅

<a id="main"></a>

## 一　基准必须计入所有重复块

记 $z=\log_2 N$，用[两侧权重表](3-12-long-memory-transfer.md#main)定义 $x_{S,\ell}=\ell/a_S$。由[物理块计数](3-12-shared-memory.md#single)，写
$$
 n_r=1+\lfloor rp\rfloor-\lfloor(r-1)p\rfloor,\qquad
 r(z,t,k,x)=\lfloor z+\tfrac12\log_2(ctk/x)\rfloor .
$$
把 $n_r$ 延拓到所有整数，用于书写极限和。

**命题 12.578（相对降幅）。** 对[共同模数的配对](3-12-long-memory-pair.md#model)，两套完整方差的首项为
$$
 \mathscr V_R^{\rm ind}/N=F(z)+o(1),\qquad
 \mathscr V_R^{\rm mem}/N=F(z)-\Gamma_h+o(1),
\tag{1}
$$
其中
$$
 F(z)=\frac{\sqrt c}{4\pi^2}
 \sum_{S=L,R}\sum_{k,\ell\ge1}g_{S,\ell}(k x_{S,\ell})^{-3/2}
 \int_1^2\sqrt t\,n_{r(z,t,k,x_{S,\ell})}\,dt .
\tag{2}
$$
令 $F_0$ 为把 (2) 中的 $n_r$ 全换成一所得的常数。则 $F_0\le F(z)\le2F_0$，且 $h=3$ 时，所有充分大的实数高度窗均有
$$
 \frac{\Gamma_3}{2F_0}+o(1)
 \ \le\ \frac{\mathscr V_R^{\rm ind}-\mathscr V_R^{\rm mem}}{\mathscr V_R^{\rm ind}}
 \ \le\ \frac{\Gamma_3}{F_0}+o(1).
\tag{3}
$$

**证明。** 独立平移使不同块及块内不同角阶正交。对固定角阶，$U$ 的两个正频率不同，因而每个空间系数贡献 $G_{S,b}(j)/2$。每层为左侧或右侧的概率各半，若本层重复，两块都使用本侧标签且平移独立。由[高度积分与尾界](3-12-long-memory-transfer.md#limit)，令模数趋于无穷后得到 (2)。另一套由[收益定理](3-12-long-memory-gain.md#main)得到。因 $1\le n_r\le2$ 且权重非负，(3) 随即成立。$\square$

<a id="mean"></a>

## 二　一个对数周期上降低了多少

取 $\nu=1$。单块基准分别为
$$
 F_{0,S}=\frac{C_*Z}{2}\sum_{\ell\ge1}g_{S,\ell}
                x_{S,\ell}^{-3/2},\qquad
 F_0=(F_{0,L}+F_{0,R})/2 .
$$
[数值计算](3-11-memory-overlap.md#run)给出 $F_{0,L}\approx0.443431,\ F_{0,R}\approx0.616081$。式 (3) 中的两端常数约为 $8.46\%$ 和 $16.91\%$。

取 $\alpha=1/7$，则 $p=1/6$，每连续六层恰有一层重复。对 $z$ 的任意长度六区间取平均，$n_{\lfloor z+y\rfloor}$ 的均值对所有固定 $y$ 都等于 $7/6$。因此
$$
 \boxed{\displaystyle
 \frac{\overline F-\overline{(F-\Gamma_3)}}{\overline F}
 =\frac{\Gamma_3}{(7/6)F_0}\approx14.49846\%.}
\tag{4}
$$
这是先分别平均两个归一化方差首项再比较。它与逐窗百分比的平均定义不同，也不代表均方根降低了同样的百分比。任一固定 $\nu>0$ 都给出相同的 (4)，因为相同的 $\sqrt c$ 因子相消，$z$ 的平移不影响周期平均。

两套日程都保留严格正的四次根下界。下面把同一频带的匹配从相邻两层延长到整段筛层，检查延长配对时出现的新频率。

[§12.298　方差收益](3-12-long-memory-gain.md#main) · [§12.300　连续长链](3-12-long-memory-chain.md#main) · [§11.48　图与数据](3-11-memory-overlap.md#figure)
