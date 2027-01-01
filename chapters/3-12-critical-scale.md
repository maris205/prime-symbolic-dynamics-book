# 第十二章 §12.316　用原谱权重支付所有相位尺度

<a id="main"></a>

## 一　可求和的尺度估计

**定理 12.595（相位分箱的跨尺度界）。** 对[上一节](3-12-critical-labels.md#main)固定的每份表，
$$
 \boxed{\displaystyle\sum_{T=2,4,8,\ldots}F_T\ll1+\mathcal E .}
\tag{1}
$$
因而 $\langle F_T\rangle\ll (1+B_*)/\log(2T)$，且每块都有一个只依赖预留记录的绕数，平均列比例有统一正下界。

<a id="local"></a>

## 二　去掉角阶零再作空间平均

**证明。** 对每个 $(q,i)$，令
$$
 G_{qi}=a_{qi}-Q_q/T,\qquad
 B_{qi}=v_{qi}+\sum_{j\ne0}x_j^{-3/2}|\widehat G_{qi}(j)|^2.
$$
减去 $Q_q/T$ 是为了不把原谱中没有的角阶零算进去。先证
$$
 B_{qi}\gg\frac{\mu_{qi}}{\sqrt{v_{qi}+1/T}}.
\tag{2}
$$
省略下标，写 $\bar G$ 为列均值。取 $L=\lfloor c_0/(2(v+1/T))\rfloor$，其中 $c_0$ 为本箱权重下界。若 $L=0$，直接用 $B\ge v\ge c_0\mu$。否则在任意连续 $L$ 列内，若有 $r$ 个位置属于对应硬箱和绕数，则
$$
 \sum_{l=0}^{L-1}(G(s+l)-\bar G)
 \ge c_0 r-L(v+1/T)\ge c_0r/2\quad(r\ge1).
$$
列按周期延拓，允许 $L>M$。平方后对起点平均，下界为 $c_0^2 L\mu/4$。由 Parseval 和几何和界，上界为
$$
 \sum_{j\ne0}\min(L^2,x_j^{-2})|\widehat G(j)|^2
 \le L^{1/2} B .
$$
因 $L\asymp(v+1/T)^{-1}$，得 (2)。

<a id="sum"></a>

## 三　同一个角阶在更细尺度上只需几何级数

由[平滑比较](3-12-critical-labels.md#main)及 (2)，$F_T\ll T^{-1/2}\sum_{q,i}B_{qi}$。展开 $w_i$，其非零角阶 $0<|k|<T$ 对应的系数为 $\gamma_k e(-ky_i)$，$|\gamma_k|\le1/T$。按 $i$ 求模方和，只有模 $T$ 同余的 $k$ 才可能相遇，每类至多两项。因此
$$
 \sum_i|\widehat G_{qi}(j)|^2
 \le\frac2T\sum_{0<|k|<T}|C_{q,k,j}|^2,\qquad
 F_T\ll T^{-1/2}+T^{-3/2}\sum_{0<|k|<T}\sum_{q,j\ne0}
 x_j^{-3/2}|C_{q,k,j}|^2 .
\tag{3}
$$
在二进 $T$ 上交换非负和。对每个固定 $k$，$\sum_{T>|k|}T^{-3/2}\ll |k|^{-3/2}$，正好得到 (1)。

<a id="mass"></a>

## 四　选取目标绕数

由单调性及 (1) 得到平均对数衰减。若 $\mu(q)=M^{-1}\sum_s Q_q(s)\le1/T$，该绕数下所有硬箱均有 $T\mu_{qi}\le1$，故
$$
 \mathbb E_{\rm rec}\sum_{\mu(q)\le1/T}\mu(q)
 \le\sqrt2\langle F_T\rangle .
$$
取固定 $T$ 足够大，使右端小于 $1/2$。剩余绕数至多 $T$ 个，最大比例的期望至少为 $1/(2T)$。逐记录选比例最大的绕数 $f$，并列取最小者，选择不涉及 $u,V$。$\square$

这里不能把 (1) 换成 $\sum_T\sup_B\langle F_T\rangle$。下一步会把所有需要相加的尺度安排在同一后层的同一个物理块里。

[§12.315　相位细分](3-12-critical-labels.md#main) · [§12.317　固定频带](3-12-critical-band.md#main)
