# 第十二章 §12.325　让所有倍角读到同一个位置

<a id="setup"></a>

## 一　保留合成频率的平方伸缩

以下证明[定理 12.603](3-12-sync-rule.md#main)。对 $\alpha\ge1/3$ 直接使用[宽度振荡](3-12-long-memory-width.md#main)与[临界斜率](3-12-long-memory-critical.md#main)。以下 $0<\alpha<1/3$。取一个物理块为目标，层号为 $r$，组数 $X=2^r$，周期 $M_r$。写
$$
 A=cR/X^2,\qquad 1000\le A\le z,\qquad
 u\in U_0=[6/5,7/5],\qquad t=Ju^2/A .
\tag{1}
$$
取 $J\in[.75A,.85A]$ 的整数，故 $1<t<2$。逐记录取该块列比例最大的绕数 $f$，并列时取最小者。按[质量引理](3-12-critical-scale.md#mass)，其比例 $\mu$ 满足 $\mathbb E\mu\gg1$。选择不依赖 $u,V$。

取固定二次幂 $D\ge2$。对 $1\le n<D$，在[完整谱](3-12-long-memory-rule.md#formula)的 $\delta=n^2J$ 项内取 $U$ 的正频率 $nf$。角阶 $n$ 的地址为
$$
 w_n=nN\sqrt{ct/(n^2J)}=uX .
$$
它在目标块读到空间整数 $nJ$。将正频率系数乘二消去余弦的因子 $1/2$，该块中绕数 $f$、角阶 $n$ 的贡献为
$$
 P_n=M_r^{-1}\sum_{s<M_r,\ q_s=f}e(n(\phi_s(u,V)-J/2)).
\tag{2}
$$
这里保留了半格相位。与其他块合并前先看这一块。

<a id="main"></a>

## 二　同一个目标提供多少正贡献

以下 $\mathbb E_0$ 表示对记录、$V$ 及 $U_0$ 上的归一化位置平均。对此处的 $P_n$ 不再积分 $U$。

**引理 12.604（目标倍角的正和）。** 一致于允许的 $J$ 和充分大目标块，有
$$
 \mathbb E_0\sum_{1\le n<D}2(1-n/D)|P_n|^2
 \ge c_1(\log D)^2-1 ,
\tag{3}
$$
其中 $c_1>0$ 与 $D$ 无关。

**证明。** 把绕数 $f$ 内的相位分到 $2D$ 个等长箱，箱质量 $b_i$ 用全块列数归一化，$\sum b_i=\mu$。设
$$
 F=\sum_i b_i(1+2Db_i)^{-1/2}.
$$
由[原权重支付所有分箱尺度](3-12-critical-scale.md#main)和 $U_0$ 长度固定，$\mathbb E_0 F\ll1/\log D$。对非零 $\mu$ 用概率权 $b_i/\mu$ 作 Jensen 估计，得到
$$
 \mu^3\le F^2\left(\mu+2D\sum_i b_i^2\right).
$$
对两边开立方再用 Hölder 不等式，有
$$
 D\,\mathbb E_0\sum_i b_i^2
 \ge \tfrac12\left(\frac{(\mathbb E_0\mu)^3}{(\mathbb E_0 F)^2}
                         -\mathbb E_0\mu\right).
\tag{4}
$$
取 Fejér 核
$$
 \Phi_D(y)=D^{-1}\left|\sum_{a=0}^{D-1} e(ay)\right|^2
 =\sum_{|n|<D}(1-|n|/D)e(ny).
$$
它处处非负，$\|y\|\le1/(2D)$ 时至少为 $4D/\pi^2$。展开 (3) 中的平方，补回角阶零 $\mu^2$ 后，每对列的权重就是相位差处的 $\Phi_D$。只保留同箱列对，得下界 $(4D/\pi^2)\sum b_i^2$。由 (4) 再扣除 $\mu^2$，对大 $D$ 可将固定损失吸收到对数平方项。对剩下的有限个 $D$ 用左端非负，缩小 $c_1$ 即得 (3)。$\square$

不必寻找一个在每个高度都强的指定角阶。若第一角矩恰为零，其他角矩仍必须共同承担 (3) 的下界。

[§12.324　定理](3-12-sync-rule.md#main) · [§12.326　完整谱投影](3-12-sync-test.md#main)
