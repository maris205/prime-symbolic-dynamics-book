# 第十二章 §12.409　无法近似消去时，绕数之间必须有短整数关系

<a id="main"></a>

## 一　把每条实际频率分给一个能命中它的绕数

固定输入和阶数，沿用[实际权重](3-12-actual-frequency-rule.md#setup)。对每个 $w_d>0$ 的频率，任选一个确实发出该频率的大分母绕数 $q_i$，使 $N+d=k_d q_i$，其中 $k_d\in\mathbb N$。同一频率只记一次，保留它合并后的全部权重。记
$$
 A_i=\sum_{d\text{ 分给 }i}k_d^2w_d .
$$
一个频率有多个来源时，分配可以按需要选取。

**定理 12.690（整数关系检验）。** 任选正整数 $M_i$。若不存在
$$
 N=\sum_i l_iq_i,\qquad l_i\in\mathbb Z,\quad |l_i|<M_i ,
\tag{1}
$$
则存在两个取值、系数绝对值和至多二的平移滤子，使
$$
 \boxed{\displaystyle \mathcal R_n\le 3\pi^2\sum_i\frac{A_i}{(M_i+1)^2}.}
\tag{2}
$$
常数不随绕数个数增长。

<a id="proof"></a>

## 二　构造同时偏向各个整数周期的概率密度

**证明。** 给定 $M$，置 $v_j=\sin(\pi j/(M+1))$，$1\le j\le M$，其余整数处为零。取
$$
 K_M(x)=\left|\sum_{j=1}^M v_j e(jx)\right|^2 .
$$
它的 Fourier 系数 $a_l=\sum_j v_jv_{j+l}$ 非负，支撑在 $|l|<M$。对所有整数 $j$，有
$$
 (v_{j-1}+v_{j+1})/2\ge\cos(\pi/(M+1))v_j.
$$
在支撑内是正弦加法公式，在外面由非负性得到。因此 $\cos(2\pi x)K_M(x)$ 的每个 Fourier 系数都至少为 $K_M$ 对应系数的 $\cos(\pi/(M+1))$ 倍。

将 $\prod_i K_{M_i}(q_it)$ 除以积分得到概率密度，记期望为 $\mathbb E_\mu$。分母为正，因为所有因子在零点都为正。对每个 $i$，以上逐项比较在乘其余因子后仍然成立，比较常数项得
$$
 \mathbb E_\mu|1-e(q_it)|^2
 \le2(1-\cos(\pi/(M_i+1)))\le\pi^2/(M_i+1)^2.
$$
条件 (1) 中的表示不存在，故乘积没有频率 $N$，即 $\mathbb E_\mu\cos(2\pi Nt)=0$。因此 $\cos(2\pi Nt)\le1/2$ 的概率至少为 $1/3$。在这个集合上 $|1-e(Nt)|\ge1$。

由 $|1-e(kx)|\le k|1-e(x)|$，式 (2) 的[残差分子](3-12-actual-frequency-window.md#phase)在全空间的期望至多 $\pi^2\sum_i A_i/(M_i+1)^2$。限制到上述集合，至少有一点不超过它的三倍。使用那一点的平移即证。$\square$

<a id="necessary"></a>

## 三　对企图突破四次根的网络有什么要求

沿满足 $V_*\to0$ 的窗列，使用[必要残差定理](3-12-actual-frequency-cost.md#main)中 $K=2,m=2$ 的正概率输入和阶数。对每一种分配和每组 $M_i$，只要
$$
 \sum_i A_i/(M_i+1)^2 < c_*\epsilon_z^{-2}/(6\pi^2),
$$
就必须存在 (1) 的整数关系。各 $q_i$ 单独都不能整除 $N$。因此这种关系需要多个绕数共同参与。关系存在只是必要条件，不能据此推定其振幅合适。

[§12.408　两点残差](3-12-actual-frequency-window.md#main) · [§12.410　逐步消去分母](3-12-actual-frequency-crt.md#main)
