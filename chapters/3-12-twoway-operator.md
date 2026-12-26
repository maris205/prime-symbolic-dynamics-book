# 第十二章 §12.161　反馈速度的自伴实现

<a id="operator"></a>

## 一　按构造的槽配对

采用[§12.160 的速度](3-12-twoway-rule.md#speed)。将一行分配到槽 $k$，就是在返回算子中把该行的角度给标号 $2k-1,2k$ 的一对通道。速度矩阵先在槽坐标中写出，在行坐标中用分配给出的置换共轭。以下只在槽坐标中计算。即使不同槽的速度支交叉，也不重新排序配对。

**命题 12.399（自伴性与倒速度守恒）。** 令 $\mathcal W=\operatorname{diag}(w_j)$，$S=\mathcal W^{-1}$。对 $0<\delta\le1$，$S$ 严格正、自伴、有紧预解式。按槽内两支配对、取 $\theta_n=\pi\beta_n$ 作[加权端点交换](3-12-mixed-boundary.md#pair)，所得单点算子及其提升都有自伴实现和紧预解式。若分支速度为 $a_j$，则
$$
a_j=j+O(1),\qquad
\sum_{j\ge1}(1/a_j-1/j)=0,\qquad
\sum_{j\ge1}|1/a_j-1/j|<\infty.
\tag{1}
$$

**证明。** $j\le2\ell+2$，$2\ell\ge16$，故 $j\delta/(2\ell)^2<1/8$。倒速度为正，且与 $1/j$ 相差 $O(j^{-2})$。其逆在 $\{f:\sum j^2|f_j|^2<\infty\}$ 上为自伴对角算子，倒算子紧。按相邻两槽将四个改变量相加为零，得 (1)。在符号奇分量上令
$$
\mathcal U_k=\begin{pmatrix}0&1\\ e^{\mathrm i\theta_n}&0\end{pmatrix}.
$$
符号偶分量取恒等。固定图后，这些矩阵的直和是一个确定的酉算子。对 $w=Sf$ 接合 $w(1)=\mathcal Uw(0)$ 及 $w'(1)=\mathcal Uw'(0)$，[定理 12.177](3-12-mixed-boundary.md#operator)给出结论。$\square$

<a id="edges"></a>

## 二　保留块内的共孔距离边

取 $0<\delta\le1/4$，$s=8,16,\ldots$。在十六个距离顶点 $j=2s-1,\ldots,2s+14$ 上取对角矩阵 $D_s=\operatorname{diag}(j)$。用[§12.51 的命中规则](3-12-graph-operator.md#graph)取实对称矩阵 $K_s$，只保留两端都在本块、$p=3,5$ 且 $j\equiv H_p\bmod p$ 的边 $(j,j+p)$，边权为固定 $g/p^2$。要求
$$
2|g|(3^{-2}+5^{-2})\le\delta/16 .
\tag{2}
$$
例如 $\delta=1/4,\ g=1/20$ 可用。在原对角倒速度上加入这些边，得到
$$
\mathcal W_s=\operatorname{diag}(w_j)+D_s^{-1}K_sD_s^{-1}.
\tag{3}
$$
此处使用[上一节式 (3)](3-12-twoway-rule.md#speed)提供的 $w_j$。小行不变。只在每个十六维块内按倒速度本征值从大到小编号，记为 $\mu_j$，再以 $t_k=(\mu_{2k-1}+\mu_{2k})/2$ 读回角位。在重数空间内固定正交基。这个模型截去了跨块边，其余预留素数通过公共输入起作用。

**定理 12.400（非对角反馈）。** 在 (2) 下，命题 12.399 仍成立，$\widehat b_k=b_k$。对每个整块状态 $\sigma=0,1$，高位组速度满足
$$
m_{s+d}^{\sigma}=2s+\alpha_{s\bmod120,d,\sigma}+O(s^{-1}),\quad 0\le d<8,
\qquad
\left|\alpha_{s\bmod120,d,\sigma}
-\left(2d-\tfrac12-(-1)^{\sigma\oplus(d\bmod2)}\delta\right)\right|\le\delta/16 .
\tag{4}
$$
每个充分高的槽在两种状态下的速度之差都有正下界。不同槽即使状态不同也有正间距。

**证明。** 在一个槽对内部及跨向下一对时，相邻对角元之差至少为
$$
\frac1{(2\ell+2)(2\ell+3)}-\frac{2\delta}{(2\ell)^2}>0
$$
（这里只比较同块内的相邻项）。因此 $\mu_j$ 可以和原 $w_j$ 按次序比较。极小极大原理给出
$$
|\mu_j-w_j|\le \frac{\delta}{16(2s-1)^2}
\le \frac{\delta}{16(2\ell)^2}\left(\frac{28}{15}\right)^2
<\frac{\delta}{4(2\ell)^2}.
\tag{5}
$$
这里 $\ell\le s+6$。故块仍正，读回的符号不变。迹不变，倒速度仍与 $1/j$ 相差 $O(j^{-2})$，块直和与前节的自伴性证明适用。

置 $b=2s$，在固定维数内展开
$$
\mathcal W_s=b^{-1}I+b^{-2}
\left(\operatorname{diag}\big(-(j-b)+(-1)^{b_k}\delta\big)+K_s\right)
+O(b^{-3}).
$$
括号内的矩阵只取决于 $s\bmod120$ 和 $\sigma$，因为块每前进十五次，距离标号增加 $240$。按序取本征值，成对平均后取倒数，(4) 中的 $\alpha$ 就是相应两个本征值的平均取负。扰动范数不超过 $\delta/16$，得 (4)。同槽的两状态极限距离至少为 $2\delta(1-1/16)$，异槽至少为 $2-2\delta(1+1/16)>0$。$\square$

<a id="count"></a>

## 三　共同的计数尺度

取 $c,\varepsilon>0$、位置势参数 $B\ge0$，令 $\nu=\sqrt c/\pi$，$\kappa=2\pi\sqrt\varepsilon$。以下只计第一阶符号奇分量的正频率，含重数，写 $Y(X)=\mathcal N(\kappa X)$。槽 $k$ 的参考计数为
$$
G(A(X/m_k),\beta_n),\quad
G(L,v)=\#\{l\in\mathbb Z:|2l+v|\le L\},\quad
A(y)=2\sqrt{(y^2-\nu^2)_+}.
\tag{6}
$$
记参考总计数为 $Y^0$。上述两种模型均有
$$
Y^0(X-C)\le Y(X)\le Y^0(X+C),\qquad
\sum_k A(X/m_k)=\mathcal M(X)+O(1),
\quad \mathcal M(X)=X(\log X+\gamma+\log(2/\nu)-1).
\tag{7}
$$
第一式使用[引理 12.194](3-12-mixed-vanishing.md#uniform)的逐组证明。组内两支都是 $2k+O(1)$ 且相差 $O(1)$，交换两通道的先后不改变比较。第二式按[§12.63 式 (7)](3-12-mixed-average.md#mean)的有界变差计算，把 $m_k$ 写两次。它们的倒数和恰等于原两支的倒数和，故 (1) 消去线性改变量。两式对输入一致。连续角主部并不等于同源计数在给定速度下的均值。

[§12.160　速度写回角位](3-12-twoway-rule.md#speed) · [§12.162　两个零投影](3-12-twoway-mixed.md#zero) · [§11.33　有限对照](3-11-twoway.md#figure)
