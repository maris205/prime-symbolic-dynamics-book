# 第十二章 §12.408　怎样判断一对平移是否足够

<a id="main"></a>

## 一　由实际能量计算最优系数

固定非零偏移权重 $w_d$，令
$$
 E=\sum_d w_d>0,\qquad
 \gamma(t)=E^{-1}\sum_d w_d e(dt).
$$
两个平移同时挪动一个常数只会给乘子乘上模一因子。故可令它们的位置为 $0,t$。

**命题 12.689（两点最小残差）。** 若 $\gamma(t)\ne1$，在所有 $p(d)=1+u(e(dt)-1)$、$u\in\mathbb C$ 中有
$$
 \frac{\min\mathcal R_n}{E}
 =\frac{1-|\gamma(t)|^2}{2(1-\Re\gamma(t))},\qquad
 u_*=\frac{1-\overline{\gamma(t)}}{2(1-\Re\gamma(t))}.
\tag{1}
$$
最优系数绝对值和为 $|1-\gamma(t)|/(1-\Re\gamma(t))$。若 $\gamma(t)=1$，则任何 $u$ 的残差都是 $E$。

**证明。** 将平方展开再除以 $E$，所得为
$$
 1+2\Re[u(\gamma(t)-1)]+2|u|^2(1-\Re\gamma(t)).
$$
配方得到 (1)，且 $\Re u_*=1/2$。若 $\gamma=1$，所有正权偏移都满足 $e(dt)=1$。$\square$

当 $1-\Re\gamma$ 有正下界时，系数绝对值和自动有界。若相位集中在一附近，必须另外检验系数的大小。只有[实际绝对残差](3-12-actual-frequency-cost.md#test)足够小，才可推出四次根下界。

<a id="phase"></a>

## 二　一个免优化的试验

要保留中心 $N=nf$，可选 $|1-e(Nt)|\ge1$，再用 (1) 的[指定系数](3-12-actual-frequency-sieve.md#main)，把其中的平移改成 $t$，$\zeta_n$ 改成 $e(-Nt)$。该滤子系数绝对值之和至多二，实际残差为
$$
 \frac{\sum_{d\ne0}w_d |1-e((N+d)t)|^2}{|1-e(Nt)|^2}.
\tag{2}
$$
也就是说，要把绝对频率 $\omega=N+d$ 同时送到接近整数的地方，同时让中心本身远离整数。下节将把找不到这种平移与一个整数关系联系起来。

<a id="integer"></a>

## 三　只用整数核对的简例

取偶数 $d_0$ 为所有 $2^j-1$、$1\le j\le H$ 的倍数。整数 $C_i=d_0 2^i+1$，$0\le i\le H$ 两两互素。若 $i<j$，则任何共同因子都整除 $2^{j-i} C_i-C_j=2^{j-i}-1$，继而整除 $d_0$，所以只能为一。令 $N=d_0 L_0+d_0/2$，在 $t=1/d_0$ 上，$e(Nt)=-1$，而 $\omega=kC_i$ 给出 $e(\omega t)=e(k/d_0)$。角阶远小于 $d_0$ 时即可同时压低这些波。

该例只演示余数，不要求 $C_i$ 为素数，也没有将它另作物理日程。[Lean 文件](../lean/ActualFrequency.lean)核对了互素、半周、偏移剩余类及清分母后的误差放大恒等式。真正的素数日程由[短区间构造](3-12-actual-frequency-plan.md#primes)给出。

[§12.407　指数差距](3-12-actual-frequency-exact.md#main) · [§12.409　必须存在的整数关系](3-12-actual-frequency-relation.md#main)
