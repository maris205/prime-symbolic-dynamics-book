# 第十二章 §12.160　让速度读入前两位角度，再写回第三位

[定理 12.395](3-12-common-window.md#main)用到原常权链的高位速度偏移小于 $0.000324$。现在改变速度律。在一个八行块里，前两个角位先决定速度的分配，读出偏移的正负以后再决定第三个角位。以下规则只读筛孔和位置，不读计数高度或待求的零点。

<a id="input"></a>

## 一　哪一次交汇同时改变了两者

仍用[§12.137 的公共输入](3-12-full-rule.md#input)。给定 $H_3,H_5$，令
$$
W=(u,v)=(U_1,U_2),\qquad Z=U_3,\qquad P_j=U_j\oplus U_{j-1}.
$$
各包的 $P_j$ 来自预留的四重交汇。$u,v,Z$ 是三个独立公平位。以下的独立性都在给定两孔后理解。

在 $n=M+r\ge8$，$M=2^m\le n<2M$，记 $r_i$ 为从零开始的低位。令 $s=8\lfloor n/8\rfloor$，用首个距离标号计重数
$$
c_s=\mathbf1_{\{2s-1\equiv H_3\bmod3\}}
     +\mathbf1_{\{2s-1\equiv H_5\bmod5\}} .
\tag{1}
$$
按[§12.148](3-12-grouped-rule.md#rule)取
$$
(x,y)=T_{c_s}(u,v),\qquad
T_0=(u,v),\quad T_1=(v,u\oplus v),\quad T_2=(u\oplus v,u).
$$
前两个角位 $C_0,C_1$ 从左到右读。它们决定八行中使用哪一对速度，称这对速度的标号 $k$ 为速度槽。
$$
\begin{aligned}
 C_0&=r_0\oplus x,\qquad C_1=r_1\oplus y,\qquad
 k=s+4r_2+2C_0+C_1,\\
 \sigma_s&=Z\oplus C_0\oplus r_0=Z\oplus x,\qquad
 b_k=\sigma_s\oplus C_1 .
\end{aligned}
\tag{2}
$$
$\sigma_s$ 在整块相同，$b_k$ 是将写入倒速度的符号位。从原始交汇看，三类块的 $\sigma_s$ 依次为 $P_2\oplus P_3,\ P_3,\ P_1\oplus P_3$。改变第三包中的任一有效交汇位，保留其余有效位不变，三类块的速度偏移都反号，第三角位也都翻转。改变前两包还会改变速度分配。

<a id="speed"></a>

## 二　用相反的倒速度偏移守住主部

固定 $0<\delta\le1$。置 $\ell=2\lfloor k/2\rfloor$，为 $k$ 所在的相邻槽对的偶数起点。在两个分支 $j=2k-1,2k$ 上先取
$$
w_j=\frac1j+\frac{(-1)^{b_k}\delta}{(2\ell)^2},
\qquad
t_k=\frac{w_{2k-1}+w_{2k}}2,\qquad
t_k^0=\frac12\left(\frac1{2k-1}+\frac1{2k}\right).
\tag{3}
$$
$w_j$ 是分支倒速度，组速度为 $m_k=1/t_k$。同一对槽的 $C_1$ 相反，四个分支的改变量之和严格为零。以下两步明确了速度对返回角的反向作用。
$$
\begin{aligned}
 \widehat b_k&=\mathbf1_{\{t_k<t_k^0\}},\qquad
 y_3=r_2\oplus\widehat b_k,\\
 (y_1,y_2)&=(C_0,C_1),\qquad y_j=U_j\oplus r_{j-1}\quad(4\le j\le m).
\end{aligned}
\tag{4}
$$
令 $R_n$ 为从左到右的 $m$ 位角字，$\beta_n=(R_n+1/2)/M$，返回角为 $\pi\beta_n$。$n<8$ 时保留 $k=n,w_j=1/j$，角字第 $i$ 位取 $U_{i+3}\oplus r_{i-1}$，$1\le i\le m$。特别地 $\beta_1=1/2$。这个小行约定用于使稍后的零投影没有有限端点误差。

在 (3) 下，$\widehat b_k=b_k$。这个等式使计算可以直接用位运算。[下一节](3-12-twoway-operator.md#edges)会加入非对角筛边，再验证用速度读出该位的条件。若只干预 $t_k$ 使它越过 $t_k^0$，保持已选的两个角位不动，(4) 的第三位就会反向。这是有先后次序的反馈，给定整张图后一次构造完毕，不涉及让算子依赖待求的谱参数。

在速度槽坐标中有
$$
m_k=2k-\tfrac12-(-1)^{b_k}\delta+O_\delta(k^{-1}).
\tag{5}
$$
这是将 (3) 取倒数展开。若 $X\asymp k^2$，翻转符号导致 $X/m_k$ 的变化量正好是 $2\delta X/(2\ell)^2$。第三位翻转在其余角位固定时改变角度比例 $1/8$。取 $\delta=1/4$ 和 $X=k^2$，前一个变化量也趋于 $1/8$。两项已在同一尺度，是否在计数中抵消仍须看[取整端点](3-12-deterministic-wheel.md#round)及两者的符号。

<a id="uniform"></a>

## 三　每一行仍然均匀

**定理 12.398（八行反馈的双射）。** 若速度读出满足 $\widehat b_k=b_k$，则每一行在自己的全部角中点上均匀，任一固定输入下八行的速度槽各用一次，每个对齐的 $2^L$ 行段都恰好使用一次全部长 $L$ 角前缀，限 $L\le m$。在 $n\ge8$ 的行之间，知道一条路径长 $L$ 的前缀，另一条同长前缀在 $L=1$ 时至多两种，在 $L\ge2$ 时唯一。

**证明。** 固定行号，撤去行位便从 $C_0,C_1$ 得到 $x,y$，反解 $T_{c_s}$ 就得 $W$。再由 $Z=y_3\oplus r_2\oplus C_1\oplus x$ 得到第三位。余下各位逐位可逆。这同时证明单行均匀和路径解码。

固定输入，八行中的 $(r_0,r_1,r_2)$ 各出现一次。从 $(C_0,C_1,r_2)$ 可反解三个行位，从 $(C_0,C_1,y_3)$ 也可先解 $r_2$。所以速度槽和角前缀各自遍历全体。两行、四行的结论直接看 (2)。再往上，每次对齐段的两半使用相反的新增行位，按前缀长度归纳即可。小行由各自的异或规则直接验证。$\square$

这里的单行均匀是给定两孔后的边缘分布。给定已经分配的速度以后，第三位可以完全确定。[Lean 文件](../lean/TwoWayReturn.lean)验证前三位的有限双射及符号关系。

[§12.159　原下界](3-12-common-window.md#criterion) · [§12.161　算子与筛边](3-12-twoway-operator.md#operator) · [§11.33　数值检验](3-11-twoway.md#figure)
