# 第十二章 §12.368　按倍角优化 Selberg 二次型

<a id="setup"></a>

## 一　交点的密度就是矩阵元

对固定谐波 $n$，省略 $\lambda_{C,n}$ 的第二个下标。记 $\mu$ 为 Möbius 函数，$\varphi$ 为 Euler 函数。每个完整公周期内，$C\mid m$ 与 $E\mid m$ 同时成立的密度为 $1/[C,E]$。故 $g_n(m)$ 的均方恰为[二次型](3-12-mixed-network-rule.md#main) $Q_n$。实际控制的波会带上非均匀的振幅分布，[§12.374](3-12-mixed-network-total.md#main)将证明同一二次型仍给出主项。

<a id="main"></a>

## 二　给定中心读数的唯一极小值

**引理 12.650（允许倍角共享因子）。** 定义 Ramanujan 和及正数
$$
 c_e(n)=\sum_{j\mid(e,n)}j\mu(e/j),\qquad
 G_n(D)=\sum_{e\le D}\frac{c_e(n)^2}{\varphi(e)} .
$$
在 $g_n(n)=1$ 的约束下，
$$
 \min Q_n=\frac1{G_n(D)},\qquad
 \lambda^*_{C,n}=\frac C{G_n(D)}
 \sum_{k\le D/C}\mu(k)\frac{c_{Ck}(n)}{\varphi(Ck)} .
\tag{1}
$$
最优权重唯一，且 $|\lambda^*_{C,n}|\le D$。

**证明。** 置 $x_e=\sum_{e\mid C,\,C\le D}\lambda_C/C$。由 $(C,E)=\sum_{e\mid(C,E)}\varphi(e)$ 和 Möbius 反演，
$$
 Q_n=\sum_{e\le D}\varphi(e)x_e^2,\quad
 \lambda_C=C\sum_{k\le D/C}\mu(k)x_{Ck},\quad
 g_n(n)=\sum_{e\le D}c_e(n)x_e.
$$
Cauchy 不等式给出极小值，等号恰要求 $x^*_e=c_e(n)/(\varphi(e)G_n(D))$。在素数幂上直接算得
$$
 c_{p^j}(n)=
 \begin{cases}
 \varphi(p^j),&j\le v_p(n),\\
 -p^{j-1},&j=v_p(n)+1,\\
 0,&j>v_p(n)+1 .
 \end{cases}
$$
对模数的乘法性来自定义，故 $|c_e(n)|\le\varphi(e)$。用 $G_n(D)\ge1$ 即得所需权重上界。$\square$

<a id="example"></a>

## 三　中心也可以由多条支路共同生成

当 $n=1$ 时 $c_e(1)=\mu(e)$，只需平方自由分母。当 $n=2,D=6$ 时，最优向量为
$$
 (\lambda_1,\ldots,\lambda_6)=
 (1,20,0,-16,-5,-12)/21 .
$$
此时中心读数 $\lambda_1+\lambda_2=1$。若强制只用与二互素的分母，均方最小值为 $4/7$，放开后降至 $4/21$。这里第 4 条支路也有贡献。

对于任一仍保持中心条件的扰动，二次型还有精确的差值公式
$$
 Q_n(\lambda^*+\Delta)-Q_n(\lambda^*)=Q_n(\Delta).
\tag{2}
$$
这是因为交叉项为 $2\sum_e c_e(n)\Delta x_e/G_n(D)=0$。后面将用它检验回路中具体一条支路的作用。

[§12.367　完整谱](3-12-mixed-network-rule.md#main) · [§12.369　极限常数](3-12-mixed-network-constant.md#main)
