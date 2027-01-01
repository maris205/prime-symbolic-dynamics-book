# 第十一章 §11.52　邻近角阶的递归回收

<a id="figure"></a>

## 一　从一条旧波追到末节点

[上一节](3-11-sync-focus.md#figure)把首对投影压到接近零，第二对仍在。现在让每个接收节点同时做两件事。在旧网格上输出反相读数，在新网格上输出一段不同分母的波。每个节点的下一层只须复制它的正表。

![图 11.52.1　六节点的邻阶接力、中心倍角和末层残差](../figures/henon-relay.png)

**图 11.52.1**　左图的每一行代表一条固定的邻阶波，沿行相加才是它的合并读数。右图先加复数再取模。前五组的旧波都遇到了反相响应，末节点仍留下整段新波。这里画的是[两张表的分布](3-12-relay-energy.md#setup)在有限列上的期望振幅。对一份固定表的选取以及完整谱的证明分别见[§12.344](3-12-relay-samples.md#main)和[§12.346](3-12-relay-terminal.md#main)。

<a id="data"></a>

## 二　取整误差与接力之后的残留

固定六个节点、$D=4$、每种表的列比例参数 $a=1/4$，依次加入 $103,101,97,89,83$。首周期为 $K_1$，取 $F_1=\lfloor K_1/16\rfloor$，其余 $F_i=K_{i-1}\lfloor(K_i/K_{i-1})/16\rfloor$。每条链的理想中心响应模为 $a/(4D)=1/64$。图表以它为单位，中心的目标读数相应按每条链承担 $1/64$ 分配。

依[活动列日程](3-12-relay-schedule.md#tables)，单表使用 $s\equiv3\bmod4$，双表的正负部分分别使用 $s\equiv1,3\bmod4$。按这些列的实际半格位置计算空间和，小数相位按密度积分。每组考察 $\lambda=1+\ell/K_i$，$1\le\ell\le12$。下表邻阶取 $n=1$，中心误差取前四阶的最大值。

| 首周期 | 前五组邻阶最大残差 | 末组第一条邻阶振幅 | 中心合并误差 |
|---:|---:|---:|---:|
| 10 007 | $5.94\times10^{-4}$ | 0.994041 | $6.00\times10^{-4}$ |
| 100 003 | $5.94\times10^{-5}$ | 0.994041 | $6.00\times10^{-5}$ |
| 1 000 003 | $5.94\times10^{-6}$ | 0.994041 | $6.00\times10^{-6}$ |

首周期增大后，活动列比例的取整误差减小。最后一次提升用 $F_6/K_6=5/83$，因此在 $\ell=1$ 处的几何平均模仍接近 $\sin(5\pi/83)/(5\pi/83)$。这解释了第三列几乎不动。有限实验缩小了参数，未将这三个周期当作极限定理的完整日程。

<a id="run"></a>

## 三　独立检查

~~~text
python examples/relay_chain.py
python examples/relay_grid_checks.py
python examples/relay_packet_checks.py
python figures/henon-relay.py
cd lean
lean NeighborRelay.lean
~~~

- [六节点期望](../examples/relay_chain.py)在小周期上另用逐列求和核对等差列的几何和，最大差约 $8.2\times10^{-18}$。
- [网格提升](../examples/relay_grid_checks.py)核对 28 个中心相位系数、1 176 组带符号的频率组合和 6 804 次网格提升。其中 756 次新网格命中而旧网格未命中，复制项的单位根平均均归零。逐链和总末项的最大绝对误差均低于 $7\times10^{-16}$。
- [移动投影](../examples/relay_packet_checks.py)在七组有理位置比上核对 138 次中心命中和 2 209 次邻近命中。后者有 697 次来自完全无法命中所测中心的绕数。直接合成与按列重排的最大相对误差约 $2.19\times10^{-11}$。测试还核对了[补回零阶](3-12-relay-positive.md#main)和[空间平移](3-12-relay-mask.md#main)。
- [Lean 文件](../lean/NeighborRelay.lean)核对整数命中、相邻偏移及多次提升关系。连续核估计和无穷角阶尾的证明在正文中。

[§11.51　同步抵消](3-11-sync-focus.md#figure) · [§12.339　匹配](3-12-relay-resonance.md#main) · [§12.341　递归定理](3-12-relay-rule.md#main) · [绘图脚本](../figures/henon-relay.py) · [§11.53　非整倍数接收](3-11-offcenter.md#figure)
