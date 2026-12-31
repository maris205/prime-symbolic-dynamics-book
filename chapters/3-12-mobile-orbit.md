# 第十二章 §12.262　重整化以后还看得见筛层吗

<a id="main"></a>

## 一　一组严格非恒定的周期函数

取[§12.261 的日程和 $G_D$](3-12-mobile-limit.md#main)。仅从公式具有周期还不能排除常数函数。下面直接比较两次读数。

**命题 12.541（相隔半个周期的差）。** 令 $\nu=1$，即 $c=1/2$。若 $D\ge24$ 且 $8\mid D$，则
$$
 \boxed{\displaystyle G_D(1/2)> G_D(1/2+D/2).}
\tag{1}
$$
特别地，$\alpha=1/25$ 给出一个有严格证明的实例。

**证明。** 把层重数写为 $1+\mathbf1_{D\mid r}$。平移 $T\mapsto T+D/2$ 使层号一律增加 $D/2$。因 $4\mid D/2$，探针命中数保持原值，来自重数一的部分完全相同。只须比较重复层多出的积分。暂时去掉共同因子 $\sqrt c/(4\pi^2)$。

取 $T=1/2$，则 $r=\lfloor\tfrac12\log_2(tx/j)\rfloor$。$j=1,\ 1\le x,t\le2$ 时，除去一个端点都有 $r=0$，故该矩形全部计入重复部分。对 $1\le x\le2$，由[半圈配对](3-12-dual-zero.md#pair)与 Cauchy–Schwarz，
$$
 W_{l,1}(x)\ge\tfrac12\sin^2(.3)\cos^2(.7)>.025.
$$
这里 $xa\in[.3,1]$ 且 $xb_F\le.7$，用 $\sin v/v$ 的单调性即可。数值下界也可用三次正弦与六次余弦的 Taylor 下界核对。故重复部分大于 $.025(2-\sqrt2)>.014$。

改取 $T=1/2+D/2$。若此时 $D\mid r$，必须有 $tx/j\ge2^D$ 或 $tx/j<2^{2-D}$。所有重复项的探针均为 $l=1$。大的一端要求 $x\ge2^{D-1}$，由 Parseval 有 $\sum_{j\ge1}W_{1,j}(x)\le1$，故这一端在积分 $t$ 前至多为 $2\cdot 2^{-(D-1)/2}$。

小的一端要求 $x<Aj$，其中 $A=2^{2-D}$。由 Parseval 和减去常数一的估计，$W_{1,j}(x)\le\min(1,x^2)$。因此
$$
\begin{aligned}
 \sum_{j\ge1}j^{-3/2}\int_0^{Aj}x^{-3/2}W_{1,j}(x)\,dx
 &\le \sum_{j\le1/A}\tfrac23 A^{3/2}
   +\tfrac83\sum_{j>1/A}j^{-3/2}\\
 &\le6\sqrt A .
\end{aligned}
$$
合并两端，乘回 $\int_1^2\sqrt t\,dt<1.22$，得到上界
$1.22(2\sqrt2+12)2^{-D/2}<.005$。两次读数严格分开。$\square$

<a id="critical"></a>

## 二　临界振幅的完整计数有两个相位

**推论 12.542（完整方差的极限区间）。** 在命题 12.541 的条件下取 $s=3$。存在连续的 $D$ 周期函数 $B_D$，使
$$
 \frac{\mathscr V_R}{N}
 =B_D(\log_2 N)+G_D(\log_2 N+2\log_2 m)+o(1).
\tag{2}
$$
当 $R$ 遍历趋于无穷的实高度，左边所有子列极限构成非退化闭区间
$$
 [\min B_D+\min G_D,\ \max B_D+\max G_D].
\tag{3}
$$
特别地，即使固定 $\log_2 N\bmod D$，也不收敛到唯一常数。

**证明。** 因 $s>1$，[整数频带](3-12-mobile-split.md#integer)给出 $\mathcal B_R+o(1)$。$1/(D+1)<1/3$，在[原整块公式](3-12-joint-energy.md#regimes)中可去掉宽度修正。定义
$$
\begin{aligned}
 b_r(k,U)&=\cos(2\pi kU)+\mathbf1_{D\mid r}\cos(4\pi kU),\\
 r_k(z,t,d)&=\left\lfloor z+\log_2\!\left(k\sqrt{ct/d}\right)\right\rfloor,\\
 B_D(z)&=\frac{\sqrt c}{\pi^2}\sum_{d\ge1}d^{-3/2}
 \int_1^2\sqrt t\,\mathbb E_U
 \left|\sum_{k\mid d}(-1)^{d/k} b_{r_k(z,t,d)}(k,U)\right|^2dt .
\end{aligned}
$$
各固定 $d$ 对应的层最终都离开初始块，故周期延拓不改变首项。由约数平方的可和界与换层点的零测性，$B_D$ 连续且以 $D$ 为周期。代入[移动能量公式](3-12-mobile-limit.md#main)得 (2)。

任给 $0\le z<D$，取 $N=2^{Dn+z}$，则第一个相位固定为 $z$。此时第二个相位模 $D$ 等于
$$
 z+2\log_2 p_{Dn+\lfloor z\rfloor}\pmod D .
$$
右边取模前严格增大并趋于无穷，相邻差由 $p_r\sim r\log r$ 趋零。对任意目标相位，取第一次越过该目标加上各个大周期倍数的项，超出量趋零。因此可以在保持第一个相位不动时逼近任意第二相位。反向由两个圆的紧致性，任意子列极限都来自某一对相位。连续函数在圆上的像是区间，故得 (3)。非退化性来自 (1)。$\square$

<a id="scope"></a>

## 三　哪些问题仍然开放

这里的极限区间属于高度窗和面积平均的谱计数。它没有选出自然筛原点的单条轨道，也没有给出黎曼零点谱的识别。定理 12.539 的机制依赖每层只读取一个新的素数周期，且重复块共用同一轮廓和慢变相位。

下一步可让新旧筛孔同时保留，例如在第 $r$ 层同时读取 $n\bmod p_{r-1}$ 和 $n\bmod p_r$。相邻层就共享一个分母因子。首先要分开只在一层出现的频带和真正跨层共享的频带，再检验每个活跃地址有没有可供抵消的伙伴。单独增加周期长度的收益已经由本组定理限定。

[§12.261　极限积分](3-12-mobile-limit.md#main) · [§12.255　临界律](3-12-mobile-rule.md#main) · [§11.44　图与数据](3-11-mobile.md#figure) · [§12.263　相邻层共享筛孔](3-12-shared-rule.md#model)
