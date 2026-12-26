# 第十二章 §12.140　全部块共用输入，怎样在全谱中分离一项

[§12.139](3-12-full-block.md#actual)的重抽办法要求一个整块能单独改变。现在恢复[§12.137 式 (1)](3-12-full-rule.md#input)的共同输入，考察两个完全指定的模型。第一个是[相位圆折回](3-12-full-rule.md#fold)，第二个是[三角递推](3-12-full-path.md#entropy)取全部 $B=0$。两种情形中输入和速度来自同一张筛图。把一个大块的位翻转时，许多别的块也会变化。

<a id="projection"></a>

## 一　用一个公共位或一个圆周字符作检验

取[§12.61 的逐层常权链](3-12-mixed-signal.md#labels)，也允许 $g=0$。沿用[§12.68](3-12-deterministic-phase.md#tail)的二通道计数，固定正的 $c,\varepsilon$ 和非负位置势参数，只计第一阶符号奇分量的正频率，含重数。记 $x_{n,l}=\omega_{n,l}/\kappa$。取非负非零的 $w\in C_c^\infty((1,\sqrt2))$，$e(v)=\exp(2\pi i v)$，定义
$$
\begin{aligned}
Z_R&=e(-1/8)R^{-3/2}\sum_{n,l}
 w(\sqrt{x_{n,l}}/R)e(-\sqrt{x_{n,l}}),\\
q(v)&=\sqrt v\,w(v),\qquad J=\int_0^\infty q(v)\,dv .
\end{aligned}
\tag{1}
$$
这里 $Z_R$ 本身只用频率。以下再沿筛图取期望，检验它与公共输入的相关。两种检验权为
$$
\Omega_{\rm circ}=e(-V),\qquad
\Omega_{\rm tri}=(-1)^{U_1},\qquad V=.U_1U_2\ldots\ .
\tag{2}
$$
两者模均为一。对三角模型也定义同一个 $V$，用来记录所有输入。下文从对应模型取 $\Omega$。期望可以一直给定 $H_3,H_5$。由[命题 12.353](3-12-full-rule.md#input)，此时 $V$ 在单位圆上均匀，未假定它与组速度独立。

令
$$
Q_R(s,v)=\sum_{l\in\mathbb Z}
 w\left(\frac{\sqrt{s\,r(l+v)}}R\right)e(-\sqrt{s\,r(l+v)}),
\qquad r(y)=\sqrt{y^2+\nu^2}.
\tag{3}
$$
此函数关于 $v$ 为偶函数且周期为一。第 $n$ 组的参考和就是 $Q_R(m_n,\beta_n/2)$。由[全角度逐支比较](3-12-mixed-vanishing.md#uniform)，在 (1) 中改用参考频率，归一化代价为 $O(R^{-1/2}\log R)$。确实，支撑内每条谱线的平方根移动 $O(1/R)$，相关线数为 $O(R^2\log R)$。

**引理 12.359（相邻行消去公共投影）。** 令 $u_n(s)=\mathbb E[\Omega Q_R(s,\beta_n/2)]$，此处 $s$ 为给定实数。对 $M\ge2$ 内的相邻两行 $n=M+2j,n+1$，恒有
$$
u_n(s)+u_{n+1}(s)=0.
\tag{4}
$$

**证明。** 相位圆中，$V$ 加半周会令 $S_m$ 加 $M$，这与把行换成其伙伴产生相同的秩，同时 $e(-V)$ 变号。三角模型中，已知某行从哪个半格开始，就已知其对应的 $U_1$。因每行均匀，给定 $U_1$ 后两行分别在相反半格的中点上均匀。翻转 $U_1$ 对换两个边缘分布，权也变号。两种证明均未要求两行独立。$\square$

固定位移以后取投影很容易。实际的 $m_n$ 既随 $n$ 变化，也随孔位变化。下一步须给出在足够大的组号上用共同速度比较的代价。

<a id="tail"></a>

## 二　大组号的总误差

**引理 12.360（投影后的尾部）。** 对充分大的固定 $A$，上述两个模型都满足
$$
\limsup_{R\to\infty} R^{-3/2}
\left|\sum_{n>AR}\mathbb E[\Omega Q_R(m_n,\beta_n/2)]\right|
\ll A^{-1/2}.
\tag{5}
$$

**证明。** 按 $RH<n\le2RH$ 分带，$H=A,2A,4A,\ldots$。只有 $H\ll R$ 有贡献，写 $K=R/H$，故 $K$ 有固定正下界。对 $s\asymp RH$，[§12.68 式 (6)](3-12-deterministic-phase.md#tail)给出
$$
\|\partial_s Q_R(s,\cdot)\|_2\ll\sqrt K/H,\qquad
\|\partial_v\partial_s Q_R(s,\cdot)\|_2\ll\sqrt K .
\tag{6}
$$
该处的证明在沿旋转序列抽样之前就已得到 (6)，只估计同一个周期函数 (3)，此处取相位参数一。其要点是对 $y=Kv$ 作尺度变换，相异平移相差 $j$ 时，平方积分中的非对角项由两次分部积分给出 $O(K(H|j|)^{-2})$，对角项为 $O(K)$，再计入各次导数的尺度因子。

令 $F=\partial_s Q_R(s,\cdot)$。把 $[0,1/2]$ 等分成 $M$ 段，用段积分和导数积分控制中点值。单行均匀给出
$$
\mathbb E |F(\beta_n/2)|
\le 2\int_0^{1/2}|F(v)|\,dv+\frac1M\int_0^{1/2}|F'(v)|\,dv
\ll\sqrt K/H,
\tag{7}
$$
因为 $M\asymp RH$。同理不用导数时可用[§12.65 式 (7)](3-12-mixed-vanishing.md#vanish)的逐行一致界 $O(\sqrt R)$。

把同对两行的速度都换成偶行的 $2n$。每一项的实际速度可能依赖所有角度，但与 $2n$ 相差至多固定常数。先将变化量的模放大到这个固定区间上 $|\partial_s Q_R|$ 的积分，再交换期望与积分，(7) 就能用于每个固定 $s$。由 (4) 替换后的整对投影为零。至多两条边界散行按 $O(\sqrt R)$ 处理。故每带代价
$$
O(RH\sqrt K/H+\sqrt R)=O(R^{3/2}H^{-1/2}).
$$
沿 $H$ 作几何求和即得 (5)。$\square$

这只控制取过 (2) 所示投影的和。对于指定的一串 $U$，(4) 没有给出逐对相消，故不能把 (5) 当成每张筛图的尾界。

[§12.139　重抽单块](3-12-full-block.md#actual) · [§12.141　留下来的共振](3-12-full-resonance.md#trace) · [§11.30　复算](3-11-full.md#figure)
