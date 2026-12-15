# 第十二章 §12.48　每一行都留下同号的共振分量

[§12.47](3-12-origin-resonance.md#coefficient) 在取自然平均后消去了偶数谐波。若各行的耦合强度随距离任意变化，这一步可能做不到。先减去零耦合的贡献，再看同一行不同谐波的相位，可以直接给出逐行估计。

<a id="kernel"></a>

令 $d=2n-1$，$a=v(1+v)$，其中 $v\ge0$，$0\le a\le1/4$。实际模型中 $a=\beta_n U_n$。在这里暂不指定 $a$ 的来源。仍写 $\mathrm e(x)=\exp(2\pi i x)$，定义
$$
K_1(d,v)=\sum_{h\ge1}(-1)^h\,2\,
\mathrm e\!\left(-\frac{d+1/2}{2h}\right)
\left[\cos\!\left(\frac{\pi(1+2v)}{2h}\right)
-\cos\!\left(\frac{\pi}{2h}\right)\right].
\tag{1}
$$

**引理 12.155（逐行中心化核的正下界）。** 对每个正奇数 $d$ 和上述任意 $v$，式 (1) 绝对收敛，且
$$
\boxed{\qquad \operatorname{Im} K_1(d,v)\ \ge\ \frac{a}{20} .\qquad}
\tag{2}
$$

**证明。** 记 $\theta_h=\pi/(2h)$，定义
$$
D_h(a)=2[\cos\theta_h-\cos(\theta_h\sqrt{1+4a})],
\qquad
b_h(d)=(-1)^h\sin\!\left(\frac{\pi(d+1/2)}h\right).
$$
因为 $1+2v=\sqrt{1+4a}$，第 $h$ 项的虚部为 $b_h(d)D_h(a)$。这里两个负号分别来自中心化的余弦差和负相位的虚部。

**振幅。** 令 $x=\theta_h\sqrt{1+4a}$。则 $0<x\le\pi/\sqrt2<\pi$，且
$$
D'_h(a)=4\theta_h^2\frac{\sin x}{x}.
$$
在此区间 $\sin x/x$ 为正且递减，因为 $\sin x-x\cos x$ 从零开始递增。因此 $D_h$ 递增且凹，由 $D_h(0)=0$ 得
$$
4D_h(1/4)a\le D_h(a)
\le \frac{2\pi}h\sin\!\left(\frac{\pi}{2h}\right)a
\le \frac{\pi^2}{h^2}a .
\tag{3}
$$
最右一项保证绝对收敛。对每个奇数 $d$ 都有 $b_1(d)=1$，故首项贡献至少是
$$
8\sin\!\left(\frac\pi2(\sqrt2-1)\right)a\ge 4.83\,a .
\tag{4}
$$
这里及以下只需 $3.14<\pi<22/7$ 和 $\sqrt2>1.414$。例如 (4) 的角度大于 $0.6499$ 且小于 $\pi/2$，而 $8(0.6499-0.6499^3/6)>4.83$。

**其余项。** 下面估计负贡献的绝对值，均以 $a$ 为单位，$a=0$ 时结论直接成立。用到的尾界是
$$
\sum_{h\ge m}\frac1{h^2}\le\frac1{m-1/2},
\tag{5}
$$
逐项用 $(h-1/2)^{-1}-(h+1/2)^{-1}$ 作上界即可。

- 若 $d\equiv1\pmod4$，则 $b_2>0$。从 $h=3$ 起合计损失至多 $2\pi^2/5<3.96$。
- 若 $d\equiv3\pmod4$ 且 $d\not\equiv1\pmod3$，则 $b_2=-1/\sqrt2$，$b_3=1/2$。对 $h=2$ 用 (3) 的正弦上界，对 $h\ge4$ 用 (5)，合计损失至多 $\pi/2+2\pi^2/7<4.40$。

余下 $d\equiv7\pmod{12}$。这时 $b_2=-1/\sqrt2$、$b_3=-1$、$b_6=-1/\sqrt2$。由 (3)，三项合计损失至多
$$
\frac{\pi}2+\frac{\pi}3+\frac{\pi^2}{36\sqrt2}<2.82 .
\tag{6}
$$
另将 $h=4,8,12$ 留出。由 (5)，其余所有 $h>1$ 中尚未处理的部分至多损失
$$
\pi^2\left(\frac1{5^2}+\frac1{7^2}+\frac1{9^2}
+\frac1{10^2}+\frac1{11^2}+\frac2{25}\right)<1.69 .
\tag{7}
$$
最后三个谐波不能同时取最坏的负值。

- 若 $d\equiv7\pmod{24}$，则 $b_{12}>0$、$b_4=-\sin(\pi/8)$，且 $d\equiv7$ 或 $15\pmod{16}$，故 $|b_8|=\sin(\pi/16)$。损失至多
$$
\frac{\pi}{2}\sin^2(\pi/8)+\frac{\pi^2}{64}\sin(\pi/16)
\le\frac{\pi(2-\sqrt2)}8+\frac{\pi^3}{1024}<0.27 .
$$
- 若 $d\equiv19\pmod{24}$，则 $b_4>0$。其余两项至多损失 $\pi^2(1/64+1/144)<0.23$。

最坏情形仍留下 $4.83-2.82-1.69-0.27=0.05$，即得 (2)。$\square$

**应用到含偶数周期的编码。** 设 $v_n$ 可在[均值半范数](3-12-origin-code.md#mean)下用任意周期的有界序列逼近，且 $\mathcal M(v_n(1+v_n))>0$。这包括在原有奇素数表上再加入模 $2$ 或模 $4$ 的周期调制，只要 $v_n$ 仍在本节规定的区间内且均值条件成立。对固定 $h$，(1) 中这一项的自然平均存在。零耦合时 $h=1$ 的余弦为零，$h>1$ 的指数因子平均为零。因此[定理 12.153](3-12-origin-resonance.md#coefficient)中 $\mathcal C$ 恰为 $\mathcal M K_1$，由 (3) 可交换求和与平均。式 (2) 保证其虚部严格为正。[推论 12.154](3-12-origin-resonance.md#omega) 的双向偏差在每个固定倍数频段内仍然成立。

若连均值都不存在，[驻相公式](3-12-origin-resonance.md#stationary)中第 $h$ 项还带有依赖 $h$ 的窗口权重，不能直接把加权和当作 (1)。此外，$v_n$ 若趋于零，(2) 给出的平均下界也可能为零。[§12.49](3-12-origin-universal.md#universal)用两个相位同时处理这两点。
