# 第十二章 §12.301　两条长链能否接走彼此的末层波

<a id="model"></a>

## 一　先明确低频能量的口径

[上一节](3-12-long-memory-chain.md#last)的末层有一条角阶一的低频波。它在段内没有伙伴，按原谱权重计入后，单条贡献就会随段长发散。要让另一条链来接，既要安排相同的频带和角频率，也要检查两条链各自把多少能量送到零附近。

沿用[增长记忆模型与完整展开](3-12-long-memory-rule.md#formula)。组数层 $r$ 有 $X=2^r$ 个地址，物理块记为 $B$。令 $M=M_r$ 为最近 $L_r$ 个素数的乘积，$L_r\to\infty,\ L_r\log(2r)=o(\sqrt r)$。写 $0<\alpha<1/2,\ p=\alpha/(1-\alpha),\ c=\nu/2>0,\ N=\sqrt R$。预留记录独立于 $U,V$ 及端部表。位置 $u\in[1,2]$，$e(y)=\exp(2\pi\mathrm i y)$。端部修正以前的角度和离散变换为
$$
 \theta_s=q_{B,s}U+f_{B,s}(u,V),\qquad
 D_{B,k,j}(u)=\frac1M\sum_{s=0}^{M-1}
          \cos(2\pi k\theta_s)e(-js/M).
\tag{1}
$$
绕数是预定的正整数，可以依赖记录，不能依赖 $u,U,V$。保留原有的相位光滑界。跨链可共用任意预留输入。每行给定 $V$ 和预留记录后仍为均匀角，仍由[可逆保面积变换](3-12-wind-return.md#map)和[原有自伴接合](3-12-merge-return.md#operator)实现，紧预解式不变。这里不改变速度或算子定义域的接合规则。

定义第 $k$ 角阶的块内低频能量
$$
 E_{B,k}=\int_1^2\sum_{1\le j\le M/2}
 (j/M)^{-3/2}\,\mathbb E|D_{B,k,j}(u)|^2\,du .
\tag{2}
$$
期望含预留记录。此处在跨块相加以前计量，零阶不在 (2) 内。完整方差 $\mathscr V_R$ 则先合并同频波，包含零阶的全部正整数平移、重复块和真实端部。

<a id="main"></a>

## 二　两个层次的结论

**定理 12.580（低频受控时的完整下界）。** 若存在固定 $0<\sigma<1/2$ 使充分大的各块满足
$$
 \boxed{\displaystyle \sup_B\sum_{k\ge1} k^{-3/2+\sigma} E_{B,k}<\infty,}
\tag{3}
$$
则对所有充分大的实数窗，
$$
 \mathscr V_R/N\gg1,\qquad \|Y-\mathcal M\|_2\gg R^{1/4}.
\tag{4}
$$
常数可依赖 (3) 的上界、$\sigma,\alpha,\nu$ 及统一光滑界。无须限制链数、绕数商、同频重数或记录间的相关性。逐角阶一致有界显然足够。即使 $E_{B,k}\ll k^a$，只要 $a<1/2$，仍能取适当的 $\sigma$。

对 $\alpha\ge1/3$，[宽度振荡](3-12-long-memory-width.md#main)与[临界斜率分离](3-12-long-memory-critical.md#main)已给出更强的无条件结论。以下新证明处理 $0<\alpha<1/3$，见[§12.307](3-12-cross-chain-mass.md#main)至[§12.310](3-12-cross-chain-floor.md#main)。若只知道 (3) 在 $\sigma=0$ 时成立，见[§12.311](3-12-cross-chain-edge.md#endpoint)和[§12.312 的高度分布定理](3-12-critical-rule.md#main)。

在证明一般下界以前，先给出满足 $\sup_{B,k}E_{B,k}<\infty$ 的两条交错长链。它们能接走一条原本有正极限贡献的末层波，并使完整方差的对数平均值严格下降。这样可以分清局部抵消、完整方差常数和增长阶这三个问题。

[§12.300　单条长链](3-12-long-memory-chain.md#main) · [§12.302　匹配路径](3-12-cross-chain-paths.md#main) · [§11.49　数值](3-11-cross-chain.md#figure)
