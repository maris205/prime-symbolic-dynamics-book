# 第十二章 §12.61　交换返回以后，还能读出 3 和 5 吗

[§12.57](3-12-graph-layers.md#signal)用一个谱平均识别了两层筛是否同时存在。现在每次返回都把相邻的两支速度交换，主导计数测试的是它们的调和平均。怎样判断信号有没有被平均掉？我们先把每一支速度与双边格上的一个整数对齐，再估计取平均造成的损失。最后选取总扭角 $\pi/4$，消去只看奇数起点时多出来的一组谐波。

<a id="labels"></a>

## 一　高位速度怎样对齐

对每个奇素数 $q$ 固定一个孔 $H_q\bmod q$。沿[同孔命中链](3-12-graph-operator.md#graph)取实常权
$$
K=g\sum_q a_q A_q,\qquad |a_q|\le q^{-2},\qquad 0<|g|\le1.
\tag{1}
$$
令 $L$ 表示 $K$ 在双边格上的延伸，$D_0e_l=l e_l$，$l\in\mathbb Z$。由[§12.57 的求和界](3-12-graph-layers.md#paths)，$\|L\|\le2|g|\sum_q q^{-2}<0.44|g|$。正半轴的速度算子为
$$
S=D-K+C,\qquad C=K(D+K)^{-1}K,
$$
其中 $C$ 紧，速度 $s_j$ 按重数递增排列。记 $\mathrm e(x)=\exp(2\pi i x)$，并按[定理 12.182](3-12-mixed-trace.md#test)置
$$
m_n=\frac{2}{1/s_{2n-1}+1/s_{2n}},\qquad
v_{2n-1}=v_{2n}=m_n,\qquad
B_m(f)=\lim_{N\to\infty}\frac1N\sum_{j\le N}\mathrm e(-f v_j).
\tag{2}
$$
下文用 $\mathbb M_l$ 表示从正整数 $1$ 起的普通平均极限，用 $\mathbb M_{l\ {\rm odd}}$ 表示只沿正奇数平均，分母取实际项数。

**引理 12.184（按整数标号）。** 双边算子 $T=D_0-L$ 在每个 $(l-1/2,l+1/2)$ 内恰有一个简单本征值 $l+\delta_l$。序列 $\delta_l$ 可由奇周期序列一致逼近，且
$$
s_j=j+\delta_j+o(1)\qquad(j\to\infty).
\tag{3}
$$
每个实数 $f$ 的 $B_m(f)$ 均存在，并有
$$
B_m(f)=\mathbb M_{l\ {\rm odd}}\,
\mathrm e\!\left(-f\left[l+\tfrac12+
                   \tfrac12(\delta_l+\delta_{l+1})\right]\right).
\tag{4}
$$

**证明。** 沿 $D_0-uL$，$0\le u\le1$，每个以 $l$ 为圆心、半径 $1/2$ 的圆周都在预解集内。由预解式的 Neumann 展开，围道投影连续，秩恒为一。谱离整数格的距离至多 $\|L\|$，故 $|\delta_l|\le\|L\|$。只保留有限多层时，对应位移以所用素数的乘积 $P$ 为周期。若截断的范数误差为 $\eta<1-2\cdot0.44$，由自伴算子有界扰动的谱包含关系，每个本征值距截断谱至多 $\eta$，且只能匹配同一整数附近的本征值。故位移一致收敛。

只知道两个算子的 Fourier 平均相等，还不能确定谁和谁配对。为证明 (3)，将 $T$ 在 $0$ 与 $1$ 之间的跨界矩阵元断开，并在正半轴加上 $uC$，记得到的直和为 $T_u$。跨界块是有限层对应的有限秩块的范数极限，故 $T_u-T=F_0+uF_1$，其中两项均紧。若 $T_u w=xw$、$\|w\|=1$，则对每个固定 $i$ 有
$$
|x-i|\,|\langle w,e_i\rangle|\le \sup_{0\le u\le1}\|T_u-D_0\| .
$$
沿任何 $x\to+\infty$ 的序列，即便 $u$ 变化，$w$ 也弱趋于零。因此 $\|(T-x)w\|\le\|F_0w\|+\|F_1w\|=o(1)$，所有高位本征值离 $T$ 的谱一致趋近于零。

在 $u=0$ 时，正半轴第 $j$ 个本征值与 $j$ 之差至多为 $\|K\|<0.44$。沿 $u$ 改变时它连续，且始终为 $j+O(1)$，这两点都来自极小极大原理。由刚证的一致估计，充分高的本征值始终无法经过任何半整数。因此到 $u=1$ 时第 $j$ 支仍对齐 $j+\delta_j$，得到 (3)。

取 $l=2n-1$。调和平均与算术平均之差为 $-(s_l-s_{l+1})^2/(2(s_l+s_{l+1}))=O(1/l)$，故 (3) 给出 (4)。对有限层位移，右边是一个周期序列乘上 $\mathrm e(-fl)$ 沿奇数的平均，按剩余类求几何和即知存在。由位移的一致逼近可传至全层。$\square$

<a id="shift"></a>

## 二　位移均方的估计

**引理 12.185（双边位移的均方）。** 对 (1) 中的任意孔位和权重，
$$
\mathbb M_l\,\delta_l^2 < 3.5\cdot10^{-8}|g|^8 .
\tag{5}
$$

**证明。** 固定 $l$，令 $Q$ 为到 $e_l^\perp$ 的投影，在这个子空间上记
$$
R=(Q(D_0-l)Q)^{-1},\quad E=QLQ,\quad H=R^{-1}-E,\quad a=L e_l .
$$
这里 $a\perp e_l$。当 $|z|\le0.44$ 时，$H-z$ 可逆，因为未扰动的谱离零至少为一且 $\|E\|+|z|<1$。所以 $l+\delta_l$ 对应的本征向量可归一化为 $e_l+w$，$w\perp e_l$。由 $(H-\delta_l)w=a$ 和 $\delta_l=-\langle w,a\rangle$ 得
$$
\delta_l=-F(\delta_l),\qquad
F(z)=\langle (H-z)^{-1}a,a\rangle .
$$
实区间上 $F'(z)=\|(H-z)^{-1}a\|^2\ge0$，故 $|\delta_l|\le|F(0)|$。使用两次预解式恒等式，
$$
H^{-1}=R+RER+REH^{-1}ER .
$$
第一项的二次型为零，因为 $l+q$ 和 $l-q$ 的分母相反、边权相同。第二项也为零，因为 $Ra$ 只在与 $l$ 奇偶相反的位置上有分量，而 $E$ 只连奇偶不同的点。于是
$$
F(0)=\langle H^{-1}b,b\rangle,\qquad b=ERa.
$$

按 $j-l$ 的奇偶拆分 $e_l^\perp$。向量 $b$ 只落在偶块。$R^{-1}$ 的偶块 $D_{\rm e}$ 离零至少为二，奇块 $D_{\rm o}$ 离零至少为一。消去奇块，$H^{-1}$ 的偶偶块等于
$$
(D_{\rm e}-E_{\rm eo}D_{\rm o}^{-1}E_{\rm oe})^{-1},
$$
其范数至多为 $(2-\|L\|^2)^{-1}$。因此
$$
|\delta_l|\le\frac{\|L\|^2}{2-\|L\|^2}\,U_l
\le0.108|g|^2 U_l,\qquad
U_l=\|Ra\|^2=2|g|^2\sum_{q:\,l\equiv H_q\bmod q}\frac{a_q^2}{q^2}.
\tag{6}
$$
每一层的命中密度为 $1/q$，可和的尾部允许逐项取平均。对 $k=6,7$，有
$$
2\sum_q q^{-k}
\le \frac2{3^k}+\frac2{5^k}+\int_5^\infty x^{-k}\,dx .
$$
这里用步长二的全部奇数估计 $7$ 起的尾部。代入 $k=6$ 给出 $\sup_l U_l<0.003|g|^2$，代入 $k=7$ 给出 $\mathbb M_l U_l<0.001|g|^2$。由 $\mathbb M_l U_l^2\le(\sup_l U_l)\mathbb M_l U_l$ 和 $0.108^2\cdot0.003\cdot0.001<3.5\cdot10^{-8}$ 即得 (5)。$\square$

<a id="signal"></a>

## 三　扭角怎样消去额外的谐波

**定理 12.186（交换后的全层判据）。** 取总扭角 $\theta=\pi/4$，令
$$
A_\theta(t)=\sum_{h\ge1}\cos(h\theta) B_m(t/h).
$$
在 (1) 中取 $a_3=1/9,\ a_5=1/25$，令 $l_0\bmod15$ 为这两层的交汇点。则
$$
\boxed{\qquad
\operatorname{Re}\!\left[\mathrm e(l_0/15)A_{\pi/4}(1/15)\right]
>5\cdot10^{-9}|g|^4 .
\qquad}
\tag{7}
$$
若 $a_3=0$ 或 $a_5=0$，则 $A_{\pi/4}(1/15)=0$。因此[交换返回的计数测试](3-12-mixed-trace.md#test)在 $\alpha=2/\sqrt{15}$ 处能区分这两种情形。两层均以指定强度存在时，[推论 12.183](3-12-mixed-trace.md#omega)给出双向四次根下界。

**证明第一步，筛选谐波。** 令 $f_h=1/(15h)$。对有限层，(4) 中的位移周期 $P$ 为所用不同素数的乘积。沿奇数平均，平移 $2P$ 得知仅当 $15h\mid2P$ 时 $B_m(f_h)$ 才可能非零。缺少 $3$ 或 $5$ 时这永远不可能。即使两者都有，$4\mid h$ 也不可能。其余偶数 $h$ 满足 $\cos(h\pi/4)=0$。这样，沿奇数配对引入的额外谐波就全部消失了。奇数 $h$ 需满足 $15h\mid P$，故只有 $h=1$ 或 $h\ge7$ 可能贡献，且 $|\cos(h\pi/4)|=1/\sqrt2$。位移的一致逼近保证这些限制对全层仍然成立。

**第二步，平均损失。** 对奇数 $h$，位移的任一有限层近似与 $\mathrm e(-f_h l)$ 具有一个公共奇周期，故 (4) 沿奇数的平均等于沿全部正整数的平均。此等式也可传入极限。写 $f=f_h$、$\tau=2\pi f$，把
$$
\exp\!\left(-i\tau\frac{\delta_l+\delta_{l+1}}2\right)
$$
换成 $\big(\exp(-i\tau\delta_l)+\exp(-i\tau\delta_{l+1})\big)/2$，误差模为 $1-\cos(\tau(\delta_l-\delta_{l+1})/2)$，至多为 $\tau^2(\delta_l-\delta_{l+1})^2/8$。乘回 $\mathrm e(-f(l+1/2))$ 并取平均，替换后的两项分别给出 $\mathrm e(-f/2)B(f)/2$ 与 $\mathrm e(f/2)B(f)/2$，其中 $B(f)=\mathbb M_j\,\mathrm e(-f s_j)$。由 (3)、(5) 得
$$
\begin{aligned}
|B_m(f_h)-\cos(\pi f_h)B(f_h)|
&\le \tfrac12(2\pi f_h)^2\,\mathbb M_l\delta_l^2\\
&<3.1\cdot10^{-9}|g|^8/h^2 .
\end{aligned}
\tag{8}
$$

**第三步，保留首项。** [§12.57 式 (5)–(7)](3-12-graph-layers.md#quartic)逐谐波给出
$$
B(f_h)=\mathbf1_{h=1}\,\mathrm e(-l_0/15)c_*g^4+R_h,\qquad
c_*>1.96\cdot10^{-8},\qquad
|R_h|\le8.1\cdot10^{-9}|g|^4/h^4 .
\tag{9}
$$
这里合并了额外四步和六步以上的贡献，使用了 $|g|\le1$。在 $h=1$ 处，由 $\cos(\pi/15)>0.97$ 和 (8) 得
$$
\operatorname{Re}\!\left[\mathrm e(l_0/15)B_m(f_1)\right]
>\left[0.97(19.6-8.1)-3.1\right]10^{-9}|g|^4
>8\cdot10^{-9}|g|^4 .
\tag{10}
$$
对其余可能贡献的奇数 $h$，由 (8)–(9) 及积分比较有
$$
\sum_{\substack{h\ge7\\ h\ {\rm odd}}}|B_m(f_h)|
\le\left(\frac{8.1}{3\cdot6^3}+\frac{3.1}{6}\right)10^{-9}|g|^4
<0.54\cdot10^{-9}|g|^4 .
\tag{11}
$$
首项乘子为 $1/\sqrt2$，其余乘子的模相同。因 $(8-0.54)/\sqrt2>5$，即得 (7)。$\square$

在原点 $l_0=7$。对固定的 $g$，其余素数层可以随筛深逐次加入，也可以改变孔位，(7) 的余量不随层数缩小。交换返回下的目标相位和旧模型不同。两者都识别同一对筛层，也都在指定计数上保留了振荡。这个判据依赖逐层常权、相邻速度配对和所选扭角。

[§12.62　从方向恢复交汇位置](3-12-mixed-decode.md#decode) · [有理数核验](../examples/henon_mixed_bound.py) · [原来的闭路估计](3-12-graph-layers.md#tail) · [交换返回的谐波展开](3-12-mixed-trace.md#test)
