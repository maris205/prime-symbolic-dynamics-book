# 第十二章 §12.347　让角频率和高度频率一起移动

<a id="setup"></a>

## 一　把邻阶也纳入检测

现在回到任意[逐块有界的模型](3-12-relay-rule.md#model)。以下只需处理 $0<\alpha<1/3$。取 $D\ge2$ 为二次幂，允许 $D=z^{o(1)}$。选最大整数 $r$ 使
$$
 A=cR/4^r\ge D^3,\qquad D^3\le A<4D^3 .
$$
取充分大的 $D$，使 $A\ge1000$。在层 $r$ 的一个固定物理块中，按记录取比例最大的绕数 $f$。沿用[目标列和相位](3-12-sync-moment.md#setup) $P_n$，取 $u\in[6/5,7/5]$，整数 $J$ 用[三角权重](3-12-sync-test.md#main) $\lambda_J$，其支撑在 $[.75A,.85A]$。写
$$
 \rho=1/64,\quad W(x)=(1-|x|/\rho)_+,\qquad
 y=\omega/f,\quad |y-n|<\rho,\qquad
 \delta=nJy,\quad t=\frac n y\,\frac{Ju^2}{A}.
\tag{1}
$$
$\omega$ 取正整数。由上述区间，$1<t<2$。给定记录和 $V$，从[完整展开](3-12-long-memory-rule.md#formula)中去掉宽度相位后，把 $A_\delta(t)$ 的正角频率 $\omega$ 的 Fourier 系数乘二，记为 $Z_{\omega,n,J}(u)$。不存在的项取零。另用独立均匀变量 $U_1$ 合成
$$
 B_{n,J}(u,U_1)=\sum_{\omega}W(\omega/f-n)
       Z_{\omega,n,J}(u)e((\omega-nf)U_1).
\tag{2}
$$
这里 $U_1$ 是分析变量，未增加模型的任何随机输入。

候选绕数 $q$ 令 $a=f/q$，则
$$
 k=ay,\qquad j'=nJM'/a,\qquad
 w_k=au2^r,\qquad v=au/2^h,\qquad h=m-r.
\tag{3}
$$
$M'$ 为候选周期。两个指标都须为正整数，$1\le v<2$。同一绕数的整段波在同一位置读表，即使相位随位置变化也无误差。只保留原有层截断。因为 $kj'=\delta M'\le O(D^2 A)M'$，截断内的整数自动满足角阶和空间上限。目标块中绕数 $f$ 只读 $k=n$，对 (2) 贡献 $P_n$。

<a id="main"></a>

## 二　合成不会引入频率个数的损失

定义实变量
$$
 \mathcal T=\sum_J\lambda_J\,
  2\Re\sum_{1\le n<D}(1-n/D)\overline{P_n} B_{n,J}.
$$
这里先不平均。范数含记录、$V$、归一化的 $u$ 区间和 $U_1$。

**引理 12.628（邻阶检测范数）。** 对任意固定 $L>0$，
$$
 \|\mathcal T\|_2\ll D^2 A^{1/4}
            (V_*(z)+O_L(z^{-L}))^{1/2}.
\tag{4}
$$
根号内误差取正上界，常数不依赖绕数大小。

**证明。** 固定 $n,J$，不同 $\omega$ 在 $U_1$ 中正交。由 (1)，
$$
 \delta^{-3/2}\sqrt t\,dt=2u^2 A^{-3/2}y^{-3}du .
$$
固定 $n$ 后，$(\omega,J)$ 不重复使用同一 $(\delta,\omega)$，故
$\sum_J\lambda_J\|B_{n,J}\|_2^2\ll n^3 A^{1/2}(V_*+O_L(z^{-L}))$。还可对 $n$ 一起求和，因为 $|y-n|<\rho<1/2$ 已使同一 $\omega$ 在固定记录下只能对应一个 $n$。所以
$$
 \sum_{n<D} n^{-3}\sum_J\lambda_J\|B_{n,J}\|_2^2
 \ll A^{1/2}(V_*+O_L(z^{-L})).
$$
$|P_n|\le1$，由 Cauchy 不等式及 $\sum_{n<D}n^3\ll D^4$ 得 (4)。[宽度和截断误差](3-12-sync-test.md#setup)在投影前按全谱估计，优于 $z$ 的任意固定负幂。$\square$

[§12.346　末节点](3-12-relay-terminal.md#main) · [§12.348　非负核](3-12-relay-positive.md#main)
