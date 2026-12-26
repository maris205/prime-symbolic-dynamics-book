# 第十二章 §12.143　用行号的中间位消去固定相位

[§12.141](3-12-full-resonance.md#dyadic)中最强的信号来自行号的低位。能否把决定首个角位的行号信息移到越来越高的位置？这一改动不会增加两条路径间的选择。对每个固定的检验频率，它确实能消去一类投影。

<a id="mask"></a>

## 一　允许任意速度向高位移动

仍用[§12.138 的三角递推](3-12-full-path.md#entropy)，所有块共用一串。对每个 $M=2^m$ 选一个整数 $0\le k_m\le m$，要求
$$
k_m\longrightarrow\infty,\qquad m-k_m\longrightarrow\infty .
\tag{1}
$$
写 $k=k_m$，$r_j$ 为块内行号 $r=n-M$ 从低到高的第 $j$ 位，从零编号。取
$$
B_{M,\ell,p,a}=
\begin{cases}
r_{k+\ell-1},&1\le\ell\le\min(k,m-k),\\
0,&\text{其余层}.
\end{cases}
\tag{2}
$$
非零分支只读 $p=\lfloor r/2^\ell\rfloor$ 的第 $k-1$ 位，确为同一地址的公共方向偏移。典型例子是 $k_m=\lfloor m/2\rfloor$。取何种日程均在观测以前确定。定理 12.355 的单行均匀、排列与零条件熵全都保留。

**引理 12.365（每个固定行频率都消失）。** 对任何给定输入串、每个整数 $h\ge1$ 和实数 $f$，
$$
\lim_{N\to\infty}\frac1N\sum_{n\le N}
\cos(\pi h\beta_n)e(fn)=0,\qquad e(v)=\exp(2\pi i v).
\tag{3}
$$
因而对[逐层常权速度](3-12-full-resonance.md#dyadic)的任意固定筛图和任意实数 $t$，把 $e(fn)$ 换成 $e(-t m_n/h)$ 也成立。

**证明。** 先固定 $L$，取 $2^L>h$。大块内 $L\le\min(k,m-k)$。用前 $L$ 位角字对应的区间中点代替 $\beta_n$，余弦误差至多 $\pi h2^{-L}$。此时只有低 $L$ 位及从第 $k$ 位开始的 $L$ 位行号进入计算。固定前一组位和输入串，后一组位逐位与已知值异或，恰好产生全部 $2^L$ 个角前缀各一次。

在块内分成对齐的 $2^k$ 行段。段内中间位不变，截短的余弦只依赖 $n\bmod 2^L$。若 $2^L f\notin\mathbb Z$，按低位分类求几何和，每段任意部分的和为 $O_{L,f}(1)$。在整个块的任意前段中，除以块长后这部分为 $O_{L,f}(2^{-k})$。

若 $2^L f\in\mathbb Z$，每 $2^L$ 个连续的完整行段合成一轮。对同一组低位，指数因子不变，所有角中点的余弦之和为零。这可由等距中点的三角和直接得到。末尾不足一轮的贡献除以块长至多为 $2^{k+L-m}$。

由 (1)，两种余项都趋零。对完整块与最后一个部分块作几何求和，再令 $L\to\infty$ 得 (3)。对 $m_n=2n-1/2+D_n+o(1)$，把 $e(-tD_n/h)$ 一致逼近为有限周期列，逐个 Fourier 项使用 (3) 即得最后的断言。$\square$

<a id="vanish"></a>

## 二　固定若干公共位以后取全谱平均

在[§12.140 式 (1)](3-12-full-circle.md#projection)中允许频率 $\alpha>0$，记
$$
Z_R(\alpha)=\sqrt{\alpha}\,e(-1/8)R^{-3/2}
\sum_{n,l} w(\sqrt{x_{n,l}}/R)e(-\alpha\sqrt{x_{n,l}}).
\tag{4}
$$
沿用该节的算子、计数分量与 Haar 筛图。仍可给定 $H_3,H_5$。检验只涉及实际谱，选择掩码时没有用到 $\alpha$。

**定理 12.366（固定频率的条件平均）。** 对每个固定 $\alpha>0$，任取固定长度 $d$ 和前 $d$ 位的函数 $F$，有
$$
\lim_{R\to\infty}\mathbb E\big[F(U_1,\ldots,U_d)Z_R(\alpha)\big]=0 .
\tag{5}
$$
特别可取任一给定前缀的指示函数，或直接取 $F=1$。

**证明。** 先按[§12.140](3-12-full-circle.md#projection)换为参考谱，将该节 $Q_R$ 中的指数改成 $e(-\alpha\sqrt{s\,r(l+v)})$，记为 $Q_{R,\alpha}$。固定 $A$ 时，$n\le AR$ 的部分由[§12.68 式 (12) 的逐组计算](3-12-deterministic-phase.md#resonance)化为
$$
\frac{2\alpha}{R}\sum_{h\ge1}\frac1h\sum_{n\le AR}
 q\left(\frac{\alpha n}{hR}\right)
 \cos(\pi h\beta_n)e(-\alpha^2 m_n/(4h))+o_A(1).
\tag{6}
$$
这里 $q(v)=\sqrt v\,w(v)$。驻相计算在 $\alpha$ 的任一正紧区间上一致，不需要该节专用于旋转尾部的条件。只有 $O_A(1)$ 个谐波。对固定 $\alpha$，由引理 12.365 分部求和，此段逐图趋零，且主和有一致上界，故乘 $F$ 取期望后也趋零。

对于 $n>AR$，分成[引理 12.360](3-12-full-circle.md#tail)中的带。取 $D=2^d$，每带按对齐的 $D$ 行组求和，边界至多剩 $2D$ 行。大块中完整组都在一个顶层块内。将每组速度一起换成两倍组首行号，位移 $O(D)$。用该引理式 (6)–(7) 对每个固定速度先取绝对值期望，归一化总代价为 $O_{F,d}(A^{-1/2})+o(1)$。这些界仍对紧区间内的 $\alpha$ 一致。

给定前 $d$ 位，组内各行占据的 $D$ 个角前缀恰为一个排列。每行在所属前缀中仍均匀。因此对共同速度 $s$ 有
$$
\mathbb E\left[\left.\sum_{n\text{ 在组内}} Q_{R,\alpha}(s,\beta_n/2)
               \right|U_1,\ldots,U_d\right]
=\frac D M\sum_{j=0}^{M-1}Q_{R,\alpha}\left(s,\frac{j+1/2}{2M}\right).
\tag{7}
$$
右端与所给前缀无关。若 $\mathbb EF=0$，各组立即消去。

对一般 $F$，以 $\mathbb EF$ 乘下列对照和。各行使用确定速度 $m_n^0=2(2n-1)(2n)/(4n-1)$，角度取本块全部中点的平均。其尾部作同一共同速度替换，代价同阶，替换后便是 (7)。对照和的全谱极限为零。事实上，[连续角平均](3-12-deterministic-wheel.md#round)给出参考计数主部加 $O(1)$，改为中点平均每行至多多出 $1/M$，总误差 $O(\log X)$。再按[§12.65 式 (5)](3-12-mixed-vanishing.md#vanish)分部积分即可。对照和的低段也趋零，因为 (6) 中固定 $h$ 的中点余弦均值在充分大块内恰为零。故原和的尾部在取期望后上极限至多为常数倍的 $A^{-1/2}$。令 $A\to\infty$ 得 (5)。$\square$

定理控制的是固定前缀下的平均。即使在这一平均意义下，也不能将逐个 $\alpha$ 的极限换成在 $\alpha=1$ 附近的一致极限。[下一节](3-12-full-drift.md#drift)给出具体反例。

[§12.142　固定掩码的典型行为](3-12-full-masks.md#window) · [§12.144　移动频率](3-12-full-drift.md#drift) · [§11.30　同一模型的两种读数](3-11-full.md#probe)
