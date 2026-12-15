# 第十二章 §12.44　全部素数层模型中，高层筛孔贡献多少方差

<a id="asymptotic"></a>

在[§12.42 的模型](3-12-shared-full.md#full)中，每行读全部奇素数。揭开 $q\le Y=T^2$ 的孔位，记所得信息为 $\mathcal F_Y$。本节计算**剩余条件方差的期望**。只看此前全部未中的行已能得到下界。要算出首项，曾经命中过的行也要计入。

沿用[自由计数](3-12-shared-hole.md#coding) $N^0(T)=\sum_n f_{n,T}(U_n)$ 和加回 $By$ 的计数 $N(T)$。记
$$
X=\frac{T}{2\pi\sqrt\varepsilon},\quad
p=\prod_{3\le q\le Y}(1-2/q)\asymp(\log T)^{-2},\quad
W=\sqrt X,\quad \mathcal L=\sqrt{Xp},\quad R=\log T .
$$
下文 $q$ 只取奇素数。给定有限命中集 $S$，从左到右按素数次序编码，在 $S$ 上取右段，其余取左段。过了最后一次命中，左端点 $u_S$ 不再改变，$u_\varnothing=0$。若 $S\subseteq\{q\le Y\}$，其前缀区间及单行概率为
$$
I_S=[u_S,u_S+\ell_S],\qquad
\ell_S=pw_S,\qquad w_S=\prod_{q\in S}\frac2{q-2}.
\tag{1}
$$
同一行内各层独立，故概率恰等于区间长度。以下会用到
$$
\sum_{S\ \text{ 有限}}w_S^{3/2}
=\prod_{q\ge3}\left(1+\left(\frac2{q-2}\right)^{3/2}\right)<\infty .
\tag{2}
$$

## 一　两支取整相位怎样平均

令 $d=2n-1$、$e=d+1$、$\eta=X/(de)$，
$$
v(b,u)=\frac{\sqrt{1+4bu}-1}2,\qquad
F_1=\frac{1+X/d+\eta v(b,u)}2,\qquad
F_2=\frac{1+X/e-\eta v(b,u)}2 .
\tag{3}
$$
实际取 $b=\beta_n$，由[§12.36 式 (1)–(3)](3-12-crt-coupling.md#triples)中的两种三点形状决定。定义辅助随机变量 $\beta$，在该公式每个素数处用独立均匀余类 $D_q$ 代替 $d\bmod q$，两种形状共用该余类。这是对**距离**的平均，与抽取环境筛孔分开。对 $q\ge5$，只有
$$
d\equiv 0,-1,-1/2\pmod q
\tag{4}
$$
才可能改变通常的三余类因子。这时因子的对数为 $O(1/q)$，其余为 $O(1/q^2)$。随机对数的绝对值期望可和。模三单独保留，故两积几乎处处存在，仍有 $1/16\le\beta\le1/4$。

**引理 12.142（单相位的短弧界与双相位的极限）。** 对 $W/R^4\le D\le WR^4$、任意 $u\in[0,1]$ 和 $j=1,2$，有
$$
\#\{D\le d<2D:\ \|F_j(d,\beta_n,u)\|\le\delta\}
\ll D(\delta+R^{-12})\qquad(\delta\ge0).
\tag{5}
$$
这里只数奇数，$\|\cdot\|$ 为到整数的距离。固定 $0<a<b_0<\infty$ 与 $u$，在 $a\mathcal L\le d\le b_0\mathcal L$ 上取均匀奇数，则
$$
(d/\mathcal L,\beta_n,\{F_1\},\{F_2\})
\ \Longrightarrow\ (\mathcal U_{[a,b_0]},\beta,\mathcal U_1,\mathcal U_2),
\tag{6}
$$
右边四项独立，后两项为单位区间均匀变量。

**证明。** 先给出处理 $\beta_n$ 的办法。把两积截到 $Z=R^{60}$，写为 $\beta_{n,Z}$。由 (4)，其后例外素数都整除 $d(d+1)(2d+1)$，至多有 $O(R)$ 个。对数尾和为 $O(R/Z)$。因 $s\mapsto s/(4(1+s))$ 对 $\log s$ 的导数有界，零因子又已保留，截断误差一致为 $O(R/Z)$。随机截断 $\beta_Z$ 则几乎处处趋于 $\beta$。

固定模三的类。对其余 $q\le Z$，以 (4) 的三种余类作例外标签，无标签时用通常因子。任意绝对值不超过一的函数 $G(d,\beta_{n,Z})$ 可按出现的标签展开。对相容标签集 $J$，系数为
$$
\sum_{K\subseteq J}(-1)^{|J|-|K|}G(d,b_K),
$$
其中 $b_K$ 是只保留 $K$ 中例外标签时的截断权重。乘上 $J$ 全部出现的指示函数后求和，即由容斥还原原函数。每项只需在一条算术级数上求和。

只保留 $|J|\le m=\lceil\log R\rceil$。若实际出现 $r\ge k=m+1$ 个标签，截断误差至多 $2\cdot3^k\binom rk$，因为 $\binom ri\le\binom rk\binom ki$ 对 $i<k$ 成立。其余行误差为零。在上述长度 $\asymp D$ 的区间上，按中国剩余定理计数，
$$
\operatorname{Avg}\binom rk
\ll \frac{(\sum_{5\le q\le Z}3/q)^k}{k!}+\frac{(3Z)^k}{D}.
$$
独立余类平均可去掉末项。对[初等素数计数上界](3-12-shared-hole.md#comparison)分部求和，得素数倒数和为 $O(\log\log Z)$。因此乘上 $3^k$ 后两项仍比任意固定的 $R^{-A}$ 小。保留项拆成单个 $G(d,b_K)$ 后，项数与级数步长均为 $T^{o(1)}$，因为 $(6Z)^{m+1}=T^{o(1)}$。

写 $\mathrm e(x)=\exp(2\pi i x)$。对 $1\le h\le R^{12}$ 的 $\mathrm e(hF_j)$，换成截断权重的误差为 $O(hR^8R/Z)$。展开后固定权重，相位关于 $d$ 的二阶导数绝对值 $\asymp hX/D^3$。用[§12.42 的二阶导数估计](3-12-shared-full.md#survivors)，每条级数的和为 $O(T^{1/4+o(1)})$，因为步长 $l$ 使二阶导数乘 $l^2$，而 $l=T^{o(1)}$。因此各频率的平均均为 $o(R^{-12})$。令 $H=\lfloor R^{12}\rfloor$。核 $|H^{-1}\sum_{h=0}^{H-1}\mathrm e(hx)|^2$ 在 $\|x\|\le1/(2H)$ 上有正常数下界，任意平移后的平均为 $O(1/H)$。用 $O(1+H\delta)$ 段覆盖即得 (5)。

对 (6)，在任意固定子区间内检验 $g(\beta_n)\mathrm e(h_1F_1+h_2F_2)$，其中 $g$ 连续、$h_j$ 为固定整数。由一致连续性及前述相位误差界，换成截断权重只产生 $o(1)$ 误差。若 $h_1+h_2\ne0$，二阶导数的主项来自 $(h_1+h_2)X/(2d)$，同上得到平均趋零。若 $h_1=-h_2=h$，相位恰为
$$
h(F_1-F_2)=\frac{hX}{2d(d+1)}\sqrt{1+4bu}.
$$
固定截断权重后，指数函数在该段的总变差为 $O_h(1+1/p)$。每条级数的和可换成积分除以步长，误差至多常数乘一加总变差，逐个步长区间比较即可。所有误差合计 $T^{o(1)}=o(\mathcal L)$。按级数密度合回积分，相当于先对独立余类取平均，因为每组标签的密度正是其概率乘奇数密度 $1/2$。前述截断误差界在此平均下也成立。令 $t=d/\mathcal L$，若 $h\ne0$，相位关于 $t$ 的导数单调且绝对值 $\gg_h1/p$，分部积分给出一致的 $O_h(p)$ 界。若 $h=0$，只剩 $\mathbb E g(\beta_Z)\to\mathbb E g(\beta)$。由三角多项式逼近即得 (6)。$\square$

## 二　所有前缀共用的上界

**引理 12.143（区间内能改变计数的行数）。** 对任意长度 $\ell$ 的区间 $I\subset[0,1]$，$f_{n,T}$ 在 $I$ 上非常值的行数至多为
$$
O(W\sqrt\ell+WR^{-4}).
\tag{7}
$$
其中 $d>b_0\mathcal L$ 的部分至多为 $O(X\ell/(b_0\mathcal L)+WR^{-4})$。

**证明。** $d<W/R^4$ 直接计数。若 $d>WR^4$，有变化就有某个 $X/r_k$ 落在该行速度范围内，由[速度界](3-12-crt-coupling.md#speeds)只需 $k\ll W/R^4$，每个 $k$ 涉及有界多行。中间分二倍区间 $d\asymp D$。按[取整公式](3-12-crt-fluctuations.md#variance)，根式造成的相位修正为 $O_c(D/X)$。若发生变化，至少一支在 $I$ 左端的主相位距整数 $\ll X\ell/D^2+D/X$。由 (5)，该段行数
$$
\ll\min(D,X\ell/D)+D^2/X+DR^{-12}.
$$
后两项求和为 $O(WR^{-4})$，首项在 $D=\sqrt{X\ell}$ 两侧分别作几何求和。若只计 $d>b_0\mathcal L$，保留 $X\ell/D$ 作界即可。$\square$

## 三　首项常数

**定理 12.144（高层平均条件方差）。** 对 $A=N^0$ 和 $A=N$ 均有
$$
\boxed{\quad
\mathbb E\operatorname{Var}(A(T)\mid\mathcal F_Y)
\sim C\,\sqrt X\,p^{3/2}\asymp\frac{\sqrt T}{\log^3T}.\quad}
\tag{8}
$$
令 $\Phi(x)=\{x\}(1-\{x\})$，则
$$
C=\frac{8\sqrt2}{15}
\left(\int_0^\infty\Phi(t^{-2})\,dt\right)
\sum_{S\ \text{ 有限}} w_S^{3/2}
\mathbb E\sqrt{\frac{\beta}{\sqrt{1+4\beta u_S}}}.
\tag{9}
$$
被积函数在无穷远为 $O(t^{-2})$，在零附近有界。由 (2) 及空集项，$0<C<\infty$。

**证明。** 先处理自由计数。由[§12.42 的两行比较](3-12-shared-full.md#anti)，有 $O(W)$ 个活跃行，各行振幅有界，给定前缀后每两行相对独立尾段的总变差为 $O(1/Y)$。所以全部条件协方差的总误差为 $O(W^2/Y)$。令 $z$ 在 $[0,1]$ 上均匀。按单行前缀概率求期望，得到
$$
\mathbb E\operatorname{Var}(N^0(T)\mid\mathcal F_Y)
=\sum_{S\subseteq\{q\le Y\}}pw_S
\sum_n\operatorname{Var}_z f_{n,T}(u_S+pw_S z)+O(T^{-1}).
\tag{10}
$$
由 (7)，除以 $\mathcal L p$ 后，任意一批前缀的贡献至多为常数乘该批的 $\sum w_S^{3/2}$ 加 $O(R^{-1})$，余项用了 $\sum_S\ell_S=1$。故由 (2) 只需对固定 $S$ 求极限。此时可先限于 $a\mathcal L\le d\le b_0\mathcal L$，两端归一化误差合计 $O_S(a+b_0^{-1}+R^{-1})$。

在这段中令 $t=d/\mathcal L$，$x,y$ 为 (3) 在 $u_S$ 处的两个小数部分。由 Taylor 展开和根式修正界，除去与 $z$ 无关的整数后，行计数为
$$
2\left(\lfloor x+\lambda z+o(1)\rfloor+\lfloor y-\lambda z+o(1)\rfloor\right),
\qquad \lambda=\frac{w_S\,\partial_u v(\beta_n,u_S)}{2t^2}.
$$
误差一致趋零，因为 $p\eta=t^{-2}+O_a(1/\mathcal L)$，$\eta p^2=O_a(p)$。取独立副本 $z'$，把方差写成差的平方期望的一半。用 (6) 并附加独立的 $z,z'$ 即可去掉误差取极限。事实上差一致有界，取整间断面在极限分布下为零测集，先删去其任意小邻域再让邻域收缩即可。

固定 $t,\beta,z,z'$，用 $\lambda=w_S\partial_u v(\beta,u_S)/(2t^2)$，对均匀 $x$，第一支取整差的均值为 $\lambda(z-z')$，方差为 $\Phi(\lambda|z-z'|)$，因为差只取相邻两个整数。第二支均值相反，方差相同，两者对 $x,y$ 独立。计入重数二及副本公式的 $1/2$，得到 $4\Phi(\lambda|z-z'|)$。再计奇数密度 $1/2$，令 $a\downarrow0,b_0\uparrow\infty$，固定 $S$ 在 (10) 中除以 $\mathcal L p$ 后的极限为
$$
2w_S\int_0^\infty
\mathbb E_{\beta,z,z'}\Phi\left(
\frac{w_S\,\partial_u v(\beta,u_S)|z-z'|}{2t^2}
\right)\,dt .
$$
用 $\int_0^\infty\Phi(K/t^2)\,dt=\sqrt K\int_0^\infty\Phi(t^{-2})\,dt$ 和
$\mathbb E\sqrt{|z-z'|}=2\int_0^1(1-r)\sqrt r\,dr=8/15$，求和恰得 (9)。

最后，(8) 左端的平方根是 $A(T)-\mathbb E[A(T)\mid\mathcal F_Y]$ 的 $L^2$ 范数。正交投影的余项算子为压缩，由[§12.40 式 (12)](3-12-shared-hole.md#comparison)，两种计数的该范数之差至多 $\|N-N^0\|_2\ll((\log T)/\sqrt T)^{1/2}$。因此加回 $By$ 不改变首项。$\square$

全方差公式现在给出
$$
\operatorname{Var}A(T)
=\operatorname{Var}\mathbb E[A(T)\mid\mathcal F_Y]
+(C+o(1))\sqrt X\,p^{3/2}.
$$
尚待估计的是第一项，即不同早期筛孔配置之间的条件均值波动。式 (8) 给出了总方差的下界，也确定了高层贡献的精确尺度。它没有给出逐个前缀配置的渐近等价式。

<a id="integral"></a>

## 四　把取整贡献和算术贡献分开

**推论 12.145（取整核的积分）。** 式 (9) 中与三点权重及筛孔编码无关的积分有闭式
$$
\boxed{\quad
\int_0^\infty\Phi(t^{-2})\,dt
=\frac23\sum_{m=0}^\infty(\sqrt{m+1}-\sqrt m)^3
=\frac{\zeta(3/2)}{\pi}.
\quad}
\tag{11}
$$

**证明。** 在 $m\le t^{-2}\le m+1$ 上令 $s=1/t$。该段积分为
$$
\int_{\sqrt m}^{\sqrt{m+1}}
\left(2m+1-s^2-\frac{m(m+1)}{s^2}\right)\,ds
=\frac23(\sqrt{m+1}-\sqrt m)^3 ,
$$
$m=0$ 时最后一项恒取零。另一种算法从周期函数 $\Phi$ 出发。在 $[0,1]$ 上对 $x(1-x)$ 分部积分两次，余弦系数为 $-1/(\pi^2 j^2)$，正弦系数为零。级数绝对收敛，在零点代值定出常数项，得到
$$
\Phi(x)=\sum_{j\ge1}\frac{1-\cos(2\pi jx)}{\pi^2 j^2}.
$$
各项非负，故可逐项积分。对第 $j$ 项先令 $u=2\pi j/t^2$，再利用
$$
\int_0^\infty\frac{1-\cos u}{u^{3/2}}\,du
=\frac2{\sqrt\pi}\int_0^\infty
s^{1/2}\left(\frac1s-\frac{s}{1+s^2}\right)\,ds
=\sqrt{2\pi}.
$$
第一步由 $u^{-3/2}=(2/\sqrt\pi)\int_0^\infty s^{1/2}e^{-su}\,ds$ 和非负积分换序得到。最后令 $s=x^2$，用 $\int_0^\infty dx/(1+x^4)=\pi/(2\sqrt2)$。此值可将原积分与 $x\mapsto1/x$ 后的积分相加，再换元 $y=x-1/x$ 直接算出。故 $\int_0^\infty(1-\cos(2\pi j/t^2))\,dt=\pi\sqrt j$，求和得 (11)。$\square$

这里 $\zeta(3/2)=\sum_{j\ge1}j^{-3/2}$ 只来自取整函数的 Fourier 系数和相位随距离按平方反比变化的规律。同一个积分也会出现在不带素数权重的相同取整问题中。模型的算术信息仍在式 (9) 的 $w_S,u_S$ 与 $\beta$ 的分布里。不能由这个常数推断算子的谱点与 $\zeta$ 的零点对应。

[§12.45](3-12-origin-code.md#mean)把平均的方向从起点改为距离。[§12.46](3-12-origin-count.md#width)将同一个区间长度的 $3/2$ 次矩用于固定环境的累计计数上界。

[§11.15　两种级数的复算](3-11-shared-holes.md#survivors) · [§12.40　逐层方差公式](3-12-shared-hole.md#variance) · [§12.42　典型配置上的局部极限](3-12-shared-full.md#anti)
