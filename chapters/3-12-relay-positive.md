# 第十二章 §12.348　补回零阶就得到非负核

<a id="main"></a>

## 一　不再要求正好命中中心

固定[一条候选列](3-12-relay-packet.md#setup)和目标中的一条列。记候选列相位为 $\phi_s$、绕数 $q$，目标列相位为 $\phi_0$。令
$$
 \theta=qU_1+\phi_s,\quad x=(s+1/2)/a,\quad
 \psi_J=-fU_1-\phi_0+J(1/2-x),
 \qquad a=f/q .
$$
写 $a=bd/c_0$ 为[约分后的分解](3-12-sync-divisors.md#setup)，$d$ 为既约分子与候选周期 $M'$ 的最大公因子。空间条件 $nJM'/a\in\mathbb Z$ 等价于 $b\mid nJ$。这里不要求 $c_0\mid n$，只要整数 $k$ 满足 $|k/a-n|<\rho$ 就可进入邻域。

**引理 12.629（零阶代价）。** 去掉两条列的质量因子，固定 $J$ 的贡献为
$$
 T_J=2\Re\sum_{1\le n<D}(1-n/D)\mathbf1_{b\mid nJ}e(n\psi_J)
                  \sum_{k\in\mathbb Z}W(k/a-n)e(k\theta).
\tag{1}
$$
有
$$
 T_J\ge-H_a(\theta),\qquad
 H_a(\theta)=\sum_{k\in\mathbb Z}W(k/a)e(k\theta)\ge0,\qquad
 \int_0^1 H_a(\theta)d\theta=1 .
\tag{2}
$$

**证明。** (1) 由 $\omega=kq$ 代入[合成式](3-12-relay-packet.md#setup)得到。$n>0$ 时支撑内 $k>0$。三角函数 $W(v)$ 是非负密度 $\rho\,\operatorname{sinc}^2(\rho t)$ 的 Fourier 变换，其中 $\operatorname{sinc}(x)=\sin(\pi x)/(\pi x)$，可由两个区间指示函数的卷积直接验证。代入并补回 $n=0$、负 $n$ 后，形式上得到两个非负核的平均。为避免对 $k$ 的无穷和交换问题，先在所有项上再乘 $(1-|k|/M)_+$，其中 $M$ 为整数。

用根单位平均表示 $\mathbf1_{b\mid nJ}$。此时补全的和是
$$
 \frac1b\sum_{j=0}^{b-1}\int_{\mathbb R}
 \Phi_M(\theta+t/a)\,
 \Phi_D(\psi_J-t+jJ/b)\,\rho\operatorname{sinc}^2(\rho t)\,dt
 \ge0 .
$$
$\Phi$ 为[Fejér 核](3-12-sync-moment.md#main)。原来带 $W$ 的和只含有限项，故 $M\to\infty$ 后得到 $T_J+H_a\ge0$。仅保留 $n=0$ 同理得 $H_a\ge0$，其常数项为一。$\square$

<a id="decay"></a>

## 二　负贡献只能在窄角区很大

若 $a\ge128$，一致于实数中心 $na$ 有
$$
 \left|\sum_k W(k/a-n)e(k\theta)\right|
 \le C\,\frac{a}{(1+a\|\theta\|)^2}=:K_a(\theta).
\tag{3}
$$
直接计项得 $O(a)$。对权重作两次差分，折点处一阶斜率的总变化是 $O(1/a)$，故还有 $O(1/(a\|\theta\|^2))$ 的界。合并即得 (3)。特别地 $\int K_a\ll1$，而 $\int_{\|\theta\|\ge1/T} K_a\ll T/a$。

令 $X_B$ 为一块的全部非目标列在 $\mathcal T$ 中的贡献。位置条件与 $J,n,k$ 无关，目标列质量合计至多一。由 (2) 先对 $U_1$ 积分，得到 $\mathbb E(-X_B)_+\le1$。这一结论还适用于独立于 $J,n,k,U_1$ 的任意列子集。它没有把同一列在各邻阶的绝对值逐项相加。

[§12.347　移动投影](3-12-relay-packet.md#main) · [§12.349　移去小集合](3-12-relay-guard.md#main)
