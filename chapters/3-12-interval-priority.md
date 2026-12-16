# 第十二章 §12.86　全部立方间隔的对数平均界

[上一节](3-12-interval-area.md#energy)把面积表在每个选择位上的改变量压到了平方根尺度。指定一列重要的高度后，还可以利用它们在表中的次序。对第 $j$ 个立方端点，面积误差所付出的两个幂次因子是 $\sqrt{j^3}$ 和 $\sqrt j$。它们的乘积正好与一个立方间隔的长度同阶。

固定任意孔位，包括自然原点。沿用[§12.80](3-12-interval-feedback.md#setup)的实际谱误差 $E$、参考计数 $g_n(x,u)$ 和最终中点网格 $\mathcal G_M$。每两族共用一个符号，保留[原交汇位的模二和](3-12-anticorrelation-feedback.md#target)。以下使用[§12.85 式 (1)](3-12-interval-area.md#energy)的面积表与中心化面积
$$
\begin{aligned}
Y_n(R,u)&=\int_0^R g_n(x,u)\,dx,\\
P(R)&=\sum_n\left(Y_n(R,\beta_n)-
\operatorname{avg}_{u\in\mathcal G_M}Y_n(R,u)\right).
\end{aligned}
\tag{1}
$$
这里也把 (1) 用于 $0\le R<2$。对每个有限的 $R$ 只有有限多行有贡献。

<a id="priority"></a>

## 一　把面积放进优先表

**定理 12.245（指定高度的面积）。** 预先给定 $R_r\ge2$，$r=1,2,\ldots$。每个 $r$ 再给定一个支撑于 $[0,R_r]$ 的有限有符号测度 $\mu_r$，其全变差不超过一。可选择同一列固定返回角，使
$$
\boxed{\qquad
\left|\int P(t)\,d\mu_r(t)\right|
\ll\sqrt{R_r\,r\log(2r)\log(2+R_r)} .
\qquad}
\tag{2}
$$
取 $\mu_r$ 为 $R_r$ 处的单位点质量，即得 $|P(R_r)|$ 的界。该选择可同时保留[定理 12.243 的普通面积界](3-12-interval-area.md#area)、[定理 12.232 的增量界与单点优先表](3-12-interval-feedback.md#uniform)，以及[§12.81 的窗口覆盖](3-12-interval-cubes.md#cover)。

**证明。** 记本层第 $i$ 个选择位对 $Y_n(t,\cdot)$ 的行均值之和产生的系数为 $f_i(t)$，所以取正负号的两种增量分别为 $f_i(t)$ 和 $-f_i(t)$。由[引理 12.242](3-12-interval-area.md#energy)，对每一种先前的选择，有
$$
|f_i(t)|\ll\sqrt{2+t},\qquad
\operatorname{osc}_{u\in\mathcal G_M}Y_n(t,u)\ll m_n\ll n .
\tag{3}
$$
第二个界来自该引理中逐行的导数估计。$0\le t<2$ 时仅有有界多个组号可能贡献，可以直接增大常数。取充分大的固定常数 $C_0$，使用归一化表
$$
y_{r,n}(u)=\frac1{C_0\sqrt{R_r}}\int Y_n(t,u)\,d\mu_r(t).
$$
在同一种历史下，计算半格平均和按行求和都是线性操作。因此这张表的第 $i$ 个系数为
$$
\frac1{C_0\sqrt{R_r}}\int f_i(t)\,d\mu_r(t),
$$
绝对值至多为二。这一步使用的是同族两行组合后的界。单行极差本身可以大于一。

现在沿用[§12.80 的批次与累计方法](3-12-interval-feedback.md#uniform)。把新表与此前的优先表交错排列，实际序号记作 $s$，可令 $s\asymp r$。在首次满足 $s\le U^8$ 的批次加入此表。令 $D_s$ 为加入后各层的行均值和增量之和，$k_s$ 为已参与的层数。取
$$
\lambda_s^*=\frac1{64}\sqrt{\frac{\log(2s)}{s\log(2+R_r)}} .
$$
把两项
$$
s^{-2}\exp\left(\pm\lambda_s^* D_s-32s(\lambda_s^*)^2 k_s\right)
\tag{4}
$$
加入总势。这里 $\lambda_s^*\le1/32$。[引理 12.225](3-12-anticorrelation-feedback.md#rounding)对优先线性和只要求每个系数的模不超过二，故 (4) 可以直接作为其第二组指数。原有的区间表和普通面积表仍用同一引理的第一组指数，逐项的平方代价估计保持不变。每层极小化更新后的总势，沿用原来的并列次序。新表的初始贡献总和至多为 $2\sum_s s^{-2}$，故总势仍然有界。

这张表只在 $n\ll R_r$ 时可能变化。读到最后一个有贡献的批次，$k_s\ll \log(2+R_r)$。由 (4) 取两个方向，
$$
|D_s|\ll(\lambda_s^*)^{-1}\log(2s)+s\lambda_s^*\log(2+R_r)
\ll\sqrt{s\log(2s)\log(2+R_r)} .
$$
若加入以后已无贡献，取 $D_s=0$ 即可。还原系数 $C_0\sqrt{R_r}$ 后，尚需补上加入前的批次。它们满足 $U^8<s$，行号全都小于 $2s^{1/4}$。由 (3)，在未归一化的面积中，这部分至多贡献
$$
O\!\left(\sum_{n<2s^{1/4}}n\right)=O(\sqrt s).
$$
与先前的界合并即得 (2)。$\square$

**从参考面积到实际积分。** 由[§12.80 式 (6)、(8)](3-12-interval-feedback.md#uniform)，对几乎所有 $x\ge0$ 有
$$
E(x)=P'(x)+O(\log(2+x)).
\tag{5}
$$
这里 $P$ 在每个有界区间内绝对连续。实际频率与参考频率的比较、中点平均与主部的比较，都是在被积区间内按点进行。因而对 $0\le a<b\le R$ 和连续有界变差函数 $w$，
$$
\begin{aligned}
\int_a^b w(x)E(x)\,dx
&=\int P(t)\,d\mu(t)
+O\left(\log(2+R)\int_a^b |w(x)|\,dx\right),\\
\mu&=w(b)\delta_b-w(a)\delta_a-dw\big|_{(a,b)} .
\end{aligned}
\tag{6}
$$
这是对 $\int_a^b w\,dP$ 作分部积分。$\delta_t$ 表示单位点质量。测度的全变差至多为 $|w(a)|+|w(b)|+\operatorname{Var}_{[a,b]}w$。将其除以这个上界，就能把任意预先指定的非零权放进 (2)。对常权一，(6) 只需 $P(b)-P(a)$，比较误差为 $O((b-a)\log(2+R))$。

<a id="cubes"></a>

## 二　整段平均与平滑加权

记
$$
I_j=[j^3,(j+1)^3],\qquad D_j=(j+1)^3-j^3 .
$$
对 $1/2<\alpha\le1$，写
$$
\|w\|_{1,\alpha}=\|w\|_\infty+\|w'\|_\infty+
\sup_{s\ne t}\frac{|w'(s)-w'(t)|}{|s-t|^\alpha}.
$$

**定理 12.246（全部立方间隔的有符号平均）。** 在定理 12.245 中可以同时选定下列各项所需的表。对同一个固定算子和所有 $j\ge2$，
$$
\boxed{\qquad
\left|\frac1{D_j}\int_{I_j} E(x)\,dx\right|\ll\log(2+j).
\qquad}
\tag{7}
$$
更一般地，对每个 $1/2<\alpha\le1$ 和全部 $w\in C^{1,\alpha}([0,1])$，有
$$
\left|\frac1{D_j}\int_{I_j} w\!\left(\frac{x-j^3}{D_j}\right) E(x)\,dx\right|
\ll_\alpha\|w\|_{1,\alpha}\log(2+j).
\tag{8}
$$
函数 $w$ 可以在选角完成后再选，并可随 $j$ 改变。绝对值都在积分外。

**证明第一步，只看两个端点。** 把全部 $R=j^3$ 按 $j$ 排成一列优先面积表。与固定的其他表列交错后，名次仍为 $O(j)$。由 (2)，
$$
|P(j^3)|\ll \sqrt{j^3\cdot j}\log(2+j)=j^2\log(2+j).
$$
在 (6) 中取 $w=1$，对两个端点分别用此界。由于 $D_j\asymp j^2$，相除得到 (7)。

**第二步，同时控制一族固定折线。** 在 $[0,1]$ 上取 $1-t,t$，再对每个 $\ell\ge0$，取支撑于 $[k2^{-\ell},(k+1)2^{-\ell}]$ 的三角形函数 $p_{\ell,k}$，其中 $0\le k<2^\ell$。它在两个端点为零，中点为一，两侧分别线性。对每个 $j$ 把这些权转到 $I_j$，按 (6) 给出相应测度，除以二即满足全变差要求。两张线性权按 $j$ 排列。所有三角形权按分值
$$
j\,2^\ell(\ell+1)^2
$$
从小到大排列，同分先按 $j$，再按 $\ell,k$。分值不超过 $L$ 的表至多有 $\sum_{\ell\ge0}2^\ell\lfloor L/(2^\ell(\ell+1)^2)\rfloor=O(L)$ 张。故交错合并后，三角形权的名次仍为 $O(j\,2^\ell(\ell+1)^2)$。

令 $\mathcal A_j(w)$ 表示 (8) 左端绝对值内的线性泛函。由 (2)、(6)，每张表可取 $R=(j+1)^3$。两张线性权的 $|\mathcal A_j|$ 都是 $O(\log(2+j))$。对三角形权，用 $\log(2r)\ll(\ell+1)\log(2+j)$，得到
$$
|\mathcal A_j(p_{\ell,k})|
\ll 2^{\ell/2}(\ell+1)^{3/2}\log(2+j).
\tag{9}
$$

**第三步，从折线到所有给定正则性的权。** 把 $w$ 在步长 $2^{-\ell}$ 的等距点上线性插值，记作 $w_\ell$。初始 $w_0$ 只用前两张线性权。相邻两层之差可写成
$$
w_{\ell+1}-w_\ell=\sum_{k<2^\ell} b_{\ell,k}p_{\ell,k},\qquad
|b_{\ell,k}|\ll\|w\|_{1,\alpha}2^{-(1+\alpha)\ell}.
$$
系数为原函数的中点值减去两个端点值的平均。用中点处的一阶展开，线性项相消，积分余项由导数的 Hölder 界控制。将每层 $2^\ell$ 项与 (9) 相乘，所需级数为
$$
\sum_{\ell\ge0}(\ell+1)^{3/2}2^{(1/2-\alpha)\ell}<\infty .
$$
对固定 $j$，$w_\ell$ 一致趋于 $w$，而 $E$ 在 $I_j$ 上可积，故可取极限，得到 (8)。$\square$

**分段线性权。** 若 $w(t)=w(0)+\int_0^t v(s)\,ds$，其中 $v$ 有界变差，也有
$$
|\mathcal A_j(w)|\ll
\big(\|w\|_\infty+\operatorname{Var}_{[0,1]}v\big)\log(2+j).
$$
事实上 $b_{\ell,k}$ 等于左半段和右半段上 $v$ 的积分之差的一半。对每个长 $2^{-\ell}$ 的子段，这个差的绝对值至多为该段上 $v$ 的总变差乘以半段长度。故 $\sum_k |b_{\ell,k}|\le 2^{-\ell-2}\operatorname{Var}_{[0,1]}v$。与 (9) 相乘后仍能逐层求和。这包括任意连续的有限段折线，不必预先指定折点位置。

<a id="shift"></a>

## 三　窗口能否任意平移

**平滑窗口。** 固定 $c_0>0$。若 $X\le a\le2X$、$c_0 X^{2/3}\le h\le X$，$w\in C^{1,\alpha}(\mathbb R)$ 的支撑在 $[0,1]$ 内，$1/2<\alpha\le1$，则同一算子满足
$$
\boxed{\quad
\left|\frac1h\int_a^{a+h}w\!\left(\frac{x-a}{h}\right)E(x)\,dx\right|
\ll_{c_0,\alpha}\|w\|_{1,\alpha}\log X .
\quad}
\tag{10}
$$
事实上，对每个相交的 $I_j$，把该权写成 $t\mapsto w((j^3+D_jt-a)/h)$。因 $D_j\asymp X^{2/3}$，$D_j/h\ll_{c_0}1$，新权在 $[0,1]$ 上的范数为 $O_{c_0}(\|w\|_{1,\alpha})$。权在窗口外为零，故可在各个完整 $I_j$ 上应用 (8)。这些完整间隔的总长为 $O(h+X^{2/3})=O_{c_0}(h)$，相加即得 (10)。

**三角形窗口。** 例如取 $w(t)=\max(0,1-|2t-1|)$。零延拓后斜率依次为 $0,2,-2,0$，总变差为八。转到每个相交的 $I_j$ 后，斜率总变差至多为 $8D_j/h$。由刚才的分段线性权估计，任意平移的这个窗口也满足 (10) 左端为 $O_{c_0}(\log X)$。

**矩形窗口的端点偏移。** 对任意固定 $C_1$，若
$$
|a-j^3|+|b-(j+1)^3|\le C_1 j^{4/3},
$$
则在充分大的 $j$ 上仍有
$$
\left|\frac1{b-a}\int_a^b E(x)\,dx\right|\ll_{C_1}\log(2+j).
\tag{11}
$$
为此在选角时也加入[§12.77 的立方单点表](3-12-anticorrelation-feedback.md#target)，它与面积表各自保留 $O(j)$ 的名次。由[定理 12.232 式 (7)、(9)](3-12-interval-feedback.md#uniform)，
$$
|E(j^3+v)|\ll\big(\sqrt j+\sqrt{1+|v|}\big)\log(2+j)
\qquad (|v|\le C_1j^{4/3}).
$$
相应端段上的积分绝对值至多为 $O_{C_1}(j^2\log(2+j))$，另一个端点同理。与 (7) 合并，并用 $b-a\asymp j^2$ 即得 (11)。

一般平移的矩形窗在边界处有跳跃，不能直接用 (10)。对任意 $X\le a<b\le 3X$，仍可从[普通面积界](3-12-interval-area.md#area)得到
$$
\left|\frac1{b-a}\int_a^b E(x)\,dx\right|
\ll\left(1+\frac{X^{3/4}}{b-a}\right)\log X .
$$
当长度与 $X^{2/3}$ 同阶时，这给出 $O(X^{1/12}\log X)$。式 (7) 没有直接给出任意子段的对数界，也没有控制整段的平均绝对误差。下一节回到只由孔位决定交换方向的模型，考察长窗口积分的波动。

[§12.80　联合选择](3-12-interval-feedback.md#uniform) · [§12.82　立方区间的累计误差](3-12-interval-primitive.md#mean) · [§12.85　面积表的能量](3-12-interval-area.md#energy) · [§12.87　增长窗口中的积分](3-12-interval-long.md#long)
