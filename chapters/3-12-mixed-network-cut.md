# 第十二章 §12.377　任意混合网络必须跨过多少频率

<a id="setup"></a>

## 一　把分母小的部分与其余部分分开

以下恢复任意[逐块原权重有界的模型](3-12-sync-rule.md#model)，不要求同一个相位分布，不要求各层独立。先研究 $\alpha<1/3$，其余范围已有一致下界。用[单平移的目标块](3-12-relay-harmonic.md#setup)和[共同频率图](3-12-offcenter-graph.md#setup)，$J=1$，$D$ 是一个足够大的**固定**二次幂，与前面构造中增长的参数分开。

固定记录、目标位置 $u$ 和 $V$，一个顶点代表一块中同一绕数的全部列。设 $a_i=f/q_i=T_i/C_i$ 既约。顶点 $i$ 允许的频率 $y$ 满足
$$
 |y-n|<1/64,\quad 1\le n<D,\quad
 a_i y\in\mathbb N,\quad nM_i/a_i\in\mathbb N,\quad
 1\le a_i u/2^{h_i}<2 .
$$
仅保留与目标相连的分量。记 $Z_{i,y}$ 为[移动投影](3-12-relay-packet.md#setup)中顶点的正侧读数，含半格相位、已乘二、去掉宽度修正。$Z_y=\sum_i Z_{i,y}$。使用范数
$$
 \|Z\|^2=\mathbb E_0\sum_y |Z_y|^2 ,
$$
其中 $\mathbb E_0$ 只平均记录、$u,V$。因 $D$ 固定且各 $y$ 唯一给出 $n$，直接按投影换元有
$$
 \|Z\|^2\ll_D V_*+O_D(z^{-2}).
\tag{1}
$$
具体地，$y$ 对应 $(ny,fy)$，取 $t=nu^2/(yA)$，$A=cR/4^r\asymp1$，雅可比及频率权重均有固定上下界。按每份输入删去分量外的频率只会减小平方和。

给定分母上限 $Q\ge D$。令 $I_Q$ 为 $C_i\le Q$ 的顶点，$\mathcal J_Q$ 为内外两侧都能命中的 $y$。在 $\mathcal J_Q$ 上记
$$
 U_y=\sum_{i\in I_Q}Z_{i,y},\qquad
 W_y=\sum_{i\notin I_Q}Z_{i,y}.
$$
在其余位置把这两个向量置零。共同频率均非整数，因为 $y=n$ 要求 $C_i\mid n$。

<a id="main"></a>

## 二　即使总和趋零，交点上的两侧能量也必须发散

**定理 12.659（跨分母的抵消代价）。** 设 $z=\log_2\sqrt R$，$\Lambda=\max_{|m-z|\le z^{0.51}}L_m\le 2z^{19/40}$，取任一满足
$$
 \eta_z=\frac{\log(2Q)\log(2+\Lambda)}{\log z}\to0
$$
的上限 $Q=Q(z)\ge D$。若沿该窗列 $V_*\to0$，则有
$$
 \boxed{\displaystyle
 \|U\|^2\gg\eta_z^{-2},\qquad
 \|W\|^2\gg\eta_z^{-2},\qquad \|U+W\|=o(1).}
\tag{2}
$$
特别地 $\|U\|/\|W\|\to1$，$\Re\langle U,W\rangle/(\|U\|\|W\|)\to-1$。常数可依赖统一预算和选定的 $D$。

例如 $\Lambda$ 至多是 $\log z$ 的固定次幂。若 $Q=D$，则跨过该分母界的两侧各自至少需要 $(\log z/\log\log z)^2$ 量级的合并能量。若 $Q=(\log z)^a$，$a>0$ 固定，则两侧各自仍至少需要 $(\log z)^2/(\log\log z)^4$ 量级。条件针对各侧已经内部相加的读数，只有来自不同侧的抵消尚未执行。

下一节证明一个允许连续权重的更强结论，再由它推出 (2)。

[§12.376　宽度限制](3-12-mixed-network-width.md#main) · [§12.378　证明](3-12-mixed-network-flow.md#main)
