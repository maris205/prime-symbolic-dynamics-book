# 第十二章 §12.500　保留上次的整数端，直接补接收端够不够

<a id="main"></a>

## 一　旧表的第三阶

固定[第 12.494 节](3-12-integer-growth-packet.md#main)的全部目标列和整数端列，以及它们的联合分布。记 $\kappa_2$ 为旧表中第 $N=2$ 组的倒对数和，$a_i=G_i$。在其他列可加入任意新绕数 $q$，要求 $f/q=T_q/C_q$ 既约，且 $C_q>2b^{47}$，也可保留绕数一。假设新表仍符合[增长记忆及光滑条件](3-12-long-memory-rule.md#model)和[逐块原权重](3-12-sync-rule.md#model)。

**命题 12.780（冻结整数端的第三阶代价）。** 新接收端可以读取旧记录，仍有
$$
 \liminf_{\ell\to\infty}\kappa_2^2\mathcal P_3
 \ \ge\ \frac{151}{140}\frac{2C_c}{27}.
\tag{1}
$$
不用新接收端时达到等号。

**证明。** 只取 $i\in\mathcal I_2$、$0<|v|\le2m_i-2$ 的 $y=3+v/G_i,\ z=3$，保留两侧，记投影为 $\Pi$。$m_i\ll b^{46}$。在[上次的完整计算](3-12-integer-growth-full.md#main)中，把这些理想旁瓣记为 $D$。取 $N=2,n=3$，得
$$
 \|D\|_{\rm sp}^2=(151/140+o(1))\,\frac{2 C_c}{27\kappa_2^2},
 \qquad |D_{i,v}|\le\frac{1}{\kappa_2 H_i}\ll\frac1{i\log b}.
$$
此处范数含全部谱权重。其余旧读数在 $\Pi$ 上的范数为 $O(1+\sqrt b)=o(1/\kappa_2)$。绕数一达不到所需角频率，删去它的部分列也一样。

## 二　大分母可选的偏移很少

一个新绕数能进入投影，须有正整数指标
$$
 k=(T_q/C_q)(3+v/G_i),\qquad j'=3M' C_q/T_q.
$$
因 $T_q\mid f$、$3\nmid f$ 且物理周期 $M'$ 为奇数，有 $T_q\mid M'$，故 $T_q\mid G_J$。又 $\gcd(3G_i+v,G_i)=1$，于是
$$
 G_i\mid T_q,\qquad C_q\mid 3G_i+v.
$$
每个 $i$ 最多选中一个 $v$。写 $a=T_q/C_q$。若 $i<i'$ 均命中，则 $|k_i-3a|/|k_{i'}-3a|\ge 2^{b/2}$。地址要求层距 $h=\log_2a+O(1)$，所以 $-O(1)\le h\le H=O(b^{43})$。

把 $i$ 分成 $u\le i<2u$ 的二进段。对同一物理块，把该段候选读数取绝对值相加，再对位置、记录及面积输入平均，记为 $D(h,u)$。由[分离角阶估计的式 (9)–(10)](3-12-recursive-lobes-old.md#hits)，有
$$
 D(h,u)\ll1,\qquad D(h,u)\ll(u/h)^{2/3}\quad(h\ge8ub).
$$
为核对替换，原证明的空间指标改为 $3M'/a$，在大 $a$ 时 $|k|\,\|3/a\|\asymp1$。小 $a$ 时直接用列质量。原偏差中心改为 $3a$，小于 $1/2$ 者仍至多一个，其余几何分离和整块位置换元均不变。若 $h\ge8ub$，偏差至少为 $2^{h/2}$，因此同样可取 $2^{\lfloor h/4\rfloor}$ 个相位箱。

记全部新读数为 $B$。按段和层距相加，
$$
 |\langle \Pi B,D\rangle_{\rm sp}|
 \ll\frac1{\log b}\sum_u\frac1u
       \left(ub+\sum_{8ub\le h\le H}(u/h)^{2/3}\right)
 \ll b=o(\kappa_2^{-2}).
$$
向 $D$ 投影即证 (1)。$\square$

这条下界说明在当前大分母范围内，接收端需要的同余关系应在产生旁瓣时就安排。下面保留目标的共同相位，重新设计两端的密度。

[§12.499　结论](3-12-joint-modes-rule.md#main) · [§12.501　同余关系](3-12-joint-modes-grid.md#main)
