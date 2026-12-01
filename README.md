# 空间推力、总能量分布与宇宙学常数

空间提供推力，真空能是空间的成分。这个模型假设，物体周围的背景推力各向相同，而某个方向上的总能量越集中，从该方向施加的推力就越弱。因此，物体被另一侧推向能量较集中的方向。

本文推导这条假设怎样在静态弱场下给出平方反比，以及扭秤测得的推力系数在什么条件下能用来预测宇宙学常数。

[弱场叠加检验](weak-field-superposition.md)（含四状态差分、双圆盘算例与历史日食约束）。

## 1. 由总能量分布计算净推力

用 $u_0$ 表示均匀的背景真空能密度，用 $\delta u(\mathbf y)=u_{\mathrm{tot}}(\mathbf y)-u_0$ 表示高出背景的总能量密度。在物体所在位置 $\mathbf x$，沿朝外的单位方向 $\hat{\mathbf n}$，定义能量柱密度

$$
\Sigma(\mathbf x,\hat{\mathbf n})
=\int_0^\infty \delta u(\mathbf x+s\hat{\mathbf n})\,ds.
$$

这里考虑局域、静态的源，并忽略试验物体对自身的作用。$\Sigma$ 的单位是 $\mathrm{J/m^2}$。设 $A_0$ 是每单位立体角的背景推力除以试验物体的惯性质量。沿 $\hat{\mathbf n}$ 看去，从该方向来的推力指向 $-\hat{\mathbf n}$。若额外能量使该方向的单位质量推力减少 $\gamma\Sigma$，则净加速度为

$$
\begin{aligned}
\mathbf a(\mathbf x)
&=-\int_{4\pi}(A_0-\gamma\Sigma)\hat{\mathbf n}\,d\Omega\\
&=\gamma\int_{4\pi}\Sigma\hat{\mathbf n}\,d\Omega\\
&=\gamma\int \delta u(\mathbf y)
\frac{\mathbf y-\mathbf x}{|\mathbf y-\mathbf x|^3}\,d^3y .
\end{aligned}
$$

第二行用到球面上各方向的均匀背景推力相消。第三行用到体积元 $d^3y=s^2\,ds\,d\Omega$。因此，平方反比来自同一份能量在更远处占据的立体角变小。净加速度朝向额外能量集中的方向。

对距离 $r$ 远大于源尺寸的情形，设源的额外总能量为 $E=\int\delta u\,d^3y$，就有

$$
|\mathbf a|\simeq\frac{\gamma E}{r^2}.
$$

普通砝码的总能量以静质量能 $Mc^2$ 为主。在球对称或可用点源近似时，与实验用的 $GM/r^2$ 比较，可得

$$
\gamma=\frac{G}{c^2}
\simeq 7.43\times10^{-28}\ \mathrm{m/kg}.
$$

对实际扭秤可以用第一条矢量积分对已知砝码的几何和能量分布计算力矩，再与测量值拟合。试验物体的质量能约掉，依赖于模型对各类试验物体采用同一个单位质量响应。可用地面实验定标，再用轨道数据检查静态弱场结果。[NIST 扭秤测量](https://www.nist.gov/publications/redetermination-gravitational-constant-bipm-torsion-balance-nist)

## 2. 从推力减少量反推背景推力

一种可以检验的候选规律是，每增加相同的能量柱密度，剩余的方向推力就减去相同比例。这等价于设

$$
\frac{dA}{d\Sigma}=-\kappa A,\qquad
A(0)=A_0,\qquad
A(\Sigma)=A_0 e^{-\kappa\Sigma}.
$$

$\kappa$ 的单位是 $\mathrm{m^2/J}$。这里的衰减随能量柱密度发生。穿过额外能量密度为零的区段时，$\Sigma$ 保持不变。

当 $\kappa\Sigma\ll1$ 时，

$$
A_0-A(\Sigma)
=A_0\kappa\Sigma-\tfrac12 A_0\kappa^2\Sigma^2
+O\!\left(A_0(\kappa\Sigma)^3\right).
$$

所以扭秤在这一近似下测得 $\gamma=A_0\kappa$。只测线性项时，同时把 $A_0$ 放大一倍、把 $\kappa$ 减半，实验预测相同。若能测得二次项，也能在这个候选模型下分开求出二者。把减弱量写成 $\gamma\Sigma-q\Sigma^2$ 时，

$$
q=\frac{A_0\kappa^2}{2},\qquad
\kappa=\frac{2q}{\gamma},\qquad
A_0=\frac{\gamma^2}{2q}.
$$

例如，可以比较两个源沿同一方向重叠和分开时的净推力。沿同一束视线，联合减弱量比两源各自减弱量之和少 $2q\Sigma_1\Sigma_2$，这是平方展开的交叉项。计算净推力时需按各自的实际几何扣除线性模型的预期差异。要把这个实验做成可判断的检验，仍需算出 $q$ 的预期量级并与仪器精度比较。

## 3. 从背景推力走到宇宙学常数

假设空间动力学进一步给出 $A_0=b\,u_0$，其中 $b$ 的单位是 $\mathrm{m^2/kg}$。再取广义相对论里均匀真空的关系 $p=-u_0$ 和 $\Lambda=8\pi G u_0/c^4$，联立可得

$$
u_0=\frac{\gamma}{b\kappa},\qquad
\Lambda=\frac{8\pi\gamma^2}{c^2b\kappa}.
$$

这个结果的条件很具体。若空间动力学能独立给出 $b\kappa$，就能用地面测得的 $\gamma$ 预测 $\Lambda$。若实验先测出二次系数 $q$，则还需要独立知道 $b$，才能把 $A_0$ 换算成真空能密度。

均匀真空对膨胀的方程在这里沿用了广义相对论。前面的方向积分只处理局部静态推力，在完全均匀时给出零净推力。完整的空间动力学还需要说明均匀真空如何使相邻自由落体彼此加速远离。

作为检验基准，Planck 的平直 $\Lambda$CDM 拟合对应 $u_0\simeq5.3\times10^{-10}\ \mathrm{J/m^3}$ 和 $\Lambda\simeq1.09\times10^{-52}\ \mathrm{m^{-2}}$。用扭秤定出的 $\gamma$ 与这个背景值对照，模型需要给出 $b\kappa\simeq1.4\times10^{-18}\ \mathrm{m^2\,s^2/kg^2}$。这个数是用膨胀观测反推的，可留作独立计算的对照。[Planck 2018 宇宙学参数](https://arxiv.org/abs/1807.06209)

目前推导已经从总能量分布得到静态平方反比，并写出了由地面实验通往 $\Lambda$ 的条件关系。待解决的是从空间本身的动力学算出 $b\kappa$，或者独立测出其中需要的量。卡西米尔腔的 Archimedes 实验方案可以通过改变真空能来研究力的变化，其观测量是两种状态之间的差值。[Archimedes 实验方案](https://arxiv.org/abs/1511.00609)
