# 第十二章 §12.314　集中以后，波移动了几层

<a id="main"></a>

## 一　完整谱里的位置

仍用[七孔表](3-12-critical-focus.md#model)，每块使用独立均匀平移。为避免与素数混淆，写 $\beta=\alpha/(1-\alpha)$。令
$$
 n_l=1+\lfloor l\beta\rfloor-\lfloor(l-1)\beta\rfloor,\qquad
 p_0^*=p_{\lfloor z\rfloor},\qquad d(z)=\frac{11}{3}\log_2 p_0^* .
$$
这里将[块数公式](3-12-shared-memory.md#single)延拓到所有整数。

**命题 12.593（移动层的方差公式）。** 对全部充分大的实数高度窗，
$$
\begin{aligned}
 V_*(z)&=\frac{\sqrt c}{\pi^2}\int_1^2\sqrt t\,
 \bigg[\frac12\sum_{k,n\ge1}(kn)^{-3/2}
 n_{\lfloor z+\frac12\log_2(ctk/n)\rfloor}\\
 &\hspace{31mm}+\frac1{16}
 n_{\lfloor z+d(z)+\frac12\log_2(ct)\rfloor}\bigg]\,dt+o(1).
\end{aligned}
\tag{1}
$$
因此 $V_*(z)\asymp1$。第二项的层距趋于无穷，贡献仍是常数量级。

**证明。** 由[完整展开](3-12-long-memory-rule.md#formula)，独立平移使不同物理块的交叉项及同一块不同角阶的交叉项消失。同一角阶在一条带上只有一个空间指标。半格与真实宽度相位模均为一。

在整数空间频率 $n$ 上，只有比例 $1/b$ 的列被改变，故模方均值为 $1/2+O(1/b)$，对角阶一致。地址 $N\sqrt{ctk/n}$ 选中唯一组数层，按 $n_l$ 计入全部物理块。由 $\sum_{k,n}(kn)^{-3/2}<\infty$ 得到第一项。非整数空间频率中大于 $1/2$ 的部分，每周期的非零模指标总能量为 $O(1/b)$，因为相对常数列的改动仅占 $1/b$。按周期和角阶求和后每块仍为 $O(1/b)$。

低频中除集中项外，每块代价为[式 (3)](3-12-critical-focus.md#main)的 $O(p_r^{-1/2})$。截断中只有 $O(\sqrt z)$ 块，且 $p_r\asymp z\log z$，以上两项合计 $o(1)$。

<a id="moving"></a>

## 二　让地址跟着角阶一起改变

剩余项的频带和地址为
$$
 \delta=K/m\sim p_r^{-20/3},\qquad
 w_K=N\sqrt{ctKm},\qquad
 \tfrac12\log_2(Km)=\tfrac{11}{3}\log_2 p_r+o(1).
\tag{2}
$$
在 $r=z+O(\sqrt z)$ 上有 $p_r/p_0^*\to1$ 一致成立。故活跃层满足
$$
 r\le z+d(z)+\tfrac12\log_2(ct)+o(1)<r+1.
$$
整个 $t$ 区间只涉及有界多个候选层。对它们，所需的 $K$ 和整周期指标 $M_r/m$ 都在截断内。把读数改成 (1) 的取整函数只在总长度 $o(1)$ 的高度集合上有影响，因为 $\log_2 t$ 的导数有正下界。每项权重趋于 $1/16$，得第二项。$\square$

平均 (1) 时，第一项各个固定平移的块数均值为 $1+\beta$。第二项也一样。在 $[Y_0,2Y_0]$ 上，$d(z)$ 单调，增量为 $O(1)$，故把 $z+d(z)$ 当作新变量仅跳过总长 $O(1)$ 的区间。记 $C_*=\sqrt c\int_1^2\sqrt t\,dt/\pi^2,\ Z=\sum_{k\ge1} k^{-3/2}$，于是
$$
 \lim_{Y_0\to\infty}\frac1{Y_0}\int_{Y_0}^{2Y_0}V_*(z)\,dz
 =C_*(1+\beta)\left(\frac{Z^2}{2}+\frac1{16}\right).
$$
在这个例子里，移动波在平均值中增加了一个正项。下文将放开各块独立平移的限制。

[§12.313　单阶集中](3-12-critical-focus.md#main) · [§12.315　相位分箱](3-12-critical-labels.md#main)
