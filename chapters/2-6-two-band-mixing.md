# 第六章证明附记　两条带上的混合与偶数滞后

取 $f(x)=1-u_cx^2$，其中 $u_c$ 是 $u^3-2u^2+2u-2=0$ 在 $(1,2)$ 中的根。记 $b=u_c-1$，$I=[-b,1]$，$L=[-b,0)$。本附记所说的物理测度，是对 $I$ 内勒贝格几乎处处的初值，连续观测的轨道时间平均所给出的概率测度。第四章从临界值 $1$ 得到的三点轨道需要单独考察。[精确临界行程](2-4-quadratic-realization.md)

**定理。** 在 $I$ 上有一个与勒贝格测度等价的物理不变概率 $\mu$。令

$$
c(h)=\frac{\mu(L\cap f^{-h}L)}{\mu(L)^2},\qquad h\ge1.
$$

则 $c(2m+1)=0$ 对每个 $m\ge0$ 成立，且 $\lim_{m\to\infty}c(2m)=2$。后一个结论是逐项极限；它不指定 $c(2)$ 或任何其他有限滞后的数值。

## 一　把两步映射化为分段一致扩张

令 $A=[-b,b]$，$B=[b,1]$。由 $1-u_c b^2=b$ 可得 $f(A)=B$、$f(B)=A$，公共端点 $b$ 是不动点。负点经过奇数步必在正带 $B$，故奇数滞后的交集为空。以下证明 $f^2$ 在 $A$ 上的混合性。

将 $A$ 中的坐标写为 $x=bt$。因为 $f^2(b)=b$、$f^2(0)=-b$，展开得到

$$
G(t)=f^2(bt)/b=-1+(2+\beta)t^2-\beta t^4,\qquad
\beta=(u_cb)^3 .
$$

原三次多项式严格递增，代入 $1.54$ 与 $1.55$ 异号，故 $0<\beta<(1.55\cdot0.55)^3<2/3$。映射 $G$ 的左右两支都满射到 $[-1,1]$。换角坐标 $t=\cos(\pi s)$，$s\in[0,1]$，记共轭映射为 $T(s)=\pi^{-1}\arccos(G(\cos(\pi s)))$。由

$$
1+G(t)=t^2(2+\beta-\beta t^2),\qquad
1-G(t)=(1-t^2)(2-\beta t^2)
$$

得到导数的单侧延拓

$$
|T'(s)|=\frac{2(2+\beta-2\beta t^2)}
{\sqrt{(2+\beta-\beta t^2)(2-\beta t^2)}}
\ \ge\ \frac{2(2-\beta)}{\sqrt{2(2+\beta)}}=:\lambda>1 .
$$

两个单调区间是 $[0,1/2]$、$[1/2,1]$，每支都连续地覆盖 $[0,1]$。上式分母在闭区间上有正下界，故 $\log|T'|$ 在各闭支上的 Lipschitz 常数可同取为 $D<\infty$。

## 二　构造测度并证明混合

用 $m$ 表示 $[0,1]$ 上的勒贝格概率。指定前 $n$ 步分别走哪一支得到区间 $J$，其内部称为一个 $n$ 阶柱。端点及它们的所有原像只有可数个，以下计算可略去。$T^n$ 在 $J$ 上单调满支，$|J|\le\lambda^{-n}$。对 $s,r\in J$，第 $j$ 步后的距离至多为 $\lambda^{-(n-j)}$。对数导数沿轨道相加便有畸变界

$$
\left|\log\frac{|(T^n)'(s)|}{|(T^n)'(r)|}\right|
\le D\sum_{j=0}^{n-1}\lambda^{-(n-j)}
\le D/(\lambda-1).
$$

记 $K=\exp(D/(\lambda-1))$。逆支从整个单位区间映到 $J$，其导数绝对值的积分为 $|J|$，故该导数介于 $|J|/K$ 与 $K|J|$ 之间。对全部逆支求和就得到 $(T^n)_*m$ 的密度，介于 $1/K$ 和 $K$ 之间。取 $m,T_*m,\ldots,(T^{n-1})_*m$ 的算术平均并取弱收敛子列。紧性保证极限 $\nu$ 存在，$T$ 连续与首尾相消给出 $T_*\nu=\nu$。两个密度界对非负连续函数积分后传给极限，所以 $\nu$ 与 $m$ 等价。

设 $E$ 为正测度集合，取一个避开柱端点的勒贝格密度点 $s\in E$。含 $s$ 的 $n$ 阶柱 $J_n$ 的长度趋零，故 $m(J_n\setminus E)/|J_n|\to0$。由于 $T^n(J_n)$ 覆盖全区间，且该支的导数至多为 $K/|J_n|$，有

$$
m([0,1]\setminus T^n E)\le K\,m(J_n\setminus E)/|J_n|\longrightarrow0 .
$$

于是 $\nu(T^n E)\to1$。这说明尾 $\sigma$ 代数 $\bigcap_nT^{-n}\mathcal B$ 平凡。事实上，若正测的尾事件 $E$ 对每个 $n$ 都可模零写为 $T^{-n}E_n$，则 $\nu(T^n E)=\nu(E_n)=\nu(E)$。这里使用了满射性和各支为 Lipschitz 映射，零集的像仍为零集。令 $n$ 趋于无穷即得 $\nu(E)=1$。

为看出混合性，令 $P_n$ 是向 $L^2(T^{-n}\mathcal B,\nu)$ 的正交投影。递减闭子空间的正交投影强收敛于向其交的投影；在这里交中只有常数。对可测 $U,V$，用 $1_V\circ T^n$ 属于该子空间，有

$$
\big|\nu(U\cap T^{-n}V)-\nu(U)\nu(V)\big|
\le \|P_n(1_U-\nu(U))\|_2\,\|1_V\|_2\longrightarrow0.
$$

## 三　回到负半轴的两点相关

用 $x=b\cos(\pi s)$ 将 $\nu$ 送回 $A$，所得 $\nu_A$ 对 $f^2$ 不变并且混合。坐标变换及其逆都绝对连续，故 $\nu_A$ 与 $A$ 上的勒贝格测度等价。定义 $\nu_B=f_*\nu_A$。它满足 $f_*\nu_B=\nu_A$；$f:B\to A$ 是导数绝对值处处为正的单调双射，故 $\nu_B$ 也与 $B$ 上的勒贝格测度等价。于是

$$
\mu=\tfrac12(\nu_A+\nu_B),\qquad f_*\mu=\mu,\qquad \mu(A)=\mu(B)=\tfrac12 .
$$

公共端点质量为零。对 $A$ 中的初值，向 $f^2$ 分别应用遍历定理于连续观测 $\phi$ 和 $\phi\circ f$，将偶步、奇步合并即得 $\int\phi\,d\mu$。取连续函数空间的可数稠密子集，可使这个结论对同一满测集上的全部连续观测成立。$B$ 中几乎所有初值一步后也进入这一满测集，因此 $\mu$ 在 $I$ 中有满勒贝格测度的吸引域。

最后，$\mu(L)=\nu_A(L)/2>0$，从而

$$
\mu(L\cap f^{-2m}L)
=\tfrac12\,\nu_A(L\cap(f^2)^{-m}L)
\longrightarrow\tfrac12\,\nu_A(L)^2=2\mu(L)^2.
$$

而且 $f^2(0)=-b<0$，故取足够接近零的负点就得到一整段两步仍为负的初值，特别地 $c(2)>0$。例如 $h=2^j$ 与 $h=q\,2^j$（$q$ 为固定奇素数，$j\ge1$），两列模型相关因此有同一个极限；算术模型给出的两列归一化相关之比却始终为 $(q-1)/(q-2)$。这就把“只有两带的奇偶交替”与“还需呈现每个奇素数的局部因子”区分开来。[第六章的参数与观测](2-6-parameter-driving.md)

<a id="calibration-recursion"></a>

## 四　用两条逆支独立计算短程相关

对第一节的 $G$，解 $G(t)=y$ 得到逆像 $t=\pm g(y)$，其中
$$
g(y)=\sqrt{\frac{2(1+y)}
 {2+\beta+\sqrt{(2+\beta)^2-4\beta(1+y)}}}.
$$
从均匀角度 $s\in[0,1]$ 的 $t=\cos(\pi s)$ 出发。写 $H_j$ 为 $G^j(t)$ 的分布函数。由于 $G(t)\le y$ 恰在 $[-g(y),g(y)]$ 上成立，且这些分布均无原子，
$$
H_0(y)=\frac{\arccos(-y)}{\pi},\qquad
H_{j+1}(y)=H_j(g(y))-H_j(-g(y)).
$$
令 $J=[-1,0]$，$D_r=J\cap G^{-r}J$。把 $J$ 按两条逆支拉回 $r$ 次再与 $J$ 相交，就得到 $D_r$ 的各个分量。将分量的 $H_j$ 质量相加并除以 2，对 $r=0$ 估计 $\ell$，对 $r\ge1$ 估计 $d_{2r}$。因两带各有一半质量，这里只除一次 2。初始角度分布对第二节构造的 $\nu$ 具有有界密度。把混合性用于此密度和事件的指示函数，即得上述推送质量随 $j\to\infty$ 收敛到相应的物理测度质量。

| 逆推深度 $j$ | $\ell$ | $d_2=\mu_{LRL}$ | $c(2)$ | $d_6/d_2$ | $d_{10}/d_2$ |
|---:|---:|---:|---:|---:|---:|
| 6 | 0.22043489 | 0.10368034 | 2.133712 | 0.936405 | 0.937003 |
| 10 | 0.22043237 | 0.10367952 | 2.133744 | 0.936401 | 0.937000 |
| 14 | 0.22043237 | 0.10367952 | 2.133744 | 0.936401 | 0.937000 |

这是确定性的浮点递推。表中显示不同深度的读数，最后一位尚无经验证的误差界。第 6.5 节还给出了用独立初值和正向轨道计数得到的对照。[定标与奇素数筛孔](2-6-parameter-driving.md#odd-prime-calibration)

<details>
<summary>用 Python 标准库重算上表</summary>

~~~python
from math import acos, fsum, pi, sqrt

u = 1.5436890126920764
beta = (u * (u - 1)) ** 3

def inverse_radius(y):
    if y == 1:
        return 1.0
    denominator = 2 + beta + sqrt((2 + beta) ** 2 - 4 * beta * (1 + y))
    return min(1.0, sqrt(2 * (1 + y) / denominator))

def cdf(depth, y):
    if y == -1 or y == 1:
        return (1 + y) / 2
    if depth == 0:
        return acos(-y) / pi
    radius = inverse_radius(y)
    return cdf(depth - 1, radius) - cdf(depth - 1, -radius)

def event_mass(depth, returns):
    intervals = [(-1.0, 0.0)]
    for _ in range(returns):
        previous = []
        for left, right in intervals:
            a, b = inverse_radius(left), inverse_radius(right)
            previous.extend([(-b, -a), (a, b)])
        intervals = previous
    return 0.5 * fsum(
        cdf(depth, min(right, 0.0)) - cdf(depth, left)
        for left, right in intervals if left < 0
    )

for depth in (6, 10, 14):
    ell, d2, d6, d10 = (event_mass(depth, r) for r in (0, 1, 3, 5))
    print(depth, f"{ell:.8f}", f"{d2:.8f}", f"{d2 / ell**2:.6f}",
          f"{d6 / d2:.6f}", f"{d10 / d2:.6f}")
~~~

</details>
