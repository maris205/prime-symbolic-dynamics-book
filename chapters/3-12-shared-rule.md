# 第十二章 §12.263　相邻层共享一个素数

<a id="model"></a>

## 一　把最新两个筛孔放进同一次返回

[只读新素数](3-12-mobile-rule.md#model)时，非整数频带的既约分母锁定一层。现在让第 $r$ 层保留上一层刚读过的素数。先试最直接的乘积周期，再试[按奇偶分读](3-12-shared-parity.md#model)。两种做法都只把指定模坐标送入快相位，旧探针产生的双谐波仍然保留。这与[§12.40 的整轮命中记录](3-12-shared-hole.md#coding)有不同的读数范围。

记 $X=2^r$ 为组数，$n=X+i,\ u=n/X$。在相邻两层写
$$
 a=p_{r-1},\quad b=p_r,\quad d=p_{r+1},\qquad M_r=ab,\quad M_{r+1}=bd .
\tag{1}
$$
以下只讨论充分大的层。初始有限个物理块沿用旧规则。取 $N=\sqrt R,\ c=\nu/2,\ m=p_{\lfloor\log_2 N\rfloor}$。在[统一截断](3-12-mobile-tail.md#main)的所有层中，$a,b,d$ 都是 $(1+o(1))m$。

在[§12.255 的记号](3-12-mobile-rule.md#model)下，令 $F_r=F_{l_r,V}$，乘积周期的读法为
$$
 x_n=\left\{q_BU-m_BV^2+\eta_B+
 \frac{\epsilon_r}{2\pi} F_r\big(2\pi(n/M_r+P_r(u)+\tau_B)\big)
 +\theta_n^{\rm end}\right\}.
\tag{2}
$$
由中国剩余定理，$n\bmod a$ 与 $n\bmod b$ 共同决定 $n\bmod ab$。每个物理块的相位标号预先确定。重复块共用本层的 $\epsilon_r,F_r,P_r$，可以各选 $\tau_B,\eta_B,q_B,m_B$。允许把原 $P_r$ 换成任意预定、各固定阶导数一致有界的光滑慢相位。保持 $0<\alpha<1/2$、调和速度、原端部权重和分余数翻转表。

角与空间平移也可由[预留的筛除交汇](3-12-wind-return.md#map)抽取，独立于公共坐标 $U,V$ 和端部表。给定这些标号及 $V$ 后，$U$ 仍均匀，额外踢动仍是 $V^2$ 的仿射函数。沿用[双谐波的可逆构造](3-12-dual-rule.md#model)，分片保面积性、单行角度均匀性、自伴接合和紧预解式都保持。记 $\mathscr V_R$ 为[完整中心计数的窗均方](3-12-wind-return.md#read)。涉及随机标号时，除非明确固定，期望也包括这些标号。

<a id="main"></a>

## 二　乘积周期保留了多少本层独有的能量

**定理 12.543（相邻素数的乘积周期）。** 若 $\epsilon_r=M_r^{-s}$，$s\ge0$ 固定，则每个充分大的高度窗都满足
$$
 \boxed{\displaystyle
 \mathscr V_R\asymp N(1+m^{3-s}),\qquad
 \|Y-\mathcal M\|_2\asymp R^{1/4}(1+m^{(3-s)/2}).}
\tag{3}
$$
对任意预定的 $0\le\epsilon_r\le1$，仍有
$$
 \boxed{\displaystyle
 \mathscr V_R\gg N,\qquad
 \mathscr V_R=O(N)\ \Longleftrightarrow\
 \sup_r M_r^3\epsilon_r<\infty.}
\tag{4}
$$
重复块的空间平移在这里可以不同，证明会保留这项差。结论对每套预定日程的几乎每张固定端部表也成立。

更具体地，若 $\epsilon_r=M_r^{-s}$，既约分母同时含有两个素数的频带贡献 $\asymp m^{3-s}$ 的归一化能量。既约分母为单个素数的能量及其中跨层交叉项绝对值之和都至多为
$$
 O\big(\min(m^{3/2},m^{2-s})\big).
\tag{5}
$$
这里能量均指方差除以 $N$。单素数频带相对双素数频带至多占 $O(1/m)$。在 $s=3$ 的临界点，单素数频带的总贡献已经是 $o(1)$。

<a id="address"></a>

## 三　哪些地址可以相遇

对角阶 $k$ 与格点指标 $j$，保留[有理频带与驻点地址](3-12-mobile-rational.md#main)
$$
 \delta=kj/M_r,\qquad w_k=kN\sqrt{ct/\delta}.
$$
若下一层 $(k',j')$ 与之同频，则因 $\gcd(a,d)=1$，
$$
 \frac{kj}{ab}=\frac{k'j'}{bd}
 \quad\Longleftrightarrow\quad
 kj=a l,\quad k'j'=d l\quad(l\in\mathbb Z_{>0}).
\tag{6}
$$
此时公共标号为 $l/b$。它在 $b\mid l$ 时落入整数频带。若两地址分别在 $[X,2X)$ 和 $[2X,4X)$，则
$$
 1<\frac{w_{k'}}{w_k}=\frac{k'}k<4 .
$$
同角阶不可能相遇。再要公共角频率相同，还须 $kq_B=k'q_{B'}$，故后一块的绕数必须降低。[Lean 文件](../lean/SharedHoles.lean)核对这些整数关系和下述两倍地址的特例。

例如 $k=a,\ k'=2d,\ j=2,\ j'=1$ 给出 $\delta=2/b$，地址比为 $2d/a$。若改为按奇偶分读同一素数，就能用 $k=1,\ k'=2$ 取得精确的两倍地址。下面先计算乘积周期的限制，再实际构造两种负相关。

[§12.262　单素数模型](3-12-mobile-orbit.md#scope) · [§12.264　频带分类](3-12-shared-bands.md#main) · [§11.45　实算](3-11-shared.md#figure)
