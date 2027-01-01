# 第十二章 §12.429　抽样误差的两种求和

<a id="main"></a>

## 一　先利用密度的集中

固定一个细类。把[上节的中心化变量](3-12-recursive-lobes-sampling.md#main)放回模 $G$ 的物理列，在类外补零，记为 $Z_k$，短表 Fourier 系数用 $1/G$ 归一化。令 $\mathcal H$ 为[非零模的空间加权平方和](3-12-sync-budget.md#main)。将圆等分成
$$
 M=\lceil (2D_0)^8\rceil
$$
段，记 $\Delta_j=1/M$，$u_j$ 为第 $j$ 段的相位质量，$B_\rho=\sum_j\sqrt{\Delta_j u_j}$。若[表中](3-12-recursive-lobes-table.md#main) $D=U_d$，则
$$
 B_\rho\ll m^{-1/2}\beta^d.
\tag{1}
$$
确实 $\rho_\sigma\le2D_C$。$D_C$ 非负，平均一，次数至多 $D_0$，故系数模不超过一，导数 $\ll D_0^2$。用每段的上确界代替函数，对平方根的积分损失至多 $O(D_0/\sqrt M)$。再用[乘积估计](3-12-recursive-lobes-product.md#main)，因 $\log D_0\asymp b\log b$，损失可吸收。

**引理 12.708（整块与驻相地址）。** 设 $a=G/C$，$x=j/G$。有
$$
 \mathbb E\sum_{k\ge1}k^{-3/2}\mathcal H(Z_k)
 \ll \sqrt A\,[\log(2M)+ B_\rho\log(2G)]+A .
\tag{2}
$$
只在实际地址所需的范围内，则
$$
 \sum_{k\ge1}\sum_{\substack{0<x<1/2\\x\asymp k/a^2}}
 (kx)^{-3/2}\mathbb E|\widehat Z_k(j)|^2
 \ll\sqrt A B_\rho+M\log^2(2G)/a .
\tag{3}
$$
(3) 的常数可依赖固定的比较常数。

<a id="proof"></a>

## 二　两次使用同一个短和

**证明。** 长度 $Y\le G$ 的循环窗至多截出两个连续编号段。段长对起点的平均合计 $O(AY)$。由[连续段估计](3-12-recursive-lobes-sampling.md#short)与 $\psi$ 的凹性，短和的平均模方满足
$$
 B(Y,k):=\mathbb E\,\overline{|S_Y Z_k|^2}
 \ll \psi_{\min(k,M)}(AY)+\sum_j\psi_{k\Delta_j}(AYu_j).
\tag{4}
$$
将 (4) 代入[二进短和界](3-12-sync-budget.md#window)。由
$\sum_{Y=1,2,4,\ldots}Y^{-1/2}\psi_v(uY)\ll\sqrt{uv}$
可得 $\mathbb E\mathcal H\ll\sqrt{A\min(k,M)}+\sqrt{Ak} B_\rho$。该求和在 $Y=v/u$ 分段即得。另由任意权重界有 $B(Y,k)\ll AY$，故 $\mathbb E\mathcal H\ll A\sqrt G$。在 $k\le G$ 用前式，以上用后式，按 $k^{-3/2}$ 相加即得 (2)。

## 三　地址限制省掉一个对数

以 $X\le k/a<2X$ 分组，$X$ 遍历二的整数次幂。非空时 $x\asymp X/a$，取整数 $Y\asymp a/X$ 使全组 $Yx\le1/2$，必要时取一。由 $x\ge1/G$ 可取 $Y\le G$。短和乘子的模 $\gg Y$，故这组每个 $k$ 的所有所需空间系数的期望模方和 $\ll Y^{-2} B(Y,k)$。组内有 $O(aX)$ 个角阶，$(kx)^{-3/2}\asymp X^{-3}$，因此组贡献至多
$$
 \ll a^{-1}\left[\psi_M(Aa/X)
       +\sum_j\psi_{aX\Delta_j}(Aa u_j/X)\right].
$$
对第二项按 $X$ 求和，每个 $j$ 在 $X=\sqrt{Au_j/\Delta_j}$ 处分段，得到 $O(\sqrt{Au_j\Delta_j})$。第一项中非空组满足 $1/C\ll X\ll a$。直接求和上界为 $O(M\log^2(2G)/a)$。下文用 $G^{-1+o(1)}$ 表示这类余项。$\square$

[§12.428　随机化](3-12-recursive-lobes-sampling.md#main) · [§12.430　逐块预算](3-12-recursive-lobes-budget.md#main)
