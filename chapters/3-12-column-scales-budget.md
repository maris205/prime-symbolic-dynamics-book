# 第十二章 §12.450　相位分格后的原权重

<a id="main"></a>

## 一　允许同一张表内分格平移

固定一份，条件于旧抽样以外的全部平移参数。写 $I_l=[l/15,(l+1)/15)$，旧相位的改变量在 $I_l$ 上为常数 $\eta_l$，两种 $\sigma$ 使用相同分格和改变量。令
$$
 Z_l(k,j)=G^{-1}\sum_{\phi_s\in I_l}
                 e(k\phi_s-j(s+1/2)/G),\qquad
 Z(k,j)=\sum_l Z_l(k,j).
\tag{1}
$$
和仅遍历该原支的活动列。负角侧以 $-k$ 代 $k$。

**命题 12.729（每份的统一估计）。** 每一份实际返回的[逐块原权重](3-12-sync-rule.md#model)有统一上界。周期扩大 $P$ 倍后，在 $k'=Pk$、$0<j<G/2$ 的有效地址，正侧读数可替换成
$$
 \sum_l e(k\eta_l)Z_l(k,j).
\tag{2}
$$
余弦因子另乘。去掉其余新增读数、恢复绕数一基准并作此替换，总谱范数误差 $O(b^{-\infty})$。单份匹配读数在完整谱中的平方范数按组至多 $O(AS)$。

**证明。** 先在旧表上估计。对每个符号细类，令 $F_\sigma$ 为其分布函数，抽样函数变为
$$
 g_k(y)=e(kv)e(k\eta_l),\qquad
 v=F_\sigma^{-1}(y)\in I_l .
$$
将[原相位分箱数](3-12-recursive-lobes-energy.md#main) $M$ 向上取整到十五的倍数。各跳点均在箱界。长度 $T_0$ 的对齐段在分位区间上每小格恰取一点。越过箱界的小格至多 $M$ 个，全函数总变差 $O(k+15)=O(k)$，箱内变差仍由 $2\pi k$ 乘角区间长度控制。因此[两次随机化证明](3-12-recursive-lobes-sampling.md#haar)中的
$$
 \min(T_0,k,M)+\sum_j\min(T_0u_j,k\Delta_j)
$$
仍是方差的常数倍上界。对单独一个格的指示乘原指数也成立。输入树正交性未变，所以任意权重估计、连续编号估计及[两种求和上界](3-12-recursive-lobes-energy.md#main)都适用。这里 $B_\rho\ll m^{-1/2}$，故中心化部分逐块代价 $O(1)$，实际地址代价 $O(\sqrt{A/m})+G^{-1+o(1)}=O(AS)$。

<a id="mean"></a>

## 二　低角阶的均值不能单独按符号估计

用概率替换掩码时，空间常数以外只剩 $\pm C$，相应均值是常数倍的 $A$ 乘
$$
 \sum_l e(k\eta_l)b_l(k),\qquad
 b_l(k)=\int_{I_l}e(kv)B(v)\cos(2\pi K v)\,dv .
\tag{3}
$$
两种符号共用改变量，才会在差中留下这个载频。$k<a/2$ 时，两个频移都与零相距 $\gg a$，按格分部积分给 $|b_l(k)|\le G^{-1+o(1)}$。空间权重 $a^{3/2}$ 乘平方再求 $k^{-3/2}$ 的和，仍为 $G^{-1/2+o(1)}$。$k\ge a/2$ 时合权有界，逐格 Parseval 给总费用 $O(A^2\int B^2)=O(A^2m)$。舍入费用按[原前缀界](3-12-recursive-lobes-budget.md#main)支付，在实际地址上再有 $O(C/\sqrt G)$ 的角阶尾节省。

最后使用[根序及均匀搬动](3-12-shared-denominator-budget.md#main)。非倍数阶的完整根组和仍为零，倍数阶按顺序重复的是修改后的相位指数。旧掩码未变，故搬动和[半格误差证明](3-12-shared-denominator-spectrum.md#main)逐字适用，得到 (2) 及总误差界。条件估计一致，可以解除条件。$\square$

给定 $V$ 后，每列仍为正整数绕数乘 $U$ 再加定值，位置导数为零。[分条保面积双射](3-12-dual-rule.md#model)和[原自伴接合](3-12-merge-return.md#operator)保留单行均匀、可逆性、自伴性及紧预解式。相位格的跳点位于面积变量上。

[§12.449　列规则](3-12-column-scales-grid.md#law) · [§12.451　第一阶](3-12-column-scales-first.md#main)
