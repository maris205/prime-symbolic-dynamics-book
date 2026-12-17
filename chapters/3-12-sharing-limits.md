# 第十二章 §12.93　共享交汇后的实际谱

[§12.91](3-12-sharing-kernel.md#kernel)和[§12.92](3-12-sharing-area.md#area)的常数来自固定速度的公平模型。本节回到实际筛图，使速度和方向都来自同一组孔位。要比较长窗，还需让高度和窗长一起增长。

<a id="actual"></a>

## 一　单点与整段的联合极限

固定[§12.75](3-12-anticorrelation-limit.md#actual)的势参数 $c_{\rm pot},\varepsilon>0$、$B_{\rm pot}\ge0$ 及速度图，写 $\nu=\sqrt{c_{\rm pot}}/\pi,\ \kappa=2\pi\sqrt\varepsilon$。在第一阶符号奇分量上按重数计入正频率。令
$$
\begin{aligned}
E_H(x)&=\mathcal N_H(\kappa x)-x\big(\log x+\gamma+\log(2/\nu)-1\big),\\
s_X^2&=\sqrt X\,\log_2 X,\qquad b_X=\sqrt X\,s_X .
\end{aligned}
\tag{1}
$$
这里 $s_X,b_X$ 只给出尺度，所有规则的方差系数留在极限中。角度由[§12.89](3-12-sharing-rule.md#rule)生成。对每一张图，始终用同一个自伴算子。下面的概率来自孔位总体。

**定理 12.262（实际谱的单点极限）。** 取任一固定两位历史规则 $\lambda$。对固定个数的确定性高度 $T_i/X\to1$，若 $|T_i-T_k|/\sqrt X\to c_{ik}\in[0,\infty]$，则
$$
\big(E_H(T_i)/s_X\big)_i
\ \Longrightarrow\ \mathcal N\big(0,(K_\lambda(c_{ik}))_{i,k}\big),
\qquad K_\lambda(\infty)=0 .
\tag{2}
$$
一阶矩和二阶混合矩也收敛。

**定理 12.263（实际谱的增长窗口）。** 若 $T_0<\cdots<T_r$，$T_i/X\to1$，且
$$
\frac{T_i-T_{i-1}}{\sqrt X}\longrightarrow\infty,\qquad
T_r-T_0=o\big(X^{3/4}/\sqrt{\log X}\big),
\tag{3}
$$
对独立标准正态变量 $G_0,\ldots,G_r$，有
$$
\boxed{\quad
\left(\frac1{b_X}\int_{T_{i-1}}^{T_i}E_H(x)\,dx\right)_{i=1}^r
\ \Longrightarrow\
\sqrt{\frac{A_\lambda}2}\,(G_i-G_{i-1})_{i=1}^r .
\quad}
\tag{4}
$$
一阶矩和二阶混合矩也收敛。两条定理在给定全部 $p\le Q=\lceil C_1 X\rceil$ 的孔位后仍对已给孔位一致成立，其中 $C_1\ge2$ 为任意固定常数。

**共同证明第一步，公平面积在一个端点上的方差。** 固定满足[引理 12.256](3-12-sharing-law.md#fair)的速度列。由[定理 12.258 和命题 12.259](3-12-sharing-kernel.md#kernel)，(2) 的协方差极限对公平计数 $Z_\lambda$ 成立。现在证明
$$
\frac{\operatorname{Var}P_\lambda(X)}{b_X^2}\longrightarrow A_\lambda/2 .
\tag{5}
$$
固定 $T>0$，写 $P_i=P_\lambda(X+iT\sqrt X)$，$i=0,1,2$。对 $i<k$，将计数协方差在对应方形上积分，有
$$
\frac{\operatorname{Var}(P_k-P_i)}{b_X^2}\longrightarrow
V_\lambda((k-i)T).
$$
事实上作高度代换 $x=X+t\sqrt X$ 后，积分域固定，归一化计数协方差由引理 12.256 和独立顶层块求和一致有界。再以 $C_{ik}$ 表示 $P_i,P_k$ 的协方差。由[§12.91 式 (11)](3-12-sharing-kernel.md#separation)，
$$
\lim_{T\to\infty}\limsup_{X\to\infty}
\max_{i<k}|C_{ik}|/b_X^2=0 .
$$
否则沿 $T_l\to\infty$ 可以再选 $X_l\ge l^2 T_l^2$，使某一对端点相对高度趋于一、间距远大于 $\sqrt{X_l}$，但归一化协方差不趋零。将这些结论用于
$$
2\operatorname{Var}P_0=
\operatorname{Var}(P_1-P_0)+\operatorname{Var}(P_2-P_0)
-\operatorname{Var}(P_2-P_1)+2(C_{01}+C_{02}-C_{12}) .
$$
先令 $X\to\infty$，前三项归一化后只剩 $V_\lambda(2T)$。再令 $T\to\infty$，由[§12.92 式 (2)](3-12-sharing-area.md#area)即得 (5)。与远距分离合用，便得到 (3) 下全部归一化面积端点的协方差矩阵趋于 $(A_\lambda/2)\operatorname{Id}$。

**第二步，公平联合极限。** 对计数或面积的任一上述向量，各顶层块独立且均值为零。每个块的各坐标除以相应的 $s_X$ 或 $b_X$ 后，由[§12.90 式 (2)](3-12-sharing-law.md#fair)知四阶矩为 $O((\log X)^{-2})$。只有 $O(\log X)$ 个块有贡献。因此所有归一化块向量的三阶绝对矩之和为 $O_r((\log X)^{-1/2})$。逐块换成同协方差的高斯向量，对光滑有界测试函数作二阶展开，三阶余项总和趋零，详见[§12.78 的正态替换](3-12-interval-decorrelation.md#cubes)。得到计数向量的高斯极限和独立的高斯面积端点。完整向量的四阶矩由独立中心块的四阶矩展开一致有界。

**第三步，筛图恢复与位移比较。** 给定 $\mathcal F_Q$，用只保留 $p\le Q$ 的截层速度，保持实际角度。取 $M_0$ 为不小于 $Q^{1/4}$ 的最小二次幂。截层速度具有统一比较常数。去掉 $M<M_0$ 后，中心化计数和面积分别至多损失 $O(M_0)$ 和 $O(M_0^2)$，后者由[引理 12.242](3-12-interval-area.md#energy)的行极差得到。二者分别为 $o(s_X)$、$o(b_X)$。由[命题 12.257](3-12-sharing-law.md#entropy)，截层大块的同一组角度在真实条件分布下的概率与公平新位下的概率之比为 $1+o(1)$。对非负函数也可用同样的比较。所以两类向量的联合极限和归一化四阶矩界均保持。

记 $Z_Q$ 为截层大块的中心化参考计数。由[§12.75 式 (9)–(11)](3-12-anticorrelation-limit.md#actual)，在上述任一高度 $t$ 有
$$
|E_H(t)-Z_Q(t)|\le J_t+O(M_0+\log X).
$$
$J_t$ 是截层大块在 $[t-C,t+C]$ 附近的非负计数增量，可取略大的固定 $C$ 回避端点。在公平模型下每行边缘均匀，大块的平均增量至多为全部行的中点平均增量，故条件比较给出 $\mathbb E(J_t\mid\mathcal F_Q)\ll\log X$。用两端中心化计数的四阶矩又有 $\mathbb E(J_t^4\mid\mathcal F_Q)\ll s_X^4$。插值得 $J_t$ 的条件二范数为 $o(s_X)$，于是 (2) 成立。

对长度为 $h$ 的区间，按[§12.87 式 (9)](3-12-interval-long.md#long)先将两端同时平移 $\pm C$，再积分夹逼。实际误差积分与未平移的截层大块面积差之间的条件二范数至多为
$$
O(h\log X+M_0^2+s_X)=o(b_X).
$$
三项分别来自区间内主部平移和中点误差、小块面积的极差、以及 $Z_Q$ 在两个固定长度小段上的积分。这里使用 (3) 的窗长上界。因而面积端点取差后给出 (4)。归一化四阶矩控制与上述条件均方逼近，也给出两条定理声称的矩收敛。所有估计对已给孔位一致，最后取平均得到无条件结论。$\square$

<a id="cubes"></a>

## 二　能否越过四次根

**推论 12.264（立方间隔和逐点障碍）。** 令 $X=j^3$，$D_j=(j+1)^3-j^3$，$\overline E_{H,j}=D_j^{-1}\int_{j^3}^{(j+1)^3}E_H(x)\,dx$。有
$$
\frac{\overline E_{H,j}}{X^{1/12}\sqrt{\log_2 X}}
\ \Longrightarrow\
\mathcal N(0,A_\lambda/9).
\tag{6}
$$
相邻两段的相关系数趋于 $-1/2$。对任意预先给定的整数子列 $j_l\to\infty$，Haar 几乎每张图上，下列两个量沿该列均有上极限 $+\infty$、下极限 $-\infty$，
$$
\frac{E_H(X)}{X^{1/4}\sqrt{\log_2 X}},\qquad
\frac{\overline E_{H,j}}{X^{1/12}\sqrt{\log_2 X}} .
\tag{7}
$$

**证明。** 因 $D_j\sim3X^{2/3}$，相邻若干立方间隔满足 (3)。代入 (4) 即得 (6)，对共用端点的差求协方差得相关系数。由[定理 12.261](3-12-sharing-area.md#unique)，(7) 两个极限分布的方差均正。给定任一正整数门槛，正向和负向越过该门槛的概率在给定 $\mathcal F_Q$ 后都有一致正下界。按[§12.78 的有限孔位逼近](3-12-interval-decorrelation.md#interior)，每个方向都几乎处处越过门槛无穷多次。对整数门槛取可数交即可。$\square$

十六条规则只有有限多个，因而可以在同一个满测集上比较 (7)。这允许把它们同时排除出要求全高度对数级误差的候选。该结论限于 Haar 典型孔位。固定自然原点没有用到上述条件分布，仍需独立判断。下一节把每对的两个位置移得更远，检验同样数目的共享方向能否改变这里的常数。

[§12.92　两种方差的比较](3-12-sharing-area.md#unique) · [§12.94　远距复用](3-12-sharing-far.md#far) · [§12.95　再读四行的位置](3-12-sharing-design.md#distance)
