# 第十二章 §12.551　在第一张表上同时选择位置、根和基础角

<a id="main"></a>

## 一　两种取根和一个共享编号

固定[日程](3-12-sector-joint-plan.md#main)中第 $l$ 轮的一条奇分母支路。取
$$
 H=dC,\quad m=\lfloor G/H\rfloor,\quad G_0=Hm,\quad\theta=G_0/G,
 \quad K=(aG\pm 2R_g e_l)/C .
\tag{1}
$$
$K$ 用[原偏移](3-12-odd-scale-crt.md#main)中该支的符号，是正整数。$H$ 是扇区数，$H_i$ 才是周期的对数。把圆分成 $H$ 个等长扇区。扇区内第 $v$ 个位置的局部坐标、虚空间坐标分别为
$$
 x_v=(v+1/2)/m,\qquad X_{h,v}=(h+x_v)/H,\quad 0\le h<H .
$$
$h$ 是空间映射 $X\mapsto HX\bmod1$ 的原像编号。每个扇区使用同一张 $m$ 列掩码。用 $e(x)=\exp(2\pi\mathrm i x)$。对 $\xi,\tau=\pm1$，按以下概率做[最大欠额舍入](3-12-offcenter-table.md#main)，剩余为此支空位，
$$
 p_{\xi,\tau}(v)=\frac{6A_i}{4\theta}
       \big[1+\xi(-1)^{d+1}\cos(2\pi x_v)\big],
 \qquad \rho_\xi(t)=B_C(t)\big[1+\xi\cos(2\pi Kt)\big] .
\tag{2}
$$
其中 $B_C(Ct)=U_{l-1}(t)$，$U_{l-1}$ 的频率都被 $C$ 整除。密度归一化及非负性见[四类表](3-12-odd-scale-table.md#main)。

取 $l_0=\lceil120\log S\rceil$。在 $l\le l_0$ 时，取一个大于 $P$、量级为 $P\log S$ 的素数 $L$。在 $l>l_0$ 时取 $L=1$。令 $c(h)$ 为 $h\bmod L$ 再作一次固定置换。以下把共享同一张基础角表的扇区称为同色，$L$ 是颜色数。颜色只决定哪些扇区共用随机输入，不改变绕数。

## 二　把筛除记录接入三次选择

以下给出一条完全指定的规则。这里的筛除记录包含模型的[独立预留交汇](3-12-wind-return.md#map)。独立性针对模型平均，不能直接赋给固定整数序列。

1. 在该支取一次命中数 $c_*=\mathbf1_{3\mid(2G+1)}+\mathbf1_{5\mid(2G+1)}$。令 $B=\lceil P\log S\rceil$。浅轮取大于 $3^{c_*}B$ 的最小素数为 $L$，故对充分大 $S$ 有 $P<L\le18B<S$。按 $c_*$ 循环移位颜色，并用它旋转五个掩码类别的平局顺序。在同一物理块上联合配位时，以命中数、扇区号、列号和支路号确定字典序，在所有可行匹配中选按此序各列最靠近首选半格的一份。首选半格为最近半格再沿正向移 $c_*$ 格，等距时用较小列号。匹配存在性见[下一节](3-12-sector-joint-place.md#main)。
2. 对每个颜色及细类，在其活动编号上取[分位数随机树](3-12-recursive-lobes-sampling.md#haar)。不同支路、不同颜色、不同细类使用不相交的预留记录。树上每个公平位可由两条模十五记录比较命中数、平局重取的[筛除规则](3-12-root-order-tree.md#main)生成。将树的首位与 $c_*\bmod2$ 作异或。给定第一步的选择，这仍是原来的树律。用同一模板时同色同编号共享整条记录。
3. 设树给出的分位数为 $Y$，$F_\xi$ 是 $\rho_\xi$ 的分布函数。先选唯一编号 $0\le n<K$ 使 $F_\xi(n/K)\le Y<F_\xi((n+1)/K)$，再在该段解 $F_\xi((n+\zeta)/K)=Y$。用广义逆约定端点。取基础角 $\eta=(n+\zeta)/K$。$n$ 是角映射 $\eta\mapsto K\eta\bmod1$ 的根编号，$\zeta$ 为其像。由此 $n$ 和 $\zeta$ 共用同一个分位数。把两者分别独立均匀抽取会破坏 (2)。

实际列使用
$$
 qU+\eta+\frac{\tau C}{G}\psi_{ad}(w)\pmod1,\qquad
 w=2^{m_B-r}u\,C/G,\qquad q=fC/G .
\tag{3}
$$
三个候选层共用角表。$\psi_{ad}$ 仍为[平滑位置补偿](3-12-odd-scale-table.md#main)。这里的角根按载频 $K$ 取，未额外附上[上组的整包长表](3-12-root-order-bundle.md#main)。

**命题 12.830（共用记录的列角）。** 给定位置和配色，单列基础角的密度为 $\rho_\xi$。在 (3) 中保留单行角度均匀、可逆保面积、自伴性和紧预解式。将掩码和基础角分别换成概率与均值时，低空间模的理想读数与原件相同。

**证明。** 第三步实际给出 $F_\xi^{-1}(Y)$。条件于其他输入，$U$ 独立均匀，$q$ 为正整数。正阶位置导数与[原返回](3-12-odd-scale-table.md#main)相同，故可用[分条双射](3-12-dual-rule.md#model)与[原算子接合](3-12-merge-return.md#operator)。最后对 $h$ 求等比和，要求 $H\mid j$。扇区内一次余弦只留 $j=H$ 的正低频，虚表归一化 $\theta$ 正好消去 (2) 中的 $1/\theta$。对两个符号分别求和即得[原式 (4)](3-12-odd-scale-table.md#main)。$\square$

这一规则从第一张表起改变了基础角的联合分布。算术命中数直接改变共用组数和匹配顺序，预留交汇产生所需的分位数。下界中也会允许更一般的分组，检验哪些结论真正依赖循环次序。

[§12.550　标签](3-12-sector-joint-plan.md#main) · [§12.552　实际半格](3-12-sector-joint-place.md#main)
