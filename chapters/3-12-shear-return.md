# 第十二章 §12.213　在驻相区间内改变剪切

[§12.212 的四带下界](3-12-joint-finite.md#four)依赖同一个位置反复读到同一个角。若角度恰好在驻相区间内开始转动，整条波还会服从倍角多项式吗？本节起取
$$
0<\alpha<1/3,\quad \nu>0,\quad c=\nu/2,\quad
N=\sqrt R,\quad e(v)=\exp(2\pi\mathrm i v).
$$
这是[上一组相邻配对](3-12-joint-gain.md#main)能持续降低方差首项的范围。保留零位置势、调和平均速度和全部谱线。以 $B=2^{b+1}$，$h=2^{1+\lfloor\alpha b\rfloor}$，$X=B/h$ 表示块、组宽和组数，$p=\alpha/(1-\alpha)<1/2$，故 $h\asymp X^p$。写 $n=X+i$，$0\le i<X$，
$$
\frac1{v_i}=\frac1h\sum_{a=0}^{h-1}\frac1{hn-1+a},
\qquad z_i(t)=\nu h\sqrt{((Rt/v_i)^2-1)_+},\qquad 1\le t\le2 .
\tag{1}
$$

<a id="rule"></a>

## 一　由筛孔重数决定往返幅度

取[原有的筛孔探针](3-12-near-return.md#bits)，只读取模三和模五两次筛除的交汇。令
$$
\begin{aligned}
 c_X&=\mathbf1_{3\mid 2X+7}+\mathbf1_{5\mid 2X+7},\qquad
 \lambda_X=(2+c_X)/4,\\
 \beta_B(V)&=\frac{2+c_X+1/4+\lambda_X(V^2-1/4)}{10},\qquad
 f_B(s,V)=\frac{\beta_B(V)}{2\pi}\sin(2\pi s).
\end{aligned}
\tag{2}
$$
例如 $X=2^{4a+2}$ 时两次都命中。筛孔同时决定平移量和二次踢动的变化幅度，组序号给出周期内的位置。在 $V=1/2$ 的实验切片上，$\beta_B=(2+c_X+1/4)/10$。以后也允许任意预定的可测函数 $1/5\le\beta_B(V)\le1/2$。设 $U,V$ 为[筛除交汇预留的两个均匀坐标](3-12-wind-return.md#map)，彼此独立。取任意正整数 $q_B$ 和实数 $m_B,\eta_B$，置
$$
x_B=\{q_BU-m_BV^2+\eta_B\},\qquad
x_i=\{x_B+f_B(n/\sqrt X,V)+\theta_i\}.
\tag{3}
$$
$\theta_i$ 是[§12.201 的端部平移](3-12-near-taper.md#rule)，中段取零。端部表由额外预留的独立位 $W$ 生成，用下述固定表结论后也可在观测前固定。本文不把参与 $\beta_B$ 的 $V$ 同时当作独立翻转表。所有规则均不读取 $R,t$。

**命题 12.480（可逆实现）。** (3) 由非自治、分片保面积的二维返回实现。给定 $V,W$ 后每组的角仍单独均匀。经过组内折叠与循环分配，每条物理行的角度均匀。原有的自伴接合与紧预解式不变。

**证明。** 记 $s_i=\sin(2\pi n/\sqrt X)/(20\pi)$。在[§12.184 的记号](3-12-wind-return.md#map)下取
$$
C_i=T_{\eta_B+(2+c_X+(1-\lambda_X)/4)s_i}B_{q_B}
 K_{a_*+(m_B-\lambda_X s_i)/q_B},\qquad F_i=C_{i+1}C_i^{-1}.
\tag{4}
$$
固定 $W$ 后，平移、分条、二次踢动各自保面积且可逆。$C_i(V,Y_*)$ 的第一坐标正是 (3)。$U$ 在给定 $V,W$ 后仍均匀，正整数倍加平移保圆周均匀。最后两项分别沿用[组内分配](3-12-merge-fold.md#fold)和[算子定义](3-12-merge-return.md#operator)。$\square$

这里的二次踢动随组序号改变。也可把 (2) 整体放进[分条前的可测剪切](3-12-near-return.md#map)。下文另用 $f_B(s,V)=s$ 作单向转动对照，它只需改变平移。两种相位在约 $\sqrt X$ 个组内都变化固定量，正弦相位一周期后回到起点。

<a id="centering"></a>

## 二　同一套计数，两种需要控制的尺度

记 $\mathscr V_R$ 为[实际计数减条件均值后的窗均方](3-12-wind-return.md#read)。以下二范数对高度和公共面积积分，表尚未固定时也对 $W$ 积分。置
$$
C_{B,k}(s)=\cos\big(2\pi k(x_B+f_B(s,V))\big),\qquad
M_B=\frac2\pi\sum_{k\ge1}\frac1k\sum_{i<X}
 w_i C_{B,k}(n/\sqrt X)\sin(\pi k z_i).
\tag{5}
$$
$w_i$ 是原来的端部保留概率。固定 $U,V,t$ 后先对 $W$ 积分，得到的中心计数就是 $\sum_B M_B$。

**引理 12.481（端部表的误差）。** 对任意固定的上述日程，用 $E_B$ 表示实际中心计数减 $M_B$，有
$$
\sum_B\|E_B\|_2=o(\sqrt R).
\tag{6}
$$
对几乎每张预先固定的表也成立。若只取 $X\asymp\sqrt R$ 的块，右边可换成 $o(R^{1/4})$。

**证明。** 给定各角，每一端仍是[逐位方差公式](3-12-near-variance.md#energy)中的有界函数族。角随组号变化，直接用每层 $O(L/D)$ 的粗界并对二次幂 $D$ 求和，得 $\|E_B\|_2^2\ll L$。这里 $L\asymp XB^{-\alpha/4}$。对 $B\le8R$ 几何求和给出 $O(R^{(1-5\alpha/4)/2})$。对临界块则为 $O(R^{1/4}R^{-\alpha/(16(1-\alpha))})$。两个界都有固定的负幂节省。由[§12.204 的二进窗求和](3-12-near-floor.md#fixed)，先对每一张表计算高度与面积二范数，再对表平均，结论对几乎每张表成立。临界块可把固定的尺度区间略加宽后作同一覆盖。这里固定表的零测例外允许依赖所选日程。$\square$

在 $X\asymp\sqrt R$ 上，要考察原先的驻相振幅。在 $X\asymp R^{2/3}$ 上，则有 $R/X^2\asymp X^{-1/2}$，门槛的相邻变化率与剪切的空间频率同阶。后一批块也必须列入全谱估计。

[§12.212　原四带证明](3-12-joint-finite.md#four) · [§12.214　驻相振幅](3-12-shear-fresnel.md#main) · [§11.40　实验](3-11-stationary-shear.md#figure)
