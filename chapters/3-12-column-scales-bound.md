# 第十二章 §12.457　固定旧表时新增质量至少要与 S 同阶

<a id="main"></a>

## 一　先算测试向量的代价

**定理 12.736（逐列返回的质量下界）。** 保持[旧活动列及其抽样律](3-12-shared-denominator-mass.md#main)，允许新增列任意依赖旧表。在原日程和位置光滑条件下，
$$
 \boxed{\displaystyle V_*\gg S/(1+\mathcal M_{\rm add}).}
\tag{1}
$$
若一列的新分母同时含多个所测素数，仍按每个所测分母分别计费。

**证明。** 对每组按[斜率核](3-12-column-scales-kernel.md#main)取 $P_*=P_1\mathbf1_{j>0,\ C\nmid j}$。在 $Y\le j/C<2Y$ 上，$\delta\asymp Y^2$。由[旧表局部计数](3-12-shared-denominator-mass.md#measure)，
$$
 \sum_{\substack{Y\le j/C<2Y\\ k\asymp aY}}
           |\widehat\mu(k,j)|^2\ll GY^2\cdot A/G,\qquad Y\ge X.
\tag{2}
$$
确实，取光滑非负函数覆盖两指标区间，分别按 $aY,CY$ 缩放。合成核除以 $GY^2$ 后按两变量快速衰减，每个相应矩形至多含常数个旧原子。因此先对 $\mu$ 积分得 $O(1/G)$，再对另一份 $\mu$ 积分得 $O(A/G)$。由 $P_*\ll1/(GXY)$，二进求和给出
$$
 \sum_{k,j} P_*^2\,\delta^{3/2}|\widehat\mu|^2
 \ll\frac A{G^2}\sum_{X\le Y\le R_0 X}\frac{Y^3}{X^2}
 \ll\frac{A R_0^3 X}{G^2}.
\tag{3}
$$
此处 $Y$ 遍历 $2^dX$。斜率重叠的计数使 (3) 只付出 $R_0^3$。

<a id="physical"></a>

## 二　足够远的层不会命中本次指标

先保留[完整展开](3-12-long-memory-rule.md#formula)的层截断。对 $R_0\le b^{100}$，所测 $\delta$ 至多是 $b$ 的固定次幂，且 $\delta\gg X^2$。若一块命中，则 $k'j'=\delta M'$，$\log_2 M'=O(b^{46})$。正整数 $k',j'$ 的对数至多 $O(b^{46})$，在完整截断内。驻相地址 $k'\sqrt R\sqrt{ct/\delta}$ 的二进层号距 $r$ 至多 $O(b^{46})$。因此可在[折回测度](3-12-shared-denominator-mass.md#measure)中只计算这段物理块的新增列。记相应总质量为 $\mathcal M_0$，区间取足够大的固定常数，对所有 $R_0$ 共用。每块所有列的归一化质量为一，测量组数 $O(b^{43})$，故
$$
 \mathcal M_0\le\mathcal M_{\rm add},\qquad \mathcal M_0\ll b^{89}.
\tag{4}
$$

固定 $w\in[1.22,1.42]$。由斜率在 $[1.01,1.05]$，
$t=(4w^2/5)(j/C)/(k/a)$ 落在 $[1,2]$，换元雅可比上下有界。保留下来的正侧投影由既约分母 $C$ 分开。用[删行引理](3-12-column-scales-remove.md#main)的共同好事件，将每组的测试内积乘 $G$，按组求和，再对 $w$、面积变量和记录取平均。好事件外把测试向量置零。对角正项仅损失 $o(1)$ 的相对量，负项用无条件质量上界。

由 Cauchy 不等式、(3) 和 $\sum A=1$，得到
$$
 c_1 R_0-C_2(1+\mathcal M_0)
 \ll \sqrt{V_* R_0^3/S}+o(1).
\tag{5}
$$
这里把正侧的 $1/2$、高度积分与固定常数吸收在隐常数内。[去宽度与截尾误差](3-12-sync-test.md#setup)乘 $R_0^{3/2}$ 仍为 $o(1)$。

取 $R_0$ 为 $1+\mathcal M_0$ 的充分大固定倍数，由 (4) 允许这样做。左端 $\gg R_0$，故 $V_*\gg S/(1+\mathcal M_0)$，推出 (1)。$\square$

## 三　结论的使用范围

对于 $\mathcal M_{\rm add}=O(\log S)$ 或 $O(S)$，只需[确定性删行](3-12-column-scales-remove.md#main)。本证明允许新列在观察旧表后联合选相位，且对同一实物列的不同角阶始终使用同一张表。若把所有旧活动列重新抽样或重新设计，不能直接引用 (1)。

将 (1) 与[逐列构造](3-12-column-scales-variance.md#main)合起来即证[定理 12.727](3-12-column-scales-rule.md#main)。下面只保留测试锥里的测度问题，检验 (3) 的代价是否还能仅靠正性降低。

[§12.456　删去整倍数](3-12-column-scales-remove.md#main) · [§12.458　连续正测度](3-12-column-scales-relax.md#main)
