# 第十二章 §12.215　局部倍角失效以后，频带能量怎样变化

<a id="main"></a>

## 一　同频项获得相同的二次相位

对实变量 $z$ 的三角多项式及其一致极限，记
$$
\mathcal A_z F=\lim_{L\to\infty}\frac1L\int_0^L F(z)\,dz .
$$
对单个指数积分后可知，这个平均只保留频率零。令 $Y=N\sqrt{ct}$，定义未传播的振幅
$$
D_d(t,z)=\sum_{k\mid d}(-1)^{d/k}
\sum_{B:\ X_B\le kY/\sqrt d<2X_B}
 C_{B,k}\!\left(\frac{k}{\sqrt d}\sqrt{\frac N{X_B}}\,z\right).
\tag{1}
$$
记 $\mathcal D$ 为固定的有限正整数集。将[§12.214 式 (2)](3-12-shear-fresnel.md#main)中 $d\in\mathcal D$ 的全部主项加起来，乘 $2/\pi$，所得实函数记为 $P_{\mathcal D}$。它已经除过 $\sqrt N$。

**命题 12.483（有限频带的能量恒等式）。** 对[§12.213](3-12-shear-return.md#rule)的两种剪切，
$$
\boxed{\displaystyle
\|P_{\mathcal D}\|_2^2
=\frac{\sqrt c}{\pi^2}\sum_{d\in\mathcal D}d^{-3/2}
 \int_1^2\sqrt t\,\mathbb E\,\mathcal A_z|D_d(t,z)|^2\,dt+o(1).}
\tag{2}
$$

**证明。** 先截到有限多个 $r$。在 (1) 的空间变量中记
$$
\lambda=\frac{kr}{\sqrt d}\sqrt{\frac N{X_B}} .
$$
代入 $z=Y/\sqrt N$ 时，实际振幅中的附加因子为
$$
e\!\left(\lambda\,\frac{Y}{\sqrt N}
  -\frac{\sqrt{ct}}{4\sqrt d}\lambda^2\right).
\tag{3}
$$
由 $j=d/k$ 直接代入可得。相同 $d$ 和相同 $\lambda$ 的各项获得完全相同的二次相位，在模方中该相位消失。

不同 $d$ 的主相位差及所有和相位的导数模为 $\gg N$。同一 $d$ 内，两个不同 $\lambda$ 的差相位导数模为 $\gg\sqrt N$。后一个断言用到 $X_B$ 为二次幂且 $X_B/N$ 在固定正紧区间中。可能的比 $X_B/X_{B'}$ 只有有限种，截断后两个不同的 $\lambda$ 有统一间距。在活跃区间的交集上分部积分，以上各项都为 $o(1)$。保留的项恰好对应空间平均，取虚部平方带来系数 $1/2$。最后用[引理 12.482](3-12-shear-fresnel.md#main)的绝对和控制去掉截断。$\square$

<a id="four"></a>

## 二　四个地址层的检验仍然有效

取 $\mathcal D=\{1,4,16,64\}$。对 $d=4^\ell$，设 $k=2^{s+\ell}$，则 (1) 读取的位置是 $2^sY$，空间坐标为 $2^s\sqrt{N/X_B}\,z$，均与 $\ell$ 无关。固定 $t,z$ 后，原始角的单坐标边缘仍然均匀。因此[四带递推的显式下界](3-12-joint-finite.md#four)逐点适用，
$$
\sum_{\ell=0}^3 8^{-\ell}\mathbb E|D_{4^\ell}(t,z)|^2
\ge 10^{-10}/1024.
$$
再取空间平均、积分，(2) 的右端就有固定正下界。由此可见，[局部的倍角偏差](3-12-shear-fresnel.md#defect)与四条频带保留正能量能够同时发生。原因在于传播改变了每个位置上的振幅，但让能相遇的分量共同转过同一相位。

这里仅对固定的四条频带得出结论。没有用它直接下界全部计数，因为尚未排除其他尺度的干涉。接下来考察在 $X\asymp N$ 上没有驻点的 $j=0$ 项。

[§12.214　驻相传播](3-12-shear-fresnel.md#main) · [§12.216　零阶驻点](3-12-shear-zero.md#main)
