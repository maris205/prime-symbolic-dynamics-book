# 第十二章 §12.374　带几何平均的完整谱求和

<a id="main"></a>

## 一　短相位区间给出近乎等量的余数类

**引理 12.656（带权除数平均）。** 令 $U_i=K/F$，$S=b^{60}$。对所有 $1\le m\le D^2$ 和所有剩余类 $a\bmod m$，
$$
 \sum_{\substack{0<|s|\le S\\s\equiv a\bmod m}}|\beta_F(s/K)|^2
 = U_i/m+O(1).
\tag{1}
$$

**证明。** 写 $G(x)=(\sin(\pi x)/(\pi x))^2$，在零处连续延拓。它的全直线积分为一，由单位区间指示函数的 Fourier 等距公式得到。且 $\int |G'|<\infty$，因为在无穷远处 $G'=O(|x|^{-2})$。用网格步长 $m/U_i$ 分段积分，误差由总变差控制，故
$$
 \sum_{s\equiv a\bmod m}G(s/U_i)=U_i/m+O(1).
$$
尾部 $|s|>S$ 代价 $O(U_i^2/S)$，删去原点代价至多一。在其余网格点，
$$
 |\beta_F(s/K)|^2=G(s/U_i)
             \left(\frac{\pi s/K}{\sin(\pi s/K)}\right)^2 .
$$
最后的乘子为 $1+O(S^2/K^2)$。因 $U_i\ll b^{24}$ 且 $K$ 超过所有固定对数幂，得到 (1)。$\square$

<a id="merge"></a>

## 二　从同频振幅到完整方差

**完成[定理 12.648 和 12.649](3-12-mixed-network-rule.md#main)的证明。** 先平方[合并振幅](3-12-mixed-network-peaks.md#main)。展开 $g_n(nK+s)^2$，交叉项的条件为 $s\equiv-nK\bmod[C,E]$。因此
$$
 \sum_{0<|s|\le S}|\beta_F(s/K)|^2 g_n(nK+s)^2
 = U_i Q_n+O(D^4).
\tag{2}
$$
$B_n(\varepsilon y)$ 换成一，$(ny)^{-3/2}$ 换成 $n^{-3}$，相对误差均为 $O(S/K)$。$U_i$ 换成 $1/w$ 的相对误差也比 $b$ 的任意固定负幂小。投影在整个 $t$ 区间都有效，两侧各带 $1/4$ 的余弦平方因子。由此主峰向量 $a^{\rm pk}$ 满足
$$
 \|a^{\rm pk}\|_{\rm sp}^2=
 C_c X_0\sum_{n\le D}n^{-3}Q_n+O(D^4/P)+o(1).
$$
特别地 $Q_n\le D^4$，主峰范数 $\ll D^2\sqrt{X_0}$。[抽样与背景](3-12-mixed-network-noise.md#main)及[其余理想项](3-12-mixed-network-peaks.md#tail)的总范数 $\ll D^2$。因而恢复整谱时，平方范数至多改变 $O(D^4\sqrt{X_0}+D^4)$。由
$$
 \frac{D^4\log D}{\sqrt{X_0}}
 \le \frac{\sqrt D\,\log D}{b(\log b)^2}=o(1)
$$
得到定理 12.648，误差一致于全部权重。

只用分母一的权重给出 $Q_n=1$。对所有可选权重，[极小值公式](3-12-mixed-network-weights.md#main)逐阶给出 $Q_n\ge1/G_n(D)$，且等号可以在所有谐波同时取得。代入[极限常数](3-12-mixed-network-constant.md#main)即得定理 12.649。$\square$

这里的主项先由完整展开导出，再做有限维优化。它与只挑出少数方向给下界的做法有不同的误差要求，尤其必须控制没有参与设计的所有列。

[§12.367　完整谱定理](3-12-mixed-network-rule.md#main) · [§12.375　删去交叉支路](3-12-mixed-network-diamond.md#main)
