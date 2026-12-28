# 第十二章 §12.211　全周期的净收益

<a id="main"></a>

## 一　统一比较两个返回日程

**定理 12.477（配对确实压低全谱首项）。** 在 $0<\alpha<1/3$ 时，对[§12.210](3-12-joint-pair.md#variance)的函数及两套返回日程，
$$
\boxed{\displaystyle
\inf_{\lambda>0}G(\lambda)>\frac14,\qquad
\limsup_{R\to\infty}
\frac{\mathscr V_R^{\rm pair}}{\mathscr V_R^{\rm ref}}
<0.99 .}
\tag{1}
$$
这里的对照为原来的递增绕数或各块公共角独立。第二个结论是方差的相对降幅。证明包括一次有限整数计算，完整程序为[henon_joint_certificate.py](../examples/henon_joint_certificate.py)。

**证明。** 取 $Z,\Omega$ 如[§12.210 式 (5)](3-12-joint-pair.md#identity)。对前 16 项直接取上界，再用积分控制尾部，得 $Z<8/3$。由 $2\sqrt2<17/6$ 得 $\Omega<11/9$。因一个有效组数最多对应两个块，
$$
D_R\le \Omega Z^2 < (11/9)(8/3)^2 .
$$
而对固定 $k=j=1$，$R$ 大时至少有一块，所以 $D_R$ 有固定正下界。若 $G>1/4$ 一致成立，则
$$
\frac{2^{-3/2}G}{D_R}
 >\frac{1/4}{(17/6)(11/9)(8/3)^2}>0.01 .
$$
由首项公式即得方差比的结论。以下证明所需的统一正下界。

<a id="tail"></a>

## 二　尾项和网格之间的误差

记 $G_{K,J}$ 为将[§12.210 式 (3)](3-12-joint-pair.md#variance) 中的双和截到 $k\le K=512,\ j\le J=65536$。删去项中只有偶 $j$ 能降低 $G$。在 $k>K$ 部分利用偶数倒幂和，在 $j>J$ 部分直接用全部整数，得
$$
G\ge G_{K,J}
-\Omega Z\left(\frac1{\sqrt{2K}}+\frac2{\sqrt J}\right)
>G_{K,J}-0.127315 .
\tag{2}
$$

置 $F(x)=\int_1^2\sqrt t\,H(xt)\,dt$。在 $1\le x\le16$ 上，
$$
\frac32F(x)=
\begin{cases}
2^{3/2}-1,&1\le x\le2,\\
(4/x)^{3/2}-1,&2\le x\le4,\\
0,&4\le x\le8,\\
2^{3/2}-(16/x)^{3/2},&8\le x\le16.
\end{cases}
\tag{3}
$$
按乘法周期 16 延拓。因此 $F$ 关于 $\log x$ 的 Lipschitz 常数至多为 $2^{3/2}<3$。取
$$
\lambda=2^a(1+b/256),\quad a=0,1,2,3,\quad b=0,\ldots,255 .
\tag{4}
$$
相邻点的对数距离至多 $1/256$，最后一点与 16 之间也如此。到最近点的误差至多一半，故 $G_{K,J}$ 在任意位置与最近网格值之差至多 $3(8/3)^2/512=1/24$。

<a id="integer"></a>

## 三　如何用整数核对全部 1024 个网格点

为使有限检验便于复算，先把对 $j$ 的求和化成前缀差。记 $\sigma_j=(-1)^{j+1}$，令
$$
P_l=\sum_{j\le l}\frac{\sigma_j}{j^{3/2}},\qquad
Q_l=\sum_{j\le l}\sigma_j(2/j)^{3/2}.
$$
对 $z>0$，取 $l=\min(J,\lfloor z\rfloor)$，$u=\min(J,\lfloor 2z\rfloor)$。直接对 $j\le zt$ 的指示函数积分得
$$
T(z)=\frac32\sum_{j\le J}\frac{\sigma_j}{j^{3/2}}
 \int_1^2\sqrt t\,\mathbf1_{j\le zt}\,dt
 =Q_u-P_l-z^{-3/2}\big((u\bmod2)-(l\bmod2)\big).
\tag{5}
$$
于是
$$
G_{K,J}(\lambda)=
 \frac23\sum_{k\le K} k^{-3/2}
 \sum_{b\in\mathbb Z}\big(T(16^b\lambda k)-T(16^b\lambda k/4)\big).
\tag{6}
$$
当 $z<1/2$ 或 $z\ge4J$ 时，$T(z)-T(z/4)=0$，内和有限。

取 $D=10^{18}$，对一切正有理数 $a/b$，用
$$
L=\operatorname{isqrt}\left(\left\lfloor D^2a^3/b^3\right\rfloor\right)
\quad\Longrightarrow\quad
L/D\le(a/b)^{3/2}<(L+1)/D .
$$
负项反向取端点，相减时下端减上端。乘正的 $k^{-3/2}$ 时按被乘区间端点的符号选择上下界。用这些整数运算计算 (4)–(6)，得到

| 有限检验 | 结果 |
|---|---:|
| 网格个数 | 1024 |
| 网格下端点的最小值所在位置 | $\lambda=4$ |
| 全部网格值的统一下界 | $0.45070837$ |
| 最大算术包围区间宽度 | $<4.1\cdot10^{-13}$ |

程序还用 $K=13,J=17$ 及 61 个有理位置直接逐对裁剪积分区间，与前缀算法相互校验。扣除 (2) 和网格误差，得
$$
G(\lambda)>0.45070837-0.127315-1/24>0.28172>1/4 .
$$
这证明了 (1)。$\square$

这份计算只给首项的下界，没有估计有限高度的渐近余项达到百分之一所需的起始高度。上下界合起来表明，联合重整化可以在全谱方差上长期获益，仍保留四次根的均方根指数。

<a id="detune"></a>

## 四　让同一对的 Hénon 参数真正不同

精确配对时 $m_A/q_A=m_B/q_B$，同一对的二次项可以并入共同角。式 (1) 的收益依靠尺度、绕数比与半格符号的配合。仅凭这个实验，无法把收益归因于二次踢动或筛孔的具体取值。现在保留全部绕数与零平移，只把每对的 $m_A$ 改为 $2M+\delta_A$，令 $m_B=M$。记实际二次踢动参数为 $a_I=a_*+m_I/q_I$，则
$$
\delta_A=m_A-2m_B=2Q(a_A-a_B).
\tag{7}
$$

**推论 12.478（踢动失配）。** 仍设 $0<\alpha<1/3$。

- 若每一对都有 $|\delta_A|\le10^{-6}$，允许每一对都不为零，(1) 中方差比的结论仍成立。
- 若随配对尺度增大有 $|\delta_A|\to\infty$，则方差与对照方差之比趋于一。特别地，保持固定非零的实际参数差 $a_A-a_B$ 属于这种情形。

**证明。** 在[§12.210 式 (3)](3-12-joint-pair.md#variance)的高度积分内，每个被选中的 $k,j,t$ 决定一对块。由[§12.206 式 (5)](3-12-joint-scale.md#labels)，其交叉项多出因子
$$
\operatorname{Re}J(k\delta_A)=\int_0^1\cos(2\pi k\delta_A v^2)\,dv .
$$
若所指尺度小于起始层，约定 $\delta_A=0$，这只影响 $o(1)$。不同标签之间仍无首项交叉。记改变后的有符号和为 $\widetilde G_R$，它未必具有对数周期。由 $1-\cos u\le u^2/2$ 得
$$
0\le1-\operatorname{Re}J(k\delta_A)
\le \min(2,4k^2\delta_A^2).
$$
取 $T=10^6$，在 $k\le T$ 用二次界，在其后用二，故
$$
|\widetilde G_R-G(\lambda)|\le
\Omega Z\left(4\cdot10^{-12} T^{3/2}+4T^{-1/2}\right)
<0.027 .
\tag{8}
$$
由于全周期检验已给出 $G>0.28172$，仍有 $\widetilde G_R>1/4$。这给出第一条。第二条对每个固定 $k,j$ 直接用[振荡核的衰减](3-12-wind-slope.md#kernel)。活跃的配对尺度一致趋向无穷，故核趋零，再由 $(kj)^{-3/2}$ 的可和性得 $\widetilde G_R=o(1)$。最后 $Q$ 随标签素数趋向无穷，故 (7) 给出固定参数差的结论。$\square$

因此小幅错开踢动标号后，两块仍能在全谱中获益。这里控制的是绕数放大后的参数差。常数 $10^{-6}$ 只是一个方便核验的充分条件。

[§12.210　配对规则](3-12-joint-pair.md#rule) · [§12.212　分段的限制](3-12-joint-finite.md#main) · [§11.39　复算](3-11-joint.md#run)
