# 第十二章 §12.47　固定原点的平方根相位共振

[§12.46](3-12-origin-count.md#saving) 给出了累计偏差的上界。这里求它的双向下界。我们不改变筛孔，不对起点取平均，只沿频率轴观察同一个算子。在任意固定倍数的高频段里，它的计数会比两项主部多出至少常数倍的 $T^{1/4}$，也会少掉至少这么多。

<a id="resonance"></a>

## 一　用什么相位检测偏差

取[全部素数层](3-12-shared-hole.md#coding)，固定任意兼容平移 $t$。这包括原点 $t=0$ 和每个普通整数起点。仍在第一阶符号奇空间按重数计数。先取反周期返回，固定 $\varepsilon,c,B>0$。记
$$
\kappa=2\pi\sqrt\varepsilon,\qquad X=T/\kappa,\qquad
M(X)=X\big(\log X+2\gamma+\log 2+\Delta(c)-1\big),\qquad
E(X)=N(\kappa X)-M(X).
\tag{1}
$$
$\Delta(c)$ 见[定理 12.120](3-12-crt-counting.md#global)，那里给出 $E(X)=O(\sqrt X)$。令 $\mathrm e(x)=\exp(2\pi i x)$。把每个正频率 $\omega$ 放在新坐标 $y=\sqrt{\omega/\kappa}$ 上。以下 $y$ 表示这一新坐标，线性势写作 $B\xi$，其中 $\xi\in[0,1]$ 是原位置坐标。取固定 $b>1$ 和非负、非零的光滑函数 $w$，其支撑紧含于 $(1,b)$。考察
$$
Z_R=\sum_{\omega}
w\left(\frac{\sqrt{\omega/\kappa}}R\right)
\mathrm e\left(-\sqrt{\omega/\kappa}\right),\qquad R\longrightarrow\infty .
\tag{2}
$$
下文证明 $R^{-3/2}Z_R$ 有非零极限。先说明去掉相位时，偏差的带权平均足够小，因而最后能同时检测到正负两个方向。

<a id="smooth"></a>

## 二　不带相位的平均

**引理 12.151（平滑平均）。** 只要每行满足[速度配对公式](3-12-shared-hole.md#coding)，对任意环境均有
$$
\int_0^\infty w(y/R)E(y^2)\,dy=O(R).
\tag{3}
$$

**证明。** 令 $F(x)=\int_{\sqrt x}^{\infty}w(u)\,du$，则 $F$ 在 $[0,\infty)$ 光滑、有紧支撑且在零附近常值。计数部分的积分等于 $R\sum_\omega F(\omega/(\kappa R^2))$。有界势 $B\xi$ 使每个有序能量增加至多 $B$，在权函数发生变化的频段内，频率位移为 $O(R^{-2})$。相关标签数为 $O(R^2\log R)$，故去掉势使这个和式（未乘 $R$）只变动 $O(R^{-2}\log R)$。

按 $d=2n-1,e=d+1$ 把速度列记作 $s_d,s_e$。下文 $k$ 取正奇数，$r_k=\sqrt{k^2+c/\pi^2}$。自由和式为 $2\sum_{l,k}F(s_l r_k/R^2)$。先把它与整数速度 $s_l=l$ 的和式比较。写 $A_F=\int_0^\infty F(u)\,du$。当 $s\le 3R$ 时，
$$
2\sum_k F(s r_k/R^2)=\frac{R^2}{s}A_F+O(s/R^2).
\tag{4}
$$
事实上 $r_k-k=O(1/k)$，有变化的项满足 $k\asymp R^2/s$，故换回 $k$ 的总误差为 $O(s/R^2)$。对步长 $2s/R^2$ 用中点积分公式便得 (4)。对 $d\le R$ 的行，由 $1/s_d+1/s_e=1/d+1/e$，主项逐对相消，误差总和为 $O(1)$。对 $d>R$ 的行，单项关于速度的一、二阶导数分别为 $O(1/d), O(1/d^2)$。利用 $s_d-d=O(1),s_e-e=O(1)$ 及 $s_d+s_e-d-e=O(1/d)$，在 $d$ 处展开，两支合计的改变量为 $O(1/d^2)$。每行至多涉及 $O(R^2/d)$ 个 $k$，故总改变量也是 $O(1)$。

下面验证整数速度的平滑余项。取光滑函数 $\chi$，在 $[0,1]$ 上为一，在 $[2,\infty)$ 上为零。用 $\chi(l/R)$ 和 $1-\chi(l/R)$ 分开求和。第一部分用 (4)。第二部分先对 $l$ 作积分近似。设
$$
H(v)=\int_0^\infty [1-\chi(u/v)]F(u)\,du
=A_F-v\int_0^\infty\chi(x)F(vx)\,dx,\qquad H(0)=A_F .
$$
则
$$
2\sum_{l,k}F(l r_k/R^2)
=A_F R^2\sum_{l\ge1}\frac{\chi(l/R)}l
+2R^2\sum_k \frac{H(r_k/R)}{r_k}+O(1).
\tag{5}
$$
说明积分近似的误差。对每个 $r_k\ll R$，被积函数 $[1-\chi(x/R)]F(xr_k/R^2)$ 在零点为零，二阶导数绝对值的积分为 $O(1/R+r_k/R^2)$。分单位区间使用梯形公式，总误差至多为这个积分的常数倍。其余充分大的 $r_k$ 不贡献，故求和后误差为 $O(1)$。

$H$ 光滑、有紧支撑，且零附近恰为一次函数。于是
$$
2R^2\sum_k \frac{H(r_k/R)}{r_k}
=2R^2\sum_k\frac{H(k/R)}k+A_F R^2\Delta(c)+O(1).
$$
确实，减去 $H(0)$ 后令 $J(v)=(H(v)-A_F)/v$，其导数在零附近为零、在其余处为 $O((1+v)^{-2})$。变化量至多为常数倍的 $\sum_{k\gg R} k^{-1}(1+k/R)^{-2}=O(1)$。

最后，对任意光滑紧支撑函数 $G$，有
$$
S_G(R):=\sum_{l\ge1}\frac{G(l/R)}l
=G(0)\log R+C_G-\frac{G'(0)}{2R}+O(R^{-2}).
$$
对 $R$ 求导得到 $-R^{-2}\sum_{l\ge1}G'(l/R)$，对后者用梯形公式再积分即得。$\chi'(0)=0$，而 $2S_H(R)-S_H(R/2)$ 中的 $1/R$ 项也恰好消去。这表明 (5) 为 $R^2(a_1\log R+a_0)+O(1)$。相应的主部积分 $R^{-1}\int w(y/R)M(y^2)\,dy$ 也有这个形式。由定理 12.120，两者之差至多 $O(R)$，故两个系数必分别相同。乘回 $R$ 得 (3)。$\square$

<a id="stationary"></a>

## 三　奇谐波的驻相项与大距离尾部

定义单支自由和
$$
Q_R(s)=\sum_k w(\sqrt{s r_k}/R)\,\mathrm e(-\sqrt{s r_k}).
$$

**引理 12.152（共振频率的展开）。** 固定充分大的 $A$。当 $1/2\le s\le (A+2)R$，写 $\rho=s/R$，有
$$
Q_R(s)=\mathrm e(1/8)\sqrt R
\sum_{h\ge1}(-1)^h\frac{\sqrt\rho}{h^{3/2}}
w(\rho/h)\,\mathrm e(-s/(2h))+O_A(1).
\tag{6}
$$
和中只有 $h\le A+2$ 可能出现。对较大的距离，成对求和满足
$$
\left|\sum_{\substack{d>AR\\ d\ \text{奇}}}
\big[Q_R(s_d)+Q_R(s_e)\big]\right|
\ll R^{3/2}/A+R\log R .
\tag{7}
$$
这里及以下，未标下标 $A$ 的隐常数可依赖 $w,b,\varepsilon,c,B$，与 $A$ 无关。

**证明。** 在 (6) 的范围内，可先用 $k$ 代替 $r_k$。相关项有 $k\asymp R^2/s$，每项相位变化为 $O(R/k^2)$，总误差 $O(s/R)=O_A(1)$。将函数在非正实轴上延拓为零，用[Poisson 求和公式](https://math.mit.edu/classes/18.785/2015fa/LectureNotes16.pdf#page=2)对步长二、起点一的格子求和。令 $u=\sqrt{s x}/R$，得到
$$
\frac R\rho\sum_{h\in\mathbb Z}(-1)^h
\int_{\mathbb R}u w(u)\,
\mathrm e\left(R\left(\frac{h u^2}{2\rho}-u\right)\right)\,du .
$$
$h=0$ 的项连续分部积分三次，连同前因子是 $O(R^{-1})$。对 $h\ne0$ 配方，驻点为 $\rho/h$，驻相值为 $-s/(2h)$。为说明误差的一致性，写 $g(u)=u w(u)$，用二次相位公式
$$
\int g(u)\,\mathrm e\big(L(u-v)^2/2\big)\,du
=\frac{\mathrm e(\operatorname{sgn}(L)/8)}{\sqrt{|L|}}
\left(g(v)+O_g(|L|^{-1})\right).
$$
这个公式可由 Fourier 反演直接得到。在二次指数中先乘 $\exp(-\pi\delta(u-v)^2)$，算高斯积分再令 $\delta\downarrow0$。括号内的精确积分为 $\int\widehat g(\xi)\mathrm e(v\xi-\xi^2/(2L))\,d\xi$，其中 Fourier 变换采用 $\mathrm e(-u\xi)$。因 $\int \xi^2|\widehat g(\xi)|\,d\xi<\infty$，误差对 $v$ 一致。取 $L=Rh/\rho$，乘回前因子后总误差为 $O(\sqrt{\rho/R}\sum_{h\ne0}|h|^{-3/2})$。负 $h$ 的主项消失，得 (6)。

为证 (7)，先把两个速度换回 $d,e$。合并后 $l$ 遍历从某处起的全部连续整数。固定 $k\ll R/A$，在权函数支撑上，$\sqrt{l r_k}$ 关于 $l$ 的导数单调，大小与 $r_k/R$ 同阶且小于 $1/2$。用[§12.42 式 (8) 证明中的一阶差分求和](3-12-shared-full.md#survivors)，再对总变差有界的权函数分部求和，得 $O(R/r_k)$。求和得到 $O(R\log R)$。

还须控制恢复速度后的变化。对 $d>AR$、$s\in[d-1,d+2]$ 以及 $j=1,2$，
$$
|Q_R^{(j)}(s)|\ll \sqrt R\,(R/d)^j .
\tag{8}
$$
令 $K=R^2/d$。对 $s$ 求导后，指数仍为 $\mathrm e(-\sqrt{s r_k})$。各项的振幅与振幅关于 $k$ 的总变差都是 $O((R/d)^j)$，因为 $\partial_s\sqrt{s r_k}=\sqrt{s r_k}/(2s)$，而 $\sqrt{s r_k}/R$ 在支撑中单调且有界。$K\le\sqrt R$ 时至多有 $O(\sqrt R)$ 项。否则 $k\asymp K$，相位 $\sqrt s\,(k^2+c/\pi^2)^{1/4}$ 的二阶导数绝对值与 $R/K^2$ 同阶。沿奇数应用[二阶导数估计](3-12-shared-full.md#survivors)，任意子段的无权和为 $O(\sqrt R+K/\sqrt R)=O(\sqrt R)$。再分部求和即得 (8)。

在 $d$ 处作二阶余项的 Taylor 展开，速度位移之和 $s_d+s_e-d-e=O(1/d)$，故
$$
|Q_R(s_d)+Q_R(s_e)-Q_R(d)-Q_R(e)|
\ll \sqrt R\,\big(R/d^2+R^2/d^2\big).
$$
对 $d>AR$ 求和得 (7)。这里要先合并两支，单独估计一阶位移会失去尾部的衰减。$\square$

<a id="coefficient"></a>

## 四　第一项为什么不会被其余项抵消

用 $\mathcal M$ 表示沿 $n=1,2,\dots$ 的自然平均，$d=2n-1$。固定平移后，$v_n(1+v_n)=\beta_n U_n$，$0\le v_n\le1/4$。由[§12.45 的奇周期逼近](3-12-origin-code.md#mean)，$v_n$ 可用奇周期列在平均绝对误差下逼近，且 $\mathcal M(\beta_n U_n)\ge1/32$。因此下文 $v_n$ 的光滑函数乘任意周期序列都存在自然平均。对偶数 $h$，若乘子为 $\mathrm e(-n/h)$，则平均为零。事实上每个奇周期逼近列平移一个周期保持不变，乘子却乘上一个非一的常数。

**定理 12.153（固定环境中的非零共振）。** 对每个全层共享环境，定义
$$
C_h=\mathcal M\left[
2\mathrm e\left(-\frac{d+1/2}{2h}\right)
\cos\left(\frac{\pi(1+2v_n)}{2h}\right)\right],
\quad
\mathcal C=\sum_{h\ge1}(-1)^h C_h .
\tag{9}
$$
级数绝对收敛，且
$$
\boxed{\quad
\lim_{R\to\infty}\frac{Z_R}{R^{3/2}}
=\mathrm e(1/8)\,\mathcal C\int_0^\infty\sqrt u\,w(u)\,du,
\qquad
\operatorname{Im}\mathcal C\ge
\left(\frac{16}5-\frac{5\pi^2}{18}\right)\mathcal M(\beta_n U_n)>0 .
\quad}
\tag{10}
$$

**证明。** 先证不抵消。所有偶数 $h$ 给出零。$h=1$ 时，$d$ 为奇数，故 $-C_1=2i\mathcal M\sin(\pi v_n)$。由 $\sin(\pi v)\ge2v$ 和 $v\ge(4/5)v(1+v)$，第一项的虚部至少为 $(16/5)\mathcal M(\beta_n U_n)$。

对 $h>1$，指数因子本身的平均为零，故可在余弦中减去 $v_n=0$ 时的值。用 $|\cos x-\cos y|\le |x^2-y^2|/2$（$x,y\ge0$），得
$$
|C_h|\le \frac{\pi^2}{h^2}\,\mathcal M\big(v_n(1+v_n)\big).
$$
又 $\sum_{h\ge3,\ h\ \text{奇}}h^{-2}\le1/9+\int_0^\infty(3+2x)^{-2}\,dx=5/18$，遂得 (10) 中的下界。选择 (2) 的相位正是为了在第一项留下这个正量，同时用奇周期性消去所有偶数项。

再求极限。加回势后每条相关谱线在 $y$ 坐标上移动 $O(R^{-3})$，故 $Z_R$ 与自由和 $2\sum_l Q_R(s_l)$ 相差 $O(R^{-1}\log R)$。只取 $d\le AR$ 时，(6) 的总误差为 $O_A(R)$。在光滑权重中把 $s_d/R,s_e/R$ 均换成 $d/R$，而在指数中由[速度公式](3-12-shared-hole.md#coding)取
$$
s_d=d-v_n+O(1/d),\qquad s_e=d+1+v_n+O(1/d).
$$
对固定 $A$，有主项的行均满足 $d\gg R$，故这些替换的总误差为 $O_A(\sqrt R)$。两支指数相加，恰好得到 (9) 中被平均的表达式。

若有界列 $a_n$ 具有自然平均，则对连续函数 $f$，由分段常数逼近有
$$
\frac2R\sum_{d=2n-1\le AR} a_n f(d/R)
\longrightarrow\mathcal M(a_n)\int_0^A f(x)\,dx .
$$
这里的 $2$ 正好与自由频率的重数一致。取 $f(x)=\sqrt x\,h^{-3/2}w(x/h)$ 并换元 $x=hu$。归一化后，保留各行的极限为
$$
\mathrm e(1/8)\sum_{h\ge1}(-1)^h C_h
\int_0^{A/h}\sqrt u\, w(u)\,du .
$$
此时只有有限项。由 (7) 所舍尾部除以 $R^{3/2}$ 后的上极限至多为常数乘 $1/A$。令 $A\to\infty$，再用绝对收敛即得 (10)。$\square$

<a id="omega"></a>

## 五　每个固定倍频段内的双向偏差

**推论 12.154（双向四次根下界）。** 固定任意 $\lambda>1$。对每个固定的全层共享环境，当 $X$ 充分大时，记 $E_+(x)=\max(E(x),0)$，$E_-(x)=\max(-E(x),0)$。两种符号都满足
$$
\boxed{\qquad
\frac1X\int_X^{\lambda X}E_\pm(x)\,dx\gg_\lambda X^{1/4},
\qquad
\frac1X\int_X^{\lambda X}|E(x)|^2\,dx\gg_\lambda X^{1/2}.
\qquad}
\tag{11}
$$
特别地，每个这样的区间里既有正偏差又有负偏差，分别至少达到常数倍的 $X^{1/4}$。对四分之一圈返回，改用其自身的两项主部，结论仍成立。

**证明。** 取 $b=\sqrt\lambda$、$R=\sqrt X$。在 (2) 中以 $N(\kappa y^2)$ 作 Stieltjes 积分。两项主部与振荡权的积分可反复分部积分，因而为 $o(1)$。对余项分部积分一次，利用 $E(y^2)=O(R)$，得到
$$
Z_R=2\pi i\int_0^\infty w(y/R)\mathrm e(-y) E(y^2)\,dy+O(R).
$$
由 (10)，有 $\int w(y/R)|E(y^2)|\,dy\gg R^{3/2}$。另一方面，(3) 表明带符号的同一平均只有 $O(R)$。相加与相减给出两种符号各自的积分下界。以 $x=y^2$ 换元，利用 $y\asymp R$ 和 $w$ 有界，得 (11) 第一式，第二式由 Cauchy–Schwarz 不等式得到。

[四分之一圈自由计数](3-12-crt-doublets.md#remaining)恰为参数 $4c$ 下反周期自由计数在 $2X$ 处的一半。故自由偏差等于 $\tfrac12 E^0_{4c}(2X)$，主部为 $\tfrac12 M_{4c}(2X)$。将 (11) 的第一式换元即可。加回势时，每条可能影响区间内计数的频率只移动 $O(1/X)$，涉及 $O(X\log X)$ 条，所以在整个区间上计数改变量的绝对值积分为 $O(\log X)$。取正部和负部都是 Lipschitz 运算，因而这种改动不影响下界。$\square$

这给出了直接适用于固定原点的排除。即使两项系数已经调到[黎曼零点计数公式](3-12-return-counting.md)的值，余项也无法始终为 $O(\log T)$。证明对反周期和四分之一圈都有效，不依赖反周期本身的近重谱。它检验的是第一阶奇空间的全部频率及其重数。若要改计一个观测看得见的不同频率，还需控制不可见方向和精确重合。双向下界也没有断言 $T^{1/4}$ 已是偏差的最优上界。

[§12.45　固定起点的编码](3-12-origin-code.md#mean) · [§12.46　累计偏差的上界](3-12-origin-count.md#saving) · [§12.48　逐行估计](3-12-origin-kernel.md#kernel) · [§12.49　任意配对强度](3-12-origin-universal.md#universal)
