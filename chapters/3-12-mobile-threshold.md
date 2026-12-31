# 第十二章 §12.260　任意振幅序列都留下四次根波动

<a id="main"></a>

## 一　先判定何时能守住四次根上界

**完成[定理 12.532](3-12-mobile-rule.md#main)的证明。** 对 $\epsilon_r=M_r^{-s}$，合并[两类能量的上界](3-12-mobile-split.md#main)与[移动下界](3-12-mobile-pair.md#sum)。$s<3$ 时移动能量发散，$s\ge3$ 时 $\mathcal I_R=\mathcal B_R+o(1)\asymp1$。再用[主部误差](3-12-wind-return.md#read)，得定理的式 (4)。对任意 $\epsilon_r=O(M_r^{-3})$，命题 12.535 同样给出 $\mathcal D_R=O(1)$ 和 $\mathcal I_R\asymp1$。

反过来，沿某列 $r\to\infty$ 有 $M^3\epsilon_r\to\infty$，其中 $M=p_r$。令 $K_1=1/\epsilon_r=o(M^3)$。当 $K_1\ge12$ 时，在 $[K_1/2,K_1]$ 中取所有不被三或 $M$ 整除的正整数 $k$。当 $K_1<12$ 时只取一。两种情形都有 $\gg K_1$ 个可用角阶，最大与最小之比至多二，而且 $k\epsilon_r\in[1/12,1]$。记最小者为 $k_-$，选择
$$
 R=\frac{X^2}{c M k_-},\qquad X=2^r .
$$
此处选择的是检验已给日程的高度。整段 $1\le t\le3/2$ 上，
$w/X=\sqrt{tk/k_-}\in[1,\sqrt3]$。$K_1=o(M^3)$ 保证所有项在截断内。对各 $k$ 用[两带共址引理](3-12-mobile-pair.md#main)，所选频带没有重复，于是
$$
 \frac{\mathscr V_R}{\sqrt R}
 \ \ge\ \mathcal D_R+o(1)
 \ \gg\ K_1(M/K_1)^{3/2}
 =\sqrt{M^3\epsilon_r}\ \longrightarrow\infty .
\tag{1}
$$
这就证明了式 (5)。$\square$

<a id="alias"></a>

## 二　整数频带里的额外项何时能有显著振幅

上面的反证只给出一列窗。若振幅在相邻层之间任意变化，能否让某些窗低于四次根？下面对每个大窗分别估计。

**引理 12.538（落回整数频带的高阶项）。** 在[两条整数频带](3-12-mobile-split.md#integer) $d=1,2$ 中，除去 $j=M l$ 的通常项，其余项必有 $k=aM,\ aj=d$。令 $y=M\epsilon_r$。对两支一致有
$$
 |D_{B,aM,\pm j}|\ll
 \begin{cases}
 y,&0\le y\le1,\\
 y^{-1/5},&1\le y\le M.
 \end{cases}
\tag{2}
$$

**证明。** 对充分大的层，$j=1,2$ 均非 $M$ 的倍数。小 $y$ 时减去常数一即可。对 $z=ay\ge1$，记连续 Fourier 系数为 $C_l(z)$。有
$$
 |C_l(z)|\ll z^{-1/5}\quad(l\in\mathbb Z),\qquad
 |C_l(z)|\ll_A |l|^{-A}\quad(|l|>C_0 z).
\tag{3}
$$
事实上 $F$ 的二至五阶导数不可能同时很小。由 $4F''+F^{(4)}=-3a_F\sin\theta$ 及其导数得统一正下界，其中 $a_F\ge.3$。减去 $l\theta/z$ 不改变这些导数。沿用[有限分段的振荡积分估计](3-12-dual-tail.md#main)，分段后使用二至五阶导数界，得第一式。第二式由周期分部积分。按[余数展开](3-12-mobile-rational.md#main)求和，$|l|\le C_0z$ 内每个余数类只有 $O(1+z/M)=O(1)$ 项，其余取 $A=3$ 即可。$\square$

<a id="all"></a>

## 三　每一个充分大的高度窗都有下界

**定理 12.539（全窗下界）。** 保留[新素数周期模型](3-12-mobile-rule.md#model)，允许任意逐层振幅 $0\le\epsilon_r\le1$，则
$$
 \boxed{\displaystyle \mathscr V_R\gg\sqrt R\qquad(R\ \text{充分大}).}
\tag{4}
$$

**证明第一步。** 只在 $\delta=1,2$ 中暂时去掉引理 12.538 的额外项，记剩余的和为 $A_1^0,A_2^0$。对于 $j=M l$，离散系数等于
$$
 D_{B,k,Ml}(u)=C_{l_r,V,0}(k\epsilon_r)+o(1)\qquad (k=1,2)
$$
且误差一致。故角系数 $B_{B,k,Ml}$ 是实数，并且在同一块内可忽略 $u$ 的变化。用 $\cos t\ge1-t^2/2$ 和
$\langle F^2\rangle\le(.5^2+.35^2)/2=.18625$，得
$$
 |C_{l_r,V,0}(\epsilon_r)|\ge.906875,\qquad
 |C_{l_r,V,0}(2\epsilon_r)|\ge.6275 .
\tag{5}
$$
单项的 $U$ 二范数等于系数模除以 $\sqrt2$。先证明
$$
 \int_1^2\mathbb E\big(|A_1^0|^2+|A_2^0|^2\big)\,dt\gg1 .
\tag{6}
$$

若 $\alpha<1/3$，两带中通常项的宽度修正都是 $o(1)$。令 $w=N\sqrt{ct}$。若 $w$ 所在层只有一块或两块绕数不同，第一带足够。若重复且绕数相同，固定 $V$，写 $\zeta=e(\eta_2-\eta_1-(m_2-m_1)V^2)$ 和 $b=|1+\zeta|$。$b\ge1/4$ 时仍用第一带。当 $b<1/4$，第二带地址 $w/\sqrt2,\sqrt2w$ 中一个留在重复层，另一个进入相邻单层，见[§12.209](3-12-joint-floor.md#small)。因为同层轮廓及振幅相同，重复项的系数模因子在第一角阶为 $b$，在第二角阶为 $2-b^2$。由反三角不等式，第二带的 $U$ 二范数乘 $\sqrt2$ 至少为
$$
 \min\big(.6275-1/4,\ (2-1/16)\cdot.6275-1\big)-o(1)>0 .
$$

若 $\alpha\ge1/3$，在第一带取长度 $1/2$ 的同层子窗。重复块的角系数为实数且二范数有统一正下界。若两块的宽度修正之差为 $\Delta$，则合计均方至少为两者均方之和乘 $1-|\cos(2\pi\Delta)|$。按[临界与大宽度的积分估计](3-12-joint-floor.md#large)，这个因子在子窗上积分有统一正下界。式 (6) 得证。

**第二步。** 固定小常数 $\eta>0$ 和大常数 $C>1$。若两带内所有可能活跃的额外项都满足 $M\epsilon_r<\eta$ 或 $M\epsilon_r>C$，由[整数项重数界](3-12-mobile-split.md#integer)及 (2)，恢复它们的二范数代价为 $O(\eta+C^{-1/5})$。先选好这两个常数，使代价小于 (6) 给出的二范数下界的一半，则 (4) 成立。

余下情形，存在一层有可能活跃的额外项满足 $\eta\le M\epsilon_r\le C$。因 $d=1,2$ 且 $k=aM$，该层必有 $X\asymp NM$。置
$$
 K_2=X^2/(cRM)\asymp M .
$$
取 $1.1K_2\le k\le1.4K_2$，去掉三与 $M$ 的倍数，仍有 $\gg M$ 个角阶。此时整窗上 $1.1\le(w/X)^2=tk/K_2\le2.8$。$k\epsilon_r$ 落在固定正紧区间，故[引理 12.536](3-12-mobile-pair.md#analytic)适用。每对非整数频带的权重有正下界，且互不重叠。因此 $\mathcal D_R\gg M$，这比 (4) 所需更强。两种情形覆盖每个充分大的 $R$。$\square$

所以，若某层恰有可能用高角阶抵消第一、第二整数频带，它还会在同一高度窗内激发一批分母为该层新素数的波。只调节层间剪切强度，无法把这批波和原来的两带一起压低。

[§12.259　移动波的下界](3-12-mobile-pair.md#sum) · [§12.261　重整化极限](3-12-mobile-limit.md#main)
