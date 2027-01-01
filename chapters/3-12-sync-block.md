# 第十二章 §12.329　一个后层内合计所有绕数

<a id="setup"></a>

## 一　共同的位置与两档分箱

固定[分组](3-12-sync-divisors.md#cost) $g\ge4\log_2 z,h$ 和后层的一块。写 $K=2^h,\ p=p_{g,h}$。以下省去后层撇号，以 $q$ 表示后层绕数，目标绕数仍为 $f$。取
$$
 T=2^{\lfloor h/2\rfloor},\qquad L\ge1 .
$$
$L$ 是分箱门槛，与记忆长度 $L_m$ 无关。在后层位置 $v$ 处用[平滑分箱](3-12-critical-band.md#split)。记 $W_{q,L}$ 为 $T v_{qi}>L$ 各箱的权重之和，$d_{q,L}$ 为它在相位圆上的均值。写 $Q_q(s)=\mathbf1_{q_s=q}$，以横线表示列平均。则
$$
 \sum_q d_{q,L}\ll L^{-1/2}F_T,\qquad
 \sum_q\overline{Q_q(1-W_{q,L}(\phi_s))}\ll\sqrt L F_T .
\tag{1}
$$
$F_T$ 为[硬分箱量](3-12-critical-labels.md#main)，$\langle F_T\rangle\ll1/h$。尖括号表示对记录、后层完整位置区间和 $V$ 平均。用 $\mathcal E_q$ 表示[双侧原权重](3-12-critical-labels.md#notation)中绕数 $q$ 的部分，$\mathcal E=\sum_q\mathcal E_q$，$\langle\mathcal E\rangle\le8B_*$。记
$$
 E_h=\sum_q\sum_{K/4<l<3DK}\sum_{j\ne0}
       (l x_j)^{-3/2}|C_{q,l,j}|^2,\qquad x_j=\|j/M'\|.
\tag{2}
$$
$j$ 取非零模指标。这里只用到 $E_h\le\mathcal E$，最后将保留它再作一次估计。

<a id="main"></a>

## 二　负贡献的三种来源

**引理 12.608（同步的单块界）。** 该组对[检测量](3-12-sync-test.md#main)的负贡献至多为
$$
 \frac{Cp}{h}+
 C_D\left[
 \frac{\sqrt L}{Ah}
 +p\,(A/\sqrt K)^{3/4}h^{-1/2}
 +A^{1/4}p^{1/2} L^{-1/4}h^{-1/2}\langle E_h\rangle^{1/2}
 \right].
\tag{3}
$$
$C$ 可依赖 $B_*$，与 $D$ 无关。$C_D$ 还可依赖 $D$。两者都与命中的绕数个数无关。

**证明。** 每个 $q$ 唯一确定 $a=f/q$。固定记录后，逐个绕数令 $v=au/K$，雅可比及其倒数均有绝对常数界。下文只把非负上界的积分扩到完整 $[1,2]$。这样对不同绕数求和时可以在同一位置使用同一份角度表。

先处理疏箱 $Z_q=Q_q(1-W_{q,L})$，这里和下文均在 $\phi_s$ 处取值。因权重与 $n,J$ 无关，可用[截峰多项式](3-12-sync-mask.md#main)控制整段负贡献，得到 $\overline{Z_qG(x_s)}$。分解
$$
 Z_q=Q_q(1-W_{q,1})+m_q Q_q+Q_q H_q,\qquad
 m_q=d_{q,1}-d_{q,L},\quad H_q=W_{q,1}-W_{q,L}-m_q .
\tag{4}
$$
第一项和第二项用 $G\le Cp$，由 (1) 合计 $\ll pF_T$。$H_q$ 的角均值为零，次数小于 $T$，系数平方和至多 $m_q$。这是因为 $0\le W_{q,1}-W_{q,L}\le1$。第三项遇到 $G$ 的常数项时，用 $\overline{Q_qH_q}\le\overline{Z_q}$，求和得 $O_D(\sqrt L F_T/A)$。

对于 $G$ 的非零空间指标 $j$，先展开 $H_q$，再用 Cauchy 不等式，有
$$
 |\widehat{Q_q H_q}(j)|\le
 \sqrt{m_q}\,(T x_j)^{3/4}\sqrt{\mathcal E_q}.
$$
没有使用原谱不存在的角阶零。由 $x_j\ll_D A/K$、$G$ 的系数绝对和界及 $\sum m_q\ll F_T$，此部分合计
$$
 \ll_D p(A/\sqrt K)^{3/4}\sqrt{F_T\mathcal E}.
$$
平均即得 (3) 的前三项。

<a id="dense"></a>

## 三　密箱在高角阶附近读取原能量

剩余部分用 $Q_q W_{q,L}$。逐个固定 $n$。角阶 $k=na$ 在 $(K/2,2DK)$ 内，$J$ 至多命中 $O_D(Ap)$ 次，指标 $j'=nJM'/a$ 互异且 $0<j'/M'\ll_D A/K<1/2$。因 $W_{q,L}$ 的 Fourier 系数平方和至多 $d_{q,L}$，有
$$
 \sum_{J\ {\rm 命中}}|C^{\rm d}_{q,k,j'}|^2
 \le d_{q,L}\sum_{|l-k|<T}\sum_{J\ {\rm 命中}}|C_{q,l,j'}|^2
 \ll_D d_{q,L} A^{3/2} E_{h,q}.
$$
这里 $C^{\rm d}$ 是插入 $W_{q,L}$ 后的变换，$E_{h,q}$ 是 (2) 的相应部分。使用了 $l x_{j'}\ll_D A$。对 $J$ 用 Cauchy 不等式，计入 $\lambda_J\ll1/A$，得到
$$
 \ll_D A^{1/4}\sqrt p\sum_q\sqrt{d_{q,L} E_{h,q}}
 \ll_D A^{1/4}\sqrt p\, L^{-1/4}\sqrt{F_T E_h}.
$$
求和所有 $n<D$ 再平均，得到末项。$\square$

[§12.328　截峰](3-12-sync-mask.md#main) · [§12.330　共同尺度](3-12-sync-scale.md#main)
