# 第十二章 §12.159　同源非零耦合下的首组方差下界

<a id="main"></a>

## 一　回答位置平移模型的问题

取[§12.155 的模型与记号](3-12-common-cut.md#model)。所有期望先给定 $H_3,H_5$，不固定完整速度。$B_i$ 是三个公共字符与实际计数的相关，$Q(T)$ 是它们的平方和在 $[T,2T]$ 上积分后除以 $T^{3/2}$。角度与速度都由同一张筛图生成。

**定理 12.395（同源两位分组）。** 对任意固定 $|g|\le1$、$|a_p|\le p^{-2}$ 及任意允许的两位逐位置置换，
$$
\boxed{\qquad \liminf_{T\to\infty} Q(T)>8\cdot10^{-6} .\qquad}
\tag{1}
$$
其中包括[§12.154 的位置平移规则](3-12-grouped-shift.md#shift)。对该规则三个方向还有各自的下界
$$
\liminf_{T\to\infty}T^{-3/2}\int_T^{2T}|B_i(X)|^2\,dX
>8\cdot10^{-6}\,p_i,\qquad
(p_0,p_1,p_2)=(8,6,1)/15.
\tag{2}
$$
这里只给出保守的下界，未断言归一方差有极限。

**证明第一步，给每个目标行指定一个字符。** 用[§12.157 式 (4)](3-12-common-grid.md#grid)的目标行集 $\mathcal J_T$、频率 $\lambda_j$ 和字符 $i(j)$。由[定理 12.392](3-12-common-grid.md#grid)和[定理 12.394](3-12-common-drift.md#sum)，对所有充分大的 $T$ 及 $j\in\mathcal J_T$，
$$
\left|\mathcal L_{\lambda_j} P_{i(j)}\right|
\ge A_0(1-0.505-0.203)>0.055,\qquad A_0=2/\pi^2 .
\tag{3}
$$
第一项损失来自其余行及高次谐波，第二项包括同源速度变化的全部影响。允许所有这些项在该读数上沿最不利方向相加。此时的 $P_i$ 仍是[截层的条件角格和](3-12-common-cut.md#tower)。

**第二步，合并行频率。** 对 $j,k\in\mathcal J_T$，有
$$
|\lambda_j-\lambda_k|=2\sqrt{\rho_j\rho_k}\,|j-k|
\ge56|j-k|.
$$
由[引理 12.391](3-12-common-grid.md#weight)，在权为 $\psi(t)\,dt$ 的二范数中，函数 $e(\lambda_j t)$ 的 Gram 矩阵每行绝对值和不超过
$$
1+\frac{2}{(56\pi a)^2}\sum_{k\ge1}k^{-2}<1.001,\qquad a=0.49.
$$
对每个 $i$ 分别取 $\mathcal J_{T,i}=\{j\in\mathcal J_T:i(j)=i\}$。用[§12.147 的对偶估计](3-12-full-energy.md#main)，
$$
1.001\sum_{i=0}^2\|P_i\|_\psi^2
\ge\sum_{i=0}^2\sum_{j\in\mathcal J_{T,i}}
        |\mathcal L_{\lambda_j}P_i|^2
\ge 0.055^2\,|\mathcal J_T|.
\tag{4}
$$
由定义
$$
|\mathcal J_T|/\sqrt T\longrightarrow
\tfrac12(1/\sqrt{28}-1/\sqrt{32})>0.006.
\tag{5}
$$

**第三步，转回实际计数。** 现在才使用[引理 12.388](3-12-common-cut.md#transfer)。三个坐标合计的加权二范数误差为 $O(T^{1/5}\log T)=o(T^{1/4})$。若把这个误差逐个加到 (3) 中，会淹没单个读数。对 (4) 开平方再使用三角不等式，误差才足够小。用 $\psi\le1/a$ 将权去掉，令 $X=Tt$，得到
$$
\liminf_{T\to\infty} Q(T)
\ge\frac{a\cdot0.055^2}{1.001}
\lim_{T\to\infty}\frac{|\mathcal J_T|}{\sqrt T}
>\frac{231}{26000000}>8\cdot10^{-6}.
\tag{6}
$$
对位置平移，翻转不改变首位读取的线性形式。首组每十五个完整四行块中三种重数的次数为 $8,6,1$，与两孔的具体取值无关。除有限小行，首行按四的倍数全局对齐，故 $|\mathcal J_{T,i}|=p_i|\mathcal J_T|+O(1)$。对各坐标单独重复 (4)–(6) 得 (2)。$\square$

<a id="scope"></a>

## 二　此下界排除了哪一种抵消

**推论 12.396（实际计数）。** 令 $M_*(X)$ 为不随未知孔位变化的任意主部，可依赖已给定的两孔。则
$$
\liminf_{T\to\infty} T^{-3/2}
 \int_T^{2T}\mathbb E|Y(X)-M_*(X)|^2\,dX>8\cdot10^{-6}.
\tag{7}
$$

**证明。** 对三个非平凡字符应用 Bessel 不等式，或直接用条件方差分解，即有 $\mathbb E|Y-M_*|^2\ge\sum_i|B_i|^2$，再用 (1)。$\square$

从而在本书的常权链和两位读取规则下，即使每一次多重筛除对速度与角度同时发生作用，沿筛图与连续高度窗的联合均方根也不能为 $o(T^{1/4})$。这与[§12.154 的紧频段一致消去](3-12-grouped-shift.md#uniform)可以同时成立。该处每个窗选一个平方根相位，这里则合并了正比例于 $\sqrt T$ 的行频率。

(7) 不给出固定自然原点或几乎每张固定筛图上的下界。它也不判断相对于独立输入，相关项的整窗积分长期为正还是为负。即使长期为负，本定理表明它的幅度仍不足以把联合均方根降到四次根以下。[两个有限窗口](3-11-common.md#holes)给出了正负两种局部响应。

<a id="center"></a>

## 三　逐图扣除速度自己的平均响应

[§11.32 的整窗实验](3-11-common.md#windows)发现，扣除每张图的均值有时会改变净抵消的符号。在无穷模型上也可以做同一个操作。记 $Y_H(X;u)$ 为固定筛图决定速度，再把公共输入指定为 $u$ 时的实际计数。原来的 $Y(X)$ 使用 $u=U(H)$。另取与筛图独立的公平串 $\widetilde U$，令
$$
\overline Y_H(X)=\mathbb E_{\widetilde U}Y_H(X;\widetilde U),
\qquad B_i^{\rm c}(X)=\mathbb E[\chi_i(Y(X)-\overline Y_H(X))].
\tag{8}
$$
这里重新输入一条串时，依赖过去公共字的表也要随这条串重新计算。保留原来各行共用输入的关系。

**推论 12.397（逐图扣均值）。** 定理 12.395 的 (1)、(2) 在把 $B_i$ 换成 $B_i^{\rm c}$ 后仍成立。特别地，
$$
\liminf_{T\to\infty}T^{-3/2}\int_T^{2T}
\mathbb E|Y(X)-\overline Y_H(X)|^2\,dX>8\cdot10^{-6}.
\tag{9}
$$

**证明。** 对任意固定图，辅助串使每行的角中点均匀。对参考计数取辅助平均，再用[单行取整公式](3-12-deterministic-wheel.md#round)，每个长 $M$ 的顶层块至多损失 $M/M=1$，只有 $O(\log X)$ 个块有贡献。连续角主部[对所有图一致](3-12-common-cut.md#transfer)。用实际谱的固定平移夹逼，得到
$$
\overline Y_H(X)=\mathcal M(X)+O(\log X)
$$
对所有图一致。因此 $|B_i^{\rm c}(X)-B_i(X)|\ll\log X$。在 $[T,2T]$ 上取二范数后乘 $T^{-3/4}$，误差只有 $O(T^{-1/4}\log T)$。由三角不等式得到两条下界，再用 Bessel 不等式得 (9)。$\square$

也可允许任意使用第一包的信息作预测。将第一包全部候选素数的孔连同 $H_3,H_5$ 生成的信息记作 $\mathcal G_1$。即便从 $Y(X)$ 中减去任意关于 $\mathcal G_1$ 可测的平方可积随机变量，$B_1,B_2$ 仍逐点不变，因为 $U_1$ 已知而第二包的奇偶位仍独立公平，$\chi_1,\chi_2$ 关于 $\mathcal G_1$ 的条件均值都为零。对位置平移规则，取这个量为 $\mathbb E[Y(X)\mid\mathcal G_1]$，由 (2) 得
$$
\liminf_{T\to\infty} T^{-3/2}\int_T^{2T}
\mathbb E\!\left[\operatorname{Var}(Y(X)\mid\mathcal G_1)\right]\,dX
>8\cdot10^{-6}\frac7{15}.
\tag{10}
$$
前一种扣除知道全部速度，但只减去公平输入的平均。后一种允许用第一包孔位作任意预测，仍有来自第二包的波动。两种估计都没有断言相对于独立重配的方差差值具有固定符号。

<a id="criterion"></a>

## 四　改变速度律时先检查什么

把[§12.155 式 (4) 的逐深度位移界](3-12-common-cut.md#model)记作 $\Delta,\delta_l$。若改动速度律后仍有该节的谱比较和主部估计、同样的截层误差率及条件角格结构，且 $\sum_l 2^l\delta_l<\infty$，则以上论证只要求
$$
10\sum_{l=4,6,\ldots}\delta_l
\left(32(1+\Delta)\pi^2/6+4+2l\log2\right)<0.495
\tag{11}
$$
就能得到某个严格正的首组下界。因为此时 (3) 仍有严格余量，后两步无须改动。达到或超过 (11) 的阈值只表示这一估计无力判定。

在保持本节条件时，单纯更换两位置换已包含在 (1) 中。[§12.160](3-12-twoway-rule.md#speed)将倒速度分配也交给前两个角位，速度再写回第三位。这样改变后首组方差可以精确消失，接下来要检验[第三位与首字的混合观测](3-12-twoway-mixed.md#variance)。

[§12.158　同源位移](3-12-common-drift.md#sum) · [§11.32　复算与局部抵消](3-11-common.md#figure) · [§12.154　问题的提出](3-12-grouped-shift.md#open)
