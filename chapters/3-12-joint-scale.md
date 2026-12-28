# 第十二章 §12.206　把三个频率放在一起

[§12.204](3-12-near-floor.md#main)把端部平滑后的均方根压到了四次根。那里的下界用到绕数递增或特定的二次踢动。现在同时放开这两项。让后块绕数与踢动都减半，第二谐波就能追上前块第一谐波的角度变化。高度方向还差多少？

<a id="setup"></a>

## 一　保留实际门槛与整块公共角

沿用[§12.198 的调和速度与计数](3-12-near-return.md#scale)。固定 $\nu>0,\ 0<\alpha<1/2$，位置势为零。以下用 $b$ 表示块指数，用 $m_B$ 表示二次踢动标号，写
$$
\begin{aligned}
N&=\sqrt R,\qquad c=\nu/2,\quad 1\le t\le2,\quad e(u)=\exp(2\pi\mathrm i u),\\
B&=2^{b+1},\quad h_B=2^{1+\lfloor\alpha b\rfloor},\quad X_B=B/h_B,\\
z_i(t)&=\nu h_B\sqrt{((Rt/v_i)^2-1)_+},\qquad 0\le i<X_B .
\end{aligned}
\tag{1}
$$
$N$ 在本组各节表示临界组数的尺度。每块用[同一张端部表](3-12-near-taper.md#rule)及公共角
$$
x_B=\{q_B U-m_B V^2+\eta_B\},\qquad q_B\in\mathbb Z_{>0},\quad m_B,\eta_B\in\mathbb R.
\tag{2}
$$
$U,V$ 独立均匀，全部块共享。各标号在观测前给定。它们可由筛孔确定，允许无界、下降、跳跃和重复。继续使用[可逆保面积剪切](3-12-near-return.md#map)及原来的自伴接合。对给定 $V$，每组角度仍单独均匀。

令 $w_i$ 为[§12.201 式 (2)](3-12-near-taper.md#rule)的权重，且
$$
S_{B,k}(t)=\frac1k\sum_{i<X_B}w_i\sin(\pi k z_i(t)),\qquad
C_{B,k}=\cos(2\pi kx_B),\qquad
M=\frac2\pi\sum_B\sum_{k\ge1} C_{B,k} S_{B,k}.
\tag{3}
$$
$M$ 是全谱中心计数的同角部分。原来的整数计数仍逐行进行。由[端部余项](3-12-near-taper.md#noise)，在高度与公共面积联合二范数下，中心计数与 $M$ 之差为 $o(\sqrt N)$。也可采用[推论 12.468](3-12-near-floor.md#fixed)的几乎任一固定翻转表。

<a id="cut"></a>

## 二　先截到有限尺度，再截到有限阶

**引理 12.470（统一截断）。** 对固定 $H>1$，只保留 $N/H\le X_B\le HN$，并取 $1\le k\le K$，所得量记为 $M_{H,K}$。当 $K$ 大于只依赖 $H$ 与固定参数的常数时，
$$
N^{-1/2}\|M-M_{H,K}\|_2
 \ll H^{-1/2}+O_H(K^{-1/2})+o(1).
\tag{4}
$$
与标号的大小及其整除关系无关。

**证明。** 块截断正是[§12.204 式 (3)](3-12-near-floor.md#main)的结论。余下只有 $O(1+\log H)$ 块，每一块都满足 $B\asymp_H N^{1/(1-\alpha)}=o(R)$。当 $k>K$，$kR/X_B^2$ 一致远离零。[早期块的高阶分离](3-12-near-early.md#early)给出 $\|S_{B,k}\|_{L^2(dt)}^2\ll X_B/k^2$。同一块的各阶在均匀公共角上正交，先求平方和，再对有限块用三角不等式即可。$\square$

<a id="labels"></a>

## 三　哪里出现了第三个整数

两项的角度相关为
$$
\mathbb E\,C_{B,k} C_{B',k'}
 =\frac12\mathbf1_{kq_B=k'q_{B'}}
 \operatorname{Re}\left(e(k\eta_B-k'\eta_{B'})J(km_B-k'm_{B'})\right),
\quad J(a)=\int_0^1 e(-av^2)\,dv .
\tag{5}
$$
见[二次踢动公式](3-12-wind-slope.md#kernel)。当两个标号同时对齐，且平移相位也相同，两个余弦逐点相等。即使踢动未对齐，相关也不一定为零。

在高度方向，需要把整个速度块求和。每个角谐波 $k$ 还会分裂为一系列由格点对偶整数 $j\ge1$ 标记的波。下一节将导出其首相位
$$
2N\sqrt{c\,k j\,t}.
$$
因此跨阶相遇要同时看 $kq_B$、$km_B$ 和 $d=kj$。第一个条件选出共同角频率，第二个条件控制二次踢动，最后一个条件选出共同的高度主相位。真正的高度相位还带有宽度修正。相遇时是抵消还是增强，则要看半整数格点给出的符号。

[§12.205　局部包下界](3-12-near-packets.md#main) · [§12.207　对偶展开](3-12-joint-poisson.md#main) · [§11.39　实验](3-11-joint.md#figure)
