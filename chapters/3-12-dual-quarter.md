# 第十二章 §12.252　八类返回的最低两条频带

<a id="main"></a>

## 一　八点采样能否把第二角阶误认为第二空间频率

使用[§12.251 的八点系数](3-12-dual-poisson.md#main)，固定 $V$。取
$$
.30\le a\le.50,\qquad .20\le b\le.35
$$
及任意相位差、八点网格的任意共同平移。这个矩形包含[筛孔公式](3-12-dual-rule.md#model)在整个 $V\in[0,1]$ 上的取值。

**引理 12.529（八点的振幅间隔）。** 一致有
$$
s_{1,1}>.13,\quad
.08<s_{1,2}<.184,\quad
s_{2,1}>.215,\quad
|D_{B,1,\pm1}|>.09 .
\tag{1}
$$

**证明。** 记八点平均为 $\langle\cdot\rangle_8$，$x=a\sin\theta,\ G=\sin(2\theta+\phi),\ y=bG$。关于 $\theta$ 的正弦和 $G$ 均有平方均值 $1/2$，分别在 $\pm1$ 和 $\pm2$ 空间阶上。因此将 $\sin(kF)$ 与相应测试函数作内积，其绝对值至多为 $s_{k,j}$。按相隔半圈的点配对，再用 $\sin t/t$ 的单调性，得
$$
\begin{aligned}
s_{k,1}&\ge\langle\sin\theta\sin(kx)\cos(ky)\rangle_8
             \ge\tfrac12\sin(ka)\cos(kb) \quad(k=1,2),\\
s_{1,2}&\ge\langle G\sin y\cos x\rangle_8
             \ge\tfrac12\sin b\cos a .
\end{aligned}
$$
例如 $\sin(.6)\cos(.7)/2>.215$，用交错级数取 $\sin$ 到三次、$\cos$ 到六次的下界即足够。

空间二阶只能来自偶频部分 $\cos x\exp(\mathrm i y)$。先减去常数一，再用八点 Parseval，
$$
2s_{1,2}^2
\le\langle|\cos x\exp(\mathrm i y)-1|^2\rangle_8
\le\langle x^4/4+y^2\rangle_8
=3a^4/32+b^2/2 .
$$
这给出上界。最后在[单支估计](3-12-dual-escape.md#coefficient)中用 $\langle|\sin\theta|^3\rangle_8\le1/2$，得
$$
|D_{B,1,\pm1}|\ge a(1/2-a^2/12-b/2)>.09.
$$
$\square$

<a id="two"></a>

## 二　当组宽修正趋零时

**完成定理 12.526 的证明。** 先取 $0<\alpha<1/3$。在[全谱公式](3-12-dual-poisson.md#formula)中只需 $d=1,2$，这两条带的宽度修正均为 $o(1)$。令 $w=\sqrt8\,y$。第一带在 $w$ 读取 $(k,j)=(1,1)$，第二带分别在 $w/\sqrt2$ 与 $\sqrt2w$ 读取 $(1,2)$ 与 $(2,1)$。

若 $w$ 所在层只有一块，第一带已有正下界。若有两块但绕数不同，两个正负频率对在 $U$ 上正交，结论相同。现在令该层重复且两块共用绕数。它们按[§12.250 的规定](3-12-dual-cycle.md#main)使用相同轮廓和慢变位置。记
$$
\zeta=e\big(\eta_2-\eta_1-(m_2-m_1)V^2\big),\qquad
\delta=|1+\zeta|.
$$
第一带两项合计的 $U$ 二范数为 $\delta s_{1,1}/\sqrt2$。若 $\delta>1/2$ 即告完成。若 $\delta\le1/2$，第二带的两个地址恰有一个留在重复层，另一个在相邻单层。相邻层必单的证明见[§12.209](3-12-joint-floor.md#small)。

- $w/\sqrt2$ 在重复层时，它的两项合计至多 $\delta\cdot.184/\sqrt2$，另一单项至少 $.215/\sqrt2$。
- $\sqrt2w$ 在重复层时，其两项因子模为 $|1+\zeta^2|=2-\delta^2$，合计至少 $(2-\delta^2)\cdot.215/\sqrt2$，另一单项至多 $.184/\sqrt2$。

由反三角不等式，第二带两种情形都有统一正下界。这里比较的是包含两个公共角符号的二范数，无须令两条复波的格点相位相同。因此两带的能量之和在每个高度都有统一正下界，忽略分界点不影响积分。

<a id="wide"></a>

## 三　组宽修正达到常数或继续增大时

取 $1/3\le\alpha<1/2$，只读第一带。$w$ 在本窗最多穿过一个二进分界，至少有一个长度不小于 $1/2$ 的子区间使用同一层。单层或不同绕数已由上段处理。若同绕数的两个块相遇，令 $\Delta$ 为两个实际宽度修正之差。由[正负支公式](3-12-dual-poisson.md#main)及 (1)，合计的 $U$ 均方至少为
$$
\frac{.09^2}{4}\left(
 |1+e(\Delta)\zeta|^2+|1+e(\Delta)\overline\zeta|^2\right)
\ge .09^2\big(1-|\cos(2\pi\Delta)|\big).
$$
两组宽分别为 $h,2h$。[实际相位展开](3-12-joint-poisson.md#width)中取 $k=1,\ d/8=1/8$，给出
$$
\Delta(t)=-\frac{3c^{3/2}h^2}{2\sqrt{t/8}\,N}
 +O(h^4/N^3)
$$
并有相应的前两阶导数界。临界 $\alpha=1/3$ 时 $h^2/N$ 在正紧区间内。由连续性与参数紧致性，上式余项去掉后，$1-|\cos|$ 在任一长度 $1/2$ 的子区间上积分都有统一正下界。若 $\alpha>1/3$，则 $|\Delta'|\asymp h^2/N\to\infty$，$|\Delta''|\ll h^2/N$。用 $1-|\cos x|\ge\sin^2 x/2$ 和一次分部积分即可。

故所有情形下[§12.251 式 (4)](3-12-dual-poisson.md#formula)给出 $\mathscr V_R\gg\sqrt R$，与首项级数的上界合并。再用[计数主部误差](3-12-wind-return.md#read)，得到[定理 12.526](3-12-dual-cycle.md#main)。$\square$

## 四　两种读取速度留下的区别

在 $\sqrt X$ 圈的读法中，[局部三项](3-12-dual-rate.md#main)可以低于四次根，但未配对的低阶波给出[同窗全谱下界](3-12-dual-escape.md#same)。八个余数类的读法把主导组数从 $R^{2/3}$ 移回 $\sqrt R$，使完整计数在所有大窗恰有四次根量级。八点采样的双谐波仍满足 $s_{2,1}>s_{1,2}$ 的严格振幅间隔，因而未能把这个量级继续压低。

若重复层的两个块分别选择八点读数，第二部分不再能提出同一个振幅。[下一节](3-12-dual-separation.md#main)改用同一相对位置上两条波的解析性，在整个位置区间上比较它们，进而把下界推广到[任意固定采样周期](3-12-dual-period.md#main)。

[§12.250　模型](3-12-dual-cycle.md#main) · [§12.251　全谱公式](3-12-dual-poisson.md#formula) · [§11.43　数值核对](3-11-dual.md#eight)
