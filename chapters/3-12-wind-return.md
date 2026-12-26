# 第十二章 §12.184　把无界绕数放回可逆的二维返回

[§12.183](3-12-phase-winding.md#main)允许公共角绕多圈，但要求圈数有统一上界。现在把每组的绕数交给筛图决定。圆上的 $x\mapsto qx\bmod1$ 会丢掉原像编号，如何让返回可逆？

<a id="map"></a>

## 一　第二个坐标保存原像编号

固定[§12.176](3-12-phase-tree.md#setup)的速度列，条件信息 $\mathcal V$ 还包括选取绕数、平移和映射参数的筛表。给定这些量，另从[四重交汇的独立预留族](3-12-cross-fair.md#fair)生成两个连续均匀坐标。这里用到的是条件 Haar 分布。具体的筛表也可固定在原点，产生两个坐标的预留输入仍须留作平均。

沿用[§12.125 的保面积 Hénon 形式](3-12-fold-rule.md#henon)。在半开单位方形上定义
$$
K_a(x,y)=(\{1-ax^2-y\},x),\qquad
B_q(u,v)=\left(\{qu\},\frac{v+\lfloor qu\rfloor}{q}\right),
\quad q\in\mathbb N_{>0}.
\tag{1}
$$
花括号取小数部分。$K_a$ 是将第一坐标取模的分段映射，$B_q$ 为分成 $q$ 条的面包师变换。再记 $T_\theta(u,v)=(\{u+\theta\},v)$。把各速度组依出现次序编号，给第 $i$ 组规定
$$
C_i=T_{\theta_i} B_{q_i} K_{a_i},\qquad
F_i=C_{i+1}C_i^{-1},\qquad Z_1=C_1(V,Y_*),\qquad
Z_{i+1}=F_i Z_i .
\tag{2}
$$
这里 $\theta_i$ 用整圈作单位，等于[上一节](3-12-phase-winding.md#main)平移参数的一半。$V,Y_*$ 独立均匀。

**命题 12.434（非自治可逆返回）。** 对任意预先指定的正整数绕数，包括无界与非单调序列，(2) 每步都是保面积双射。取 $a_*=51/50$，令 $m_i=q_i(a_i-a_*)$，则第一坐标 $x_i$ 和折叠组相位 $w_i$ 满足
$$
U=\{1-a_*V^2-Y_*\},\qquad
x_i=\{q_iU-m_i V^2+\theta_i\},\qquad
w_i=\operatorname{dist}(2x_i,2\mathbb Z).
\tag{3}
$$
$U,V$ 仍独立均匀。给定 $V$ 后，每个 $w_i$ 单独均匀。

**证明。** 两个逆映射分别为
$$
K_a^{-1}(s,t)=(t,\{1-at^2-s\}),\qquad
B_q^{-1}(s,t)=\left(\frac{s+\lfloor qt\rfloor}{q},\{qt\}\right).
$$
直接代入即可，包括半开边界。各光滑分片的 Jacobian 行列式为一，分界集为零测集。复合相消给出 $Z_i=C_i(V,Y_*)$。条件于 $V$，第一步是均匀坐标的反射平移。整数倍和取小数部分保持圆的均匀分布，最后的三角折叠得到单位区间均匀分布。$\square$

[独立 Lean 文件](../lean/SieveWinding.lean)验证有限版本。把 $qN\times N$ 个格点重排为 $N\times qN$，第二坐标记录原来的条带号。连续双射的证明使用上面的逆式。

<a id="read"></a>

## 二　保留原来的谱计数

用[§12.168 的组内正反交替折叠](3-12-merge-fold.md#fold)和独立的均匀循环平移分配物理行。对 $\nu>0$、零位置势，记 $h_i$ 为组内分支数，$v_i$ 为实际速度，$y$ 为高度参数。第一阶奇分量在物理门槛 $\kappa\nu y$ 以下的正频率计数为
$$
Y(\nu y)=\sum_iG(z_i(y),w_i),\qquad
z_i(y)=\nu h_i\sqrt{((y/v_i)^2-1)_+},\qquad
G(z,w)=\#\{l\in\mathbb Z:|2l+w|\le z\}.
\tag{4}
$$
条件均值 $S_v=\sum_i z_i$ 保持原值。每一物理行角度比例依然均匀，给定相位以后仍用[同一自伴接合与紧预解式](3-12-merge-return.md#operator)。在组宽指数 $0<\alpha<1/2$ 时，[主部估计](3-12-phase-scale.md#linear)给出
$$
\sup_{R\le y\le2R}|S_v(\nu y)-\mathcal M(\nu y)|=o(R^{1/4}),
\qquad
\mathcal M(X)=X(\log X+\gamma+\log(2/\nu)-1).
\tag{5}
$$
以下只需追踪取整部分 $E(y)=Y(\nu y)-S_v(\nu y)$ 的窗方差
$$
\mathscr V_R=\frac1R\int_R^{2R}\mathbb E_{U,V}|E(y)|^2dy .
\tag{6}
$$

这一实现使用了[早期 Hénon 研究](2-6-henon-reversal.md#faithful)的二次踢动，另加分条重排。若 $a_i$ 全相同，二次项可并入公共角。参数随组改变时，差值会进入真正的协方差。式 (2) 明确给出了随时间变化的坐标变换，未从保面积性推出混合性或正熵。若坚持光滑环面双射且把第一坐标精确指定为 $qU$，诱导的整数矩阵第一行为 $(q,0)$，在 $q>1$ 时不可能有行列式 $\pm1$。分条的作用就在于保留这部分信息。

[§12.183　有界绕数](3-12-phase-winding.md#main) · [§12.185　二次踢动与共振](3-12-wind-slope.md#kernel) · [§11.36　实验](3-11-winding.md#figure)
