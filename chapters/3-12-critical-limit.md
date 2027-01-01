# 第十二章 §12.323　多长的高度区间内一定能看到四次根波动

<a id="main"></a>

## 一　把比例估计局部化

**推论 12.602（较短的对数区间）。** 记
$$
 \Lambda(Y_0)=\max_{Y_0/2\le m\le3Y_0}L_m,\qquad
 H_0(Y_0)=\Lambda(Y_0)^2+\Lambda(Y_0)\log(2Y_0).
$$
在[原权重条件](3-12-critical-rule.md#model)下，对充分小的固定 $\lambda>0$，
$$
 \limsup_{Y_0\to\infty}
 \sup_{H_0(Y_0)\le H\le Y_0}
 \frac{|\{z\in[Y_0,Y_0+H]:V_*(z)<\lambda\}|}{H}
 \ll \lambda^{1/3}.
\tag{1}
$$
特别地，若 $L_r=2+\lfloor\log_2 r\rfloor$ 在大层成立，则任意充分靠后、长度为足够大常数乘 $(\log Y_0)^2$ 的对数高度区间中，均有固定正比例的窗满足四次根下界。

**证明。** 对 $\alpha\ge1/3$ 直接用逐窗界。对其余 $\alpha$，按[定理 12.591 的证明](3-12-critical-density.md#main)固定 $Q,A_0$。若后层 $m$ 有项进入检测，则 $k j'=\delta M'$，故
$$
 2^{m-r-1}<k\le A_1 M',\qquad
 m-r\le O_{A_0}(1)+O(\Lambda\log(2Y_0)).
\tag{2}
$$
这里先用原有截断知 $m\in[Y_0/2,3Y_0]$，再使用 $\log M'\ll\Lambda\log(2Y_0)$ 缩小范围。目标层满足 $r=z+O_{A_0}(1)$。当 $H\ge H_0$ 时，所有后层因此都落在一个长 $O(H)$ 的整数区间 $[l,u]$ 内。固定 $A_0$ 后可取充分大 $Y_0$，使长度的倍数不依赖 $A_0$。

只需重新估计[素数对数的总变差](3-12-critical-sparse.md#main)。在此区间求和，有
$$
 \sum_{m=l}^u\eta_m\le
 \Lambda^2(\log_2 p_u-\log_2 p_{l-\Lambda})
 \ll \Lambda^2\big(O(H/Y_0)+o(1)\big)=o(H).
\tag{3}
$$
由 $p_n\sim n\log n$，中间估计对 $n\asymp Y_0$ 一致。最后一步用了 $\Lambda^2=o(Y_0)$ 和 $\Lambda^2\le H$。所以不正常层仍只占 $o(1)$，正常层的前缀估计不变。[远层积分](3-12-critical-density.md#main)中除以 $H$ 代替 $Y_0$，其余推导相同。$\square$

<a id="scope"></a>

## 二　这次排除了什么

| 要求 | 目前得到的结论 |
|---|---|
| 单行均匀、自伴、紧预解式和原权重有界 | [七孔表](3-12-critical-focus.md#main)同时满足，单项集中比例可趋于一 |
| 固定正频带内靠一个越来越高的角阶维持正质量 | [固定频带界](3-12-critical-band.md#main)排除 |
| 所有充分大窗都改善到 $o(R^{1/4})$ | [高度分布定理](3-12-critical-rule.md#main)排除 |
| 每个充分大的窗都满足同一个正的四次根下界 | [下一节](3-12-sync-rule.md#main)证明对数平方记忆的情形，更一般的范围见[§12.336](3-12-sync-limits.md#main) |

式 (1) 的尺度是 $z=\log_2\sqrt R$，并非原高度 $R$ 的等长区间。式中的门槛 $\lambda$ 要在令 $Y_0$ 趋于无穷以前固定，不能直接代入快速缩小的门槛。

以下固定一个目标层，考察它能同时获得多少后层的帮助。[同步构造](3-12-sync-construction.md#main)能让第一对投影消失，下一对仍留下固定振幅。

[§12.312　定理与假设](3-12-critical-rule.md#main) · [§12.322　高度分布](3-12-critical-density.md#density) · [§11.50　复算](3-11-critical-focus.md#run)
