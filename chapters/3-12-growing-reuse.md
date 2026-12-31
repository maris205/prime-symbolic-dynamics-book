# 第十二章 §12.287　复用同一筛除记录的相位能降多少方差

<a id="main"></a>

## 一　整条谱的负交叉项

**定理 12.566（相邻层的共同相位）。** 对[两套配对日程](3-12-growing-baseline.md#model)，令
$$
 a_*=2^{-5/2}(1-2^{-1/2})=\frac{\sqrt2-1}{8}.
$$
用[深度常数](3-12-growing-atoms.md#infinite) $S,\mathcal B$ 和[基准函数](3-12-growing-baseline.md#main) $\mathcal F$，有
$$
 \boxed{\displaystyle
 \frac{\mathscr V_R^{\rm ind}-\mathscr V_R^{\rm mem}}N
 = C_* Z^2 a_* S+o(1).}
\tag{1}
$$
对所有充分大的实数高度窗，
$$
 \boxed{\displaystyle
 .0111<
 \frac{\mathscr V_R^{\rm ind}-\mathscr V_R^{\rm mem}}
      {\mathscr V_R^{\rm ind}}<.0189 .}
\tag{2}
$$
这两个方差均包括全部角阶、空间频率、重复物理块以及真实端部。式 (2) 是指定规则的方差比例，未对某一固定平移记录或单个高度作逐点断言。

<a id="cross"></a>

## 二　有哪些波确实可以相遇

**证明。** 两套规则只在配对块之间存在差异。设左角阶为 $k$，右角阶为 $k'$。共同相位 $T$ 的积分要求 $k'=2k$。再对 $U$ 积分，要求 $p_{d+1}=p_{d'+1}$，即两侧深度相同。对 $V$ 的踢动和深度平移随之相消。

记左、右周期为 $M=p_r,M'=p_{r+1}$。同一频带要求 $jM'=2j'M$。因 $M,M'$ 为不同奇素数，所有相遇均为
$$
 j=2Mn,\qquad j'=M'n,\qquad
 \delta=2kn,\qquad n\ge1 .
\tag{3}
$$
所以它们从各自的离散 Fourier 变换中读取空间零阶。左、右地址依次为 $w=N\sqrt{ctk/(2n)}$ 和 $2w$。对每个固定 $k,n,t$，左地址选中唯一组数层，右地址自动进入下一层。两层首块被选中的概率为 $1/2$。

空间零阶的深度权重乘积相加得到
$$
 S_{M,M'}=\sum_d\mu_{M,d}\mu_{M',d}\longrightarrow S .
$$
由 $\mu_{M,d}\le1/P_d$ 可逐项取极限。两半格因子之比为 $(-1)^n$，固定 $k,n$ 的宽度相移差在 $\alpha<1/3$ 时趋零。模方中的交叉项取两倍实部，匹配余弦的平均乘积为 $1/2$，再乘配对概率 $1/2$。因此
$$
 \frac{\mathscr V_R^{\rm mem}-\mathscr V_R^{\rm ind}}N
 = C_*\,2^{-5/2} S
 \sum_{k\ge1} k^{-3/2}\sum_{n\ge1}(-1)^n n^{-3/2}+o(1).
$$
取极限前所有项都受常数乘 $(kn)^{-3/2}$ 控制。固定 $k,n$ 后相关层都在截断内，故支配收敛适用。把 $n$ 按奇偶分开，内和为 $-(1-2^{-1/2})Z$，得到 (1)。$\square$

奇数 $n$ 产生相消，偶数 $n$ 产生增强。二者的权重不同。非整数带在这里由单层保留，产生负号的交叉项全在两层共读的整数频带。

<a id="ratio"></a>

## 三　从绝对收益换成方差比例

由[独立上下界](3-12-growing-baseline.md#repeat)，忽略统一的 $o(1)$ 后，降幅在
$$
 \frac{2a_* S}{1.686\,\mathcal B}
 \quad\text{与}\quad
 \frac{2a_* S}{\mathcal B}
$$
之间。以下有限估计给出严格余量。把两个级数取到 $p_{d+1}=19$，即 $P_8=9699690$，由[定义式](3-12-growing-atoms.md#infinite)直接求和，
$$
 .37972411<S_8<.37972412,\qquad
 2.08670<\mathcal B_8<2.08671 .
$$
$S$ 的剩余项至多为 $(\sum_{d\ge8}\pi_d)^2=P_8^{-2}$。因 $1+x-2x^2\le9/8$，$\mathcal B$ 的剩余项至多为
$$
 \frac9{8\sqrt{P_8}}\frac1{1-1/\sqrt{23}}<.000457 .
$$
代入 $.37972<S<.37973$ 及 $2.0867<\mathcal B<2.0872$，上下端分别严格大于 $.0111$ 和严格小于 $.0189$，均有固定余量。恢复误差即得 (2)。

例如 $\nu=1$ 时，(1) 的绝对收益系数约为 $0.01171778$。若再取 $\alpha=1/7$，把两个归一化方差的首项各自在一个对数周期上平均，再求降幅，得到
$$
 \frac{2a_* S}{(1+1/6)\mathcal B}\approx 1.615\% .
$$
这个数取的是两个平均值之比。每窗的比例仍须用 $\mathcal F(\log_2 N)$ 作分母。由[完整下界](3-12-growing-floor.md#finish)，两套规则均保持四次根量级。

[§12.286　独立日程](3-12-growing-baseline.md#model) · [§12.288　打乱余数标签](3-12-growing-permutation.md#main) · [§12.289　最小周期](3-12-growing-profile.md#main)
