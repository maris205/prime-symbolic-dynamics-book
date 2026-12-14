# 第十二章 §12.10　筛层给出的算术长度与自伴权重的限制

[§12.9](3-12-henon-periodic-trace.md#clock) 说明了仅靠几何乘子产生全部素数长度的困难。若重新接入第一篇的筛层，能否从已有算子中读出 $\log p$？能。更进一步，如果允许不同素数在同一空间内作用，能否用这种耦合改变谱，同时保持欧拉乘积？本节在一个明确的自伴模型中回答这两个问题。

<a id="sieve-clock"></a>

## 一　从每层删除的质量读取长度

令 $M$ 为已经加入的素数之积，新筛素数为 $p\nmid M$。[定理 10.2](3-10-spectral-model.md) 使用完整圆周的均匀测度，给出
$$
T_p^*T_p=(1-1/p)I,\quad
D_p=I-T_p^*T_p=p^{-1}I,\quad
-\log D_p=(\log p)I .
\tag{1}
$$
第一层可从 $M=1$ 的单点空间开始，向模 $p$ 的非零类复制一个值，公式相同。换成幸存点上的条件概率会使 $D_p=0$，读法随之失效。

**命题 12.20（逐层归一化）。** 在每个旧轮的常数函数直线上各保留一次 (1) 的读数。令 $\mathcal H$ 为这些直线的正交直和，取各自的单位向量 $e_p$。定义
$$
Le_p=(\log p)e_p,\qquad
\mathcal D(L)=\left\{x:\sum_p(\log p)^2|x_p|^2<\infty\right\}.
$$
则 $L$ 自伴且有紧预解式。在 $\operatorname{Re}s>1$，
$$
\det(I-e^{-sL})=\prod_p(1-p^{-s})=\frac1{\zeta(s)},\qquad
\sum_{m\ge1}\operatorname{Tr}(Le^{-msL})=-\frac{\zeta'(s)}{\zeta(s)} .
\tag{2}
$$

**证明。** 用每个基向量测试伴随的定义，得到相同的定义域和对角元。预解式在非实点的对角元趋于零，可由有限秩截断逼近。$\sum_p p^{-\operatorname{Re}s}<\infty$，故 $e^{-sL}$ 为迹类，对角行列式为绝对收敛的乘积。第二式将每个 $p$ 的几何级数求和即可，绝对收敛由 $\sum_{n\ge2}(\log n)n^{-\operatorname{Re}s}<\infty$ 保证。$\square$

这里有两项明确输入。筛层按素数逐一加入，常数直线的选择使每层只计一次。若取整个旧轮空间，局部因子的指数会变为 $\varphi(M)$。例如模 $6$ 加入 $5$ 时，旧幸存类是 $1,5$，整个空间会给出 $(1-5^{-s})^2$。另一个等价做法是逐层使用归一化迹。

$L$ 的特征值已知为 $\log p$。式 (2) 在绝对收敛半平面重新组织了筛法输入，还没有得到零点的谱。在 $\operatorname{Re}s=1/2$，$e^{-sL}$ 连 Hilbert–Schmidt 类都不属于，因为 $\sum_p1/p$ 发散。

<a id="rigidity"></a>

## 二　允许不同素数作用在同一个空间

给同一个复 Hilbert 空间上的每个素数指定自伴迹类算子 $A_p$，不要求正性，也不预设它们可交换。设对某个实数 $\sigma_0$，
$$
\sum_p p^{-\sigma_0}\|A_p\|_1<\infty,\qquad K(s)=\sum_p p^{-s}A_p .
\tag{3}
$$
用通常的算子迹，形成候选行列式 $\det(I-K(s))^{-1}$。这里将 $s$ 的依赖全部放进 $p^{-s}$，没有另外加入素数幂或合数项。

**定理 12.21（自伴系数的刚性）。** 在 (3) 下，下列三项等价。

1. 对所有充分大的实数 $s$，$\det(I-K(s))^{-1}=\zeta(s)$。
2. $-\log\det(I-K(s))$ 的 Dirichlet 系数在所有 $p^2,p^3,pq$（$p\ne q$）处分别为 $1/2,1/3,0$。
3. 每个 $A_p$ 是秩一正交投影，且不同素数的像空间两两正交。

所以除了公共零空间外，唯一的这类表示与命题 12.20 的对角表示酉等价。

**证明。** 取 $s$ 充分大，使 $\eta=\sum p^{-s}\|A_p\|_1<1$。由[迹类行列式的对数展开，Bornemann 式 (3.3)](https://arxiv.org/pdf/0804.2543#page=10)，
$$
-\log\det(I-K(s))=\sum_{m\ge1}\frac{\operatorname{Tr}(K(s)^m)}m .
\tag{4}
$$
展开所有有序乘积，绝对值之和受 $\sum_m\eta^m/m$ 控制，因此可以按整数的乘积分组。两个绝对收敛的 Dirichlet 级数在充分大的实轴上相同则逐项系数相同。否则取最小的不同指标 $n$，差乘 $n^s$ 再令 $s\to\infty$，其余项由支配收敛趋零，矛盾。将 (4) 与 $\log\zeta(s)=\sum_{p,m}p^{-ms}/m$ 比较，得到第二项。

由唯一分解，第二项给出
$$
\operatorname{Tr}(A_p^2)=\operatorname{Tr}(A_p^3)=1,\qquad
\operatorname{Tr}(A_p A_q)=0\quad(p\ne q).
\tag{5}
$$
最后一式来自两个有序乘积的平均和迹的循环性。固定 $p$，按重数列出 $A_p$ 的非零实特征值 $\lambda_j$。由 $\sum_j\lambda_j^2=1$，每个 $\lambda_j\le1$。于是
$$
0=\sum_j\lambda_j^2(1-\lambda_j).
$$
各项非负，故每个非零特征值都为 $1$，平方和又保证只有一个。写 $A_p$ 为单位向量 $u_p$ 上的正交投影，(5) 的混合项就是 $|\langle u_p,u_q\rangle|^2$。因此各方向两两正交。最后在这些方向上 $K(s)$ 的对角元为 $p^{-s}$，其余空间上为零，回到 (2)。$\square$

若取消自伴性，结论可以失效。只改动两个素数的二维块，取
$$
A_2=\begin{pmatrix}1&1\\0&0\end{pmatrix},\qquad
A_3=\begin{pmatrix}0&0\\0&1\end{pmatrix}.
$$
其余素数仍各占外面一条正交直线。二维块保持上三角，行列式不变，但 $A_2A_3\ne A_3A_2$。还须分清，定理假设的是生成欧拉乘积的每个系数都自伴，Hilbert–Pólya 所要求的自伴性则属于最终的零点算子。这是两个不同的条件。

<a id="finite"></a>

## 三　有限误差下，两个状态能容纳多少素数

**命题 12.22（维数下界）。** 取 $k$ 个不同素数。若自伴矩阵 $A_p$ 都作用在同一个 $d$ 维空间，且对 $0\le\delta<1$ 满足
$$
|\operatorname{Tr}A_p-1|\le\delta,\quad
|\operatorname{Tr}(A_p^2)-1|\le\delta,\quad
|\operatorname{Tr}(A_p A_q)|\le\delta\quad(p\ne q),
\tag{6}
$$
则
$$
d\ge\frac{k(1-\delta)^2}{1+k\delta}.
\tag{7}
$$
这些是 $p,p^2,pq$ 处的误差，其中 $p^2$ 的对数级数系数先乘 $2$。

**证明。** 令 $S=\sum_p A_p$。由 (6)，$\operatorname{Tr}S\ge k(1-\delta)$，而 $\operatorname{Tr}S^2\le k(1+\delta)+k(k-1)\delta$。用 $(\operatorname{Tr}S)^2\le d\operatorname{Tr}S^2$ 即得。$\square$

**三素数、二维的精确分界。** 若只用二维自伴矩阵承担三个素数，(7) 要求
$$
\delta\ge\delta_*=2-\frac{\sqrt{33}}3\approx0.085146 .
$$
该界对 (6) 可以取到。令 $t=1-\delta_*$，$r^2=(1+\delta_*)/2-t^2/4$，取 $\theta=0,2\pi/3,4\pi/3$ 三个角，分别置
$$
A_\theta=\frac t2 I+r\begin{pmatrix}
\cos\theta&\sin\theta\\\sin\theta&-\cos\theta
\end{pmatrix}.
$$
每个矩阵的迹为 $t$，矩阵平方的迹为 $1+\delta_*$，任意两个不同角的混合迹为 $t^2/2-r^2=\delta_*$，最后一步用 $3(1-\delta_*)^2=2(1+3\delta_*)$。这里允许有负特征值，也未要求三次矩。这个界限定的是矩阵表示维数，平面上动力系统的函数空间可以是无限维的。

**再加入三次矩。** 若 $|\operatorname{Tr}(A_p^3)-1|\le\delta\le1/16$，则最大特征值 $t_p\ge(1-\delta)/(1+\delta)$，因为 $\sum\lambda_j^3\le t_p\sum\lambda_j^2$。取相应单位特征向量的投影 $P_p$，有
$$
\|A_p-P_p\|_{\rm HS}^2=\operatorname{Tr}(A_p^2)+1-2t_p\le5\delta .
$$
由 (6)，$\|A_p-A_q\|_{\rm HS}^2\ge2-4\delta$。故对应的单位向量彼此至少相距 $\epsilon=\sqrt{1-2\delta}-\sqrt{10\delta}>0$，这里用了 $\|P_p-P_q\|_{\rm HS}\le\sqrt2\|u_p-u_q\|$。在实维数 $2d$ 的空间中比较半径 $\epsilon/2$ 的不交开球与半径 $1+\epsilon/2$ 的大球体积，得到
$$
d\ge\frac{\log k}{2\log(1+2/\epsilon)} .
$$
因此即使保留固定小误差，加入的素数无限增多时，所需的维数也没有统一上界。

## 四　对 Hénon 提升的含义

[§12.9 的两相位例子](3-12-henon-periodic-trace.md#multiplier) 要求保留两种几何权重才能准确复现同一条投影轨道的重复平均。若想让这两个状态同时承担不同素数，还要面对 (7) 的维数限制。即使把维数放开，定理 12.21 也表明，在 (3) 的精确自伴模型里，不同素数之间的相互作用会被混合系数排除。

由此得到一个具体的后续问题。能否从筛层和可逆轨道中导出**依赖返回历史的算子**，先解释素数幂和混合项的消去，再独立建立最终算子的自伴性？验证时至少应保留 $p^2,p^3,pq$ 三组系数，另做同熵、不同相位的对照。去掉自伴系数条件只会放宽模型，上三角例子已经表明，单有非交换性仍可对行列式完全不可见。

[§12.11](3-12-henon-phase-recovery.md) 由两轮的相对相位读出新素数。[§12.12](3-12-henon-history.md#repeats) 给出按删除历史相乘的两状态模型，并在上述三组系数上检验它。[§12.13](3-12-henon-local.md) 与 [§12.14](3-12-henon-residue.md) 转向真实导数，证明局部词估计和固定旧轮的剩余类展开。
