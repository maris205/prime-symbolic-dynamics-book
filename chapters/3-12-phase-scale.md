# 第十二章 §12.178　每个大块都留下一层取整波动

沿用[§12.176 的公共相位](3-12-phase-tree.md#rule)。记 $\langle f\rangle_R=R^{-1}\int_R^{2R}f(y)\,dy$，
$$
V_0(R)=\left\langle\operatorname{Var}(Y(\nu y)\mid\mathcal V)\right\rangle_R,\quad
\mathcal E_R=\left\langle\mathbb E|Y(\nu y)-\mathcal M(\nu y)|^2\right\rangle_R,
\quad \mathcal M(X)=X(\log X+\gamma+\log(2/\nu)-1).
$$
下标零表示尚未让两块读到同一地址。下述方差界对允许的速度写回一致。

<a id="scale"></a>

## 一　临界角格数随高度移动

**定理 12.427（细分组的取整尺度）。** 设 $0<\alpha<1/2$。则
$$
\boxed{\quad V_0(R)\asymp\sqrt R\log R,\qquad
\mathcal E_R^{1/2}\asymp R^{1/4}\sqrt{\log R}.\quad}
\tag{1}
$$
在 $B\le R/4$、$N\ge C_\nu\sqrt R$ 的每个顶层块，取整方差的窗平均均为 $\asymp\sqrt R$。单是 $D\asymp_\nu N/\sqrt R$ 附近的一层就达到这一量级。

**证明第一步，上界。** 记 $\rho=R/N^2$。同块有 $v_i\asymp B$、$|v_i-v_j|\ll h|i-j|$。事实上调和平均随起始标号平移的导数为组内倒数平方平均除以倒数平均的平方，在一和固定常数之间。每组再移动 $O(1)$ 不改变上界，对大块还保留相应下界。所有可能活跃的 $B\ll R$ 均有
$$
\left\langle |z_i-z_j|\right\rangle_R\ll \rho |i-j|.
\tag{2}
$$
因为速度导数的模在 $y>v$ 上为 $\nu h y^2/(v^2\sqrt{y^2-v^2})$，在 $y<v$ 上为零。先对 $y$ 取窗平均，得到 $O(hR/B^2)$，包括跨越入口的情形。再沿两个速度之间积分即可。

把[§12.177 式 (4)](3-12-phase-energy.md#test)的上界平方，使用 $\min(1,t^2)\le\min(1,|t|)$。按长 $2D$ 的段数计，
$$
\langle V_{B,D}\rangle_R\ll\frac ND\min(1,D^2\rho).
\tag{3}
$$
在 $D=N/\sqrt R$ 分开求两个几何和，加上至多 $1/4$ 的尾项，每块共 $O(\min(N,\sqrt R))$。由于不同块之间的任意两组都不相关，可直接求和。小块的 $N\asymp B^{1-\alpha}$ 几何增长，大块数为 $O(\log R)$。

<a id="linear"></a>

## 二　整段落在同一条斜边上的代价

**第二步，下界。** 对定理所指的大块，令 $T=N/\sqrt R$。取小常数 $c>0$，选二次幂 $cT/2<D\le cT$。增大 $C_\nu$ 可使 $D\ge1$。取 $c$ 时只需依赖 $\nu$。在 $B\le R/4$，整个高度窗都远离起点。对 $i<j$ 有
$$
z_i-z_j\asymp_\nu (j-i)\rho,\qquad
\frac{d}{dt}Dz_i(Rt)\asymp_\nu DR/N\asymp_{\nu,c}\sqrt R,\quad 1\le t\le2 .
\tag{4}
$$
故每一长 $2D$ 段的 $Dz_i$ 极差小于 $1/16$，相距至少 $D/2$ 的两项之差至少为固定正数。对每段首组 $i_0$，使 $\{Dz_{i_0}\}\in[1/4,3/8]$ 的高度占固定正比例，由 (4) 换元即得。在这些高度，整段向量都在同一坐标的同一条斜边上，且次序单调。即使 $z$ 在奇数单位段上，坐标反射与符号翻转也保持距离。每段有正比例的跨半段组对相距至少 $D/2$。代入[平方差公式](3-12-phase-energy.md#pair)，每段窗平均贡献 $\gg1$，合计 $\gg N/D\asymp\sqrt R$。

以后还要用一个稍强的事实。记
$$
b_I(z)=\frac1D\sum_{i\in I}\sigma_D(i)a_D(z_i).
\tag{5}
$$
上述同一批高度上，将左半的每一项与右半相距恰为 $D$ 的项配对，差向量全部同向，故 $\|b_I(z)\|\gg1$。特别地 $\langle\sum_I\|b_I(z)\|^2\rangle_R\gg\sqrt R$。

满足条件的二进块有 $\asymp_\alpha\log R$ 个，因为 $1/(2-2\alpha)<1$。最后，单组均匀使条件均值仍为 $S_v=\sum_i z_i$，这里遍历全部块。[定理 12.416](3-12-merge-bias.md#bound)给出
$$
\sup_{R\le y\le2R}|S_v(\nu y)-\mathcal M(\nu y)|
 \ll 1+R^{(3\alpha-1)/2}=o(R^{1/4}).
\tag{6}
$$
总均方误差等于 $\mathbb E V_0$ 加平均偏差平方，得到 (1)。$\square$

<a id="slow"></a>

## 三　多出来的对数来自多少块

同一速度列上独立均匀相位的窗方差 $V_{\rm ind}\asymp R^{1-\alpha}$，见[§12.172 第一部分](3-12-merge-balance.md#variance)。因此所有不同组协方差的有序和，取窗平均后为 $-V_{\rm ind}(1-o(1))$。这说明负相关已经抵掉了独立模型的整个方差首项。

**推论 12.428（接近平方根的细分）。** 对固定 $p>0$，改用
$$
h\asymp\sqrt B/(\log B)^p,\qquad h\ \text{为二次幂且至少为二}.
$$
小块按合法宽度取整。则 $V_0(R)\asymp\sqrt R\log\log R$，主部偏差为 $o(R^{1/4})$。

**证明。** 取 $H=\sqrt R/(\log R)^p$。在[§12.170](3-12-merge-bias.md#bound)的远区把 $\sum_{B\ll R} h_B^2/R$ 估为 $O(1)$，近区宽度均与 $H$ 可比，故偏差为 $O(1+H^{3/2}/\sqrt R+H/\sqrt R)$。式 (2)–(5) 仍成立。$B\le R/(\log R)^{2p}$ 的块组数相加为 $O(\sqrt R)$。其后只有 $O(\log\log R)$ 个块。从该分界的充分大固定倍数到 $R/4$ 又有 $\gg_p\log\log R$ 个块满足下界条件。$\square$

[§12.177　平方差](3-12-phase-energy.md#pair) · [§12.179　跨块共享](3-12-phase-cross.md#rule) · [§11.35　核验](3-11-phase-memory.md#figure)
