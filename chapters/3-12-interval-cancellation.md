# 第十二章 §12.84　负相关恰好抵消多少面积

[上一节](3-12-interval-process.md#process)把高度 $X$ 附近、横向尺度为 $\sqrt X$ 的误差曲线送到单位方差的中心高斯过程 $G(t)$。这里考察它的长窗口积分。若相关函数有正的总积分，窗口积分的方差会随窗长线性增长。我们的过程有一段负相关，它恰好抵消了正相关的全部面积。

<a id="zero"></a>

## 一　相关核只变号一次

仍用[§12.78 式 (12)–(15)](3-12-interval-decorrelation.md#separation)的归一化，
$$
\mathbb E[G(t)G(t+c)]=\rho(c)=K(c)/K(0),
\qquad K(0)=\frac{16(5\sqrt2-6)}{225}.
$$
令 $p(t)=\min(t,2-t)$，$0\le t\le2$。这是 $u,v$ 在单位正方形内均匀时 $1+v-u$ 的密度。在以下积分里用 $\mathbb E_p$ 表示对这一个变量取平均。置
$$
\mathcal C(y)=\frac{(1-|y|)_+^3-4(1/2-|y|)_+^3}{6},
\qquad D_r(x)=2\mathcal C(x)-\mathcal C(x+r)-\mathcal C(x-r).
$$
则
$$
K(c)=\frac14\mathbb E_p\int_0^\infty D_{ts^2}(cs)\,\frac{ds}{s^2}.
\tag{1}
$$

**定理 12.240（负尾与零面积）。** 存在唯一 $c_*\in(0,\sqrt{8/3})$，使 $K(c_*)=0$。在 $0\le |c|<c_*$ 时 $K(c)>0$，在 $|c|>c_*$ 时 $K(c)<0$。还有
$$
\boxed{\quad
\int_{\mathbb R}K(c)\,dc=0,\qquad
K(c)=-\frac7{192|c|^3}-\frac{31}{384|c|^7}
       +O(|c|^{-11})\quad (|c|\to\infty).
\quad}
\tag{2}
$$

**证明第一步，先求总面积。** $\mathcal C$ 支撑在 $[-1,1]$，二阶导数有界。对 $0\le r\le1$ 用二阶差分，对 $r>1$ 分别平移积分，得到
$$
\int_{\mathbb R}|D_r(x)|\,dx\ll\min(r^2,1),\qquad
\int_{\mathbb R}|xD_r(x)|\,dx\ll(1+r)\min(r^2,1).
\tag{3}
$$
在 (1) 中先对 $c$ 积分，令 $x=cs$。不带权时用 (3) 第一式乘 $s^{-3}$，带 $|c|$ 时用第二式乘 $s^{-4}$。因 $r=ts^2$ 且 $0\le t\le2$，这两种上界在零点和无穷远都可积。因此两次换序均合法。不带权时 $\int_{\mathbb R}D_r(x)\,dx=0$，证明零面积。

**第二步，消去无穷积分。** 对 $0<y<1$ 令
$$
L(y)=-\mathcal C'(y)/y=
\begin{cases}
1-3y/2,&0<y\le 1/2,\\
(1-y)^2/(2y),&1/2<y<1 .
\end{cases}
$$
在 $y\ge1$ 令 $L(y)=0$。定义
$$
k(z)=\frac14\int_0^\infty D_{v^2}(zv)\,\frac{dv}{v^2}\quad(z\ge0).
$$
在 (1) 中令 $v=s\sqrt t$，得 $K(c)=\mathbb E_p[\sqrt t\,k(|c|/\sqrt t)]$。以下给出只在紧区间上积分的公式，
$$
\begin{aligned}
k(z)&=\frac14\int_0^1 L(y)
  \left(\sqrt{z^2+4y}+\sqrt{(z^2-4y)_+}-2z\right)dy,\\
K(c)&=\frac14\mathbb E_p\int_0^1 L(y)
  \left(\sqrt{c^2+4ty}+\sqrt{(c^2-4ty)_+}-2|c|\right)dy .
\end{aligned}
\tag{4}
$$

事实上，$\mathcal C(x)=\int_0^1 yL(y)\mathbf1_{\{|x|\le y\}}\,dy$。将 $D_{v^2}(zv)$ 分成两个差，先对每个指示函数之差的绝对值做 $y$ 积分，恰得 $|\mathcal C(zv)-\mathcal C(zv\pm v^2)|\ll\min(v^2,1)$。故可先对 $v$ 积分。

固定 $y>0$。$zv\le y$ 对应 $v\le y/z$，$z=0$ 时上端为无穷。$zv+v^2\le y$ 对应 $v\le a$，而 $|zv-v^2|\le y$ 对应 $v\le b$，其中
$$
a=\frac{\sqrt{z^2+4y}-z}{2},\qquad
b=\frac{\sqrt{z^2+4y}+z}{2}.
$$
最后这个区间在 $z^2>4y$ 时还要去掉 $(l,h)$，这里 $l,h=(z\mp\sqrt{z^2-4y})/2$。三个指示函数按 $2,-1,-1$ 合并，在零附近恰好抵消。对 $dv/v^2$ 积分得到
$$
-\frac{2z}{y}+\frac1a+\frac1b+
\frac{\sqrt{(z^2-4y)_+}}{y}.
$$
末项在需要挖去区间时就是 $1/l-1/h$。用 $ab=y$ 得 (4)。

<a id="sign"></a>

**第三步，证明变号唯一。** $k(0)>0$。对 $z>0$ 令 $y=z^2r$，
$$
k(z)=\frac{z^3}{4}\int_0^\infty L(z^2r)h(r)\,dr,\qquad
h(r)=\sqrt{1+4r}+\sqrt{(1-4r)_+}-2 .
\tag{5}
$$
在 $0<r\le1/4$，平方根的严格凹性给出 $h(r)<0$。此后 $h(r)=\sqrt{1+4r}-2$，故它在 $r=3/4$ 从负转正。因此 $z\ge2/\sqrt3$ 时 $k(z)<0$。

在 $0<y<1$ 上，$yL'(y)/L(y)$ 的两段分别为 $-3y/(2-3y)$ 和 $-(1+y)/(1-y)$，在 $y=1/2$ 处都为 $-3$，全程严格递减。因此 $0<z_1<z_2<2/\sqrt3$ 时，在分母为正处，
$$
\frac{L(z_2^2 r)}{L(z_1^2 r)}
$$
先严格递减，分子为零后保持零。将此比值与它在 $3/4$ 处的值比较。在 $h<0$ 处比值较大，在 $h>0$ 处比值较小，所以若 $k(z_1)\le0$，由 (5) 必有 $k(z_2)<0$。由连续性，$k$ 在正轴上只有一个零点，记为 $z_*$。

再将 $t=(c/z)^2$ 代入 $K(c)$，把 $p$ 在 $[0,2]$ 外补为零。对 $c>0$ 有
$$
K(c)=2c^3\int_0^\infty k(z)p(c^2/z^2)\frac{dz}{z^4}.
\tag{6}
$$
当 $c\ge\sqrt2\,z_*$ 时整个有效区间上 $k(z)\le0$，积分严格为负。若 $0<c_1<c_2<\sqrt2\,z_*$，在 $z>c_1/\sqrt2$ 上，比值 $p(c_2^2/z^2)/p(c_1^2/z^2)$ 非降。确实，$tp'(t)/p(t)$ 在 $0<t<1$ 等于一，在 $1<t<2$ 等于 $-t/(2-t)$，分段求导即可。此比值在 $z_*$ 处为正，而在 $(c_1/\sqrt2,c_2/\sqrt2)$ 上为零。在 (6) 中将比值换成它在 $z_*$ 处的值，会严格增大积分，因为 $k$ 在左侧为正、右侧为负。故一旦 $K(c_1)\le0$，就有 $K(c_2)<0$。结合 $K(0)>0$ 和连续性，得到所述唯一零点及其范围。

**第四步，尾部的两个系数。** 当 $c\to+\infty$ 时，(4) 第二式中括号内的表达式一致等于
$$
-4t^2 y^2 c^{-3}-20t^4 y^4 c^{-7}+O(c^{-11}).
$$
这是将两平方根按 $\pm4ty/c^2$ 展开后相加，奇次项恰好抵消。由分段积分或分部积分，
$$
\int_0^1 y^2 L(y)\,dy=\frac1{32},\qquad
\int_0^1 y^4 L(y)\,dy=\frac1{128},\qquad
\mathbb E_p t^a=\frac{2^{a+2}-2}{(a+1)(a+2)}\quad(a\ge0).
$$
代入 $\mathbb E_p t^2=7/6$、$\mathbb E_p t^4=31/15$，再用偶性即得 (2)。$\square$

<a id="window"></a>

## 二　积分方差有有限上限

令
$$
I(T)=\int_0^T G(t)\,dt,\qquad V(T)=\operatorname{Var}I(T).
$$
这里 $T$ 表示放大坐标中的窗长。每次只用有限区间上的高斯分布，各区间上的限制由同一个协方差核给出。

**定理 12.241（长窗口的积分方差）。** $V(T)$ 在 $T>0$ 上严格递增，且
$$
\boxed{\quad
V_\infty=\lim_{T\to\infty}V(T)=\frac{28+12\sqrt2}{49},\qquad
V(T)=V_\infty-\frac1{K(0)}
\left(\frac7{192T}+\frac{31}{5760T^5}+O(T^{-9})\right).
\quad}
\tag{7}
$$
因此长窗平均 $I(T)/T$ 的标准差与 $\sqrt{V_\infty}/T$ 渐近相等。

**证明。** 由平稳性，
$$
V(T)=\frac{2}{K(0)}\int_0^T(T-c)K(c)\,dc,\qquad
V'(T)=\frac{2}{K(0)}\int_0^T K(c)\,dc .
$$
若 $0<T\le c_*$，导数显然为正。若 $T>c_*$，把导数中的积分写成 $-\int_T^\infty K(c)\,dc$ 仍为正。用 (2) 的零面积和 (3) 给出的绝对一阶矩，可写成
$$
K(0)V(T)=
-\int_{\mathbb R}|c|K(c)\,dc
+2\int_T^\infty(c-T)K(c)\,dc .
\tag{8}
$$
第二项用 (2) 逐项积分即给出 (7) 的修正项。

计算第一项。在 (1) 中令 $x=cs$，再将平移量转移到 $|x|$ 上。由 $|x+r|+|x-r|-2|x|=2(r-|x|)_+$，得到
$$
\begin{aligned}
-\int_{\mathbb R}|c|K(c)\,dc
&=\frac12\mathbb E_p\int_{\mathbb R}\mathcal C(y)
     \int_0^\infty(ts^2-|y|)_+\frac{ds}{s^4}\,dy\\
&=\frac13\mathbb E_p[t^{3/2}]
       \int_{\mathbb R}\frac{\mathcal C(y)}{\sqrt{|y|}}\,dy .
\end{aligned}
\tag{9}
$$
第二行将 $s$ 从 $\sqrt{|y|/t}$ 积到无穷。代入
$$
\mathbb E_p[t^{3/2}]=\frac{8(4\sqrt2-1)}{35},\qquad
\int_{\mathbb R}\frac{\mathcal C(y)}{\sqrt{|y|}}\,dy
=\frac{32}{105}\left(1-\frac{\sqrt2}{4}\right)
$$
可知 (9) 为 $64(17\sqrt2-12)/11025$。其中第二个积分只需将 $\mathcal C$ 的两个截断三次幂分别缩放到 $[0,1]$，使用 $\int_0^1(1-y)^3y^{-1/2}dy=32/35$。最后除以 $K(0)$ 即得 (7)。$\square$

**相邻的两个长窗口。** 对 $i=0,1,\ldots$ 令 $I_i(T)=\int_{iT}^{(i+1)T}G(t)\,dt$。这些积分联合高斯，因为 Riemann 和联合高斯且由核的连续性在均方中收敛。由平稳性和方差的极化恒等式，对固定 $k\ge1$，
$$
\operatorname{Cov}(I_0(T),I_k(T))
=\frac{V((k+1)T)+V((k-1)T)-2V(kT)}2 .
$$
因此当 $T\to\infty$ 时，相邻两窗积分的相关系数趋于 $-1/2$，隔开至少一个整窗的两个积分趋于独立。这里用的是长窗口内的积分。[§12.78 式 (17)](3-12-interval-decorrelation.md#cubes)的 $-1/2$ 来自两个区间共用的端点，两个统计量的定义不同。

<a id="order"></a>

## 三　回到谱计数时先取哪个极限

在[定理 12.239](3-12-interval-process.md#process)的纯筛孔模型中，令
$$
I_X(T)=\int_0^T Y_X(t)\,dt
=\frac{1}{\sigma(X)\sqrt X}
  \int_X^{X+T\sqrt X} E_H(x)\,dx,
\qquad \sigma(X)^2=K(0)\sqrt X\log_2 X .
$$
固定 $T$，该定理及其后的整段平均矩估计给出 $I_X(T)$ 到 $I(T)$ 的分布、一阶矩和二阶矩收敛。于是
$$
\lim_{T\to\infty}\lim_{X\to\infty}
\operatorname{Var}_H I_X(T)=\frac{28+12\sqrt2}{49}.
\tag{10}
$$
同样，固定有限多个相邻窗口，先对各积分的线性组合作 $X\to\infty$ 的极限，再令 $T\to\infty$，就能得到上面的相邻积分结论。式 (10) 没有给出对任意增长窗长 $T=T(X)$ 的一致估计。若希望在单个算子上直接控制有限高度的积分，还要另作论证。

[§12.78　临界间距的相关核](3-12-interval-decorrelation.md#separation) · [§12.83　高斯过程](3-12-interval-process.md#process) · [§12.85　反馈规则下的面积](3-12-interval-area.md#area)
