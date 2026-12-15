# 第十二章 §12.34　频率的两项计数律与不可消去的聚集

[定理 12.104](3-12-return-form.md#fock) 给出了离散谱。若把它用于希尔伯特–波利亚问题，第一道检验是谱点的数目。本节分别计数整个构型空间、第一阶符号奇分量，以及一个真实观测能区分的不同谱点。

约定以 $H_\varepsilon$ 的特征值 $E$ 为能量，**另取非负自伴算子 $\sqrt{H_\varepsilon}$ 的特征值 $\omega=\sqrt E$ 为频率**。这是从二阶位置算子转到一阶尺度的选择。[§12.29](3-12-sieve-generator.md#measures) 中的衰减率对应 $E$。若要使用有正负两支的算子，可取正负两个副本，下文只比较正支。

用于检验的是无条件的 Riemann–von Mangoldt 公式。把 $0<\operatorname{Im}\rho\le T$ 的全部非平凡零点按重数计入，则
$$
N_\zeta(T)=\frac{T}{2\pi}\left(\log\frac{T}{2\pi}-1\right)+O(\log T),
\qquad N_\zeta(T+1)-N_\zeta(T)=O(\log T).
\tag{1}
$$
第二式由第一式相减即得。参见 [Hasanalizade、Shen 与 Wong，式 (1.5)](https://www-math.nsysu.edu.tw/~pjwong/stuff/CountingRiemannZeros.pdf#page=3)。以下只用这些必要条件。

<a id="all"></a>

## 一　全部构型给出的谱太多

**命题 12.110（对称张量各阶的计数障碍）。** 只要单点空间无穷维、$L$ 严格正且有紧预解式，固定 $\varepsilon>0$，全空间中 $\sqrt{H_\varepsilon}$ 的计重数函数比任意固定次幂增长得快。这一结论允许把 $\mathcal A$ 换成任意有界非负自伴算子。

**证明。** 取 $L$ 的前 $m$ 个正交归一本征向量，本征值按序不超过 $\ell_m$。只使用这 $m$ 个方向并令总占据数至多为
$$
n=\left\lfloor\frac{T^2-\|\mathcal A\|}{\varepsilon\ell_m}\right\rfloor .
$$
当 $T$ 足够大时，[占据数公式](3-12-return-form.md#fock) 给出维数为 $\binom{n+m}m$ 的子空间，其中每个单位向量的能量至多 $T^2$。由极小极大原理，计数至少为常数倍的 $T^{2m}$，而 $m$ 任意。在原模型中常数是零模，去掉它只少一个方向。一般有界扰动即使不保持常数，也可把上述试验空间与常数的正交补相交，维数至多损失一。$\square$

所以即使能改变单点权重使本征值增长得极快，保留所有对称张量阶仍会遇到这个障碍。以下转到 $F$ 所在的第一阶奇分量，它在新旧两个算子下都是约化子空间。

<a id="count"></a>

## 二　奇分量的首项和第二项

采用[§12.33 式 (4)](3-12-return-spectrum.md#odd)，记 $N_-(T)$ 为**所有** $d\ge1$ 的第一阶奇频率按重数的计数。即使个别 $K_d=0$，这里也保留该距离。定义
$$
X=\frac{T}{2\pi\sqrt\varepsilon},\qquad
r_k=\sqrt{k^2+c/\pi^2},\qquad
\Delta(c)=2\sum_{\substack{k\ge1\\ k\ {\rm odd}}}
       \left(\frac1{r_k}-\frac1k\right).
\tag{2}
$$

**定理 12.111（两项计数律）。** 对任意固定 $\varepsilon,c,B>0$，
$$
\boxed{\quad
N_-(T)=X\big(\log X+2\gamma+\log 2+\Delta(c)-1\big)
       +O_{\varepsilon,c,B}(\sqrt T).
\quad}
\tag{3}
$$
首项来自整数间距与反周期谐波的乘积。势 $By$ 不改变前两项，跨层保留率 $p$ 在这个分量中完全消失。

**证明。** 先去掉 $By$。自由频率是 $2\pi\sqrt\varepsilon\,d\,r_k$，$k$ 取正奇数，每对 $(d,k)$ 有正负两个 Fourier 方向。设 $A(v)=\lfloor v\rfloor$、$R(v)=\#\{k\ge1:k\ {\rm odd},\ r_k\le v\}$。有
$$
A(v)=v+O(1),\qquad R(v)=v/2+O_c(1).
$$
取 $Y=\sqrt X$，每个命中 $d r_k\le X$ 必有 $d\le Y$ 或 $r_k\le Y$，两个条件同时成立时必命中。故自由计数 $N_-^0$ 满足
$$
\tfrac12 N_-^0(T)=
\sum_{d\le Y}R(X/d)+\sum_{r_k\le Y}A(X/r_k)-A(Y)R(Y).
\tag{4}
$$
这一步在有限列表上只用容斥，重复项照计。[独立 Lean 文件](../lean/ReturnCounting.lean) 的 <code>split_count</code> 与 <code>full_rectangle</code> 验证这一分割。实际应用只需列到 $X$，实数阈值的比较由上面的不等式给出。

第一和用 $\sum_{d\le Y}1/d=\log Y+\gamma+O(1/Y)$。第二和利用
$$
\sum_{r_k\le Y}\frac1{r_k}
=\frac{\log Y+\gamma+\log2+\Delta(c)}2+O_c(1/Y).
$$
事实上奇数调和和等于全部调和和减去偶项，$r_k-k=O_c(1/k)$ 只会在截止处改动有界个项，倒数差的尾部为 $O_c(Y^{-2})$。代入 (4)，减去交叠的 $X/2+O_c(\sqrt X)$，再乘二即得自由情形。

恢复 $0\le By\le B$，有序能量相对自由能量只会上移至多 $B$。因此 $T^2>B$ 时
$$
N_-^0(\sqrt{T^2-B})\le N_-(T)\le N_-^0(T).
\tag{5}
$$
两个自变量相差 $O_B(T^{-1})$，代入已证渐近式即得 (3)。$\square$

**两项都能调齐。** 在已经选定的坐标和 $2d$ 权重下，匹配 (1) 的 $T\log T$ 需要 $\varepsilon=1$。取 $c=1$ 时，第二项之差除以 $T/(2\pi)$ 趋于
$$
2\gamma+\log2+\Delta(1)\approx1.74814565 .
$$
这严格为正，因为 $|\Delta(1)|\le\pi^{-2}\sum_{k\ge1}k^{-3}<2/\pi^2$。进一步，$\Delta(c)$ 在 $c\ge0$ 上连续严格递减，由零趋向负无穷。连续性用紧区间上一致的 $O(k^{-3})$ 界，末一结论先取任意有限个奇项再令 $c\to\infty$ 即得。因此存在唯一 $c_*>0$ 使
$$
2\gamma+\log2+\Delta(c_*)=0 .
\tag{6}
$$
[数值复算](3-11-return-spectrum.md#count) 给出 $c_*\approx125.23$。这是利用目标公式反求的参数，独立的筛法推导没有给出这个值。在这一步即使调齐两项，(3) 的误差也只控制到 $O(\sqrt T)$。

<a id="cluster"></a>

## 三　不用调参就能检出的矛盾

令 $\mathcal N_F(I)$ 表示[式 (6) 的谱测度](3-12-return-spectrum.md#cyclic)经 $E\mapsto\sqrt E$ 推前以后，落在区间 $I$ 内的**不同正质量原子数**。两个距离若恰好给出同一频率只算一次。对正整数 $P$ 记 $\mathrm d(P)$ 为正因子个数。

**定理 12.112（可见的局部聚集）。** 对每组固定的 $\varepsilon,c,B>0$，存在常数 $C,C_0$，使所有充分大的奇数 $P$ 满足
$$
T_P=2\pi\sqrt\varepsilon\,P^3,\qquad
\boxed{\quad
\mathcal N_F([T_P,T_P+C/P])\ \ge\ 2\,\mathrm d(P)-C_0 .
\quad}
\tag{7}
$$
因此即使只保留 $F$ 在谱投影下生成的最小闭约化子空间，也不可能得到 (1) 的局部计数。该结论包括 (6) 的参数。

**证明。** 对每个 $d\mid P$ 取 $k=P^3/d$，它是正奇数。自由能量中 $d^2 k^2$ 完全相同。由逐块的极小极大原理，与这对自由方向对应的两个有序能量都在
$$
[T_P^2+4\varepsilon c d^2,\quad
 T_P^2+4\varepsilon c d^2+B].
\tag{8}
$$
由[定理 12.108](3-12-return-spectrum.md#odd)，这两个能量互异且对每个 $K_d\ne0$ 都有严格正的观测质量。

取固定 $d_0$ 充分大，使 $d\ge d_0$ 时 $K_d\ne0$ 且 $4\varepsilon c(2d+1)>B$。前一条件来自[定理 12.82](3-12-kernel-tail.md#ratio)。这样 (8) 在不同的保留距离上两两不交。去掉 $d<d_0$ 至多损失 $2(d_0-1)$ 个计数。又因 $d\le P$，开平方后各点与 $T_P$ 之差介于零和
$$
\frac{4\varepsilon c P^2+B}{2T_P}=O_{\varepsilon,c,B}(P^{-1})
$$
之间，得 (7)。其他距离即使重合，也不能消去这些正质量。

最后取 $P=15^m$，则 $d=3^i5^j$，$0\le i,j\le m$，共有 $(m+1)^2$ 个。式 (7) 给出至少 $2(m+1)^2-O(1)$ 个不同可见频率。整个区间最终短于一，包含在 $(T_P-1/2,T_P+1/2]$ 内，而 (1) 对这个区间只允许 $O(\log T_P)=O(m)$ 个零点，连重数都算在内。矛盾。$\square$

这个检验还可加强。把 $15$ 换成任意固定的 $r$ 个不同奇素数之积，便沿相应子列得到常数倍的 $(\log T_P)^r$ 个谱点。对任意有界自伴能量扰动，即便混合不同距离，极小极大原理仍把自由能量按序移动至多扰动的范数。因此同样的窄窗聚集按重数仍成立，只需向两边略放宽区间。此时各点是否互异、能否被 $F$ 读到，须另行证明。若在**频率**上作有界自伴扰动，窗口至多扩大固定长度，(1) 的障碍仍在。

<a id="mass"></a>

## 四　密集谱点与微小谱权重可以并存

**命题 12.113（观测的高频质量）。** 记 $\widehat\mu_{\varepsilon,F}$ 为按频率表示的谱测度，不除以 $\tau V$。则
$$
\widehat\mu_{\varepsilon,F}((T,\infty))
\sim\frac{8\tau\sqrt\varepsilon}{\pi T}
           \sum_{d\ge1}d\,\sigma(d)K_d^2 .
\tag{9}
$$

**证明。** 先去掉 $By$。常数在 $e^{\pm i k\pi y}$ 上的平方投影合计为 $8/(\pi^2 k^2)$，$k$ 为正奇数。对固定 $d$，超过 $T$ 的条件为 $r_k>X/d$。由奇数上的平方倒数尾和 $\sum_{k>u,\ k\ {\rm odd}}k^{-2}\sim1/(2u)$，该块的单位常数尾质量渐近为 $8\sqrt\varepsilon\,d/(\pi T)$，并一致受 $C_{\varepsilon,c}\min(1,d/T)$ 控制。乘距离权重后由指数尾作支配收敛，得到自由式。

为比较两个不交换的谱投影，记奇分量算子为 $H$，自由者为 $H_0$，$R=H-H_0$。设 $P=\mathbf1_{(u,\infty)}(H)$、$Q=\mathbf1_{[0,u-h]}(H_0)$，其中 $u>h>0$。以下指数与相应投影的乘积均按有界谱乘子理解，特别是 $Qe^{s(H_0-u)}$ 只取 $[0,u-h]$ 上的部分。在这两个谱子空间之间有
$$
PQ=\int_0^\infty e^{-s(H-u)}P R Q e^{s(H_0-u)}\,ds,\qquad
\|PQ\|\le \|R\|/h .
$$
对 $e^{-s(H-u)}PQe^{s(H_0-u)}$ 求导再积分即可，$Q$ 的像在共同算子域内，积分范数由 $\|R\|e^{-sh}$ 控制。取 $u=T^2$、$h=T$，分解 $F=QF+(I-Q)F$。则扰动后的高频投影范数至多为自由能量超过 $T^2-T$ 的投影范数加 $B\|F\|/T$。交换两个算子并用 $u=T^2+T$ 得对应下界。自由两端的范数均渐近于同一个常数乘 $T^{-1/2}$，平方即得 (9)。$\square$

所以只用谱质量作图时，一段极密的高频簇可能几乎看不见。反过来，把每个原子都计为一会舍弃乘子差的幅度信息。这两项检验应同时保留。

**对后续模型的要求。** 这里的聚集源自可分离的主频率 $2\pi\sqrt\varepsilon\,d k$。若保持它，只在低阶加入有界耦合，按重数的障碍仍存在。[§12.36](3-12-crt-coupling.md#speeds) 让筛轮的共端点三元组和提升数码进入最高阶系数，[§12.37](3-12-crt-counting.md#local) 再检验 (7) 的同乘积分支是否仍聚在一起。

[§12.35　热相关的平方根律](3-12-return-heat.md#heat) · [§11.13　计数复算](3-11-return-spectrum.md#count) · [§12.10　欧拉乘积与自伴性](3-12-sieve-euler-trace.md#rigidity)
