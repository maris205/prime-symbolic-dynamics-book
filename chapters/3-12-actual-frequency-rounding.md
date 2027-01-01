# 第十二章 §12.399　保留最强频率的消零条件，再压缩平移数

<a id="main"></a>

## 一　把少量等式和剩余频率的均方放在一起

固定一份输入和一个倍角。设 $w_d\ge0$ 是[大分母一侧](3-12-actual-frequency-rule.md#setup)在非零偏移 $d=\omega-nf$ 上同频合并后的能量，只有有限项非零。用正权平移平均，简记[加权残差](3-12-actual-frequency-rule.md#main)为 $\mathcal R(p)$，即
$$
 p(d)=\sum_i x_i e(dt_i),\qquad x_i\ge0,\quad\sum_i x_i=1,\qquad
 \mathcal R(p)=\sum_{d\ne0}w_d|p(d)|^2 .
$$
指定一组非零偏移 $\mathcal J$，令 $J=|\mathcal J|$。可以先挑出能量最大的几项。问题是能否用同一批平移使这些项严格为零，并控制其余项。

**引理 12.680（带等式约束的舍入）。** 若 $m\ge4(2J+1)$，则存在至多 $m$ 个平移的正权平均，满足
$$
 \boxed{\displaystyle
 p(d)=0\quad(d\in\mathcal J),\qquad
 \mathcal R(p)\le\frac4m\sum_{d\ne0,\ d\notin\mathcal J}w_d .}
\tag{1}
$$
因 $p(-d)=\overline{p(d)}$，也可把正负偏移配成一对，仅计一个约束，并在右侧同时去掉两项。

<a id="mod"></a>

## 二　限制在指定的平移网格上

设平移只能取 $i/L$，$0\le i<L$，$L$ 为正整数。定义
$$
 W_a=\sum_{\substack{d\ne0\\d\equiv a\bmod L}}w_d,\qquad
 \mathcal A\subseteq\{1,\ldots,L-1\},\qquad
 E_{\rm tail}=\sum_{a\ne0,\ a\notin\mathcal A}W_a .
$$
若 $m\ge4(2|\mathcal A|+1)$，则可以取至多 $m$ 个网格点，使
$$
 p(a)=0\quad(a\in\mathcal A),\qquad
 \mathcal R(p)\le W_0+\frac4m E_{\rm tail}.
\tag{2}
$$
这里 $W_0$ 来自非零偏移中的 $L$ 的倍数。它们在这个网格上与中心完全相同。若 $L\le m$，取全部 $L$ 个点的均匀平均就只剩 $W_0$，无需限制 $|\mathcal A|$。取 $L$ 足够大，使所有指定偏移和有权偏移模 $L$ 后互异且非零，(2) 便给出 (1)。

<a id="proof"></a>

## 三　沿一个二次函数为凹的方向逼近边界

**证明。** 只需证 $L>m$ 时的 (2)。从 $x_i=1/L$ 出发。由根单位求和，初始时所有非零剩余类的乘子均为零。保持如下实线性等式和区间约束，
$$
 \sum_i x_i=1,\qquad
 \sum_i x_i e(ai/L)=0\quad(a\in\mathcal A),\qquad
 0\le x_i\le2/m .
$$
等式的实秩至多为 $r_0=1+2|\mathcal A|$。只对剩余项组成实对称 Gram 矩阵
$$
 G_{ij}=\sum_{a\ne0,\ a\notin\mathcal A}
          W_a\cos(2\pi a(i-j)/L).
$$
对实向量 $x$，$x^\mathsf T Gx$ 正是剩余项的平方和，故 $G$ 半正定，每个对角元等于 $E_{\rm tail}$。

一旦某个坐标达到零或 $2/m$，就将其固定。若仍有 $\ell>m/2$ 个自由坐标，则其中保持全部等式的方向空间维数至少为 $\ell-r_0\ge\ell/2$。取这个空间的一组标准正交基，在各基向量上求二次型的和。由半正定性，总和不超过自由坐标主子矩阵的迹 $\ell E_{\rm tail}$。因此有非零可行方向 $u$ 满足
$$
 u^\mathsf T Gu\le2E_{\rm tail}\|u\|_2^2 .
$$
于是势函数
$$
 \Psi(x)=x^\mathsf T Gx-2E_{\rm tail}\|x\|_2^2
$$
在直线 $x+tu$ 上为凹函数。沿正反两向分别走到第一个触及区间边界的点，其中至少一个端点的势不增加。取该端点，至少多固定一个坐标。

有限步后自由坐标不超过 $m/2$。达到 $2/m$ 的坐标由总质量限制也不超过 $m/2$，故支撑至多为 $m$。初始势非正，最终有
$$
 x^\mathsf T Gx\le2E_{\rm tail}\|x\|_2^2\le4E_{\rm tail}/m .
$$
加回 $W_0$ 即得 (2)。$\square$

若 $L$ 很大，可以先仅保留实际出现或被指定的非零剩余类，设共 $K$ 类。先保持总质量为一，并令这 $K$ 个复矩均为零。具体地，初始均匀平均若有超过 $2K+1$ 个正权坐标，沿等式的非零齐次解走到一个坐标为零，再重复。得到至多 $2K+1$ 个原子。把超过 $2/m$ 的原子在同一位置等分，使每份至多 $2/m$，再按上法舍入。重复位置最后合并，支撑不会增加。这一步限制的是初始解压缩后的规模。

[§12.398　平移后的必要代价](3-12-actual-frequency-cost.md#main) · [§12.400　截尾必要条件](3-12-actual-frequency-tail.md#main)
