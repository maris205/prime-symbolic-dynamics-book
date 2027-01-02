# 第十二章 §12.563　跨颜色共同抽样要满足怎样的聚集条件

<a id="main"></a>

## 一　同时量两个尺度

给定[共同网格](3-12-sector-joint-kernel.md#main)，令
$$
 \rho(u,z)=U_*Y\|x_u-x_z\|+a_*Y\|\eta_u-\eta_z\| .
$$
对每个试验点 $u$ 和全部实际提升点 $z$，定义
$$
 n_Y(u)=\left[\sum_{z\in\lambda}\exp(-c_1\sqrt{\rho(u,z)})\right]_Q,\qquad
 m_{Y,D}(u)=\left[\sum_{z\in\lambda}
       \mathbf 1_{\rho(u,z)\le c_2/D}\right]_Q .
\tag{1}
$$
方括号表示对试验点 $u$ 的空间坐标作 $Q$ 次平移平均。上式按重数计点，不乘质量。$c_1,c_2$ 为充分小的固定正数。$n_Y$ 看一个较宽的邻域，$m_{Y,D}$ 在两个方向同时收窄 $D$ 倍。若 $u$ 在 $\mu_C$ 的支撑上，整组空间根都在 $\lambda_C$ 中，故 $m_{Y,D}(u)\ge1$。

**推论 12.842（密集程度的必要变化）。** 有固定 $\epsilon>0$，对 $2\le D,\ b^{-1}\le Y,\ DY\le1$，
$$
 \boxed{\displaystyle
 \mathcal F\gg\frac1{DY}
 \sum_g\mathbb E\int_{\{n_Y\le\epsilon D m_{Y,D}\}}
                         m_{Y,D}\,d\mu_C .}
\tag{2}
$$
尤其令 $2\le D\le b,\ Y=1/D$。若 $\mathcal F=o(1)$，则对每一预定的 $D=D(b)$，除合计期望质量 $o(1)$ 外，所有受检点都必须满足
$$
 n_{1/D}>\epsilon D m_{1/D,D}\ge\epsilon D .
\tag{3}
$$
这是逐个尺度的断言，未把不同尺度的例外集合视为同一集合。

**证明。** [斜率核](3-12-growth-exponent-kernel.md#main)的支撑满足 $|k|\le Da_*Y,\ |j|\le2DU_*Y$，全部系数非负。故在 $\rho(u,z)\le c_2/D$ 的邻域内，每项实部都至少为其原点值的一半。全核非负，原点值 $\gg D$。结合低角阶部分的衰减得
$$
 h\gg D m_{Y,D},\qquad |h-v|\ll n_Y.
$$
选足够小的 $\epsilon$，在 (2) 的积分范围内 $v\ge h/2$。代入[加权下界](3-12-sector-joint-kernel.md#main)即得 (2)，再用 $m_{Y,D}\ge1$ 得 (3)。$\square$

例如在 $ad\le P$ 的日程中，只追踪 $1\le a/d\le1.01$ 的第一轮正支一个细类。这样的标签有 $\asymp P$ 对。共同位置窗内每对的细类质量合计 $\asymp\sum A_i=1$，故受检质量总计 $\asymp P$。若在某个 $D$ 上有固定比例的受检质量落入 (2) 的集合，则 $\mathcal F\gg P$。这个检验不要求先找出独立的颜色。

## 二　仅靠复制完全重合的点会怎样

若所有点整体重复同样多次，(1) 的两项同步放大，二者的比值没有改善。若要满足 (3)，需要在较宽的邻域里找到许多新邻点，而在较细的邻域内避免同比增长。这里计入同一分母的全部可命中列，不能只数自己那张表上的点。满足 (3) 仍只是必要条件，远不足以保证各 Fourier 系数相消。

[§12.562　加权下界](3-12-sector-joint-kernel.md#main) · [§12.564　下一步](3-12-sector-joint-limits.md#main)
