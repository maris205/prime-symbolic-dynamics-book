# 第十二章 §12.120　错开复用后，负交叉项能累积多大

[§12.119 式 (5)](3-12-memory-rule.md#pair)允许把所有复用拆成单对的期望。本节先只保留 $1\le k\le r$ 的配对，求出每个延迟的贡献，再对全部延迟求和。位置移到前一个块，同时把方向翻转，会改变长窗积分的判号。

<a id="kernel"></a>

## 一　两种宽度和三种行距

采用[§12.116 的二通道参考表](3-12-cross-kernel.md#kernel)，正的非降速度 $m_n=2n+O(1)$、$m_n\gg n$，$\nu>0$。记 $\tau(v)=\max(0,\min(v,1-v))$。固定 $k\ge1$、$q=2^k$，写
$$
\begin{aligned}
I_q(t)&=\int_{\mathbb R}\tau(v)\tau(q(v+t-1)-1)\,dv,\qquad
F_q(t)=\tfrac12(I_q(t)+I_q(-t)),\\
\mathcal K_q(l,c)&=\frac14\int_0^\infty
 [2F_q(cs)-F_q(cs+s^2l)-F_q(cs-s^2l)]\,\frac{ds}{s^2}.
\end{aligned}
\tag{1}
$$
$I_q$ 支撑在 $[1/q,1+2/q]$。对行距函数 $\psi$，取 $U,V$ 独立均匀于 $[0,1]$，令
$$
L_\psi(h)=\mathbb E\psi(|h+U-V|),\qquad
\mathcal D_{q,\sigma}\psi=
\begin{cases}
[2L_\psi(1)-L_\psi(q-1)-L_\psi(q+1)]/q,&\sigma=0,\\
[2L_\psi(2q-1)-L_\psi(q-1)-L_\psi(3q-1)]/q,&\sigma=1 .
\end{cases}
\tag{2}
$$
记 $K_0$ 为独立基准，$\varepsilon=1-2\sigma$。下文用 $K^{[r]}_\sigma$ 表示保留前 $r$ 种延迟的核。

**定理 12.322（延迟的逐项贡献）。** 在公平模型下，令 $Z$ 为减去逐行中点平均的计数。若 $Y\ge X\to\infty$、$(Y-X)/\sqrt X\to c<\infty$，则只保留前 $r$ 种延迟时
$$
\boxed{\quad
\frac{\operatorname{Cov}(Z(X),Z(Y))}{\sqrt X\log_2 X}
\longrightarrow K^{[r]}_\sigma(c)
=K_0(c)-\sum_{k=1}^r\frac{\varepsilon}{2q}
 \mathcal D_{q,\sigma}\big[\mathcal K_q(\,\cdot\,,c)\big],
\quad q=2^k .
\quad}
\tag{3}
$$
完整日程的极限为右边取 $r\to\infty$。固定 $\nu$ 后，收敛对给定比较界内的速度列一致。

**证明第一步，求有符号的距离分布。** 按 §12.119 式 (5) 的配对公式，只需在独立基准下求两个系数的乘积。以长 $d$ 的行段为单位，把目标长 $2qd$ 块的左端设为零。先忽略循环移位跨越首尾的一对位置块。源的两行分别在
$$
b=q-2+2q\sigma,\qquad b+1
$$
号行段。目标两行各自在 $0,\ldots,q-1$ 和 $q,\ldots,2q-1$ 号行段中均匀选择。确实，每个长 $d$ 段中有一行进入兄弟格 $a+1$。从该格再走 $k$ 位，到达指定后代的概率为 $1/q$，与最早的 $d$ 段排列独立。

若两个段不同，段内位置独立均匀，距离函数的均值趋于 $L_\psi$。若同段，进入 $a,a+1$ 的两行来自相反半段，距离服从相应的兄弟格分布。原块方案中两种同段项都落在目标左半，出现概率相同、符号相反，故完全抵消。前块方案没有同段项。于是可将同段项暂时都用 $L_\psi(0)$ 替代。设 $L=L_\psi$，
$$
\sum_{j=t}^{t+q-1}[L(j-b)-L(j-b-1)]
=L(t+q-1-b)-L(t-1-b).
\tag{4}
$$
取 $t=0$ 的和减 $t=q$ 的和，除以 $q$，由偶性恰得 (2)。

**第二步，求角格乘积。** 固定小的 $\delta>0$ 和大的 $B$，保留
$$
X^{1/2+\delta}\le M\le X^{1-\delta},\qquad
B^{-1}\le a_*=d\sqrt X/M\le B .
\tag{5}
$$
对固定的 $q$，目标层的尺度为 $qa_*$。源层在 (5) 外的交叉项可按 Cauchy–Schwarz 用[独立基准的删层界](3-12-interval-decorrelation.md#variance)和配对不重复性控制。这里 $r$ 固定，最后恢复两端。跨首尾的一对位置块每层贡献 $O_{B,q}(1)$，因为两端各只有有界多个父格会触及跳点。它在归一化后消失。

以目标块左端 $n_i$ 写 $x=n_i/M,\ s=a_*/x$，以 $d$ 放大角度。两行相距 $l$ 个长度单位时，跳点的相对位移由行距项 $\pm s^2l$ 和高度项 $cs$ 组成，误差 $o(1)$。由[§12.91 的相位平均](3-12-sharing-kernel.md#history)，起点的折回方向和放大相位模二联合均匀。位置步长改为固定倍数 $2qd$ 只改变导数估计的常数。两块合起来跨过接缝的例外数为 $O_{B,q,c}(1+X/M)=o(M/d)$。中点与有界速度误差为 $O_q(d/M+dX/M^2)=o(1)$。

源在偶格内的坐标为 $v$。目标在相邻奇格的第 $1$ 号后代（从零编号），所以两条折线的乘积正好是 (1) 的被积函数。反向折回时位移变号，平均给出 $F_q$。求和只取偶格，把相位平均乘以 $1/2$。两个高度次序合计，用
$$
H_s(l)=F_q(cs+s^2l)+F_q(cs-s^2l)
$$
表示。于是每个目标位置块的平均交叉项为 $\varepsilon\,\mathcal D_{q,\sigma}H_s/2$。在单点 $c=0$ 时，这里已经包含两倍协方差。

**第三步，核对尺度系数。** 位置块长 $2qd$，对其求和并除以 $\sqrt X$ 得积分因子
$$
\frac{1}{2qa_*}\int_1^2 G(a_*/x)\,dx
=\frac1{2q}\int_{a_*/2}^{a_*}G(s)\frac{ds}{s^2}.
$$
固定 $m-(\ell-1)$，所有层号都可作源。满足 (5) 的顶层块数为 $(1/2-2\delta)\log_2 X+O(1)$。对各尺度求和，积分区间铺满正轴。合并偶格、位置和顶层块三个因子，恢复两端后得到
$$
\frac{\varepsilon}{8q}\int_0^\infty
  \mathcal D_{q,\sigma}H_s\,\frac{ds}{s^2}
=-\frac{\varepsilon}{2q}\mathcal D_{q,\sigma}
 [\mathcal K_q(\,\cdot\,,c)].
\tag{6}
$$
末式用 $\mathcal D_{q,\sigma}1=0$。对固定 $q$，$F_q$ 二阶导数有界，(1) 的方括号为 $O_q(\min(s^4,1))$，这里 $l$ 只取有界范围。

**第四步，无界延迟。** 在所有地址中，把不满足 (5) 的地址记作集合 $S$。按[§12.119 式 (5)](3-12-memory-rule.md#pair)，删掉任何一批配对只删掉相应的交叉项。当 $2^r>B^2$ 时，延迟大于 $r$ 的每一对至少一端属于 $S$。把属于 $S$ 的那端放在前面，对全部被删项一次用 Cauchy–Schwarz。每端最多出现一次，故归一化误差至多为
$$
O\big((\delta+1/B)^{1/2}\big)+o(1)
\tag{7}
$$
即独立基准的尾部能量和总能量之积的平方根量级。此界也适用于任取一批长延迟及对各项取绝对值。先选 $\delta,B$ 再取 $r$，这就证明了完整日程的极限。$\square$

<a id="cost"></a>

## 二　单点和长窗为什么会作出不同选择

令 $k_0=16(5\sqrt2-6)/225$、$a_0=64(17\sqrt2-12)/11025$ 为[单点和长窗积分的独立方差常数](3-12-cross-kernel.md#constants)。定义 $C_\gamma(q,\sigma)=\mathcal D_{q,\sigma}[l^\gamma]$，其中
$$
L_\gamma(h)=\frac{(h+1)^{\gamma+2}-2h^{\gamma+2}+(h-1)^{\gamma+2}}
 {(\gamma+1)(\gamma+2)},\qquad h\ge1 .
$$
另令 $p=1,3$，
$$
\begin{aligned}
J_{p,q}&=\int_0^\infty I_q(t)t^{-p/2}\,dt\\
&=\frac{q\sum_{i,j=0}^2(-1)^{i+j}\binom2i\binom2j
 [i/2+(j+2)/(2q)]^{4-p/2}}
 {\prod_{l=1}^4(l-p/2)}.
\end{aligned}
\tag{8}
$$

**命题 12.323（每个固定延迟的符号与衰减）。** 对第 $k$ 个延迟，单点和长窗积分方差常数的相对降幅分别为
$$
\boxed{\quad
g_k=-\frac{\varepsilon J_{3,q} C_{1/2}(q,\sigma)}{16q k_0},
\qquad
h_k=\frac{\varepsilon J_{1,q} C_{3/2}(q,\sigma)}{6q a_0}.
\quad}
\tag{9}
$$
这里先在有限延迟核上以 $K(0)$ 和 $-\int |c|K(c)\,dc$ 定义两个常数，完整日程的长窗转移见[§12.121](3-12-memory-spectrum.md#actual)。每个 $k$ 都有

| 规则 | 单点 $g_k$ | 长窗积分 $h_k$ |
|---|---|---|
| 原块同向 | 正 | 负 |
| 前块反向 | 正 | 正 |

两种规则均满足
$$
|g_k|\asymp 2^{-5k/2},\qquad |h_k|\asymp 2^{-3k/2}.
\tag{10}
$$

**证明。** 将第一条折线反射，用两条折线各自的区间卷积表示，第二条半宽为 $1/(2q)$，其卷积前的放大因子为 $q$。四次积分得 (8)。也可直接换元得到
$$
qJ_{p,q}=\int_{[0,1]^2}
 \frac{\tau(v)\tau(w)}{(v+(1+w)/q)^{p/2}}\,dv\,dw
 \ \uparrow\
 j_p=\frac{1-2^{p/2-1}}{4(1-p/2)(2-p/2)} .
\tag{11}
$$
原点可积。按[§12.116 式 (12)](3-12-cross-kernel.md#constants)换元，$\mathcal K_q(l,0)=-J_{3,q}\sqrt l/8$，其负的一阶绝对权积分为 $J_{1,q}l^{3/2}/3$。有限延迟下每个核的总积分为零，乘 $|c|$ 后仍绝对可积。代回 (3) 得 (9)。

原块的 $C_\gamma$ 严格为负，因为 $L_\gamma$ 严格递增且 $q\ge2$。前块的三项等距，$L_{1/2}$ 严格凹，$L_{3/2}$ 严格凸，故 $C_{1/2}>0>C_{3/2}$。反转方向同时使两个降幅为正。再用 $L_\gamma(h)\sim h^\gamma$，
$$
q^{1-\gamma}C_\gamma(q,\sigma)\longrightarrow
\begin{cases}
-2,&\sigma=0,\\
2^{\gamma+1}-1-3^\gamma,&\sigma=1 .
\end{cases}
\tag{12}
$$
两个指数的极限都非零，结合 (11) 即得 (10)。$\square$

<a id="sum"></a>

## 三　无穷多个负项的总量

由 $|C_\gamma|\le 2(3q)^\gamma/q$、$j_3<1/2$、$j_1<1/8$ 及 $k_0,a_0>1/16$，两项的绝对值分别小于 $8q^{-5/2}$、$8q^{-3/2}$。用[有理区间程序](../examples/henon_memory_certificate.py)计算前 $32$ 项，再加上两条几何尾界，得到如下结果。正值表示方差首项下降。

| 规则 | 单点总降幅 | 长窗积分总降幅 |
|---|---:|---:|
| 原块同向 | $0.704338\%$ | $-13.277736\%$ |
| 前块反向 | $0.157038\%$ | $4.976704\%$ |

以每一种延迟都能产生单点负交叉项为条件，仍有选择复用位置的余地。前块反向牺牲了一部分单点降幅，换来积分方差也下降。两种安排的长延迟项都可求和，累计降幅远小于一。以上没有比较全部可能的返回规则。

[§12.119　按路径配对](3-12-memory-rule.md#pair) · [§12.121　从核到实际算子](3-12-memory-spectrum.md#actual) · [§11.27　有限核验和区间](3-11-memory.md#figure)
