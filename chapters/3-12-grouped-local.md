# 第十二章 §12.152　每个位置都可以换表时的高度检验

[上一节的有限证书](3-12-grouped-all.md#certificate)需要首层选表具有周期。现在允许每个对齐的 $D$ 行段独立指定任意置换。为此改变概率条件。以下固定速度及全部选表规则后，要求公共串仍为独立公平位。这在 $g=0$ 且只按位置和已给定的小筛轮选表时成立，也适用于固定速度后另供独立公共串的对照。不把这个条件代入一般的同源模型。

<a id="local"></a>

## 一　联合观察首个公共字

沿用[命题 12.375](3-12-grouped-rule.md#bounded)，$D=2^d$，$W$ 为第一个公共字。用 $\mathcal H$ 表示 $D$ 个输入字上的复值零均值函数，范数为均匀测度下的二范数。对 $n\ge D$ 令 $j_n(w)$ 为给定 $W=w$ 后的角格号，$I_{n,w}=[j_n(w)/D,(j_n(w)+1)/D)$。记
$$
\begin{aligned}
L(y)&=2\sqrt{(y^2-\nu^2)_+},\qquad b_n=T/m_n,\\
V_n(y)(w)&=D\int_{I_{n,w}}\big[G(L(y),v)-L(y)\big]\,dv,\\
P_T(t)&=\sum_{n\ge D} V_n(b_nt).
\end{aligned}
\tag{1}
$$
每行的格号随 $w$ 遍历全部角格，因此 $V_n(y)\in\mathcal H$。对齐的 $D$ 行段还有另一种遍历，每个固定 $w$ 下恰好使用全部角格，故
$$
\sum_{n\in I} V_n(y)=0
\qquad (I\text{ 为完整的对齐 }D\text{ 行段}).
\tag{2}
$$

**引理 12.382（整组抵消与谐波大小）。** 对实际计数 $Y$ 或参考计数，在 $1\le t\le2$ 上一致有
$$
\mathbb E[Y(Tt)\mid W]-\mathbb EY(Tt)
=P_T(t)+O_D(\log T)
\tag{3}
$$
作为 $\mathcal H$ 中的等式。写 $z=\sqrt{(y^2-\nu^2)_+}$，在 $V_n$ 的展开中，$e(hz)$ 对应的向量系数为
$$
v_{n,h}(w)=\frac{D}{\pi i h}\int_{I_{n,w}}\cos(\pi h v)\,dv ,
\quad h\ne0.
\tag{4}
$$
它的范数与行号和置换无关，等于
$$
a_h=
\begin{cases}
0,& D\mid h,\\
\displaystyle\frac{\sqrt2D}{\pi^2h^2}\left|\sin\frac{\pi h}{2D}\right|,&D\nmid h .
\end{cases}
\tag{5}
$$

**证明。** 对参考计数，给定公共字后每行在所属角格内均匀使用中点。由[单组取整](3-12-deterministic-wheel.md#round)，每行的中点误差至多 $D/M$。小于 $D$ 的行只有有限条，每行减去均值后波动至多一。实际计数与参考计数的差，先对全部输入取绝对值平均，由[引理 12.371](3-12-full-first.md#wave)的平移夹逼为 $O(\log T)$。给定一个概率 $1/D$ 的字，界至多放大 $D$ 倍，得 (3)。

对[§12.139 式 (3)](3-12-full-block.md#band)作角格平均即得 (4)，可先取 Fejér 平均，积分后的系数为 $O_D(h^{-2})$，连续三角波的级数绝对收敛。积分给出因子 $2\sin(\pi h/(2D))/(\pi h)$ 乘 $\cos(\pi h(j+1/2)/D)$。若 $D\nmid h$，余弦在格中点上的平方平均为 $1/2$。若 $D\mid h$，正弦因子或全部余弦为零。得到 (5)。$\square$

<a id="tail"></a>

## 二　尾部不需要单独的一位反号

令 $\mathcal L_\lambda$ 逐坐标使用[§12.146 的高度权](3-12-full-first.md#tail)。取 $N=D\lfloor T^{4/5}/D\rfloor-1$，以 $P_{T,H}$ 表示 $D\le n\le N$ 且 $1\le |h|\le H$ 的截断。下文假设 $m_n$ 递增，$m_n=2n+O(1)$，充分大时相邻速度之差有正下界。

**引理 12.383（向量尾界与频率分离）。** 若 $\lambda\asymp_A\sqrt T$，则
$$
\|\mathcal L_\lambda(P_T-P_{T,H})\|_{\mathcal H}
\le C_D/H+o_{A,D}(1),
\tag{6}
$$
其中 $C_D$ 与 $A$ 和置换表无关。取固定正整数 $q$，$a_q>0$，并记
$$
J_T=\{j:\sqrt T/A\le j<2\sqrt T/A\},\qquad
\lambda_j=qT/m_j .
$$
设某些 $j\in J_T$ 对 $1\le h\le H$ 中的一组阶数 $\mathcal B$ 满足
$$
|q m_n-hm_j|\ge\eta>0
\quad\text{只要}\quad hb_n\in[\lambda_j/2,2\lambda_j].
\tag{7}
$$
若 $H\ge q$，$q\notin\mathcal B$，则对这些行，
$$
\|\mathcal L_{\lambda_j}(P_T)\|_{\mathcal H}
\ge a_q-\!\!\sum_{\substack{1\le h\le H\\h\notin\mathcal B,\ h\ne q}}
 a_h-C_D/H-O_{D,H,q,\eta}(A^{-4})-o_{A,D,H,q}(1).
\tag{8}
$$

**证明。** 对 (6)，将[引理 12.372 式 (6)](3-12-full-first.md#tail)的相邻对换成整段。对足够大的行号，段内各行的投影都可减去将 $b_n$ 换成段首尺度后的投影，因为由 (2) 它们合计为零，对每个谐波也如此。具体地，写 $K_n(b)=\mathcal L_\lambda(V_n(b\,\cdot))$，一段的模至多为
$$
D\int_{b_{\rm end}}^{b_{\rm start}}
\max_{n\in I}\|\partial_{\log b}K_n(b)\|_{\mathcal H}\,\frac{db}{b}.
$$
各段积分区间的内部不相交。对于 $n>N$，$V_n$ 仅从 $D$ 个连续分段线性函数与 $L(y)$ 的复合中排列坐标，故尺度导数估计在有限族上一致。与引理 12.372 第二步相同，紧尺度用可积导数的紧性，大尺度至 $O(T^{1/5})$ 用斜率总变差 $O_D(b^2)$，得 $o_{A,D}(1)$。

对 $n\le N$ 的高次谐波，用 (4) 的固定向量乘同一标量振荡积分。引理 12.372 第三步给出每阶远区 $O(\log T/\lambda)$，近区 $O(1+h^2/\lambda)$ 且只在 $h\ll\lambda T^{-1/5}$ 时存在。乘上 $D a_h\ll_D h^{-2}$ 求和即得 (6)。

对 (8)，固定 $H$ 后负频率和远区按[定理 12.373 的分离计算](3-12-full-energy.md#main)总计 $o(1)$。近区同一阶 $h$ 的相邻频率至少相距常数倍的 $A^2$，常数可依赖 $h,q$。除最近项外，按距离排序分部积分两次得总计 $O_{H,q,D}(A^{-4})$。若 $h\in\mathcal B$，最近项也因
$$
|hb_n-\lambda_j|=\frac{T|hm_j-qm_n|}{m_nm_j}\gg_{h,q}\eta A^2
$$
而可略去。其余每阶至多付出 $a_h$。当 $h=q$ 时保留 $n=j$，积分因子趋于一，范数趋于 $a_q$。用反三角不等式即得 (8)。$\square$

若先选大 $H$ 再选大 $A$，能让 (8) 在正比例的 $j$ 上有固定正下界，则
$$
\frac1T\int_T^{2T}\operatorname{Var}(\mathbb E[Y(X)\mid W])\,dX\gg \sqrt T .
\tag{9}
$$
事实上对 $\mathcal H$ 的每个正交坐标应用[§12.147 式 (5)](3-12-full-energy.md#main)的 Gram 矩阵估计再求和，得到 $\|P_T\|_{L^2(\psi;\mathcal H)}^2\gg |J_T|$。最后用 (3) 吸收 $O_D(\log T)$ 误差。整个分离步骤在参考波上完成，无须将每个频率的微小读数单独传到实际谱。

[§12.151　周期选表](3-12-grouped-all.md#bound) · [§12.153　选择目标谐波](3-12-grouped-separate.md#power) · [§11.31　联合方差](3-11-grouped.md#variance)
