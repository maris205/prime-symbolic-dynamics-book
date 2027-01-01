# 第十二章 §12.388　一行如何同时参与两条边

<a id="setup"></a>

## 一　按层距分配振幅和宽度

沿用[四个顶点及其日程](3-12-shared-grid-schedule.md#main)。在每个 $r$ 预先选取 $\xi\le m\le1$，$m$ 表示希望补回的中心振幅。固定每个谐波的一组[权重](3-12-shared-grid-weights.md#main)，满足该节 (1) 和 $|\lambda_{e,C,n}|\le1$。定义
$$
 a_j=\frac{m}{jT},\qquad
 w_j=\frac{T}{mjb^2},\qquad
 X=\frac{m^3}{\xi^2},\qquad
 \sum_j a_j=m,\quad \sum_j a_j^2/w_j=X .
\tag{1}
$$
$\sqrt{a_j w_j}=1/(jb)$。同一尺度的两个端点在公共网格上使用完全相同的宽度。取 $L=32D+1$，每条边分配的列比例为 $A_j=8D^2 a_j$，充分大时 $2A_j<1$。

<a id="main"></a>

## 二　每列只用一个角度

**引理 12.669（两条边的同时实现）。** 在顶点 $C$ 的每块上，令 $H=H_{j,C}$，$x_s=C(s+1/2)/H$。对两条入射边各设 $L$ 个类 $(e,v)$，$0\le v<L$，取
$$
 p_{e,v}(x)=\frac{A_j}L\left[
 1+\frac1{2D^2}\sum_{n=1}^{D}(-1)^{n+1}\lambda_{e,C,n}
             \cos(2\pi nx)\cos(2\pi nv/L)\right].
\tag{2}
$$
不活动类占 $1-2A_j$。这些概率可实现为一张预定的可测返回表。对 $0<l/H<1/2$，将列分类换成概率、再对整数平移取均值所得的理想空间读数只在 $l=nC$ 出现。写 $G=G_{j,e}, d=H/G, F=\lfloor w_jG\rfloor$。去掉余弦因子 $1/2$，每条边在 $y=k/\kappa$ 的理想读数为
$$
 (-1)^{n+1}a_j\lambda_{e,C,n} B_n(\varepsilon y)\beta_F(\varepsilon y)
 \ \mathbf1_{\,Gy\in C\mathbb Z},\qquad \varepsilon=\pm1,
\tag{3}
$$
其中 $B_n$ 沿用[有限相位平均](3-12-mixed-network-envelope.md#main)。须另满足地址条件。

**证明。** 括号在 $[1/2,3/2]$ 内，按 $v$ 求和为每边 $A_j$。对全部 $2L+1$ 类一次使用[最大欠额舍入](3-12-offcenter-table.md#main)，各类在循环区间上的计数偏差为 $O_D(1)$。在类内用独立的[分层序列](3-12-sync-table.md#strata)，取
$$
 J_e(Y)=G\lfloor dY\rfloor+\lfloor F\{dY\}\rfloor,\qquad
 \phi_s=(J_e(Y_t)+v/L)/\kappa .
\tag{4}
$$
$t$ 为本类编号。相邻的两块使用相同分类，各块各类的硬币用 $V$ 的互不相交位。每个活动列取本顶点的 $q$，不活动列用绕数一、相位零。

(2) 的正空间指数给出 $l=nC$，半格相位抵消，两个余弦及 $A_j$ 给出 (3) 的常数。整数平均由[复制造成的零点](3-12-shared-grid-pair.md#main)给出，因为 $Hy=kC$，$d\mid kC$ 等价于 $d\mid k$，又等价于 $Gy\in C\mathbb Z$。在 $|y-n|<1/16$ 时，由[原地址区间](3-12-mixed-network-envelope.md#range)，两块中恰有一块读到该频率。$\square$

同一列只有一个相位。顶点的两类边在空间 Fourier 系数中相加。相位不随位置变化，给定 $V$ 后 $qU+\phi_s$ 仍均匀。[分条前水平剪切](3-12-dual-rule.md#model)和[自伴接合](3-12-merge-return.md#operator)保证可逆保面积性、自伴性和紧预解式。整个日程固定后，返回不再读取观测窗。

[§12.387　权重](3-12-shared-grid-weights.md#main) · [§12.389　逐块原权重](3-12-shared-grid-budget.md#main)
