# 第十二章 §12.141　路径完全互解时留下的平方根共振

[上一节](3-12-full-circle.md#tail)已经控制了大组号的投影。现在证明，对于相位圆和零掩码三角模型，余下各组的第一谐波没有被高次谐波抵消。这里的主角是模二的行号。它既决定一条角路径的首位，又出现在组速度的驻相因子中。

<a id="dyadic"></a>

## 一　二进位和奇周期速度的分离

沿用[§12.68 的速度展开](3-12-deterministic-phase.md#resonance)。对每一张给定的筛图，
$$
m_n=2n-1/2+D_n+o(1),\qquad
D_n=(\delta_{2n-1}+\delta_{2n})/2,\qquad |D_n|\le\Delta=0.000324 .
\tag{1}
$$
$D_n$ 是奇周期列的一致极限。由[§12.61 引理 12.185 式 (6)](3-12-mixed-signal.md#shift)和该式下的逐点估计，用 $0.108\cdot0.003$ 即得此界。$g=0$ 时取 $\Delta=0$。以下 $\mathbb M_n$ 指沿正整数 $n$ 的自然平均。

对 $h=2^s b$、$b$ 奇，令 $d=2^{s+1}$，则 $2h=db$。取整数 $a_h,c_h$ 使
$$
a_h b+c_h d\equiv1\pmod{db},\qquad
C_h=\mathbb M_n\left[\cos(\pi h\beta_n)e(-m_n/(4h))\right].
$$
$h=1$ 时可取 $a_1=1,c_1=0$。

**引理 12.361（两个互素周期）。** 两个模型中 $C_h$ 都存在。写
$$
\begin{aligned}
A_h&=\mathbb M_n\left[\cos(\pi h\beta_n)e(-a_h n/d)\right],\\
B_h&=\mathbb M_n\left[e(-c_h n/b)e(-D_n/(4h))\right].
\end{aligned}
$$
则
$$
C_h=e(1/(8h))A_h B_h,\qquad
|A_h|\le \frac2{\pi b},\qquad
|B_h-\mathbf1_{b=1}|\le \frac{\pi\Delta}{2h}.
\tag{2}
$$
相位圆和零掩码三角模型分别满足
$$
A_1=-\frac2\pi\sin(2\pi V),\qquad
A_1=\frac2\pi(-1)^{U_1}.
\tag{3}
$$

**证明。** 相位圆中，令 $\phi(n)=\sum_{j\ge0} n_j2^{-j-1}$，$n_j$ 是从低到高的二进位。因 $n=M+r$，有 $\phi(n)=\operatorname{rev}_m(r)/M+1/(2M)$。[圆上中点公式](3-12-full-rule.md#fold)给出
$$
\cos(\pi h\beta_n)=\cos(2\pi h(V+\phi(n)))+O_h(1/M).
$$
在三角模型中，向[§12.138 式 (1)](3-12-full-path.md#entropy)依次输入 $n$ 的低位，令递推一直继续。前 $m$ 项与实际行相同，所得无穷角字和原角中点相差至多 $1/M$。因掩码为零，前 $L$ 项只取决于 $n\bmod 2^L$ 和公共输入。给定输入后，从行位到输出角位也可逐位反解。因此两个模型中的余弦都可以先忽略趋零误差，再由二次幂周期的序列一致逼近。

由 (1) 和 $1/(2h)\equiv a_h/d+c_h/b\pmod1$，可先对两个有限互素周期作直积平均，再取一致极限，得到 (2) 的分解。这个论证逐张筛图进行，不需要 $A_h,B_h$ 作为孔位函数彼此独立。去掉 $D_n$ 后第二个平均为 $\mathbf1_{b=1}$，用 $|e(x)-1|\le 2\pi|x|$ 得最后一界。

给定 $n\bmod d$，相位圆的 $\phi(n)$ 在一个长度 $1/d$ 的区间内按均匀测度平均。三角模型的无穷角字也如此，因为其余的低位到角位仍逐位双射。前者对 $\cos(2\pi h(V+x))$ 取段平均，绝对值至多 $d/(\pi h)=2/(\pi b)$。后者对 $\cos(\pi h x)$ 在 $[j/d,(j+1)/d]$ 取段平均。两端正弦分别为 $\sin(\pi bj/2)$ 和 $\sin(\pi b(j+1)/2)$，差的模为一，故同一界成立。$h=1$ 时直接在前后半段积分，乘行号的奇偶符号就得 (3)。$\square$

<a id="trace"></a>

## 二　两种模型的全谱投影

**定理 12.362（共同输入的共振下界）。** 取[§12.140 的 $Z_R,\Omega,J$](3-12-full-circle.md#projection)。两个模型均满足
$$
\begin{aligned}
\lim_{R\to\infty}\mathbb E(\Omega Z_R)
 &=2J\sum_{h\ge1}\mathbb E(\Omega C_h),\\
\left|\lim_{R\to\infty}\mathbb E(\Omega Z_R)
        -2J e(1/8)\,z\right|
 &\le \frac{\pi^2\Delta}{2}J,\qquad
z=\begin{cases}
i/\pi,&\text{相位圆},\\
2/\pi,&\text{零掩码三角递推}.
\end{cases}
\end{aligned}
\tag{4}
$$
第一行在取过期望后绝对收敛。因而两种投影极限的模分别大于 $0.635J$ 和 $1.271J$。这些都是 Haar 筛图上的结论，也允许固定 $H_3,H_5$。

**证明第一步，截到有界个谐波。** 固定充分大的 $A$，先只取 $n\le AR$。由[§12.140 的逐支位移比较](3-12-full-circle.md#projection)可先用参考谱。对每组按[§12.68 式 (12) 以前的驻相计算](3-12-deterministic-phase.md#resonance)取 $\alpha=1$、$Y=2R$，得到这部分的归一化和
$$
4\sum_{h\ge1}\frac1{2hR}\sum_{n\le AR}
 q\left(\frac{m_n}{2hR}\right)\cos(\pi h\beta_n)e(-m_n/(4h))
 +o_A(1).
\tag{5}
$$
该计算中逐组移位只通过 $\cos(\pi h\beta_n)$ 进入，允许任意角列。具体地，将 $r(l+\beta_n/2)$ 暂换为 $|l+\beta_n/2|$，每组代价 $O_A(1)$。两条半轴移位求和后只有正谐波有驻点，二次相位配方给出 $m_n/(2hR)$ 处的振幅及相位 $-m_n/(4h)$。原来的平滑组号截断在此换成硬截断，因为这些估计逐组成立。式 (5) 只有 $O_A(1)$ 个谐波，误差对孔位一致。

权中 $m_n$ 换成 $2n$ 所产生的归一化误差为 $o_A(1)$。固定 $h$ 后用引理 12.361 分部求和，再用有限和的有界性取期望。乘以 $\Omega$ 后这一段的极限是
$$
2\sum_{h\ge1}J_h(A)\,\mathbb E(\Omega C_h),\qquad
J_h(A)=\int_0^{A/h} q(v)\,dv .
\tag{6}
$$

**第二步，分离公共相位。** 在 (2) 中先用 $\mathbf1_{b=1}$ 代替 $B_h$。相位圆的 $A_h$ 只含 $V$ 的第 $\pm h$ 次谐波，乘 $e(-V)$ 后平均只留下 $h=1$。三角模型中，对每个固定的行号，给定 $U_1$ 后角度在指定半段内均匀取中点。对偶数 $h$，该半段上的余弦积分为零，因而先沿行取平均再沿输入取期望也为零。此处可用有界收敛，且 $b=1$ 时除了一以外的 $h$ 都是偶数。两种模型的首项由 (3) 积分，正好给出 $z$。

**第三步，全部谐波的扰动可求和。** 不对筛图上的速度和角度作独立假设。将 (2) 的两个界相乘，每个 $h$ 的误差至多 $\Delta/(bh)$，且
$$
\sum_{s\ge0}\sum_{b\ {\rm odd}}\frac{\Delta}{2^s b^2}
=\frac{\pi^2\Delta}4 .
\tag{7}
$$
所以 (6) 可令 $A\to\infty$，又由[引理 12.360](3-12-full-circle.md#tail)大组号余项消失。得到 (4)。$\square$

<a id="count"></a>

## 三　回到计数误差

沿用[§12.139 的实际余项](3-12-full-block.md#actual)。对所有充分大的 $T$ 有
$$
\boxed{\qquad
\frac1T\int_T^{2T}\mathbb E|E_H(X)|\,dX\gg T^{1/4},\qquad
\frac1T\int_T^{2T}\mathbb E|E_H(X)|^2\,dX\gg\sqrt T .
\qquad}
\tag{8}
$$

事实上取 $R=\sqrt T$，以 $y=\sqrt X$ 书写 (1) 为计数函数的 Stieltjes 积分。主部与孔位无关且 $\mathbb E\Omega=0$，投影后恰好消失。余项分部积分，$w(y/R)e(-y)$ 的导数一致有界，故
$$
|\mathbb E(\Omega Z_R)|
\ll R^{-3/2}\int_R^{\sqrt2 R}\mathbb E|E_H(y^2)|\,dy
\ll R^{-5/2}\int_T^{2T}\mathbb E|E_H(X)|\,dX .
$$
用 (4) 即得第一式，再用 Cauchy–Schwarz 得第二式。

由此可见，公共位消去了两路径之间的自由选择，却保留了与行号奇偶同步的首项。式 (8) 是沿高度和筛图的联合平均，尚未证明两个显式模型在指定自然原点上的下界。若要区分个别相位上的共振和更广的高度均方障碍，可以再让每个地址有一个预定方向偏移，见[下一节](3-12-full-masks.md#window)。

[§12.140　尾部](3-12-full-circle.md#tail) · [§12.142　固定掩码](3-12-full-masks.md#upper) · [§11.30　有限谐波](3-11-full.md#figure)
