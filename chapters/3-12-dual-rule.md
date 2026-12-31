# 第十二章 §12.242　用同一次筛除控制两个空间谐波

<a id="model"></a>

## 一　幅度、相位差与读数速度

[§12.240 的最后一步](3-12-repeat-floor.md#last)利用了单正弦剪切的第二空间频率。现在直接在返回角里加入一条倍频波。以弧度写轮廓
$$
F(\theta)=a\sin\theta+b\sin(2\theta+\phi).
\tag{1}
$$
这里 $a,b$ 是两个振幅，$\phi$ 是第二条波相对于第一条波的相位差。改变整个轮廓的位置 $\theta\mapsto\theta+\tau$，第二条波的自变量要增加 $2\tau$，$\phi$ 保持原值。

沿用[原速度与端部平移](3-12-chirp-return.md#rule)，以 $X$ 为组数，$n=X+i,\ u=n/X$，$V$ 为第二面积坐标。一个具体的选择是
$$
\begin{aligned}
c_X&=\mathbf1_{3\mid 2X+7}+\mathbf1_{5\mid 2X+7},\\
a&=(6+c_X+2V^2)/20,\qquad b=(4+c_X+V^2)/20,\\
\phi&=(1+c_X)\pi/3,\qquad P(u)=u+(1+c_X)(u-1)^2/32 .
\end{aligned}
\tag{2}
$$
同一次探针的命中数决定两个振幅的截距、相位差及空间升速。系数的数值是模型设计。参数在给定筛表与 $V$ 后确定，不读取计数窗。一般理论还会允许各物理块单独选择轮廓。

记 $e(s)=\exp(2\pi\mathrm i s)$，$U,V$ 是[由预留筛除交汇生成的独立均匀坐标](3-12-wind-return.md#map)，$\theta_i^{\rm end}$ 为原端部表给出的整圈平移。规定
$$
x_i=\{q_B U-m_B V^2+\eta_B+F(\Theta_i)/(2\pi)+\theta_i^{\rm end}\}.
\tag{3}
$$
先用 $\Theta_i=2\pi\sqrt X\Phi_B(u)$，最后另考察[每八组转一圈再加慢变相位](3-12-dual-cycle.md#main)的读数。两种速度分别讨论。

**命题 12.516（双谐波返回）。** 各 $q_B$ 为正整数，$m_B,\eta_B$ 为实数。只要参数与空间相位在给定 $V$、筛表和端部表后不依赖 $U$，式 (3) 可以用分片的或可测的保面积双射实现。单行角度均匀，自伴接合、紧预解式以及原计数主部保持不变。

**证明。** 对 (2)，写 $F(\Theta_i)=p_i+d_i V^2$。在[Hénon 踢动及分条公式](3-12-wind-return.md#map)中使用踢动标号 $m_B-d_i/(2\pi)$ 和平移 $\eta_B+p_i/(2\pi)+\theta_i^{\rm end}$。对一般可测轮廓，用[分条以前的水平剪切](3-12-near-return.md#map)，把所需额外平移除以 $q_B$ 放入剪切。各因子有保面积逆，顺序用 $C_{i+1}C_i^{-1}$。条件于 $V$ 及表，整数倍 $q_B U$ 仍在圆上均匀。最后沿用[组内分配和原算子](3-12-wind-return.md#read)。$\square$

<a id="both"></a>

## 二　一个角阶要检查两个符号

令 $\langle\cdot\rangle$ 表示在 $[0,2\pi]$ 上取归一化平均。对角阶 $k$ 和空间频率 $r$ 定义
$$
C_r(k)=\left\langle\exp(\mathrm i kF(\theta)-\mathrm i r\theta)\right\rangle
 =\sum_{l\in\mathbb Z}J_{r-2l}(ka)J_l(kb)\exp(\mathrm i l\phi).
\tag{4}
$$
由两个正弦指数的绝对收敛 Fourier 展开相乘即得，$J_{-j}(x)=(-1)^jJ_j(x)$。双谐波通常不再有 $|C_r(k)|=|C_{-r}(k)|$。

**命题 12.517（两支能量）。** 取 $x_B=q_B U-m_B V^2+\eta_B$。在未加端部平移的角余弦中，空间 $r$ 阶的复系数为
$$
B_{k,r}=\tfrac12\left(e(kx_B) C_r(k)+e(-kx_B)\overline{C_{-r}(k)}\right),
\qquad
\mathbb E_U|B_{k,r}|^2=\tfrac14 W_r(k),
\tag{5}
$$
其中 $W_r(k)=|C_r(k)|^2+|C_{-r}(k)|^2$。

**证明。** 将余弦拆成正负两个角指数。因 $q_B>0$，二者的 $U$ 频率不同，故正交。若对端部表平均，余弦还需乘各位置的保留概率 $w_i$，能量相应乘 $w_i^2$。$\square$

因此在一个物理块中要同时消去第一、第二空间频率，必须检验 $C_1,C_{-1},C_2,C_{-2}$ 四个数。下一节先给出一个可以严格求出的单支双零点。

[§12.241　重复层的端部](3-12-repeat-rate.md#statement) · [§12.243　单支与双支](3-12-dual-zero.md#main) · [§11.43　实算](3-11-dual.md#figure)
