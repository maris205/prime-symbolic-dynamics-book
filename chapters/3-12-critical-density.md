# 第十二章 §12.322　临界条件下的完整谱下界

<a id="main"></a>

## 一　把全部远层交叉项合并

**命题 12.601（远层平均代价）。** 在[检测设置](3-12-critical-test.md#setup)中，将所有 $2^h>8A_1$ 的候选投影和记为 $G_{\rm far}$。先固定 $Q$ 和充分大的 $A_0$，有
$$
 \limsup_{Y_0\to\infty}\frac1{Y_0}
 \int_{Y_0}^{2Y_0}|\langle F,G_{\rm far}\rangle|\,dz
 \ll_Q A_0^{5/6}.
\tag{1}
$$
常数还可依赖模型固定参数和 $B_*$，不依赖 $A_0$。

**证明。** 对高度 $z$，目标层号 $r=z+O_{A_0}(1)$。由[完整截断](3-12-long-memory-rule.md#formula)，每个活跃后层 $m=z+O(\sqrt z)$。因此在所取高度区间内，充分大时所有候选都在 $[Y_0/2,3Y_0]$。固定 $m,h$ 后，左端只能是 $r=m-h$，它被选中的 $z$ 集合长度有与 $A_0$ 无关的上界。对每个候选块，将内积的统一上界乘以这一长度即可。不需要假设右端层号随 $z$ 单调。

对固定后层块，先合计全部 $h$。由[密箱界](3-12-critical-dense.md#main)，密箱代价为 $O(A_1^{5/4}D^{-1/4})$。由[疏箱界](3-12-critical-grid.md#light)，疏箱代价为
$$
 O_Q\left(\sqrt D + A_1\sqrt D
                \sum_{h\in\mathcal X_m}\langle F_{2^{h-2}}'\rangle\right).
$$
最后才对所有后层求和并除以 $Y_0$。由[稀疏层距引理](3-12-critical-sparse.md#main)，在固定 $A_1,D$ 后，含例外层距的项趋于零。故左端至多为常数乘
$$
 A_1^{5/4}D^{-1/4}+\sqrt D .
$$
两项平衡时 $D=A_1^{5/3}$。因 $A_1$ 是 $A_0$ 的固定倍数，得到 (1)。$\square$

<a id="density"></a>

## 二　从代价换成窗口比例

**完成[定理 12.591](3-12-critical-rule.md#main)的证明。** 取足够大的固定 $Q$，由[近层控制](3-12-critical-test.md#main)有
$$
 \|F\|^2\ge c_0\rho A,\qquad
 |\langle F,G_{\rm near}\rangle|\le c_0\rho A/8 .
$$
当远层内积绝对值也不超过 $c_0\rho A/8$ 时，展开 $\|F+G\|^2$ 并仅舍去非负的 $\|G\|^2$，得到 $\|F+G\|^2\ge c_0\rho A/2$。由[全谱检测不等式](3-12-critical-test.md#setup)，对充分大 $z$，
$$
 V_*(z)\ge c_2 A_0^{-1/2}
\tag{2}
$$
其中 $c_2>0$ 与 $A_0$ 无关。这里统一吸收了固定 $A_0$ 下的 $o(1)$。由 (1) 和 Markov 不等式，(2) 失败的窗口上比例至多为
$$
 C_Q A_0^{5/6}/(\rho A_0)\ll_Q A_0^{-1/6}.
$$
给定充分小的固定 $\lambda>0$，取 $A_0=(c_2/\lambda)^2$。先让 $Y_0\to\infty$，得到
$$
 \boxed{\displaystyle
 \limsup_{Y_0\to\infty}
 \frac{|\{z\in[Y_0,2Y_0]:V_*(z)<\lambda\}|}{Y_0}
 \ll \lambda^{1/3}.}
\tag{3}
$$
这里 $\rho$ 只取决于已经固定的 $Q$。全程保留了竞争项相互之间的全部交叉项，最后将其作为一个整体的非负模方舍去。$\square$

<a id="rms"></a>

## 三　换回主部与均方根

令 $D_*(z)=\|Y(\nu Rt)-\mathcal M(\nu Rt)\|_2/R^{1/4}$，范数含 $t\in[1,2]$ 和全部模型平均。由[条件均值估计](3-12-phase-scale.md#linear)，$|D_*(z)-\sqrt{V_*(z)}|=o(1)$。因此 $D_*(z)<\epsilon$ 的窗口上比例是 $O(\epsilon^{2/3})$。若 $D_*(z)\to0$，对每个固定 $\epsilon>0$ 该比例都应趋一，与此矛盾。

这个结论排除了哪怕只节省一个缓慢发散因子的全高度改善。它仍允许某些稀疏的高度子列存在更强抵消。

[§12.321　例外层距](3-12-critical-sparse.md#main) · [§12.323　局部高度区间](3-12-critical-limit.md#main)
