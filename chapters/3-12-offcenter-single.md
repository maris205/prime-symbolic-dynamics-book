# 第十二章 §12.358　分母超过整段长度时单独接收

<a id="main"></a>

## 一　留下一个缺失的素因子

**命题 12.641（指定单条波）。** 记第一条链的末节点为 $K=K_i$，$i=b^{15}+b$。从 $1\le\ell\le W$ 中保留
$$
 8\mid K+\ell,\qquad (K+\ell,C_* K_{\max})=1 .
\tag{1}
$$
其中可任选 $\lfloor b^{14}/2\rfloor$ 条，同时安排各自的接收层。在原日程的指定投影中，每张表在 $1\le n\le N_1$ 只可能命中它所选的那一条及其倍角，且能给出所需的反相读数。

**证明。** 第一个条件给出 $W/8+O(1)$ 个偏移。$C_*$ 排除至多 $W/C_*+1$ 个。$K_{\max}$ 的每个素因子大于 $W$，共排除 $O(b^{15})$ 个。故候选数 $\sim W/8$。

把所选偏移与不同整数 $s=i+1,\ldots,i+\lfloor b^{14}/2\rfloor$ 配对。令 $d$ 是 $K_{\max}/K$ 中跳过第一个新素数 $p_{r-i}$ 后，接下来的 $s$ 个素数之积。可用素数有 $b^{15}+b^{14}-b-2$ 个，足够。取
$$
 H=Kd,\quad C=(K+\ell)/8,\quad q=fC/H,\quad
 a'=H/C,\quad \kappa=8d=a'\lambda .
\tag{2}
$$
$(H,C)=1$，$H\mid f$。在层距 $\lfloor\log_2 a'\rfloor$ 及后一层各取一块。两周期均含 $H$，因为所需素数均来自 $K_{\max}$，层距加上其下标跨度小于[记忆长度](3-12-relay-schedule.md#main)。

由[邻近素数乘积的宽度](3-12-sync-scale.md#main)，$\log_2 d=s\log_2 p_r+o(1)$，同样有 $\log_2 K_s=s\log_2 p_r+o(1)$。该估计对跳过的因子也适用，因为每个下标都在同一局部范围内。故新层的对数位置为 $\log_2 K_s+3+o(1)$，取整后比原节点高二至四层，两个层对不交。更远节点间距趋于无穷。[上一节的层对](3-12-offcenter-class.md#main)距两侧原节点也都趋于无穷。所有新层严格晚于原发送层。

<a id="isolate"></a>

## 二　只留下所选的一条

命中 $\lambda'=1+\ell'/K_j$ 必须有 $a'n\lambda'\in\mathbb N$。因为 $n|\ell'|$ 小于最小筛孔，故 $K_j\mid H$ 且 $C\mid n(K_j+\ell')$。若 $j>i$，缺失的 $p_{r-i}$ 使第一条不成立。若 $j<i$，则 $n(K_j+\ell')<C$。中心也因 $n<C$ 被排除。剩下 $j=i$ 时须有 $C\mid n(\ell'-\ell)$，但 $2N_1W<C$，只剩 $\ell'=\ell$。反之此时角阶 $k=n\kappa$，空间指标比例 $nC/H$，地址与[同余类接收](3-12-offcenter-class.md#main)相同，只需将其中地址的 $\kappa$ 换成 $a'$。

<a id="response"></a>

## 三　把复振幅写回两侧

在[相位表](3-12-offcenter-table.md#main)中选
$$
 \tau_n=C_n(n\lambda)\beta_{F_i}(n\lambda),\qquad
 J(y)=\lfloor F'y\rfloor,\qquad F'=\lfloor w_0\kappa\rfloor .
$$
$C_n$ 是[原表的余弦积分](3-12-relay-samples.md#main)。在 $k=n\kappa$ 上，整数部分的指数恒为一。由有限相位公式，正侧读数为 $-R_n(n\lambda)\beta_{F_i}(n\lambda)$ 加舍入误差，负侧为共轭主项加误差。$D<n\le N_1$ 的主项为零。误差 $\ll L^2(1+N_1 C)/H=o(r^{-10})$。

对其他所有角阶，$g_l$ 的变差 $\ll lw_0$，$\beta_l$ 以整数 $\kappa$ 为周期，一周期平方和为 $\kappa/F'\asymp1/w_0$。[能量引理](3-12-offcenter-energy.md#main)去掉变差第二项后给出一致上界。可选能量有界的一份固定表，指定读数不受选择影响。$\square$

<a id="tail"></a>

## 四　合计所有倍角

**完成[定理 12.636](3-12-offcenter-rule.md#main)的证明。** 同余类提供 $\gg P_0 W/C_*$ 条不同邻阶，原先每条的第一阶振幅 $\gg1/P_0$，故所选投影原能量 $\gg W/(C_*P_0)\gg b^{10}$。接收后，原中心、非末节点以及新增选中的各投影按[逐链相消](3-12-relay-telescope.md#main)与上述两命题合并。$n\le N_1$ 的总误差逐读数为 $O(b^{15}r^{-10})$，含[真实宽度修正](3-12-relay-terminal.md#main)。中心 $n>D$ 仍须另计原目标，其加权和 $O(D^{-2})$。

所有接收表数 $O(b^{15})$，每表活动比例 $O(a)$，每个投影每表至多用一个角阶，故更高阶的读数 $\ll 1+b^{15}a\ll b^2$。总共至多 $O(b^{41})$ 组，尾和 $\ll b^{45}N_1^{-2}=o(1)$。这就证明了加表后的断言。各表预先固定，周期只取自已出现的筛孔。新增绕数按原模型允许取任意正整数，未要求其所有素因子都在筛孔中。由[保面积返回](3-12-wind-return.md#map)及[自伴接合](3-12-merge-return.md#operator)，单行仍均匀，紧预解式也保留。$\square$

[§12.357　同余类](3-12-offcenter-class.md#main) · [§12.359　任意接收表](3-12-offcenter-budget.md#main) · [§11.53　复算](3-11-offcenter.md#run)
