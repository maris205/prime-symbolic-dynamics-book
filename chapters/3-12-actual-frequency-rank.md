# 第十二章 §12.401　实际频率的差集与平移数下界

<a id="main"></a>

## 一　只要出现足够多的差，少数平移就有误差

[舍入引理](3-12-actual-frequency-rounding.md#main)给出了精确消去一批偏移后其余项的能量上界。现在只用有限个实际偏移给出下界。令 $A\subset\mathbb Z$ 有 $L\ge2$ 个元素，记有序差的重数
$$
 r_A(d)=\#\{(a,b)\in A^2:a-b=d\}.
$$
这里的 $A$ 是用于测试的一组整数。与实际谱作比较的是它的差集。

**命题 12.682（差集的秩下界）。** 设 $p(d)=\sum_{j=1}^m c_j e(dt_j)$，其中 $c_j$ 允许为复数，$\sum_jc_j=1$。则
$$
 \boxed{\displaystyle
 \sum_{d\ne0}r_A(d)|p(d)|^2\ge L^2/m-L .}
\tag{1}
$$
若 $w_d\ge\lambda r_A(d)$ 对所有 $d\ne0$ 成立，$\lambda\ge0$，则 $\mathcal R(p)\ge\lambda(L^2/m-L)$。若只近似满足此条件，且 $\sum_j|c_j|\le K$，仍有
$$
 \mathcal R(p)\ge\lambda(L^2/m-L)
        -K^2\sum_{d\ne0}(\lambda r_A(d)-w_d)_+ .
\tag{2}
$$

**证明。** 考察矩阵 $B=(p(a-b))_{a,b\in A}$。记 $v_j=(e(at_j))_{a\in A}$，则
$$
 B=\sum_j c_j v_jv_j^*,\qquad
 \operatorname{rank}B\le m,\qquad \operatorname{tr} B=L .
$$
取到其列空间的正交投影 $\Pi$。由 $\Pi B=B$ 和矩阵内积的 Cauchy 不等式，
$$
 L^2=|\operatorname{tr}(\Pi^*B)|^2
 \le\|\Pi\|_{\rm F}^2\|B\|_{\rm F}^2
 \le m\left(L+\sum_{d\ne0}r_A(d)|p(d)|^2\right).
$$
其中 $\|\cdot\|_{\rm F}$ 为 Frobenius 范数。这个证明不要求 $B$ 自伴。移项得 (1)，再用 $|p(d)|\le K$ 支付缺少的权重，得 (2)。$\square$

注意 $r_A(d)$ 关于正负号对称，而复权平移的 $|p(d)|$ 未必对称。因此在 (2) 中要分别检查两侧的能量，不能先把两侧加起来再任意分摊。

<a id="sharp"></a>

## 二　三角形权重的精确最小值

取 $A=\{0,g,2g,\ldots,(L-1)g\}$，其中 $g$ 是正整数。令总能量 $E>0$，对 $d\ne0$ 取
$$
 w_d=\frac{E\,r_A(d)}{L(L-1)} .
$$
只有 $d=kg$、$0<|k|<L$ 时非零，重数为 $L-|k|$。由 (1)，当 $1\le m\le L$ 时，
$$
 \mathcal R(p)\ge E\frac{L-m}{m(L-1)}.
\tag{3}
$$
若 $m\mid L$，取 $t_j=j/(mg)$，$j=0,\dots,m-1$，各权重 $1/m$。此时 $p(kg)=\mathbf1_{m\mid k}$。将 $A$ 的下标按模 $m$ 分类，每类有 $L/m$ 个，故 $\sum_{a,b\in A}|p(a-b)|^2=L^2/m$，在 (3) 达到等号。

特别地，完全消去这组非零偏移最少需要 $L$ 个平移。只求近似消去时，在 $m\le L/2$ 的范围，剩余能量仍至少为 $E/(2m)$。所以即使只看有限频率，也不能对任意能量分布保证比 $E/m$ 更快的统一衰减。

<a id="scope"></a>

## 三　与整类频率消去的区别

[完整倍数类的最小支撑](3-12-shared-grid-dense.md#optimal)只取决于要处理的素数个数。本节检验给定数据中的偏移是否含有较重的有序差。一个测试集 $A$ 可以很大，也可能根本找不到满足权重条件的大差集。上面的三角形权重是有限平移问题的锐性例子，未假设每个这样的权重都能由满足原预算的物理块生成。

[§12.400　截尾能量](3-12-actual-frequency-tail.md#main) · [§12.402　频率网络的构造](3-12-actual-frequency-plan.md#main)
