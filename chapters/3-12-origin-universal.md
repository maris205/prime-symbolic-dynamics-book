# 第十二章 §12.49　任意相邻配对强度都留下四次根偏差

前几节先后使用了筛孔的整除结构、奇周期逼近和周期平均。现在把这些条件全部去掉。每行的耦合强度可以任意指定，甚至不要求它在各个模类上有平均值。我们只保留相邻配对的形式和非对角元的大小限制。

<a id="universal"></a>

## 一　结论及范围

对 $d=2n-1$、$e=d+1$，让
$$
W_n=\frac1{de}
\begin{pmatrix}e&b_n\\\overline{b_n}&d\end{pmatrix},
\qquad |b_n|\le\tfrac12,\qquad
v_n(1+v_n)=|b_n|^2,\quad v_n\ge0 .
\tag{1}
$$
沿用[§12.36 式 (8)–(9)](3-12-crt-coupling.md#speeds) 的共同对角化模型。由于两个本征值只依赖 $|b_n|$，复相位不改变这两支速度。记 $\kappa=2\pi\sqrt\varepsilon$，$E(x)=N(\kappa x)-M(x)$，其中 $M$ 是[§12.47 式 (1)](3-12-origin-resonance.md#resonance) 的两项主部。固定 $\varepsilon,c>0$、$B\ge0$，计第一阶奇分量，按重数计。

**定理 12.156（相邻配对的统一障碍）。** 固定任意 $\lambda>2$。对所有满足 (1) 的序列，当 $X$ 充分大时，同时有
$$
\boxed{\quad
\frac1X\int_X^{\lambda X} E_+(x)\,dx\gg X^{1/4},\qquad
\frac1X\int_X^{\lambda X} E_-(x)\,dx\gg X^{1/4}.
\quad}
\tag{2}
$$
这里 $E_\pm(x)=\max(\pm E(x),0)$。阈值与隐常数只依赖 $\lambda,\varepsilon,c,B$。反周期与四分之一圈返回都成立，后一种相应使用自身的两项主部。特别地，任意选择全部 $b_n$ 都无法把计重数的余项压到 $O(\log X)$。

与[推论 12.154](3-12-origin-resonance.md#omega)相比，结论适用的模型范围更大，频段则要求更宽。下面的 $2$ 来自两个测试函数支撑的相对位置，尚未证明它是最佳端点。

<a id="tests"></a>

## 二　两个相位对齐同一行

**证明。** 只需证明反周期情形。置 $R=\sqrt X$，选取非负非零光滑函数 $\psi$，其支撑紧含于 $(1,\sqrt{\lambda/2})$。记
$$
J=\int_0^\infty\psi(u)\frac{du}{u}>0,\qquad
w_\alpha(u)=u^{-3/2}\psi(u/\alpha),
\qquad \alpha\in\{1,\sqrt2\}.
$$
两个权函数都支撑在 $(1,\sqrt\lambda)$ 内。令 $y=\sqrt{\omega/\kappa}$，$\mathrm e(x)=\exp(2\pi i x)$，定义
$$
Z'_\alpha=\sqrt\alpha\,\mathrm e(-1/8)R^{-3/2}
\sum_\omega w_\alpha(y/R)\,\mathrm e(-\alpha y).
\tag{3}
$$
我们将证明
$$
\liminf_{R\to\infty}\inf_{(b_n)}
\left(\tfrac54\operatorname{Im}Z'_1-\operatorname{Re} Z'_{\sqrt2}\right)
\ge 0.02 J.
\tag{4}
$$

先截到 $d\le AR$，其中 $A>\sqrt\lambda$ 充分大。[引理 12.152](3-12-origin-resonance.md#stationary)不要求周期或独立性。把其二次相位改为 $hu^2/(2\rho)-\alpha u$，其中 $\rho=s/R$。驻点变为 $\alpha\rho/h$，单支主项变为
$$
\mathrm e(1/8)\sqrt R
\sum_{h\ge1}(-1)^h
\frac{\alpha\sqrt\rho}{h^{3/2}}\,
w_\alpha(\alpha\rho/h)\,\mathrm e(-\alpha^2s/(2h)).
$$
两值 $\alpha$ 均为固定常数，尾部的一阶差分、二阶导数和成对 Taylor 界不变，只需相应放大 $A$ 的下限。加势造成的归一化误差也趋零。由[速度展开](3-12-origin-code.md#mean)，权重中的 $s$ 可换成 $d$，指数中的 $s$ 可换成 $d-v_n,d+1+v_n$。对固定 $A$，权重非零的距离都与 $R$ 同阶，故误差对任意序列一致。于是
$$
\begin{aligned}
Z'_\alpha
&=\sum_{\substack{d\le AR\\d\text{ 奇}}}\frac2d
\sum_{h\ge1}\psi\left(\frac d{hR}\right)B_{\alpha,h}(d,v_n)
+O_\psi(A^{-1})+o_{A,\psi}(1),\\
B_{\alpha,h}(d,v)
&=2(-1)^h\mathrm e\!\left(-\frac{\alpha^2(d+1/2)}{2h}\right)
\cos\!\left(\frac{\pi\alpha^2(1+2v)}{2h}\right).
\end{aligned}
\tag{5}
$$
隐常数还可依赖固定模型参数。$2/d$ 中的 $2$ 是自由频率的重数。注意两次测试在同一个 $h$ 上对每一行的权重**完全相同**。这正是选择 $w_\alpha$ 的理由。

当 $h=1$ 时，令 $u=\sin(\pi v)$。逐行有
$$
\tfrac54\operatorname{Im} B_{1,1}-\operatorname{Re}B_{\sqrt2,1}
=\tfrac52\sin(\pi v)+2\cos(2\pi v)
=2+4u(5/8-u)\ge2 .
\tag{6}
$$
这是因为 $0\le v\le(\sqrt2-1)/2$，故 $u\le\sin(0.651)<0.607$，最后一步可取正弦的五次 Taylor 上界。对奇数 $d$ 求和，主项下界趋于 $2J$。

<a id="loss"></a>

## 三　其余谐波最多能抵消多少

固定 $h\ge2$。当 $v=0$ 时，(5) 中的两个原始指数分别取整数速度 $d,d+1$，合计在整周期上的平均为零。事实上当 $\alpha=1$ 时频率为 $1/(2h)$，当 $\alpha=\sqrt2$ 时为 $1/h$，在连续整数上都无常数项。因 (5) 的权重缓慢变化，按周期分组作 Riemann 求和，基线贡献趋于零。

再估计从 $v=0$ 到实际 $v$ 的变化。第二个测试在 $h=2$ 时实部恒为零。其余所需项令 $\theta=\pi\alpha^2/(2h)$，$a=v(1+v)\in[0,1/4]$，由[上一节的正弦比估计](3-12-origin-kernel.md#kernel)得
$$
0\le 2\big(\cos\theta-\cos(\theta\sqrt{1+4a})\big)
=4\theta^2\int_0^a
\frac{\sin(\theta\sqrt{1+4z})}{\theta\sqrt{1+4z}}\,dz
\le\theta\sin\theta\le\theta^2 .
\tag{7}
$$
因此对任意选择的 $v_n$，负向损失至多是这个振幅上界乘一个周期函数的正部。两类周期函数分别为
$$
\pm\sin\!\left(\frac{\pi(d+1/2)}h\right),\quad h\ge2,
\qquad
\pm\cos\!\left(\frac{2\pi(d+1/2)}h\right),\quad h\ge3 .
$$
符号只随 $h$ 和测试而定。沿 $d=2n-1$，它们均值为零、均方为 $1/2$。对平方作倍角展开即可，第一组 $h=2$ 与第二组 $h=4$ 时平方直接恒为 $1/2$。由 Cauchy–Schwarz，正部的平均至多为 $1/(2\sqrt2)$。这个估计先逐行去掉未知的耦合强度，再对**已知周期函数**取平均，完全允许 $v_n$ 与其符号相关。

对固定 $A$，(5) 只有有限个 $h$。任一这样的周期平均乘上的积分为 $\int_0^{A/h}\psi(u)\,du/u\le J$。第一组在 $h=2$、第二组在 $h=3,4$ 用 $\theta\sin\theta$，其余用 $\theta^2$。由 $\sum_{h\ge m}h^{-2}\le1/(m-1/2)$，全部负向损失的上极限不超过
$$
\frac{J}{2\sqrt2}
\left[
\frac54\left(\frac{\pi}{4\sqrt2}+\frac{\pi^2}{10}\right)
+\frac{\pi\sqrt3}{6}+\frac{\pi}{4\sqrt2}+\frac{2\pi^2}{9}
\right]<1.98 J .
\tag{8}
$$
末式用 $\pi<22/7$、$\sqrt2>1.414$、$\sqrt3<1.733$ 即可。先令 $R\to\infty$，再令 $A\to\infty$，由 (6)–(8) 得 (4)。

于是每个充分大的 $R$，两个测试至少有一个的未归一化振荡和模长 $\gg R^{3/2}$。对这个测试按[§12.47 第五部分](3-12-origin-resonance.md#omega)分部积分，主导因子从 $2\pi i$ 换为 $2\pi i\alpha$，得
$$
\int w_\alpha(y/R)|E(y^2)|\,dy\gg R^{3/2}.
$$
[引理 12.151](3-12-origin-resonance.md#smooth)仅依赖配对速度，故同一积分去掉绝对值为 $O(R)$。两个权函数都非负，且只有两个选择，因而正负部分各自给出 (2)。四分之一圈返回由自由计数缩放和有界势的积分误差同样得到。$\square$

## 四　哪些改动还在定理的范围内

改变命中字的编码、加入素因子重数、把两端分开记录，甚至为每行单独选择复数 $b_n$，只要式 (1) 与后续的两支谱公式保持不变，就都受 (2) 约束。即使两项系数完全校准，[零点计数所要求的对数余项](3-12-return-counting.md)也与 (2) 不相容。

能否从同一筛孔同时命中的行构造跨越多个二元组的速度矩阵，同时控制定义域与两项计数律？[§12.51](3-12-graph-operator.md#operator)给出一种构造。此时 (5) 的两个测试[可以同时失效](3-12-graph-cancel.md#connected)，更一般的[共孔连接下界](3-12-graph-sparse.md#sparse)仍排除了指定形式的计数律。

[§12.47　全层共享的每个固定倍数频段](3-12-origin-resonance.md#omega) · [§12.50　原点的窄窗补位](3-12-origin-window.md#window) · [§11.16　复算](3-11-origin.md#window)
