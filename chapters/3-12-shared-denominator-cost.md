# 第十二章 §12.446　任意逐列响应的多尺度代价

<a id="main"></a>

## 一　只测旧波也能给出必要条件

**定理 12.725（新增列质量）。** 在[逐列模型](3-12-shared-denominator-mass.md#main)中，存在固定常数 $c_1,c_2>0$，使充分大的稀疏高度窗满足
$$
 \boxed{\displaystyle \mathcal M_{\rm add}\ge c_1\log(S/V_*)-c_2 .}
\tag{1}
$$
因而只要 $V_*=O(1)$，就已需要 $\mathcal M_{\rm add}\gg\log S$。在 $\mathcal M_{\rm add}=O(1)$ 时仍有 $V_*\gg S$，常数可以依赖质量上界。这里允许新列之间任意相关，还允许它们读取旧相位。

**证明。** 固定一个组和共同位置 $w$，先不取平均。选非零非负光滑函数 $\psi$，紧支撑于 $(1,1.01)$。取 $1\le n\le b^{47}$ 个尺度，写
$$
 Y_d=2^dX,\quad K_d=aY_d,\quad J_d=CY_d,\qquad
 W_d(k,j)=\frac{\psi(k/K_d)\psi(j/J_d)}{K_dJ_d},
 \quad 0\le d<n .
\tag{2}
$$
这些矩形不交，且 $t=(4w^2/5)(j/C)/(k/a)$ 在 $[1,2]$，换元雅可比有统一正下界和上界。使用[完整展开](3-12-long-memory-rule.md#formula)的 $H=\exp(\sqrt{\log\sqrt R})$。$Y_d$ 及其倒数至多为 $H^{o(1)}$。对截断内地址有效的块，$f/q'$ 在常数乘 $H^{-1}$ 和常数乘 $H$ 之间，故 $k'\asymp(f/q')Y_d$、$j'\asymp M'Y_d/(f/q')$ 均小于 $H^2$。整数命中不会被角阶与空间指标的截断切掉。

<a id="kernel"></a>

## 二　相邻尺度上的负贡献不能一直重复

令 $\Psi_d(x,u)=\sum_{k,j}W_d(k,j)e(ku-jx)$。对任意固定 $N_0\ge6$，
$$
 |\Psi_d(x,u)|\ll(1+K_d\|u\|+J_d\|x\|)^{-N_0}.
\tag{3}
$$
对两变量分别反复差分即可，每次在较大的方向做一次分部求和节省相应尺度乘距离的倒数。原点的值一致大于正数，在 $K_d\|u\|+J_d\|x\|\le\epsilon$ 时实部仍为正，其中 $\epsilon>0$ 固定。由第一个离开该邻域的尺度起求几何尾，得到
$$
 \Re\sum_{d<n}\Psi_d(x,u)
 \ge -C_0(1+K_0\|u\|+J_0\|x\|)^{-N_0}.
\tag{4}
$$
常数与 $n$ 无关。将右边对[旧测度](3-12-shared-denominator-mass.md#measure)积分，按基准矩形分格，绝对值一致为 $O(1/G)$，允许把原点平移到任意位置。

现在以 $\widehat\mu$ 测试 $\widehat{\mu+\nu}$。每个旧原子与自身配对，在每个尺度都有正贡献。旧原子个数 $\asymp AG$，每对质量乘积 $1/G^2$。其余配对的负部用 (4)，由 $\mu+\nu$ 非负，得到
$$
 \Re\sum_{d,k,j}W_d(k,j)\overline{\widehat\mu(k,j)}
                 \widehat{\mu+\nu}(k,j)
 \ \ge\ \frac{c_3 n A-C_4(A+m_C(w))}{G}.
\tag{5}
$$
这里先在所有整数指标上定义测度的 Fourier 系数。下一步才删掉其他支路可能参与的投影。

## 三　删去整倍数空间指标

保留 $C\nmid j$。删除部分的核为 $C^{-1}\sum_{v=0}^{C-1}\Psi_d(x+v/C,u)$，由 (3) 其模至多
$$
 \ll C^{-1}(1+1/Y_d)(1+K_d\|u\|)^{-3}.
$$
这是因为间隔 $1/C$ 的网格在长度 $1/J_d$ 内至多有 $1+C/J_d$ 个点。再用[旧表角区间计数 (5)](3-12-shared-denominator-mass.md#measure)，将此核的绝对值对任意平移的 $\mu$ 积分，得到上界
$$
 \ll G^{-1}(1+1/Y_d)(1/C+\theta/Y_d).
$$
求和为 $O(1/G)$，因 $n/C=o(1)$、$CX\to\infty$ 且 $\theta/X^2=64^2$。因此删去这些指标后 (5) 仍成立，只需增大 $C_4$。剩余读数就是[实际投影](3-12-shared-denominator-mass.md#measure)，不同组的既约分母互异。

<a id="sum"></a>

## 四　换回完整权重

由 (3) 及旧表基准矩形计数，每个尺度 $\sum_{k,j}W_d|\widehat\mu|^2\ll A/G$。因 $\delta\asymp Y_d^2$ 且 $W_d\ll1/(G Y_d^2)$，有
$$
 \sum_{d,k,j} W_d^2\,\delta^{3/2}|\widehat\mu|^2
 \ll \frac A{G^2}\sum_{d<n}Y_d\ll \frac{A\,2^n X}{G^2}.
\tag{6}
$$
将删项后的 (5) 乘 $G$，按组相加并对共同位置、面积坐标和记录平均。用 Cauchy 不等式、(6) 和 $\sum A=1$。另一因子以完整方差控制，因为投影两两不同，正侧余弦系数 $1/2$ 和换元只花固定常数。于是
$$
 c_3 n-C_5(1+\mathcal M_{\rm add})
       \ll\sqrt{V_*\,2^n/S}+o(1).
\tag{7}
$$
这里使用[去宽度估计](3-12-sync-test.md#setup)。截断与宽度误差有 $H$ 的固定负幂节省，乘 $2^{n/2}=H^{o(1)}$ 仍可忽略。

若 $S/V_*\ge2$，取 $n=\lfloor\log_2(S/V_*)\rfloor$。由[长记忆指数下界](3-12-long-memory-rule.md#main)和 $T=O(b^{45})$，它小于 $b^{47}$。代入 (7) 得 (1)。比值较小时增大常数即可。$\square$

[§12.445　计费方式](3-12-shared-denominator-mass.md#main) · [§12.447　可继续检验的机制](3-12-shared-denominator-limits.md#main)
