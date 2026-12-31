# 第十二章 §12.291　共同素因子能让哪些频带相遇

<a id="gcd"></a>

## 一　共享的分母和各自的代价

写两层周期 $M=ag,\ M'=dg,\ g=\gcd(M,M')$。因 $(a,d)=1$，
$$
 \frac{kj}{M}=\frac{k'j'}{M'}
 \quad\Longleftrightarrow\quad
 kj=a\ell,\quad k'j'=d\ell,\quad \delta=\ell/g
\tag{1}
$$
对某个正整数 $\ell$ 成立。若 $(k,a)=1$ 则 $a\mid j$。以[对数长度的例子](3-12-long-memory-rule.md#model)为例，相邻两层的共同部分有 $L_r-1$ 或 $L_r$ 个素因子。可共享的频带网格确实会越来越密。

若 $X'=2^h X,\ h\ge1$，在同一高度有 $w_{k'}/w_k=k'/k$。公共角积分还要求 $kq=k'q'$，故
$$
 2^{h-1}<k'/k=q/q'<2^{h+1}.
\tag{2}
$$
特别地，沿匹配方向绕数严格下降。若 $q\le Q$，则 $2^h<2Q$。[Lean 文件](../lean/MemoryOverlap.lean)给出整除和交叉相乘后的整数不等式证明。实地址的 (2) 直接由两层各自的半开区间得到。

<a id="position"></a>

## 二　把同一块的所有 Fourier 输出放在同一位置

取充分大的 $A_0$，可固定也可取 $H^{o(1)}$ 中随 $N$ 增长的量。由[单块计数](3-12-shared-memory.md#single)，在不超过 $N\sqrt{c/A_0}$ 的最大二次幂及其下方共 $L_0=\lceil1/(1-p)\rceil$ 层中，选只有一个物理块 $B$ 的层 $X=2^r$。于是
$$
 A=cR/X^2\in[A_0,4^{L_0}A_0),\qquad
 \delta=J+s/M,\quad 0\le s<M,\quad .75A\le J\le .85A .
\tag{3}
$$
此处 $s$ 为 Fourier 指标，$J$ 取整数。各对 $(s,J)$ 给出不同频带。逐带改元
$$
 t=\delta u^2/A,\qquad 6/5\le u\le7/5,\qquad
 \delta^{-3/2}\sqrt t\,dt=2u^2 A^{-3/2}\,du .
\tag{4}
$$
此时 $1\le t\le2$。目标角阶一位于 $uX$，其余角阶 $k\ge2$ 都位于后层的 $kuX$。目标空间指标 $MJ+s$ 在截断内。由 Parseval 和单行均匀性，
$$
 \sum_{s=0}^{M-1}\mathbb E|D_{B,1,s}(u)|^2=1/2 .
\tag{5}
$$

<a id="main"></a>

## 三　绕数本身可以很大

**命题 12.570（整数商有界）。** 若存在固定整数 $Q$，使充分大层的任一绕数除以后层任一绕数，一旦商为正整数就不超过 $Q$，则 $\mathscr V_R/N\gg_{\alpha,\nu,Q}1$。

**证明。** 令 $P=\operatorname{lcm}(1,\ldots,Q)$。取固定 $A_0>100P$。所有截断内周期的最小素因子最终大于 $Q$。因 $(M,P)=1$，对每个 $s$ 都能在 (3) 中取一个 $J$ 使 $MJ+s\equiv1\bmod P$。在 $U$ 上投影到目标的正负绕数。若后层角阶 $k$ 有贡献，必有 $2\le k\le Q$。同频条件给出
$$
 k j'M=(MJ+s)M'.
$$
因 $(k,M')=1$，这迫使 $k\mid MJ+s$，矛盾。于是投影恰好保留目标。把 (5) 按 (4) 积分，代回[完整展开](3-12-long-memory-rule.md#formula)即得严格正下界。$\square$

例如只用奇素数及其两倍作绕数就可取 $Q=2$，即使绕数本身趋于无穷。若允许任意整数商，下一节改为给每个指标保留一批 $J$。

[§12.290　增长记忆](3-12-long-memory-rule.md#main) · [§12.292　筛选频率](3-12-long-memory-sift.md#main)
