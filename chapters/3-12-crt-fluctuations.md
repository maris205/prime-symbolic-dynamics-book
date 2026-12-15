# 第十二章 §12.38　谱计数的随机波动与局部概率界

[上一节](3-12-crt-counting.md#local)控制了每个单位频率窗中有多少条谱线。现在把窗口扩大到整个 $(0,T]$。一次选定所有筛轮余类，随后对同一个算子不断升高阈值 $T$。即使每个单位窗都符合局部计数上界，累积误差仍可能超过对数尺度。

<a id="variance"></a>

## 一　计数的方差来自哪些距离

沿用[成对速度](3-12-crt-coupling.md#speeds)。第 $n$ 对取 $d=2n-1$、$e=d+1$，记
$$
\begin{aligned}
v_n&=\frac{\sqrt{1+4\beta_n U_n}-1}{2},
&0<\beta_*\le\beta_n\le\tfrac14,\\
\frac1{s_{n,1}}&=\frac1d+\frac{v_n}{de},
&\frac1{s_{n,2}}&=\frac1e-\frac{v_n}{de}.
\end{aligned}
\tag{1}
$$
$\beta_n$ 是确定的，$U_n$ 独立且在 $[0,1]$ 上均匀。以下概率均指这些余类读数的联合分布。固定 $\varepsilon,c,B>0$。记 $X=T/(2\pi\sqrt\varepsilon)$、$r_k=\sqrt{k^2+c/\pi^2}$，$k$ 取正奇数。对速度 $s$，自由频率 $2\pi\sqrt\varepsilon\,s r_k$ 各计两次。令 $N^0(T)$ 为全部速度的自由计数，$N(T)$ 为在各反周期块 $4\varepsilon s^2(-\partial_y^2+c)$ 上加回势 $By$ 后的频率计数。二者都按重数计入第一阶符号奇分量。

**定理 12.123（方差阶与高斯极限）。** 令 $M_T=\mathbb E N^0(T)$，$V_T=\operatorname{Var}N^0(T)$，则
$$
V_T\asymp\sqrt T,\qquad
\operatorname{Var}N(T)\sim V_T,\qquad
\frac{N^0(T)-M_T}{\sqrt{V_T}}\Longrightarrow\mathcal N(0,1),
\quad
\frac{N(T)-M_T}{\sqrt{V_T}}\Longrightarrow\mathcal N(0,1).
\tag{2}
$$
标准差的量级是 $T^{1/4}$。这里中心取实际自由计数的期望，尚未估计它与两项渐近主式之差的精确阶。

**证明第一步，方差上界。** 写
$$
R(z)=\#\{k\ge1:k\ {\rm odd},\ r_k\le z\}
=\left\lfloor\frac{1+\sqrt{(z^2-c/\pi^2)_+}}2\right\rfloor,\qquad
Y_n=R(X/s_{n,1})+R(X/s_{n,2}),
\tag{3}
$$
其中 $x_+=\max(x,0)$。于是 $N^0(T)=2\sum_n Y_n$，各对独立，每个 $T$ 下只有有限对非零。由于 $R(z)=z/2+O_c(1)$ 且两速度的倒数和恒定，
$$
Y_n=\frac X2\left(\frac1d+\frac1e\right)+O_c(1).
$$
所以即使最前面几对的读数很大，每对减去自身均值后仍有统一常数界。

由 $0\le v_n\le1/4$ 得 $s_{n,1}\in[d-1/4,d]$，$s_{n,2}\in[e,e+2/3]$。当 $d>\sqrt X$，若 $Y_n$ 能随 $U_n$ 改变，必有某个 $X/r_k$ 落入这两个区间之一。这样的 $k$ 至多有 $O(\sqrt X)$ 个，每个阈值至多落入有界个区间。加上 $d\le\sqrt X$ 的部分，随机项总共只有 $O(\sqrt X)$ 对。独立性给出方差上界。

**第二步，找出足够多的相邻取值。** 由 $U_n=v_n(1+v_n)/\beta_n$，$v_n$ 的密度在其支撑上为 $(1+2v)/\beta_n$。各支撑都包含 $[0,v_*]$，其中 $v_*=(\sqrt{1+4\beta_*}-1)/2>0$，该段上密度至少为四。

取充分大的固定正整数 $D$，使 $(D+0.24)v_*/2>1$。只看
$$
D+0.24\ \le\ \eta_d=\frac X{d(d+1)}\ \le\ D+0.26 .
\tag{4}
$$
解这两个二次不等式，区间端点是 $\sqrt{X/(D+0.26)}+O(1)$ 与 $\sqrt{X/(D+0.24)}+O(1)$。故其中有 $\asymp\sqrt X$ 个连续排列的奇数 $d$，全部满足 $d\asymp\sqrt X$。

在 (3) 中的两个取整符号内，分别取出主项
$$
a_d(v)=\frac{1+X/d+\eta_d v}{2},\qquad
b_d(v)=\frac{1+X/e-\eta_d v}{2}
\tag{5}
$$
各自余下的修正为 $O_c(X^{-1/2})$。这里 $v=v_n$，误差由 $X/s_{n,j}\asymp\sqrt X$ 和根式有理化得到，对 (4) 中的全部 $d,v$ 一致。两主项相加与 $v$ 无关，记其和为 $S_d$。相邻的两个奇数满足
$$
S_{d+2}-S_d=-\frac{X}{d(d+2)}-\frac{X}{(d+1)(d+3)}
=-2\eta_d+O(X^{-1/2}).
$$
由 (4)，这个差与某个半整数的距离最终小于 $0.04$。若 $\{S_d\}$ 和 $\{S_{d+2}\}$ 都在 $[0.2,0.8]$ 外，两者模一之差到最近整数的距离至多为 $0.4$，矛盾。把相邻奇数两两分组，得到至少常数倍 $\sqrt X$ 个满足 $\{S_d\}\in[0.2,0.8]$ 的 $d$。

固定其中一个 $d$。当 $v$ 遍历 $[0,v_*]$，$a_d(v)$ 扫过的区间长于一。因此事件
$$
\{a_d(v)\}\in[0.05,0.10],\qquad
\{a_d(v)\}\in[0.90,0.95]
$$
各自的概率至少为 $\delta=4\cdot0.05\cdot 2/(D+0.26)>0$，这里花括号表示小数部分。在两种事件上，$a_d,b_d$ 距整数均至少 $0.05$，故充分大的 $X$ 下取整不受根式修正影响。第一种事件给出 $Y_n=\lfloor S_d\rfloor$，第二种给出 $Y_n=\lfloor S_d\rfloor-1$。用独立副本 $Y'_n$ 计算 $\operatorname{Var}Y_n=\mathbb E(Y_n-Y'_n)^2/2\ge\delta^2$，即得方差下界。

**第三步，自由计数的极限分布。** 令 $Z_n=2(Y_n-\mathbb E Y_n)$。各 $Z_n$ 一致有界，且 $\sum_n\mathbb E Z_n^2=V_T$。对固定实数 $t$，逐项展开特征函数，
$$
\mathbb E e^{itZ_n/\sqrt{V_T}}
=1-\frac{t^2\mathbb E Z_n^2}{2V_T}
+O_{c,t}\!\left(\frac{\mathbb E Z_n^2}{V_T^{3/2}}\right).
$$
将各项取对数后求和得到 $-t^2/2+O_{c,t}(V_T^{-1/2})$。由独立性，总和标准化后的特征函数趋于 $e^{-t^2/2}$。对光滑紧支撑测试函数作 Fourier 反演并用支配收敛即得积分收敛。标准化后二阶矩为一，对区间外的尾部用切比雪夫不等式控制，再由光滑逼近得到分布收敛。

**第四步，加回有界势。** 由逐块极小极大原理，$T^2>B$ 时
$$
0\le N^0(T)-N(T)\le W_T=N^0(T)-N^0(\sqrt{T^2-B}).
\tag{6}
$$
这个窄窗的长度是 $O_B(T^{-1})$。两速度对 $v$ 的导数绝对值为 $s^2/(de)$，由支撑界得其统一正下界。$v$ 的密度有统一上界，各速度的支撑区间重叠次数有界，故所有速度的密度之和有统一上界。固定 $k$，命中窄窗的速度区间长为 $O_{\varepsilon,B}(1/(Tr_k))$。又因速度有正下界，只需考虑 $k=O_\varepsilon(T)$。求和得
$$
\mathbb E W_T=O((\log T)/T),\qquad
\mathbb E W_T^2=O((\log T)/T).
\tag{7}
$$
第二式利用 $W_T$ 由独立对相加，每对在窄窗内至多贡献常数条线。这可由 $r_{k+2}-r_k$ 有严格正下界看出。因此各对的方差之和至多为常数乘总期望，另加总期望的平方即可。由 (6)–(7)，两种计数之差在二次均值下趋于零，标准差之差也趋于零。结合前三步即得 (2)。$\square$

<a id="smallball"></a>

## 二　落入指定区间的概率

总计数的均值可能有系统性的偏移。要和一个给定的零点公式比较，可以把区间中心完全放开，直接估计最有利的命中概率。

**定理 12.124（反集中界）。** 对 $A=N^0$ 或 $A=N$，任意 $h\ge0$ 均有
$$
\sup_{x\in\mathbb R}\Pr\{A(T)\in[x,x+h]\}
\ll (1+h)\,T^{-1/4}.
\tag{8}
$$
隐常数可依赖固定模型参数，与区间位置和长度无关。

**证明。** 对第二步找到的每个 $Y_n$，用相邻两整数的概率下界及独立副本得
$$
1-\big|\mathbb E e^{itY_n}\big|^2
=\mathbb E[1-\cos(t(Y_n-Y'_n))]
\ge4\delta^2\sin^2(t/2).
$$
这些块有至少常数倍的 $\sqrt T$ 个，其他块的特征函数模至多为一。故 $\sum_n Y_n$ 的特征函数模至多为 $\exp(-a\sqrt T\sin^2(t/2))$，其中 $a>0$。对任一整数 $j$，由整数指数在 $[-\pi,\pi]$ 上的正交性，
$$
\Pr\Big\{\sum_n Y_n=j\Big\}
\le\frac1{2\pi}\int_{-\pi}^\pi\exp(-a\sqrt T\sin^2(t/2))\,dt
\ll T^{-1/4}.
$$
最后用 $\sin(|t|/2)\ge |t|/\pi$。自由计数是该整数和的两倍，长度 $h$ 的区间内至多有 $1+\lfloor h/2\rfloor$ 个偶数。加回势后只需再加 $\Pr(W_T\ge1)\le\mathbb E W_T$，由 (7) 可吸收入右端。$\square$

<a id="exclude"></a>

## 三　几何阈值上的排除

**推论 12.125（两项主式与对数余项）。** 固定 $q>1$，令 $T_m=q^m$。对任意预先给定的确定函数 $G$，几乎处处有
$$
\lim_{m\to\infty}\frac{|N(T_m)-G(T_m)|}{\log T_m}=+\infty .
\tag{9}
$$
特别地，取 $\varepsilon=1$ 并用[两项计数公式的校准值](3-12-return-counting.md#count) $c=c_*$，该模型的第一阶奇频率按重数几乎必然无法给出黎曼零点的正纵坐标。

**证明。** 对每个固定正整数 $L$，由 (8)，
$$
\sum_{m\ge1}\Pr\{|N(T_m)-G(T_m)|\le L\log T_m\}
\ll_L\sum_{m\ge1}(1+m)q^{-m/4}<\infty .
$$
从任意下标起对事件取并，概率至多是相应级数的尾和，故几乎处处只会命中有限次。对所有正整数 $L$ 取可数交得到 (9)。整个证明在同一组 $U_n$ 上进行，不要求不同 $m$ 的计数独立。式 (7) 甚至给出 $N(T_m)=N^0(T_m)$ 几乎处处最终成立。

现在取 $G(T)=T(\log(T/(2\pi))-1)/(2\pi)$。由 Riemann–von Mangoldt 公式，零点计数与此式的差为 $O(\log T)$，见 [Hasanalizade、Shen 与 Wong，式 (1.5)](https://www-math.nsysu.edu.tw/~pjwong/stuff/CountingRiemannZeros.pdf#page=3)。这和 (9) 矛盾。$\square$

对[§12.37 的只改导数模型及距离跳跃模型](3-12-crt-counting.md#principal)，同一几何阈值排除也成立。由有界频率位移和典型单位窗界，两者与 $N(T)$ 的差至多为 $O_\omega(\log T)$。这个误差不改变 (9) 的发散结论。

这里的概率一事件允许依赖预先给定的 $G$、$q$ 和模型参数。结论针对独立的成对速度分布，未排除零测集中的特殊余类序列。局部条件控制单个短窗，(9) 还要求研究不同频率窗之间累积误差的抵消。若要进一步检验确定性的筛轮耦合，需要查明它是否仍有 (4) 中那么多相互独立的计数变化。

[§12.36　跨距离耦合](3-12-crt-coupling.md#speeds) · [§12.37　单位窗计数](3-12-crt-counting.md#local) · [§12.39　翻号与四分之一圈](3-12-crt-doublets.md#doublets) · [§11.14　分段积分复算](3-11-crt-coupling.md#variance)
