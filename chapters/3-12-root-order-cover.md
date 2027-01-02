# 第十二章 §12.546　用原权重控制能接近旧点的列

<a id="main"></a>

## 一　同一绕数在一个物理块内只收一次费用

沿用[共同网格](3-12-root-order-lift.md#main)和[分离的旧子表](3-12-root-order-trim.md#main)。固定一个 $C$，将全部命中者的提升测度记为 $\lambda=\lambda_C$。为比较两种质量条件，本节和下节用 $D$ 表示下列参数，与原来定义偏移用的整数无关。

- 若 $\mathbb E\|\lambda\|\ll\kappa/\sigma$，取 $D=1$。
- 若不给总活动质量附加上界，取 $D=\sigma$。

令 $K_1\ge1$ 为固定常数，稍后再选定，取
$$
 Y_0=K_1\sqrt D/\sigma,\qquad
 \rho(x,\eta)=U_*Y_0\|x\|+a_*Y_0\|\eta\|.
$$
点数均按重数计。写 $\rho(u,z)=\rho(u-z)$。

**引理 12.826（接近质量及两种计数）。** 存在正子表 $\mu_0\le\mu_{\rm cut}$ 和 $\lambda_0\le\lambda$，满足
$$
 \mathbb E\|\mu_0\|\gg\kappa/\sigma,\qquad
 \mathbb E\|\lambda_0\|\ll D\kappa/\sigma .
\tag{1}
$$
每个 $\mu_0$ 点到每个 $\lambda-\lambda_0$ 点的角距离至少为 $G_I^{.96}/M$。对任意点 $z$ 和 $t\ge1$ 有
$$
 \begin{aligned}
 \#\{u\in\mu_0:\rho(u,z)\le t\}
 &\ll (1+t)^2,\\
 \frac1C\sum_{l=0}^{C-1}
   \#\{u\in\mu_0:\rho(u+(l/C,0),z)\le t\}
 &\ll (1+t)^2\left(\frac1{K_1^2D}+o(1/D)\right).
 \end{aligned}
\tag{2}
$$
主项的隐常数不依赖 $K_1$。允许在选择辅助尺度后再取期望，实际返回不依赖这些选择。

**证明。** 若 $D=1$，直接取 $\mu_0=\mu_{\rm cut}$、$\lambda_0=\lambda$。若 $D=\sigma$，在每个实际读取的物理块内，对该块的全部 $q_i=fC/G_i$ 列一起做下面的选择。此处包括原始列。即使不同来源共用同一个绕数，也对合并后的整类使用原权重。

回到[角带覆盖](3-12-integer-growth-cover.md#main)取根前的坐标，用 $G_i$ 作尺度，门槛为一。具体地，对该类列的原角圆随机选取 $G_i^{.02}\le W_i\le G_i^{.04}$ 间的一个二次幂。记每格质量为 $p_v$，格密度为
$$
 D_v=W_i\sum_l p_l(1+\operatorname{dist}_{W_i}(v,l))^{-8}.
$$
用 $\mathcal B_i$ 表示该类在当前物理块、当前位置的[双侧原权重](3-12-root-strata-kernel.md#main)，未对输入取平均。由于物理周期至少为 $G_i$，[矩形检验及尺度求和](3-12-root-strata-kernel.md#sum)给出
$$
 \mathbb E_{W_i}\sum_{D_v\le z}p_v\ll
      \sqrt z\,\mathcal B_i/H_i,\qquad 1\le z\le G_i^{.01}.
$$
标出 $D_v>1$ 的格。用 $z=1$ 估计未标出的质量。再按 $z$ 的二次幂分档，利用[全圆覆盖](3-12-root-strata-cover.md#main)对 $\sum_v p_v(1+D_v)^{-3/4}$ 的估计，得到标出格的总长度期望至多 $O(\mathcal B_i/H_i+G_i^{-.0075})$。每档的衰减为 $2^{-a/4}$，其中 $z=2^a$。末项来自超出最高可用密度后的总质量上界一。

令 $\lambda_0$ 只含未标出的原子及其全部提升点。标出格向两侧各扩一格，取 $L_i$ 个角根，在公共角圆上求并集 $E$。取根保持长度。对每个物理块，实际位置 $u=2^{r-m}(G_i/C)w$ 与 $w$ 的换元雅可比和逆均有界。将非负积分扩大到 $1\le u\le2$，再用逐块原权重。每个 $i$ 至多遇到有界个块，故
$$
 \mathbb E\|\lambda_0\|+\mathbb E|E|\ll
 \sum_{i=I}^J(1/H_i+G_i^{-.0075})\ll\kappa .
\tag{3}
$$
这里用的是 $H_i$，即每个前缀自身的对数。最长前缀的对数不能代替各个 $H_i$。

从 $\mu_{\rm cut}$ 中删去角坐标落在 $E$ 上的全部点，得到 $\mu_0$。$E$ 可用 $O(\sum_i L_i W_i)$ 个区间表示，若同前缀有多个块则分别计入。该数除以 $M$ 至多为 $O(JG_I^{-.96})$。由[旧角带估计](3-12-root-order-trim.md#main)式 (2)，旧质量损失期望为 $O(\kappa/\sigma^2)+O(b^{-\infty})=o(\kappa/\sigma)$。未删点与各标出点的角根相隔至少 $1/(L_iW_i)\ge G_I^{.96}/M$。这就证明了 (1) 和距离结论。

## 二　先数旧点，再数它们的空间平移

在 $\rho$ 距离的一单位球内，角区间长度至多 $2C/(MY_0)$，小于[旧前缀间距](3-12-root-order-trim.md#main) $4Cb^2/M$。因此即使加入空间平移，也只会遇到一个旧前缀 $i$。在未平移时，映回原表的空间区间长至多 $2/(CY_0)$，角区间长至多 $2C/(G_iY_0)$，两者都趋零。每个原列在这两个区间内至多贡献一份根，跨圆周接缝时可拆成有界段。代入[旧表局部计数](3-12-root-order-trim.md#main)式 (3)，球内点数至多
$$
 O\left(1+\frac{A_iM_i'}{Y_0^2}
          +\frac{b M_i' C}{G_iY_0}\right)=O(1).
\tag{4}
$$
这里末项保留了列掩码的舍入误差。它一致趋零，且 $A_i M_i'/Y_0^2\ll 1/(K_1^2D)$。

再考虑全部平移。暂不数 $Q$ 个空间根。[旧角计数](3-12-root-order-trim.md#main)式 (4) 乘 $M$ 给出，单位球对应角区间内至多有 $O(1+C/(\sigma^2Y_0))$ 个旧角根。对每一个角根，其 $Q$ 个空间根再作 $l/C$ 的平移，因 $(Q,C)=1$，恰为网距 $1/(QC)$ 的等距列。故命中空间条件者至多 $O(1+1/Y_0)$ 个。除以 $C$，单位球的平均计数至多
$$
 O\left((1+1/Y_0)
       \left(\frac1C+\frac1{\sigma^2Y_0}\right)\right)
 \ll \frac1{K_1^2D}+o(1/D).
$$
这里 $1/Y_0=\sigma/(K_1\sqrt D)$，$D\le\sigma$，$C>2^{b/4}$。固定 $K_1$ 后 $Y_0\to0$。最后用 $O((1+t)^2)$ 个单位球覆盖半径 $t$ 的球，得 (2)。这个覆盖也适用于平移平均，因每个单位球的估计对中心一致。$\square$

[§12.545　修剪旧角带](3-12-root-order-trim.md#main) · [§12.547　完整分数模](3-12-root-order-floor.md#main)
