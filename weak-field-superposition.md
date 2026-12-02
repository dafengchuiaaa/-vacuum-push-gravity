# 空间推力模型的静态弱场极限与非线性叠加检验

## 摘要

空间提供推力，真空能是空间的成分。本文考察一种静态模型。沿某个方向的额外总能量越多，空间从该方向施加的推力就越弱。假设方向推力随能量柱密度按指数减弱，其线性极限复现牛顿加速度。两个源在探测器视野中重叠时，模型还预言一个负的轴向交叉加速度。本文给出四状态差分的精确表达式、同轴圆盘的解析结果和有限厚度算例，并将交叉项与 Majorana 型引力屏蔽观测对应起来。在这一对应成立的条件下，历史日食数据即可把算例信号压到约 $10^{-22}\ \mathrm{m/s^2}$。

## 1. 方向推力与线性极限

设 $\hat{\mathbf n}$ 从探测器指向源所在方向，$u_0$ 是均匀真空能密度，$\delta u=u_{\rm tot}-u_0$ 是高出背景的总能量密度。对局域普通物质，在非相对论近似下取 $\delta u\simeq \rho c^2$。在位置 $\mathbf x$，定义质量柱密度 $C$ 及参数 $h$

$$
C(\mathbf x,\hat{\mathbf n})
=\int_0^\infty\frac{\delta u(\mathbf x+s\hat{\mathbf n})}{c^2}\,ds,
\qquad h=\kappa c^2 .
$$

这里 $C$ 的单位是 $\mathrm{kg/m^2}$，$h$ 的单位是 $\mathrm{m^2/kg}$，$\kappa$ 是能量柱密度的衰减系数。设各向同性背景按单位惯性质量和单位立体角计的推力大小是 $A_0$。沿 $\hat{\mathbf n}$ 射线，来自该方向的推力指向 $-\hat{\mathbf n}$，剩余大小为 $A_0e^{-hC}$。均匀项在球面积分中抵消，故

$$
\mathbf a[C]=A_0\int_{4\pi}(1-e^{-hC})\hat{\mathbf n}\,d\Omega.
$$

对 $hC\ll 1$ 展开一阶并使用 $d^3y=s^2ds\,d\Omega$，得到

$$
\mathbf a_{\rm lin}(\mathbf x)
=A_0h\int \rho(\mathbf y)
\frac{\mathbf y-\mathbf x}{|\mathbf y-\mathbf x|^3}\,d^3y .
$$

因此在普通物质上用扭秤定标得到 $A_0h=G$。原始推导的系数 $\gamma$ 满足 $\gamma=A_0\kappa=G/c^2$。线性实验固定了乘积，接下来需要单独测量 $h$。[原始推导](README.md) · [NIST 扭秤测量](https://www.nist.gov/publications/redetermination-gravitational-constant-bipm-torsion-balance-nist)

## 2. 四状态差分

在探测器位置和其他源构成的背景保持固定时，令两个可调源的柱密度为 $C_1$ 和 $C_2$，固定背景为 $C_b$。测量两个源都关闭、分别开启和同时开启四种状态。将朝源一侧记为 $+z$，定义

$$
D_z=a_{11,z}-a_{10,z}-a_{01,z}+a_{00,z}.
$$

在线性牛顿模型中，四项相消。对指数模型直接代入，可得

$$
D_z=-A_0\int_{4\pi} e^{-hC_b}
(1-e^{-hC_1})(1-e^{-hC_2})\,
(\hat{\mathbf n}\cdot\hat{\mathbf z})\,d\Omega .
$$

因此，只有两源在同一束射线上都有柱密度时才会贡献交叉项。两源都位于 $+z$ 一侧且视野确有重叠时，$D_z<0$。在所有相关柱密度都满足 $hC\ll 1$ 时，首个非零项为

$$
D_z\simeq -Gh\int_{4\pi}
C_1 C_2(\hat{\mathbf n}\cdot\hat{\mathbf z})\,d\Omega.
$$

实际测量中可以把两源分别移到停放位置来实现开关。此时需用四种状态的实际几何计算柱密度，不能直接把停放源当作消失。线性叠加仍会在差分中消去各个源独立移动的信号。若同时改变了探测器位置、支架变形或环境质量分布，这些变化也会进入差分，需要单独估计。

## 3. 同轴圆盘的信号量级

把探测器放在原点。两个薄圆盘垂直于 $z$ 轴，中心位于 $z=d_i>0$，各有半径 $R_i$ 和面质量密度 $\sigma_i$。盘 $i$ 覆盖到角度 $\theta_i=\arctan(R_i/d_i)$。在覆盖范围内，射线穿过盘的柱密度为 $C_i=\sigma_i/\cos\theta$。写 $\theta_*=\min(\theta_1,\theta_2)$，则

$$
\begin{aligned}
D_z
&\simeq-2\pi Gh\sigma_1\sigma_2
\int_0^{\theta_*}\tan\theta\,d\theta\\
&=-2\pi Gh\sigma_1\sigma_2\,\ln(\sec\theta_*).
\end{aligned}
$$

取两块半径 $0.10\ \mathrm m$、厚度 $0.010\ \mathrm m$ 的钨盘，密度取 $1.93\times10^4\ \mathrm{kg/m^3}$，各约 $6.06\ \mathrm{kg}$。盘中心距探测器分别为 $0.20\ \mathrm m$ 和 $0.40\ \mathrm m$。有限厚度计算令 $\mu=\cos\theta$。对圆盘 $i$，沿射线的路径长度为

$$
L_i(\mu)=\max\!\left\{0,
\min\!\left(\frac{d_i+t_i/2}{\mu},\frac{R_i}{\sqrt{1-\mu^2}}\right)
-\frac{d_i-t_i/2}{\mu}\right\},
\qquad 0<\mu<1.
$$

以 $C_i(\mu)=\rho_i L_i(\mu)$ 代入积分。薄盘解析式与有限厚度计算一致到约 $0.015\%$。有限厚度结果如下。

| 量 | 数值 |
| --- | ---: |
| 近盘的线性轴向加速度 | $8.55\times10^{-9}\ \mathrm{m/s^2}$ |
| 远盘的线性轴向加速度 | $2.42\times10^{-9}\ \mathrm{m/s^2}$ |
| 交叉项系数 $-D_z/h$ | $4.74\times10^{-7}\ \mathrm{kg/(m\,s^2)}$ |

这是理想布局的信号计算。实验的有效灵敏度需要针对四状态差分评估。例如，一项已发表的布拉格原子重力仪实验在积分 $1000\,\mathrm s$ 后报告了约 $2.7\times10^{-8}\ \mathrm{m/s^2}$ 的重力加速度灵敏度。这个数字可用作量级对照。[布拉格原子重力仪实验](https://doi.org/10.1088/1367-2630/15/2/023009)

## 4. 历史屏蔽观测的对应

将太阳记为源 1，月球记为源 2。在线性极限，太阳每单位立体角贡献 $d\mathbf a_\odot=G C_\odot\hat{\mathbf n}\,d\Omega$。两源的领先交叉项正好可以写成

$$
d\mathbf a_{\rm cross}\simeq -h C_{\rm Moon}\,d\mathbf a_\odot .
$$

这就是 Majorana 弱屏蔽的逐射线形式。它只作用于月球和太阳视圆重叠的方向，最终信号需按太阳柱密度和仪器的测量轴加权。若日食观测所用的仪器相对于地面的响应、潮汐扣除和地球整体响应近似也适用于此模型，则可以转用 Slichter、Caputo 和 Hager 对 1961 年日食数据报告的 95% 上限 $h\lesssim 2.6\times10^{-15}\ \mathrm{cm^2/g}$。本文给出的是参数对应和条件换算，尚未重新拟合原始日食数据。[1961 年日食实验](https://doi.org/10.1029/JZ070i006p01541) · [Majorana 弱屏蔽方程与地面响应](https://doi.org/10.1103/PhysRevD.63.062002)

换成国际单位后，$h\lesssim2.6\times10^{-16}\ \mathrm{m^2/kg}$，等价于 $\kappa\lesssim2.9\times10^{-33}\ \mathrm{m^2/J}$。结合 $A_0h=G$，在这一候选模型下得到 $A_0\gtrsim2.6\times10^5\ \mathrm{m/s^2}$，按单位立体角计。该值描述的是相消前每个方向的背景推力。对于上述双盘，允许的交叉信号满足

$$
|D_z|\lesssim 1.23\times10^{-22}\ \mathrm{m/s^2}.
$$

这比前节引用的仪器灵敏度约低十四个数量级。已有实验还用苏黎世扭秤数据限制过 Majorana 参数。精确转用该约束，需要重算装置的源、屏蔽物与测试质量几何。[苏黎世实验的屏蔽分析](https://doi.org/10.1103/PhysRevD.61.101101)

## 5. 完整指数曲线与数值复现

按 $A_0h=G$ 固定线性系数，可用四状态差分的精确表达式计算整个指数模型的信号。图中历史日食上限左侧为按第 4 节条件换算仍允许的参数范围，水平线为已发表的重力仪灵敏度量级。

![双圆盘的精确交叉信号、条件日食约束与重力仪灵敏度](dual-disk-constraints.svg)

对于两盘均位于 $+z$ 一侧、固定背景柱密度非负的布局，由 $1-e^{-x}\leq\min(1,x)$ 可得

$$
|D_z|
\leq G\int_{4\pi}\min(C_1,C_2)\,
(\hat{\mathbf n}\cdot\hat{\mathbf z})\,d\Omega
\leq a_{\mathrm{far,lin}}
\simeq 2.42\times10^{-9}\ \mathrm{m/s^2}.
$$

因此，即使暂且放开日食约束，在继续固定 $A_0h=G$ 的形式外推中，这个双盘布局的信号也达不到图中的仪器灵敏度。取 $C_b=0$ 做数值扫描，曲线峰值约为 $9.9\times10^{-10}\ \mathrm{m/s^2}$，对应 $h\approx6.3\times10^{-3}\ \mathrm{m^2/kg}$。接近这个峰值时，盘内典型射线已超出薄屏近似，实验上的 $G$ 定标也须重新检查。

用 Python 3.10 或以上版本可复现数值。绘图需要 Matplotlib。

~~~sh
python dual_disk.py
python dual_disk.py --plot dual-disk-constraints.svg
~~~

## 6. 模型的适用范围

本文的可检验结果是静态弱场中的交叉项，以及它与已有屏蔽观测的对应。线性平方反比固定 $A_0h$，交叉实验检验 $h$。这套方程仍需补充空间和物体之间的动量交换规律，才能判断多体系统是否守恒以及移动源应如何处理。射线积分在这里针对局域源。若直接延伸到无限、含均匀物质的宇宙，还需规定如何处理背景柱密度。

把推力实现为可吸收的定向能流时，才有具体的吸收发热和运动阻力可算。当前模型只规定了静态方向响应，未来的动力学需要明确推力如何传播，以及能量和动量如何交换。总能量密度出现在源项，也只规定了什么会改变推力。要用光线偏折或 Shapiro 延迟检验模型，还需给出光的传播方程。静态公式对所有试验物体使用同一个按惯性质量归一化的响应，这相当于在这个近似里先设定了弱等效原理。要从成分实验得到独立约束，需要推出不同材料是否有响应差异。

把背景推力 $A_0$ 换算为宇宙真空能密度，仍需独立得到两者之间的动态关系。日食上限约束的是局部遮挡参数。这与原始推导中以宇宙学常数为目标的条件公式相接，待计算的物理关系见 [README 的宇宙学部分](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/0bb12f20c21862aef80afe7d9489dbbe07e17dc6/README.md#3-从背景推力走到宇宙学常数)。
