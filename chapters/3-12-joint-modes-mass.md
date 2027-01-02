# 第十二章 §12.510　越过四次根需要多少不同位置的非整数商

<a id="main"></a>

## 一　把观测放到许多不同的早层

本节允许截断内的所有正整数绕数，不再要求 $q\le f$，也不假设 $\mu_H=o(1)$。保留[同一基准 $f=2^rG_J$](3-12-joint-modes-early.md#main)、预定高度窗、增长记忆及逐块原权重条件。质量均为每块内的列比例，先逐块相加，再对记录取期望。令
$$
 \mathcal M_{\rm ext}=\mathbb E_{\rm rec}\sum_{B\ {\rm retained}}
      \frac1{M_m}\#\{s:q_{B,s}\nmid f\}.
$$

对每个 $t=1,2,\ldots$，从 $3t,3t+1$ 选使 $r-h_t$ 为单块层的 $h_t$，只保留 $h_t\le b/2$。逐记录选该块中占比最大的 $q_t\mid f$，无此列时置 $q_t=1$。记本块非整数商质量的期望为 $e_t$。在整个层截断中，记符合下式的非整数商列的总质量期望为 $m_t$，
$$
 \nu_2(q)=\nu_2(q_t),\qquad
 \tfrac{1.005}{2}\lambda_t<\lambda(m,q)\le1.01\lambda_t,\qquad
 \lambda_t=2^{-h_t}q_t/f.
\tag{1}
$$
$\nu_2$ 表示二的指数。这个集合由实际的 $q_t$ 决定。

**定理 12.791（分离的地址条件）。** 存在与 $t,b$ 无关的正常数 $c_0,C_0$，使
$$
 \begin{aligned}
 c_0&\le C_0\big(e_t+m_t+\kappa+2^{3h_t/2}\sqrt{V_*}\big),\\
 \sum_t(e_t+m_t)&\le2\mathcal M_{\rm ext}.
 \end{aligned}
\tag{2}
$$
特别地，记 $\log_2^+ x=\max(0,\log_2 x)$。有
$$
 \boxed{\displaystyle
 1+\mathcal M_{\rm ext}\gg
 \min\{b,\log_2^+(1/V_*)\}.}
\tag{3}
$$
若 $V_*=0$，右端按 $b$ 理解。在稀疏高度子列上若 $V_*\to0$，非整数商总质量必须发散。

## 二　一份列质量在哪些检验中可以重复使用

**证明。** 取 $h=h_t$ 和 $q_0=q_t$，使用[提前观测的式 (2)、(3)](3-12-joint-modes-early.md#main)。原最大类的期望比例有统一正下界 $c$，故目标能量 $A_0\ge c-e_t$。不再假定该目标一定很大。[有理取根](3-12-joint-modes-guard.md#main)表明，额外列要命中，必须 $\nu_2(q)=\nu_2(q_t)$。实际地址要求
$$
 \lambda_t u/2<\lambda(m,q)\le\lambda_t u .
$$
因此非整数商只付 $O(m_t)$。

说明随 $h$ 增长的常数。取一张固定的光滑非负函数，支撑于 $(-2,2)$，按二周期平移和为一。将它平移到离 $1.8\cdot4^h$ 最近的整数处。它的支撑落在 $4^h(1.26,2.42)$ 内，[空间核估计](3-12-joint-modes-guard.md#main)的两次差分常数完全一致。远层角窗的分档只随相对层距 $m-(r-h)$ 改变。$h\le b/2$，所有 $l>0$ 的候选层仍在 $r<m\le r+O(b^{43})$，所以原来的 $O(\kappa)$ 一致。截断中的物理空间指标至多 $O(4^h M_m)$，$4^h\le r$，仍在保留范围。

在[乘窗配对](3-12-joint-modes-guard.md#main)中取密度门槛 $D=1$。把中心和非中心一起用 Cauchy，因 $\|T\|_\chi\le1$ 且 $\int|1-g|^2\le1$，有
$$
 A_0\le O(\kappa+m_t)+
       \left(\mathbb E\sum_v\|P_v\|_\chi^2\right)^{1/2}.
$$
在此窗 $\delta\asymp4^h$，高度换元的雅可比仍为常数量级。故最后一项 $\ll 2^{3h/2}(\sqrt{V_*}+O(r^{-10}))$。这里用[原截断和宽度误差](3-12-sync-test.md#setup)小于 $r$ 的任意固定负幂，放大后仍可吸收。得到 (2) 第一式。

各早层不同，所以 $\sum e_t\le\mathcal M_{\rm ext}$。若同一非整数商列能在两次 (1) 中使用，则两次所选 $q_t$ 的二指数相同，商为两个筛孔子积之比。由[统一子积估计](3-12-integer-growth-grid.md#main)，
$$
 \log_2(\lambda_t/\lambda_{t'})=
 h_{t'}-h_t+l\log_2 p_r+o(1)
$$
其中 $l$ 为整数。若 $l\ne0$，绝对值至少为 $b/2+o(b)$。若 $l=0$，因两次层距至少相差二，绝对值至少为 $2-o(1)$。两者均与 (1) 所需的比值不超过 $2.02/1.005$ 矛盾。这是逐记录的不相交性，故 $\sum m_t\le\mathcal M_{\rm ext}$。

最后取 $h_t\le\min(b/2,\frac14\log_2^+(1/V_*))$。当这个上限充分大时，$2^{3h_t/2}\sqrt{V_*}\le V_*^{1/8}$，每次都要求 $e_t+m_t\gg1$。所选次数与上限同阶，加总即得 (3)。上限有界时用左边的一即可。$\square$

## 三　只在后层添加接收端的情形

若 $m<r$ 始终只用整数商，则所有 $e_t=0$。沿任何 $V_*\to0$ 的子列，对每个固定 $H$，必有
$$
 \mu_H\longrightarrow\infty .
$$
因为 $h_t\ge H$ 时，(1) 中的列都计入 $\mu_H$，而满足上面小误差条件的这类 $t$ 越来越多，且每份质量只能用一次。这个结论要求非整数商的归一化位置向零延伸。原有接收端即使总质量已经发散，由于只占据 $1/2<\lambda\le2$，仍无法满足它。

[§12.509　单次提前观测](3-12-joint-modes-guard.md#main) · [§12.511　新的位置选择](3-12-joint-modes-limits.md#main)
