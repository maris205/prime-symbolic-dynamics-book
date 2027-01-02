# 第十二章 §12.526　用奇分母接走同一整数端的偶数偏移

<a id="main"></a>

## 一　先让每一轮都命中实际频率

固定[一组](3-12-odd-scale-plan.md#main)，省略 $i,g$，记 $G=G_i,\ M=M_i',\ \pi_i=G_i/G_{i-1}$，$P=\prod_{l=1}^s C_l^+C_l^-$。每个 $g$ 再选不同的素数 $R_g\in(2^{b^2},2^{b^2+1})$，令 $D=2R_g$。这个素数只标记偏移，不参加绕数或短周期。由中国剩余定理选 $|e_l|\le P\pi_i$，使
$$
 \begin{aligned}
 De_l&\equiv-aG\pmod{C_l^+},&
 De_l&\equiv aG\pmod{C_l^-},\\
 e_l&\equiv0\pmod{C_j^\pm}\quad(j\ne l),&
 e_l&\equiv P(4M+1)3^{l-1}\pmod{\pi_i}.
 \end{aligned}
\tag{1}
$$
写 $F_M(x)=M^{-1}|\sum_{j=0}^{M-1}e(jx)|^2,\ J_M=F_M^2/\int F_M^2$，并置
$$
 W(x)=J_M(DPx),\qquad
 U_l(x)=W(x)\prod_{u=1}^l(1-\cos(2\pi De_u x)),\qquad U_0=W .
$$
频率 $n$ 对应 $y=a+n/G,\ z=d$。全部次数和偏移量均不超过 $D_0=10D(M+s)P\pi_i$，$\log D_0=O(b^2)$，故 $D_0/G=O(b^{-\infty})$。

**引理 12.805（逐轮相消和组间分离）。** 有
$$
 U_s+\sum_{l=1}^s\sum_{\epsilon=\pm1}
    \tfrac12 e(\epsilon De_l x) U_{l-1}=W .
\tag{2}
$$
第 $l$ 轮第 $\epsilon$ 支的频率满足 $C_l^\epsilon\mid aG+n$，所有偏移均为偶数。无论接收进行到哪一轮，不同组的非零偏移给出不同的 $(y,z)$。此外
$$
 \int U_l=1,\quad
 \int U_l^2=(3/2)^l\int J_M^2,\quad
 \int\sqrt{U_l}\ll M^{-1/2}(23/24)^l .
\tag{3}
$$

**证明。** $U_{l-1}$ 的频率均被 $C_l^\pm$ 整除，平移后由 (1) 得到角阶整除。合并正负两支，恰从 $U_l$ 恢复 $U_{l-1}$。对次数至多二的各乘积因子，先除去公因子 $D$，再逐个模 $C_l^+$ 约化，只有每一因子都取常数项才可能给出零频率。故可沿用[平方和及平方根积分](3-12-recursive-lobes-product.md#main)的逐因子计算。

任一偏移写成 $n=D(Pv+\sum_l c_l e_l)$，其中 $|v|\le2M-2,\ c_l\in\{-1,0,1\}$。若 $\pi_i\mid n$，则
$$
 v+(4M+1)\sum_l c_l3^{l-1}\equiv0\pmod{\pi_i}.
$$
其绝对值小于 $\pi_i$，因为 $M3^s$ 仅为 $b$ 的固定次幂。先得 $v=0$，再由平衡三进制的唯一性得全部 $c_l=0$。因此非零偏移的 $y$ 约分后仍含末素因子 $\pi_i$，与任何更短前缀的读数分离。同一 $i$ 内，$|n/D|\le (2M+s\pi_i)P<\min_g R_g$。故不同 $g$ 的非零偏移也不相等。$\square$

## 二　中心与旁瓣在不同尺度上如何相加

对同一 $(a,d)$，各尺度的整数端在中心相干相加，系数和为一。奇分母不整除 $aG$，全都不能直接贡献中心。旁瓣则按 (2) 在各自前缀内逐频消去。每一步把**该组含中心**的平方和乘 $2/3$。扣去中心后的平方和为 $(3/2)^l\int J_M^2-1$，相邻两步的比值一般不恰等于 $2/3$。

共享分母是否还会让不同前缀的随机波相遇，要另看[分数模的角阶限制](3-12-odd-scale-fraction.md#main)。上述互斥只针对理想频谱。

[§12.525　日程](3-12-odd-scale-plan.md#main) · [§12.527　真实列相位](3-12-odd-scale-table.md#main) · [Lean 整除检验](../lean/OddScale.lean)
