# 第十二章 §12.150　所有可逆线性读法都留下同一个输入字

[§12.148](3-12-grouped-rule.md#rule)打破了统一的首位控制。还有什么东西在换表时不动？任意可逆线性变换都把零送到零。观察首个公共字等于零的事件，就能同时预测所有行的第一个角格。

<a id="anchor"></a>

## 一　共同原像

固定组宽 $d$，$D=2^d$。允许首组每个对齐位置块各选一个置换 $\pi_n$，只要求存在同一个字 $w_*$ 使 $\pi_n(w_*)=0$ 对所有块成立。后面各组不用满足这个限制。置
$$
F_*=D\mathbf1_{\{W=w_*\}}-1,\qquad
\mathbb EF_*=0,\qquad \mathbb E|F_*|=2(1-1/D).
\tag{1}
$$
令 $\operatorname{rev}_d(r)$ 表示保留前导零的 $d$ 位反转。给定 $W=w_*$，首组输出格号为 $\operatorname{rev}_d(n\bmod D)$。未给定 $W$ 的余弦积分为零。

**引理 12.378（零字留下的谐波）。** 在[§12.149 式 (2)](3-12-grouped-trace.md#projection)取 $F_*$，仅 $2h\mid D$ 时 $C_h^0$ 非零，且
$$
C_1^0=\frac2\pi,\qquad
C_h^0=\frac{2e(1/(4h))}{\pi h\sin(\pi/(2h))}
\quad (h=2,4,\ldots,D/2\text{ 中的二次幂}).
\tag{2}
$$

**证明。** 角格积分只依赖 $n\bmod D$。沿模 $D$ 的每个余类求指数平均，除非 $2h\mid D$，平均都为零。设 $h=2^s$，$s+1\le d$。再对 $n\bmod 2h$ 固定的那些角格求平均，恰好是在长 $1/(2h)$ 的一段上积分。段号为 $j=\operatorname{rev}_{s+1}(n\bmod 2h)$，故均值为
$$
\frac2\pi\big(\sin(\pi(j+1)/2)-\sin(\pi j/2)\big).
$$
$h=1$ 时括号为 $(-1)^n$，抵消指数。对 $h\ge2$，括号等于 $(-1)^{n_s\oplus n_{s-1}}$，这里 $n_i$ 从低位起编号。随余类 $r=n\bmod 2h$ 递增，四个等长区间的符号依次为 $+,-,-,+$。由于整轮指数和为零，带符号均值为
$$
-\frac1h\sum_{r=h/2}^{3h/2-1}e(-r/(2h))
=\frac{e(1/(4h))}{h\sin(\pi/(2h))}.
$$
乘回 $2/\pi$ 即得 (2)。$\square$

<a id="resonance"></a>

## 二　增加组宽为何没有消去共振

**定理 12.379（固定宽度的共同原像下界）。** 在[§12.149 的同源速度模型](3-12-grouped-trace.md#projection)内，上述规则满足
$$
\liminf_{R\to\infty}
\operatorname{Re}\frac{\mathbb E[F_*Z_R]}{J}>0.28d .
\tag{3}
$$
于是首个公共字的条件计数方差在每个充分大的连续高度窗内满足
$$
\frac1T\int_T^{2T}\operatorname{Var}\big(\mathbb E[Y(X)\mid W]\big)\,dX
\gg \frac{d^2}{2^d-1}\sqrt T .
\tag{4}
$$
这里先固定 $d$ 再令 $T$ 增大。适用对象包括由筛除重数选择任意可逆二进线性变换的规则。

**证明。** 无位移时，由 (2) 得投影主项
$$
L_d=\frac4\pi e(1/8)+
\sum_{\substack{h=2^s\\1\le s<d}}
\frac{4 e(3/(8h))}{\pi h\sin(\pi/(2h))}.
\tag{5}
$$
首项实部大于 $0.90$。其后每项实部至少为 $8\cos(3\pi/8)/\pi^2>0.30$。由定理 12.376，允许同源扰动后总损失至多 $2\varepsilon_d<0.012+0.003d$，得 (3)。应用[推论 12.377 的分部积分](3-12-grouped-trace.md#count)，用 $\mathbb E|F_*|^2=D-1$ 作 Cauchy–Schwarz，即得 (4)。$\square$

两位规则给出 $L_2\approx1.244852+1.732100i$。检验 (1) 也就是把三个非平凡 Walsh 字符相加，某一位不再统一控制各行，三者之和却能看到共同原像。随组宽增加，$W=w_*$ 的概率为 $2^{-d}$，这正是 (4) 中常数恶化的原因。此证明未对随高度增长的组宽给出同一结论。

[§12.149　同源扰动](3-12-grouped-trace.md#cut) · [§12.151　加入平移](3-12-grouped-all.md#walsh) · [§11.31　读数](3-11-grouped.md#variance)
