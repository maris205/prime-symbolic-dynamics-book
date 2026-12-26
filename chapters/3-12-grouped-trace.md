# 第十二章 §12.149　当速度和角度来自同一张筛图

[分组规则](3-12-grouped-rule.md#bounded)用筛孔生成公共输入。速度也读取其中一些孔位。若先把全部速度固定，再把公共输入当成独立公平位，可能改变所研究的系统。下面只暂时截断速度中的大素数层，角度始终使用原来的公共串。

<a id="projection"></a>

## 一　以首个公共字检验实际谱

全节沿用[§12.61 的逐层常权模型](3-12-mixed-signal.md#labels)，固定实权 $|a_p|\le p^{-2}$、$|g|\le1$，包括 $g=0$。只计第一阶符号奇分量的正频率，含重数。取[§12.140 式 (1)](3-12-full-circle.md#projection)的实际谱和
$$
Z_R=e(-1/8)R^{-3/2}\sum_{n,l}w(\sqrt{x_{n,l}}/R)e(-\sqrt{x_{n,l}}),
\quad e(u)=\exp(2\pi iu),\quad q(v)=\sqrt v\,w(v),\quad J=\int q>0.
\tag{1}
$$
$w$ 非负光滑且支撑紧含于 $(1,\sqrt2)$，$x_{n,l}=\omega_{n,l}/\kappa$。以下期望沿 Haar 筛图取，给定 $H_3,H_5$。令 $D=2^d$，$W=(U_1,\ldots,U_d)$，$F=F(W)$ 为固定的零均值函数。记
$$
a_{n,h}=\mathbb E[F\cos(\pi h\beta_n)],\qquad
C_h^0=\lim_{N\to\infty}\frac1N\sum_{n\le N}a_{n,h}e(-n/(2h)).
\tag{2}
$$
这里的上标零表示未计入速度位移。若 $n$ 足够大，给定 $W$ 后首个角格号为 $j_n(W)$。用角格积分代替中点平均得
$$
a_{n,h}=\mathbb E\left[F D\int_{j_n(W)/D}^{(j_n(W)+1)/D}
                      \cos(\pi h v)\,dv\right]+O_{h,F,D}(1/M).
\tag{3}
$$

**定理 12.376（同源扰动界）。** 对[§12.148 第二节](3-12-grouped-rule.md#bounded)的规则，若 (2) 的极限均存在且只有有限个非零，则
$$
\limsup_{R\to\infty}
\left|\frac{\mathbb E[FZ_R]}{J}
           -2\sum_{h\ge1}e(1/(8h))C_h^0\right|
\le\mathbb E|F|\,\varepsilon_d ,
\tag{4}
$$
其中，记 $\Delta=0.000324$、$B=16D^2$，
$$
\varepsilon_d=\pi\Delta(1+\log B)+4\Delta+\frac{\pi}{4096B^2}.
\tag{5}
$$
特别地 $\varepsilon_2<0.008$，对所有 $d\ge1$ 有 $\varepsilon_d<0.006+0.0015d$。$g=0$ 时右端可直接取零。

**证明第一步，低段与尾部。** 固定大 $A$。按[§12.143 式 (6)](3-12-full-middle.md#vanish)取 $\alpha=1$，乘 $F$ 并取期望后，$n\le AR$ 的归一化和为
$$
\frac2R\sum_{h\ge1}\frac{e(1/(8h))}{h}
 \sum_{n\le AR}q(n/(hR))e(-n/(2h))\,
 \mathbb E\!\left[F\cos(\pi h\beta_n)e(-D_n/(4h))\right]+o_A(1).
\tag{6}
$$
这里 $m_n=2n-1/2+D_n+o(1)$ 是[§12.141 式 (1)](3-12-full-resonance.md#dyadic)的展开，$|D_n|\le\Delta$。固定 $A$ 时只有有界多个 $h$，速度展开中逐图趋零的余项可用有界收敛。

$n>AR$ 的部分按[§12.143 式 (7)](3-12-full-middle.md#vanish)每 $D$ 行一组。在每个完整组中暂把速度换成两倍组首行号。由给定 $W$ 后各行均匀铺满相应角格且整个组用遍所有格，共同速度时组和的条件期望与 $W$ 无关，乘 $F$ 平均即为零。按[引理 12.360 的尺度导数估计](3-12-full-circle.md#tail)，速度替换及边界代价为 $O_{D,F}(A^{-1/2})+o(1)$。此处只需未给定速度时的单行均匀。

若先把 (6) 的最后一个指数换成一，分部求和即得极限
$$
2\sum_{h\ge1}e(1/(8h)) C_h^0\int_0^{A/h}q(v)\,dv .
$$
为证明 (4)，还需使换掉的部分在 $A$ 增大时仍可求和。

<a id="cut"></a>

## 二　按谐波的阶数决定暂时保留多少素数

**证明第二步，剩余公共位仍然公平。** 对 $h\le B$，用 $|e(-D_n/(4h))-1|\le\pi\Delta/(2h)$ 即可。对于 $h>B$，取
$$
Q=4096h^2,\quad k=\left\lfloor\frac{\log_2 Q}{4}\right\rfloor,\quad
L=d\lceil k/d\rceil .
$$
此时 $L\ge d$，且 $2^L\le 2^{d-1}Q^{1/4}=4D\sqrt h$。把双边位移截到 $p\le Q$，记为 $D_n^{[Q]}$。由[§12.61 的双边谱比较与位移估计](3-12-mixed-signal.md#shift)，
$$
|D_n^{[Q]}|\le\Delta,\qquad
|D_n-D_n^{[Q]}|\le 2\sum_{p>Q}p^{-2}\le 2/Q .
\tag{7}
$$
最后一界用扰动范数估计。截层前后每个本征值离对应整数都小于 $0.44$，而 $2/Q<0.12$，因此最近的本征值确实有同一标号。

给定所有 $p\le Q$ 的孔以及前 $L$ 包全部候选孔位。第 $i>L$ 包的每个候选素数都严格大于 $2^{4i}>Q$，且预留族互不相交。由[公平取位](3-12-cross-fair.md#fair)，后续包仍独立公平。给定 $U_L$ 后取前缀异或并不改变这一性质。因此 $F,D_n^{[Q]}$ 已确定，角度却仍在一个长 $2^{-L}$ 的角格内均匀取中点。此处特意让 $L$ 落在组末。

固定 $h$ 再令 $n\to\infty$，上述角格内的余弦均值模至多 $2\cdot 2^L/(\pi h)+o_h(1)$。先用 (7) 去掉截断误差，再用角格积分，得到
$$
\begin{aligned}
\limsup_{n\to\infty}\left|
\mathbb E\left[F\cos(\pi h\beta_n)
       \big(e(-D_n/(4h))-1\big)\right]\right|
&\le \mathbb E|F|\left(\frac{\Delta 2^L}{h^2}+\frac{\pi}{hQ}\right)\\
&\le \mathbb E|F|\left(4D\Delta h^{-3/2}
                  +\frac{\pi}{4096h^3}\right).
\end{aligned}
\tag{8}
$$
对固定 $A$，(6) 每项的非负振幅求和后上极限不超过 $2J$。先逐项使用上述界，再以 $\sum_{h>B}h^{-3/2}\le 2/\sqrt B$ 和 $\sum_{h>B}h^{-3}\le1/(2B^2)$ 控制总和，得 (5)。令 $A\to\infty$，尾部消失，证毕。$\square$

<a id="count"></a>

## 三　从投影回到计数

**推论 12.377（条件期望的高度窗下界）。** 若 (4) 中有限和连同前面的二倍因子的模大于右端，令 $Y(X)=\mathcal N_H(\kappa X)$，则每个充分大的 $T$ 都满足
$$
\frac1T\int_T^{2T}|\mathbb E[FY(X)]|\,dX\gg_F T^{1/4},\qquad
\frac1T\int_T^{2T}\operatorname{Var}\!\left(\mathbb E[Y(X)\mid W]\right)dX
\gg_F \sqrt T .
\tag{9}
$$

**证明。** 取 $R=\sqrt T$。按[§12.141 的分部积分](3-12-full-resonance.md#count)，保留带符号期望至分部积分之后再取模，有
$$
|\mathbb E[FZ_R]|\ll T^{-5/4}\int_T^{2T}|\mathbb E[FY(X)]|\,dX .
$$
由 (4) 的严格间隔得第一式。以 $\mathbb EF=0$ 和条件期望的定义，$|\mathbb E[FY]|^2\le\mathbb E|F|^2\operatorname{Var}(\mathbb E[Y\mid W])$。再对高度使用 Cauchy–Schwarz 得第二式。$\square$

全方差公式说明 (9) 也给出总方差下界，故从 $Y$ 中减去任何确定主部都不能绕过这一均方障碍。结论沿筛图与高度取平均，不指定自然原点。

[§12.148　读位规则](3-12-grouped-rule.md#rule) · [§12.150　全零字](3-12-grouped-zero.md#anchor) · [§12.151　任意两位置换](3-12-grouped-all.md#certificate)
