# 第十二章 §12.259　在同一地址读两条移动频带

<a id="main"></a>

## 一　分母、地址与角阶同时锁定

取[有理频带公式](3-12-mobile-rational.md#main)。给定层 $r$ 和正整数 $k$，要求
$$
 3\nmid k,\qquad M_r\nmid k,\qquad M_r>3.
$$
令 $M=M_r,\ X=2^r$。记
$$
 w=N\sqrt{ctkM},\qquad x=k\epsilon_r,\qquad
 \delta=k/M,\qquad \delta'=4k/M .
\tag{1}
$$
以下各项取在[截断](3-12-mobile-tail.md#main)内，特别要求该层保留且 $2k\le K$。

**引理 12.536（两带共址）。** 若 $X\le w<2X$，则 (1) 的两个频带分别只含该层的 $(k,1)$ 与 $(2k,2)$。若 $x$ 在某个固定的正紧区间 $[a,b]$ 内，对充分大的 $M$ 一致有
$$
 \mathbb E_{U,V}\left(|A_\delta(t)|^2+\tfrac18|A_{\delta'}(t)|^2\right)
 \gg_{a,b}1 .
\tag{2}
$$
常数不依赖重复层内两块所选的绕数、踢动标号或角平移。

**证明第一步。** 两个分数的既约分母都是 $M$，因而其他层无法进入。对 $\lambda=1,2$，若 $k'j'=\lambda^2k$，则该项地址为 $\lambda w/j'$。落在 $[X,2X)$ 要求 $\lambda/2<j'<2\lambda$。对第一带仅有 $j'=1$。对第二带 $j'=2$ 或 $3$，但 $3\nmid4k$，故只余 $j'=2$。两个实际地址都等于 $w$。见[独立 Lean 文件](../lean/MobilePeriod.lean)。

<a id="pair"></a>

## 二　任意组宽下的倍角关系

**第二步。** 令 $u=w/X$。固定 $V$ 后，任取公共角的一个符号 $\sigma=\pm1$。在 (1) 两带中，同一符号的角系数模分别为
$$
 \tfrac12|D_{B,k,\sigma}(u)|,\qquad
 \tfrac12|D_{B,2k,2\sigma}(u)|.
$$
只有一块或两块绕数不同时，投影到一块的角频率即可。若两块绕数相同，因 $F,P,\epsilon_r$ 同层共用，两个块在第一带的相位比为
$$
 \zeta_\sigma=e\big(\Delta_{2,k,\delta}-\Delta_{1,k,\delta}
       +\sigma k(\eta_2-\eta_1-(m_2-m_1)V^2)\big),
$$
下标 $1,2$ 表示两个物理块。由[真实宽度修正的倍角式](3-12-mobile-rational.md#main)，第二带的比恰为 $\zeta_\sigma^2$。即使相位修正随高度快速转动，此等式仍精确成立。由
$$
 |1+\zeta|^2+|1+\zeta^2|\ge 2\qquad(|\zeta|=1)
$$
可知两个模至少有一个不小于一。第二带的能量权重为第一带的 $4^{-3/2}=1/8$，故 (2) 的左侧对任意固定符号至少为
$$
 \frac1{32}\int_0^1
 \min\big(|D_{B,k,\sigma}(u)|^2,\ |D_{B,2k,2\sigma}(u)|^2\big)\,dV .
\tag{3}
$$

当 $a\le x\le1$ 时有直接的振幅保证。[第一频率的单支界](3-12-dual-escape.md#coefficient)对 $xF$ 的两支都给出正下界。对 $2xF$，由[半圈配对](3-12-dual-zero.md#pair)得
$$
 \langle\sin(2\theta+\phi)\sin(2xF)\rangle
 \ge\tfrac12\sin(2xb_F)\cos(2xa_F)>0 ,
$$
这里 $a_F$ 表示[§12.255 式 (2)](3-12-mobile-rule.md#model)的第一振幅。故第二频率至少有一支足够大，可逐个 $V$ 选择这一支，再积分。离散系数与相应连续系数乘 $e(jP_r(u))$ 相差 $o(1)$，由一致光滑性和[余数展开](3-12-mobile-rational.md#main)即得。

<a id="analytic"></a>

## 三　当倍率落在任意正紧区间

**第三步。** 为处理稍后的整数频带，需要把 (2) 延伸到任意有限的 $b$。只取 $\sigma=+1$。对固定 $x>0$，只要证明 $C_{l,V,1}(x)$ 与 $C_{l,V,2}(2x)$ 各自关于 $V^2$ 不恒为零，(3) 的连续版本就严格为正。因为零集测度为零，且此积分对 $x$ 连续，由紧致性与有限个命中数即可得到统一下界。

令 $v=V^2$，写 $20F=A(\theta)+vG(\theta)$，其中
$$
 G(\theta)=2\sin\theta+\sin(2\theta+\phi),\qquad
 \phi\in\{\pi/3,2\pi/3,\pi\}.
$$
系数关于 $v$ 是整函数。取 $v=\mathrm i T$，对应正倍率 $y=x$ 或 $2x$，将积分除以 $\langle\exp(-yTG/20)\rangle$。所得平均的权重集中在 $G$ 的唯一最小点。事实上
$$
 G'=4\cos((3\theta+\phi)/2)\cos((\theta+\phi)/2).
$$
候选点 $\theta_h=(\pi-\phi+2\pi h)/3$，$h=0,1,2$，对应值 $3\sin\theta_h$。其余候选 $\pi-\phi$ 对应值 $\sin\phi$。只有 $\theta_2$ 的值为负。任意小邻域以外的质量因此指数趋零。归一化积分趋于 $\exp(\mathrm i y A(\theta_2)/20-\mathrm i j\theta_2)$，模为一。故两个整函数都不恒零，得到 (2)。$\square$

<a id="sum"></a>

## 四　把约 $m^s$ 个角阶合起来

**推论 12.537（移动能量的匹配下界）。** 若 $\epsilon_r=M_r^{-s}$，$s\ge0$ 固定，则
$$
 \mathcal D_R\asymp m^{(3-s)/2}.
\tag{4}
$$

**证明。** 上界见[命题 12.535](3-12-mobile-split.md#main)。$s=0$ 取 $k=1$。$s>0$ 令 $K_0=m^s$，取 $0.4K_0\le k\le0.6K_0$，去掉三的倍数。给定 $k,t$，令 $r$ 为使
$$
 4^{r+1}/M_r>N^2ctk
$$
成立的最小正整数。由于 $M_r$ 递增，在充分大高度有
$4^r/M_r\le4^r/M_{r-1}\le N^2ctk$。这正好给出 (1) 的地址条件。由 $p_r\sim r\log r$，先得 $r=\log_2N+O_s(\log\log N)$，再得 $M_r/m\to1$。因此整个 $k,t$ 范围只用到 $X\asymp N\sqrt{mK_0}$ 的有界多个层，均在截断内。

把这些层的 $M_r$ 的倍数一律去掉，$s>0$ 时至多损失 $O(1+K_0/m)$ 项，仍有 $\gg K_0$ 个 $k$。此时 $x$ 在 $[1/4,1]$ 内。不同层的分母不同，同层 $k$ 的比小于四，故在每个 $t$ 所取的频带两两不同。可以在[非负能量和](3-12-mobile-rational.md#main)中逐个高度选项。用 (2) 后得到
$$
 \mathcal D_R\gg K_0(m/K_0)^{3/2}=m^{(3-s)/2}.
$$
$s=0$ 时同一论证只用一对频带。$\square$

[§12.258　上界](3-12-mobile-split.md#main) · [§12.260　任意振幅序列](3-12-mobile-threshold.md#main)
