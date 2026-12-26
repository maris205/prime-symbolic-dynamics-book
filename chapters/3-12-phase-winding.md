# 第十二章 §12.183　允许不同谐波相遇的公共角

[§12.182](3-12-phase-residual.md#main)允许所有速度组共用一个角，但直接平移会把第一谐波和高阶分开。现在给每组一个正整数绕数 $q_i$。例如 $q_i=3$ 的第一谐波和 $q_j=1$ 的第三谐波就使用同一个公共角频率。

<a id="main"></a>

## 一　有限绕数仍有下界

**定理 12.433（任意有界整数绕数）。** 取[§12.176 的宽度与速度](3-12-phase-tree.md#setup)，$0<\alpha\le1/3$。给定 $\mathcal V$ 后令 $U$ 在 $[0,1)$ 上均匀，取
$$
w_i=\operatorname{dist}(2q_i U+\theta_i,2\mathbb Z),
\qquad 1\le q_i\le Q,\quad q_i\in\mathbb Z .
\tag{1}
$$
绕数与平移均可依赖全部速度，$Q$ 固定。则对所有充分大的 $R$，
$$
\left\langle\operatorname{Var}(Y(\nu y)\mid\mathcal V)\right\rangle_R
\gg_{\alpha,\nu,Q}\sqrt R .
\tag{2}
$$
常数不依赖绕数与平移的具体选择。每组相位单独均匀，故[主部偏差界](3-12-phase-scale.md#linear)仍成立。

**证明第一步，按两个频率编号。** 选取[§12.182 的中块](3-12-phase-residual.md#test)，组数 $N=\sqrt R/A$，其中 $A_0\le A\le C_\alpha A_0$，$A_0$ 稍后固定。对所有块的组 $j$，用其本块组数 $N_j$ 与从零起的局部序号 $i_j$ 置 $n_j=N_j+i_j$。每个整数 $n$ 最多对应两组，因各块组数为二次幂且同一组数至多重复一次。$N\le n<2N$ 内每个整数恰有一组。

令 $t=y/R$，$\phi_j(t)=\pi z_j(Rt)$。由[角度展开](3-12-phase-residual.md#test)，中心计数在 $U$ 的第 $r$ 个正频率上的 Fourier 系数乘 $\pi$ 为
$$
Z_r(t)=\sum_{j:q_j\mid r}
 e^{\mathrm i k\pi\theta_j}\frac{\sin(k\phi_j(t))}{k},
\qquad k=r/q_j,\qquad 1\le r\le Q.
\tag{3}
$$
只在这个有限频率集合内取检验。再按高度频率 $\omega_n=\pi\nu R/(n+1/2)$ 分类。写
$$
b_{n,r}^{(k)}=\sum_{j:n_j=n,\, q_j=r} e^{\mathrm i k\pi\theta_j},
\qquad b_{n,r}=b_{n,r}^{(1)} .
$$
正阶 $k$ 的线性高度频率 $k\omega_{n_j}$ 与 $\omega_n$ 相等，当且仅当 $k$ 为奇数且 $n_j=kn+(k-1)/2$。在这组频率上定义
$$
C_{n,r}=b_{n,r}+
\sum_{\substack{k\mid r,\ k\ge3\\ k\ {\rm odd}}}
 \frac1k b_{kn+(k-1)/2,\,r/k}^{(k)} .
\tag{4}
$$

<a id="odd"></a>

## 二　奇次共振不能逐层吞掉全部系数

对于奇数 $k$，有 $|b_{n,r}^{(k)}|\le k|b_{n,r}|$。零项或一项时直接成立。两项时由 $x^k+y^k$ 提取因子 $x+y$，余因子为 $k$ 个模一项的带符号和。故
$$
|b_{n,r}|\le |C_{n,r}|+
 \sum_{\substack{k\mid r,\ k\ge3\\k\ {\rm odd}}}|b_{kn+(k-1)/2,\,r/k}|.
\tag{5}
$$
对每个 $N\le n<2N$，取唯一一组的绕数 $r$，则左端为一。反复使用 (5)，每条路径上 $r$ 严格下降，所到下标满足 $n'+1/2=d(n+1/2)$，其中 $d$ 整除初始 $r$，故 $N\le n'<2QN$。展开至多产生只依赖 $Q$ 的有限项，必有一项 $|C_{n',r'}|\ge c_Q>0$。每个终点至多来自 $Q$ 个不同的初始 $n$，因为给出 $d$ 就能反解 $n$。于是
$$
\sum_{N\le n<2QN}\sum_{r=1}^Q|C_{n,r}|^2\gg_Q N .
\tag{6}
$$

<a id="error"></a>

## 三　从线性频率回到实际门槛

**第二步，早期误差。** 取非零实光滑 $\chi$ 紧支于 $(1,2)$，归一化 $\int\chi^2=1$。对每个 $n,r$ 计算
$$
T_{n,r}=\int\chi(t)^2 Z_r(t)e^{-\mathrm i\omega_n t}\,dt .
$$
先取 $v_j<R/2$ 的各项。对 $c_1 N\le n_j\le C_1N$，其中 $c_1,C_1$ 是稍后选取的正常数，有
$$
\frac{v_j}{h_j}=n_j+\frac12+O(1/h_j+h_j/B_j),\qquad
 B_j\ll N^{1/(1-\alpha)}\ll N^{3/2}.
\tag{7}
$$
第一式来自组中心与调和平均之差 $O(h_j^2/B_j)$ 以及 $O(1)$ 的速度移动。将平方根在 $v_j/(Rt)=0$ 处展开，在任意固定 $C^s[1,2]$ 范数下有
$$
\|\phi_j(t)-\omega_{n_j}t\|_{C^s}
 \ll_s \frac R{N^2}(1/h_j+h_j/B_j)+\frac RN(B_j/R)^2
 \ll_s o_{A_0}(1)+A^{-2}.
\tag{8}
$$
这里先固定 $A_0$ 再令 $R\to\infty$。第二项在 $\alpha=1/3$ 仍受 $N^2/R$ 控制，这正是本节指数范围的来源。

由 (8)，完全同频的正项给出 $C_{n,r}/(2\mathrm i)$，误差 $O_Q(A^{-2})+o_{A_0,Q}(1)$。不同频的正项满足
$$
|k\omega_{n_j}-\omega_n|\gg_Q
 A^2 |n_j+1/2-k(n+1/2)|.
$$
非零时末因子至少为 $1/2$。把 (8) 给出的小相位计入光滑振幅，分部积分两次，对每个 $k$ 按半整数间距求和，得 $O_Q(A^{-4})$。负频项由频率之和直接估计。对 $n_j$ 在比较区间外且 $v_j<R/2$ 的组，[精确导数式](3-12-phase-residual.md#test)表明，只要 $c_1$ 充分小、$C_1$ 充分大，目标频率与其各阶导频的差至少为 $\max(R/N,R/n_j)$ 的固定倍数。这里用 $v_j/h_j\asymp n_j$ 和 $k\le Q$。多次分部积分后总误差为 $o(1)$。这些界对每个检验一致。

**第三步，晚期误差与总能量。** 固定 $r$，检验函数 $\chi e^{\mathrm i\omega_n t}$ 的 Gram 矩阵每行绝对和有界，因为相邻频距 $\gg_Q A^2$ 且 $\widehat{\chi^2}$ 快速衰减。故内积平方和由被检函数二范数平方的固定倍数控制。晚期 $v_j\ge R/2$ 先乘一个 $\chi$，只保留 $|\xi|\asymp_Q R/N$ 的频带。带外的检验函数尾部由 $\widehat\chi$ 快速衰减控制，即使累加所有检验与所有组也为 $o(1)$。对带内部分，按 $k\le Q$ 和晚期各块分别用[引理 12.431](3-12-phase-band.md#band)，再用上述 Gram 界。得到
$$
\sum_{n,r}\left|T_{n,r}-\frac{C_{n,r}}{2\mathrm i}\right|^2
 \ll_Q N A^{-4}+N A^{-2}+o_{A_0,Q}(N).
\tag{9}
$$
取 $A_0$ 足够大，(6) 与三角不等式给出 $\sum|T_{n,r}|^2\gg_Q N$。再用一次 Gram 界和 $U$ 上的 Parseval 不等式，即得 (2)。$\square$

这允许 $q_j=1,2,3,\ldots,Q$ 任意混用。要沿着这套公共角规则突破四次根，至少要放弃统一的绕数上界，或把角度改成更一般的保测函数。绕数无界时，(5) 的递推长度、(8) 的相位误差及入口频带估计都需要新的控制。仅仅找到一对同频谐波还不能判断整体是否相消。

[§12.182　第一谐波的必要条件](3-12-phase-residual.md#main) · [§12.180　可实现的净抵消](3-12-phase-gain.md#main) · [§11.35　复算](3-11-phase-memory.md#figure) · [§12.184　无界绕数返回](3-12-wind-return.md#map)
