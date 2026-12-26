# 第十二章 §12.162　两个单独的观测归零，联合观测留下什么

<a id="zero"></a>

## 一　固定全部后续输入仍有两个零投影

沿用[§12.160](3-12-twoway-rule.md#input)的 $W=(u,v)$、$Z$，令 $V=(U_4,U_5,\ldots)$。把三类块的符号写成
$$
\xi_0=(-1)^{Z+u},\qquad \xi_1=(-1)^{Z+v},\qquad \xi_2=(-1)^{Z+u+v}.
\tag{1}
$$
由 $\xi_0\xi_1\xi_2=(-1)^Z$ 可还原 $Z$，再读回 $u,v$。所以三个符号是相互独立的公平符号，且与 $V$ 独立。

**定理 12.401（计数的精确分解）。** 对[§12.161](3-12-twoway-operator.md#count)中的实际计数和参考计数，均存在只依赖 $X,V$ 以及给定两孔的量 $A_*,D_0,D_1,D_2$，使
$$
Y=A_*+\sum_{i=0}^{2}\xi_iD_i .
\tag{2}
$$
因而对每个高度都有
$$
\mathbb E[Y\mid W,V]=\mathbb E[Y\mid Z,V]=\mathbb E[Y\mid V]=A_*,
\qquad
\operatorname{Var}(Y\mid V)=\sum_iD_i^2 .
\tag{3}
$$
特别地，[§12.155](3-12-common-cut.md#model)的首组统计量 $Q(T)$ 对所有 $T$ 恰为零。

**证明。** 固定 $V$。在一个八行块内按槽 $k$ 重新求和。给定 $k$ 就知道 $C_0,C_1,r_2$，它们依次来自 $k-s$ 的第二、第一、第三个低位。第 $4$ 位以后的行位在块内相同。由[角度公式](3-12-twoway-rule.md#speed)，速度和角度对 $(W,Z)$ 的依赖只剩 $\sigma_s$。含块内筛边时，整个倒速度矩阵也只依赖该位。选取速度基后，各槽的谱计数相加即可，故此结论对实际计数成立。

记第 $s$ 块在两种状态下的计数为 $A_s^0,A_s^1$。它等于
$$
\tfrac12(A_s^0+A_s^1)+\tfrac12\xi_{c_s}(A_s^0-A_s^1).
$$
把所有平均项和小行合在 $A_*$ 中，取
$$
D_i=\frac12\sum_{s:\,c_s=i}(A_s^0-A_s^1).
\tag{4}
$$
每个高度只有有限多项。固定 $W$ 时可用 $Z$ 翻转每个符号，固定 $Z$ 时各非零线性形式又都平衡。因此两种单独的平均都消去符号项。利用 (1) 的正交性得到条件方差。$\square$

<a id="variance"></a>

## 二　哪些负相关还可能存在

定义 $B_i^\times(X)=\mathbb E[\xi_iY(X)]=\mathbb E_V D_i(X,V)$，得
$$
\begin{aligned}
\operatorname{Var}(\mathbb E[Y\mid W,Z])&=\sum_i|B_i^\times|^2,\\
\operatorname{Var}(Y)&=\operatorname{Var}_V A_*+\sum_i\mathbb E_V D_i^2
\ \ge\ \sum_i|B_i^\times|^2 .
\end{aligned}
\tag{5}
$$
在固定后续串时，不同重数的符号项没有交叉贡献。同一重数内不同块仍可通过 (4) 中的正负项抵消。若 $D_i$ 不为零，后续串上的平均也可能使 $B_i^\times$ 很小。下一步必须直接估计这些平均以后的量。

(3) 只说给定首字或第三位的**均值**不变。给定首字时，三个符号只剩两个联合取值，它们的条件联合分布已经变了。由此不能推出 $Y$ 与首字独立。

[数值对照 B](3-11-twoway.md#controls)保留槽分配和角字，人工把速度偏移设成零并保留原来的第三位。这时 (2) 仍成立，故两个单独的零投影并不需要非零偏移。原来的[定理 12.395](3-12-common-window.md#main)要求固定行读入公共字时使用原链速度。在新规则中，行选哪个速度本身取决于首字。换到槽坐标后，同一槽的前两个角位甚至已经固定。两条结论适用于不同的联合分布。

<a id="wave"></a>

## 三　只在对应的重数上分离谐波

在槽 $k=s+d$，$0\le d<8$，固定状态 $\sigma$。其角格号及连续平均响应为
$$
\begin{aligned}
a_{k,\sigma}&=2(d\bmod4)+\big(\lfloor d/4\rfloor\oplus\sigma\oplus(d\bmod2)\big),\\
F_a(y)&=8\int_{a/8}^{(a+1)/8}\big(G(A(y),v)-A(y)\big)\,dv .
\end{aligned}
\tag{6}
$$
对 $t\in[1,2]$ 令
$$
P_i^\sigma(t)=\sum_{s:\,c_s=i}\ \sum_{k=s}^{s+7}
  F_{a_{k,\sigma}}(Tt/m_k^\sigma),\qquad
P_i^\times=(P_i^0-P_i^1)/2.
\tag{7}
$$
这里 $m_k^\sigma$ 表示整块取这个状态时的组速度。

**引理 12.402（从分组平均转回实际谱）。** 一致有
$$
B_i^\times(Tt)=P_i^\times(t)+O(\log T).
\tag{8}
$$

**证明。** 固定完整的 $(W,Z)$ 后速度已定。由后续位的公平性，每行在已知的八分之一角格内遍历中点。换为连续格平均每行误差至多 $8/M$，共 $O(\log T)$。参考谱在固定平移 $X\pm C$ 间的计数增量非负，角格积分均值不超过整个单位角区间积分的八倍。用[§12.161 式 (7)](3-12-twoway-operator.md#count)的主部估计，合计 $O(\log T)$，故实际谱可作同一替换。

把所有槽的连续主部一起相加才使用该式，得 $\mathcal M(X)+O(1)$，与首三位无关的主项在乘 $\xi_i$ 后消失。小行也无贡献。对剩下的中心取整项按 (4) 求和，得到 (8)。这里没有要求某一类块单独满足全谱的主部公式。$\square$

[§12.161　算子](3-12-twoway-operator.md#operator) · [§12.163　第四谐波](3-12-twoway-frequency.md#four) · [§11.33　复算](3-11-twoway.md#run)
