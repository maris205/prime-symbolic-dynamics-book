# 第十二章 §12.369　为什么混合后出现四次方级数

<a id="main"></a>

## 一　每个谐波多得到一个因子

**引理 12.651（最优均方的渐近）。** 对每个固定 $n$，
$$
 \frac{G_n(D)}{\log D}\longrightarrow n,\qquad
 (\log D)\sum_{n\le D}\frac1{n^3G_n(D)}\longrightarrow\zeta(4).
\tag{1}
$$

**证明。** 令 $a(e)=c_e(n)^2/\varphi(e)$，写 $a=h*(1/m)$，星号表示 Dirichlet 卷积，第二个函数在 $m$ 处取值 $1/m$。于是
$$
 h(p^j)=a(p^j)-a(p^{j-1})/p .
$$
若 $p\nmid n$，仅 $j=1,2$ 可能非零，值分别为 $1/(p(p-1))$ 与其相反数。若 $p\mid n$，由[素数幂公式](3-12-mixed-network-weights.md#main)也只有有限项。因此 $\sum_e|h(e)|<\infty$。设 $p^v\parallel n$，含 $v=0$，则
$$
 \sum_{j\ge0} h(p^j)
 =(1-1/p)\left(\sum_{j=0}^{v}\varphi(p^j)+\frac{p^v}{p-1}\right)=p^v .
$$
故 $\sum_e h(e)=n$。把
$$
 G_n(D)=\sum_{e\le D}h(e)\sum_{m\le D/e}1/m
$$
除以 $\log D$，按绝对可和性取极限，即得第一式。

<a id="uniform"></a>

## 二　把固定谐波推广到全部受控谐波

只保留与 $n$ 互素的平方自由模数，有
$$
 G_n(D)\ge\sum_{\substack{e\le D\\(e,n)=1}}\frac{\mu^2(e)}{\varphi(e)}
 \ge\sum_{\substack{m\le D\\(m,n)=1}}\frac1m
 \ge\frac{\varphi(n)}n\sum_{m\le D}\frac1m .
$$
中间一步将 $m$ 按不同素因子的乘积分组，给定平方自由根 $e$ 后，把指数放至无穷所得倒数和为 $1/\varphi(e)$。最后一步将每个整数分成与 $n$ 互素的部分和由 $n$ 的素因子组成的部分，再放开后一部分的上限。故 $(\log D)/(n^3G_n(D))\le1/(n^2\varphi(n))$ 可求和。由控制收敛即得第二式。$\square$

原始谱的 $n^{-3}$ 来自 $n^2$ 附近的高度频率。混合优化又把第 $n$ 阶的均方降至渐近的 $1/(n\log D)$。两个来源分别贡献三次幂与一次幂。还需要证明这种整数优化能由一套真实的返回规则实现。

[§12.368　最优权重](3-12-mixed-network-weights.md#main) · [§12.370　安置支路](3-12-mixed-network-schedule.md#main)
