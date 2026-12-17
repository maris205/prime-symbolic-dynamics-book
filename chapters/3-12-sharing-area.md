# 第十二章 §12.92　哪一种共享能同时降低两种方差

[上一节](3-12-sharing-kernel.md#constants)给出了固定高度的计数方差。现在让窗口变长，问同一套共享规则是否也降低计数误差积分的方差。比较时对所有规则使用相同的尺度。若先把每条曲线分别调成单位方差，比较的量就会改变。

<a id="area"></a>

## 一　正负面积仍然相消

沿用[§12.91 式 (1)–(2)](3-12-sharing-kernel.md#kernel)中的 $S,W,B,u,v$，记
$$
A_\lambda=-\int_{\mathbb R}|c|K_\lambda(c)\,dc,\qquad
V_\lambda(T)=\int_0^T\int_0^T K_\lambda(t-s)\,dt\,ds .
\tag{1}
$$
这里 $V_\lambda$ 按未除以 $K_\lambda(0)$ 的核计算，$A_0=K_0(0)V_\infty$，$V_\infty$ 是[§12.84 式 (7)](3-12-interval-cancellation.md#window)的常数。

**定理 12.260（长窗积分的方差常数）。** 对[十六种方向规则](3-12-sharing-rule.md#parents)，$K_\lambda$ 及 $|c|K_\lambda(c)$ 绝对可积，且
$$
\int_{\mathbb R}K_\lambda(c)\,dc=0,\qquad
\lim_{T\to\infty}V_\lambda(T)=A_\lambda .
\tag{2}
$$
令
$$
J_3=\int_0^2\mathcal C(y-1)\frac{dy}{\sqrt y}
=\frac{16}{105}\sum_{k=0}^4(-1)^k\binom4k(k/2)^{7/2}.
$$
则
$$
\boxed{\begin{aligned}
A_\lambda&= A_0+u\,\eta_1-v\,\eta_2,\qquad
A_0=\frac{64(17\sqrt2-12)}{11025},\\
\eta_1&=\frac{J_3}{3}(1-2^{-3/2})\,\mathbb EW^{3/2},\qquad
\eta_2=\frac{J_3^2}{4}.
\end{aligned}}
\tag{3}
$$

**证明。** 对 $S$ 写 $D_r^S(x)=2S(x)-S(x+r)-S(x-r)$。$S$ 支撑在 $[-2,2]$ 且二阶导数有界。与[§12.84 式 (3)](3-12-interval-cancellation.md#zero)同理，
$$
\int|D_r^S(x)|\,dx\ll\min(1,r^2),\qquad
\int |xD_r^S(x)|\,dx\ll(1+r)\min(1,r^2)
\qquad(r\ge0).
$$
在 $K_Z^S(c)$ 的积分中令 $x=cs$，$r=Zs^2$，其中 $0\le Z\le2$。对第一式再积 $ds/s^3$，对第二式再积 $ds/s^4$，均有一致的可积上界。因 $\int D_r^S(x)\,dx=0$，有 $\int K_Z^S(c)\,dc=0$。独立核也满足此式，由[§12.91 式 (8)](3-12-sharing-kernel.md#history)得零面积。故
$$
V_\lambda(T)=\int_{-T}^T(T-|c|)K_\lambda(c)\,dc
=A_\lambda+\int_{|c|>T}(|c|-T)K_\lambda(c)\,dc ,
$$
得到 (2)。这一结论不要求修正后的核只有一个变号点。

计算带权面积。把平移转移到 $|x|$ 上，使用
$|x+r|+|x-r|-2|x|=2(r-|x|)_+$，有
$$
\begin{aligned}
-\int_{\mathbb R}|c|K_Z^S(c)\,dc
&=\frac12\mathbb E\int_{\mathbb R}S(y)
 \int_0^\infty(Zs^2-|y|)_+\frac{ds}{s^4}\,dy\\
&=\frac{\mathbb E Z^{3/2}}{3}
 \int_{\mathbb R}\frac{S(y)}{\sqrt{|y|}}\,dy
=\frac{J_3}{3}\mathbb E Z^{3/2}.
\end{aligned}
\tag{4}
$$
用 $\mathcal C(y-1)$ 的截断三次幂展开及 $\int_0^1(1-z)^3z^{-1/2}dz=32/35$ 得到 $J_3$ 的有限和。最后由[§12.91 中的矩公式](3-12-sharing-kernel.md#constants)，
$$
\mathbb E W^{3/2}=\frac{8(4\sqrt2-1)}{35},\qquad
\mathbb E W^{3/2}-\mathbb E B^{3/2}=3J_3/4 .
$$
代入该节式 (8) 即得 (3)。$\square$

<a id="unique"></a>

## 二　十六条规则的唯一共同改进

**定理 12.261（两位历史的分类）。** 若同一个函数 $\lambda(\xi_L,\xi_R)$ 用于所有兄弟父格对，则
$$
\boxed{\quad
K_\lambda(0)<K_0(0)\ \text{且}\ A_\lambda<A_0
\quad\Longleftrightarrow\quad
\lambda(\xi_L,\xi_R)=-\xi_L\xi_R .
\quad}
\tag{5}
$$
十六条规则的两个常数都严格为正。

**证明。** 按[§12.91 式 (10)](3-12-sharing-kernel.md#constants)及 (3)，两项下降量为
$$
K_0(0)-K_\lambda(0)=u\delta_1+v\delta_2,\qquad
A_0-A_\lambda=-u\eta_1+v\eta_2 .
\tag{6}
$$
有 $0<\delta_2<\delta_1<K_0(0)$ 及 $0<\eta_2<\eta_1<A_0$。例如用 $1.41421<\sqrt2<1.41422$、$1.73205<\sqrt3<1.73206$ 代入有限根式，逐项向外取界，可得
$$
\begin{aligned}
0.0027&<\delta_1<0.0029,&0.00018&<\delta_2<0.00020,\\
0.014&<\eta_1<0.016,&0.0010&<\eta_2<0.0011 .
\end{aligned}
$$
又 $K_0(0)>0.076$、$A_0>0.069$。因 $|u|+|v|\le1$，两常数均正。

由 $a,b\in\{-1,0,1\}$，只要 $u\ne0$ 就有 $|v|\le |u|$。若 $u>0$，第二项下降量为负。若 $u<0$，第一项下降量为负。余下 $u=0$ 时，同时改进恰要求 $v>0$，于是 $a=-1,b=1$。这迫使两个同向输入都输出负号，两个异向输入都输出正号，反之亦然。$\square$

[Lean 文件](../lean/SharedIntersections.lean)中的 <code>simultaneous_gain</code> 与 <code>unique_rule</code> 用整数权重核验真值表的分类。这里实数常数的推导和比较采用上述书面证明。

| 规则 | 单点常数 $K_\lambda(0)$ | 长窗常数 $A_\lambda$ | 单点方差变化 | 长窗积分方差变化 |
|---|---:|---:|---:|---:|
| 各族独立 $0$ | 0.07616482 | 0.06990153 | 基准 | 基准 |
| 固定同向 $+$ | 0.07338647 | 0.08479403 | −3.648% | +21.305% |
| 固定反向 $-$ | 0.07894318 | 0.05500903 | +3.648% | −21.305% |
| 两位历史 $*$ | 0.07597557 | 0.06884757 | −0.248% | −1.508% |

**为什么会出现平方？** 从 (6) 取 $u=0,v=1$，两个下降量恰好是 $J_1^2/32$ 与 $J_3^2/4$。每个平方中，一个因子来自两格响应的重叠，另一个来自[两组距离](3-12-sharing-rule.md#parents)的矩差。几何上的两个半格和两个四分之一块在这里给出了同一组截断幂积分。两项都下降，但下降的是方差的首项系数。它们仍然为正。

**量词。** (5) 限于只读左右上层两个方向、全层使用同一张确定性真值表的规则。允许再读四行在各自四分之一块中的位置时，候选大幅增加。[§12.95](3-12-sharing-design.md#optimal)将用两个方差的相对下降比例中较小的一个作为优化目标。

[§12.91　临界核](3-12-sharing-kernel.md#kernel) · [§12.93　实际谱的两个极限](3-12-sharing-limits.md#actual) · [§11.22　数值与证书](3-11-sharing.md#run)
