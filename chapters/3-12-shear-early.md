# 第十二章 §12.217　把零阶驻点以外的早期块分开

以下只对[往返正弦剪切](3-12-shear-return.md#rule)与单向转动 $f(s)=s$ 作估计。先固定 $V$。记
$$
\rho=R/X^2,\qquad D=k\rho,\qquad T=(\rho\sqrt X)^{-1}=X^{3/2}/R ,
$$
这里 $T$ 专指剪切频率与门槛变化率的比值。定义
$$
A_k(s)=e(k f_B(s,V))=\sum_{r\in\mathbb Z}a_{k,r}e(rs),\qquad
S_k(t)=\sum_{i<X}w_i A_k(n/\sqrt X)\sin(\pi k z_i).
\tag{1}
$$
$S_k$ 与 $U$ 无关。在每一块内，先对 $U$ 积分，因 $q_B>0$ 得
$$
\|M_B\|_2^2=\frac2{\pi^2}\sum_{k\ge1}k^{-2}
 \int_1^2\mathbb E_V|S_k(t)|^2\,dt.
\tag{2}
$$
块与块之间仍允许任意相关。

<a id="coeff"></a>

## 一　空间频率靠近零时的系数

存在固定小常数 $c_0>0$ 和大常数 $C_0>1$，使
$$
\sum_r|a_{k,r}|^2=1,\qquad
|a_{k,r}|\ll k^{-1/2}\quad(|r|\le c_0k),\qquad
|a_{k,r}|\ll_m |r|^{-m}\quad(|r|>C_0k).
\tag{3}
$$
第一式为 Parseval。单向转动只有 $r=k$。正弦剪切的系数积分相位为 $k\beta_B\sin(2\pi s)/(2\pi)-rs$。若 $|r|\le k/20$，驻点附近二阶导数模 $\gg k$，取半径 $k^{-1/2}$ 的邻域用长度估计，外侧分成有界个导数单调段分部积分。若 $|r|>2k$，一阶导数模 $\gg|r|$，由周期性反复分部积分即得末式。因而 $\sum|a_{k,r}|\ll\sqrt k$。

零空间频率 $r=0$ 单独处理。它给原有权正弦和乘 $a_{k,0}$。由于 $|a_{k,0}|\le1$，由 (2) 及[§12.204 第一部分](3-12-near-floor.md#main)，所有块的这部分二范数相加至多 $O(R^{1/4})$。下文需要去掉它时记为 $M_B^{\ne0}$，不改变端部权重。

<a id="main"></a>

## 二　统一截断

**引理 12.485（早期块）。** 在 $B\le R/4$ 上，对每个固定的充分大 $H$，
$$
\frac1{\sqrt R}\sum_{X\notin[R^{2/3}/H,\,HR^{2/3}]}
 \|M_B\|_2
 \ll H^{-3/4}+o(1).
\tag{4}
$$
保留下来的块只有 $O(1+\log H)$ 个，方差各为 $O_H(R)$，且各块删去 $k>K$ 的方差为 $O_H(X/K+R/K^2)$。

**证明第一步。** [§12.216 式 (3)](3-12-shear-zero.md#main)对任意空间相位适用，故
$$
\|M_B\|_2^2\ll X+X/\rho=X+X^3/R.
\tag{5}
$$
截去低阶后分别多出 $1/K,1/K^2$。在 $X<R^{2/3}/H$ 对二范数求几何和，除以 $\sqrt R$ 后为 $O(H^{-3/2})+o(1)$。每个 $X$ 至多出现两次。

**第二步。** 当 $X>HR^{2/3}$，有 $T>H^{3/2}$。取固定小 $\delta>0$，使 $\delta C_0<1/8$。对 $k>\delta\sqrt X$ 仍用 (5) 的截尾式，得方差 $O(\sqrt X+1/\rho)$。对其余 $k$ 只看 $0<|r|\le\sqrt X/4$。由 (3)，更远的部分即使用长度 $X$ 也小于任意固定负幂。

在实组序号上，两个正弦支的相位为
$$
\pm k z(s)/2 + r(X+s)/\sqrt X.
$$
前项的一阶导数模为 $O(D)$，二阶导数模 $\asymp D/X$，见[§12.202](3-12-near-early.md#sum)。若 $|r|>C k/T$，取 $C$ 足够大，合相位的导数单调且距整数至少为常数乘 $|r|/\sqrt X$。按相邻差分部求和，单个空间频率的和为 $O(\sqrt X/|r|)$。由 Cauchy–Schwarz 及 (3)，这些频率合计为 $O(\sqrt X)$，给出 $O(X)$ 方差。

余下 $0<|r|\le C k/T$ 只在 $k\ge T/C$ 出现。增大 $H$ 使 $C/T<c_0$，其系数绝对和至多 $C'\sqrt k/T$。每个频率由[二阶导数估计](3-12-near-late.md#high)得 $O(\sqrt{X/D})$，因为 $D\le\delta/T<1$。故方差至多
$$
C'\sum_{k\ge T/C}k^{-2}\frac{k}{T^2}\frac X{k\rho}
\ll\frac X{\rho T^3}=\frac R T.
\tag{6}
$$
于是大块的 $M_B^{\ne0}$ 方差至多 $O(X+1/\rho+R/T)$。对 $B\le R/4$，前两项的平方根之和至多 $O(R^{(1-\alpha)/2}+R^{1/2-\alpha})$，第三项的平方根之和为 $O(\sqrt R\,H^{-3/4})$。补回零空间频率即得 (4)。$\square$

这里用到了剪切的具体空间谱。若任意指定随组变化的角度，(3) 的小频率系数界不再自动成立。

[§12.216　零阶驻点](3-12-shear-zero.md#main) · [§12.218　入口](3-12-shear-entry.md#main)
