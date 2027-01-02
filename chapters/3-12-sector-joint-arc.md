# 第十二章 §12.555　扇区弧段的偏差与全部空间权重

<a id="main"></a>

## 一　一个不丢频率的恒等式

把 $H$ 个扇区排成圆。$n_c(u,t)$ 是从 $u$ 开始的 $t$ 个连续扇区内颜色 $c$ 出现的次数。以实际比例 $p_c$ 为准，定义
$$
 D_t=\frac1H\sum_{u=0}^{H-1}\sum_c(n_c(u,t)-t p_c)^2,\qquad 0\le t\le H .
$$

**定理 12.834（弧段恒等式）。** 对[任意分组](3-12-sector-joint-spectrum.md#main)都有
$$
 \boxed{\displaystyle
 B=\frac{\pi^2}{6}w_0+\frac{\pi^2}{H}\sum_{t=0}^{H-1}D_t .}
\tag{1}
$$
且 $D_t\ge t-t^2w_0$。对本组 $L$ 色轮排，
$$
 B\asymp L,\qquad
 B_{\rm I}=\frac{\pi^2}6 w_0+O(Ld^4/H^2),\qquad
 w_0=L^{-1}+O(L/H^2).
\tag{2}
$$
最后一行要求 $(L,d)=1$，在规定的 $ad\le P$ 和 $L>P$ 或 $L=1$ 下自动满足。

**证明。** 对每个颜色的指示减去均值后做离散 Fourier 变换，再乘长度 $t$ 的几何和。由 Parseval，
$$
 D_t=\sum_{j=1}^{H-1}w_j
 \frac{\sin^2(\pi jt/H)}{\sin^2(\pi j/H)} .
\tag{3}
$$
非零余数的分子对 $t$ 平均恰为 $1/2$。将 $B$ 中正整数按模 $H$ 合并。零余数给出第一项。其余利用 $w_{H-j}=w_j$ 补成双侧再除二，用
$\sum_{n\in\mathbb Z}(n+x)^{-2}=\pi^2/\sin^2(\pi x)$。此式也可直接对 $[0,1]$ 上的 $e(xt)$ 作 Fourier 级数，用 Parseval 得出。代回 (3) 即得 (1)。

由于整数 $n_c(u,t)$ 的平方不小于自身，且对 $u$ 的均值为 $tp_c$，故 $D_t\ge t-t^2w_0$。取 $t$ 约为 $1/(2w_0)$，结合 (3) 的分子至多一，得 $B\gg 1/w_0$。若 $w_0>1/2$，直接用零余数项。

## 二　当扇区数不能整除颜色数

在未跨接缝的连续段上，写 $t=a_0L+v$。有 $v$ 色出现 $a_0+1$ 次，其余出现 $a_0$ 次。于是相对 $t/L$ 的平方偏差和为 $v(L-v)/L$，见[有限组合证明](../lean/SectorJoint.lean)。取 $t=H$ 即得 $w_0$ 的公式。跨接缝时拆成两段，再用 $|t p_c-t/L|\le1$，每色偏差至多三，故 $D_t\ll L$。由 (1) 和下界得 $B\asymp L$。若 $L\mid H$，逐段无接缝误差，代入 (1) 还得到 $B=\pi^2 L/6$。

对整数空间行写 $j=Cv$。若 $d\nmid v$，单色的几何和公比为 $e(-Lv/d)$，故 $|W_c(j)|\ll d/H$，此时 $w_j\ll Ld^2/H^2$。乘 $d^2/v^2$ 相加得到 (2)。$d\mid v$ 的部分恰为全部零余数。$\square$

轮排把整数部分降到 $1/L$ 量级，同时把总量推到 $L$ 量级。这一比较是在扇区指标上做的。下一步须检验，实际计数窗会不会恰好错开昂贵的那些角阶。

[§12.554　频谱](3-12-sector-joint-spectrum.md#main) · [§12.556　驻相地址](3-12-sector-joint-address.md#main) · [§11.68　数值核对](3-11-sector-joint.md#figure)
