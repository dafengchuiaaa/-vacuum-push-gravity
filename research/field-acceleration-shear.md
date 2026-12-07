# 纳维–斯托克斯方程研究：场强、能量差与黏性

从整体能量的方向合成计算场强抵消份额，在相邻流层线性交换动量的假设下，得到不可压缩流体的黏性项。本文给出常黏度与空间变黏度方程、动能账及涡量拉伸的极限检验。

## 一、场密度与场强系数

$K$ 是无量纲场密度，$a$ 是无量纲场强系数。两处的场强系数差 $\Delta a=a_2-a_1$ 表现为黏性。$a$ 的取值由 $K$ 的允许范围及其换算关系决定。

按[有界 K 原式](../README.md#有界-k-公式)，

$$
\int_{1/2}^{K}\frac{du}{u(1-u)}=\ln\frac{K}{1-K},
\qquad
\ln\frac{1-K}{K}=n_K\ln\frac{a}{a_K}.
$$

其中 $a_K$ 为 $K=1/2$ 时的系数，$n_K$ 为无量纲指数。对 $0<K<1$、$a_K>0$、$n_K>0$ 的正分支，

$$
a=a_K\left(\frac{1-K}{K}\right)^{1/n_K},
\qquad
\frac{da}{a}=-\frac{dK}{n_KK(1-K)}.
$$

在该分支上，$K\to1^-$ 时 $a\to0^+$，$K\to0^+$ 时 $a\to+\infty$。

## 二、由两层整体能量计算黏度

取两个到测点等距、推力方向相反的流层。两层整体能量 $U_1,U_2$ 采用同一个能量零点；沿用弱场原式时，先扣除各自区域的共同参考背景。取 $U_1\ge U_2\ge0$、$U_1>0$，把第一层作为未抵消的参考。两层方向能量的合成量沿第一层的方向，大小为 $\Delta U=U_1-U_2$。在同一参考场强、距离与弱场耦合下，将合成响应换算为有效系数 $a_{\rm 合}$。设总能量 $U_{\rm 总}=U_1+U_2$、相对能量差 $d=\Delta U/U_{\rm 总}$，则

$$
r_a\equiv\frac{a_{\rm 合}}{a_1}=\frac{U_1-U_2}{U_1}=\frac{2d}{1+d},
\qquad
\chi\equiv1-r_a=\frac{U_2}{U_1}=\frac{1-d}{1+d}.
$$

若交换两层编号，统一取 $d=|U_1-U_2|/(U_1+U_2)$，以能量较大的一层为参考。若两层到测点的距离不同，在点源近似下，合成步骤使用沿方向投影的 $U_i/r_i^2$；以下能量比公式取等距条件。[弱场及能动张量公式](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/ee0f871/research/unified-field-natural-units.md)

将两个有效系数代入同一条有界 $K$ 曲线，得到

$$
K_{\rm 合}=\left[1+\frac{1-K_1}{K_1}r_a^{\,n_K}\right]^{-1},\qquad
\chi=1-\left[\frac{(1-K_{\rm 合})K_1}
{K_{\rm 合}(1-K_1)}\right]^{1/n_K}.
$$

$0\le r_a\le1$ 对应 $K_{\rm 合}\ge K_1$。取层间距 $\ell$、交换时间 $\tau>0$，假定相邻两层按相对速度线性交换动量，交换率为 $\chi/\tau$。由此得到

$$
\boxed{\nu=\frac{\ell^2}{\tau}\chi
=\frac{\ell^2}{\tau}\frac{U_{\rm 总}-|\Delta U|}{U_{\rm 总}+|\Delta U|}},
\qquad 0\le\nu\le\nu_{\max}\equiv\frac{\ell^2}{\tau}.
$$

自然单位下 $[\ell]=[\tau]=\mathrm{GeV}^{-1}$，故 $[\nu]=\mathrm{GeV}^{-1}$。$K$ 或能量差决定区间中的位置，$\ell^2/\tau$ 需要指定交换尺度或独立定标。

## 三、三维动量方程和动能账

令 $\mathbf u$ 为流速。在三个坐标方向上，以 $\chi_{j,\pm}$ 表示当前流层与正、负邻层之间的抵消份额。每个界面用同一个系数，界面两侧动量改变量等量反向。对等质量流层，交换加速度为

$$
\mathbf g_{\rm 黏}(\mathbf x)=\frac1\tau\sum_{j=1}^{3}\left[
\chi_{j,+}\bigl(\mathbf u(\mathbf x+\ell\mathbf e_j)-\mathbf u(\mathbf x)\bigr)
+\chi_{j,-}\bigl(\mathbf u(\mathbf x-\ell\mathbf e_j)-\mathbf u(\mathbf x)\bigr)
\right].
$$

在三方向具有同一个宏观系数 $\nu$ 的各向同性近似下，正负界面的系数取界面位置处的值。对光滑场做长波展开，邻层和的首项是 $\sum_j\partial_j(\nu\,\partial_j\mathbf u)$。恒密度 $\rho$、低速弱场下的方程为

$$
\boxed{\partial_t\mathbf u+(\mathbf u\cdot\nabla)\mathbf u
=-\frac{\nabla p}{\rho}-\nabla\Phi_g
+\sum_{j=1}^{3}\partial_j(\nu\,\partial_j\mathbf u),\qquad
\nabla\cdot\mathbf u=0.}
$$

$p$ 为压力，$\Phi_g$ 为弱场推力势。常 $\nu$ 时，交换项化为 $\nu\nabla^2\mathbf u$，即标准不可压缩纳维–斯托克斯方程的黏性项。空间变 $\nu$ 时，邻层交换给出上面的逐分量扩散形式。

对等质量为 $m$ 的两个流层，交换造成的流动动能净损耗为

$$
-\frac{dE_{\rm 流动}}{dt}\bigg|_{\rm 交换}
=\frac{m}{\tau}\frac{U_{\rm 总}-|\Delta U|}{U_{\rm 总}+|\Delta U|}
|\mathbf u_1-\mathbf u_2|^2 .
$$

周期边界下，势力和压力对不可压缩流动的总功为零，由连续的动量方程得到

$$
\frac{d}{dt}\int\frac{\rho|\mathbf u|^2}{2}\,d^3x
=-\rho\int\nu\,|\nabla\mathbf u|^2\,d^3x.
$$

这确定流动动能转出的总量。独立演化各层整体能量 $U_i(t)$ 时，还需要能量通量或转出能量在各层间的分配关系。

## 四、能量差与层间距的极限

**整体能量趋于相等。** $d\to0$ 时，$a_{\rm 合}\to0$，$K_{\rm 合}\to1$，且

$$
\nu=\nu_{\max}\bigl(1-2d+O(d^2)\bigr)\longrightarrow\nu_{\max}.
$$

黏性达到有限上限。反过来，$d\to1$ 时，能量较小的一层趋于零，$\nu=\nu_{\max}[(1-d)/2+O((1-d)^2)]\to0$。两层速度相同时，交换耗散为零，即使 $d=0$。

**层间距趋于零。** 对光滑、严格为正的整体能量密度 $\varepsilon(\mathbf x)$，取相邻同体积流层，界面两侧距离均为 $\ell/2$。在方向 $j$ 上，

$$
d_j=\frac{\ell}{2}|\partial_j\ln\varepsilon|+O(\ell^2),\qquad
\chi_j=1-\ell|\partial_j\ln\varepsilon|+O(\ell^2).
$$

固定 $\tau$ 时，$\ell\to0$ 给出 $\nu\to0$。若取 $\ell^2/\tau\to\nu_0>0$ 的扩散极限，则三个方向的主阶扩散系数都趋于 $\nu_0$，局部能量差进入高阶修正。这个极限适用于平滑能量密度；靠近零能量密度或空间梯度与 $1/\ell$ 同阶时，该展开不能直接使用。

## 五、对涡量拉伸的检验

记 $\boldsymbol\omega=\nabla\times\mathbf u$，$Y=\int|\boldsymbol\omega|^2\,d^3x$。周期边界和常黏度下，

$$
\frac12Y'=
\int\boldsymbol\omega\cdot(\boldsymbol\omega\cdot\nabla)\mathbf u\,d^3x
-\nu\int|\nabla\boldsymbol\omega|^2\,d^3x.
$$

为检验能量相等给出的最大黏度，取边长 $2\pi/k_0$ 的周期盒和一个初始速度场

$$
\mathbf u_0=A\bigl(-\sin(k_0y),\,0,\,\sin(k_0x)+\sin(k_0x+k_0y)\bigr),
\qquad k_0>0,\ A>0 .
$$

代入积分，拉伸项为 $2\pi^3A^3$，涡量梯度的平方积分为 $24\pi^3 k_0 A^2$。在 $d=0$ 对应的最大常黏度极限 $\nu=\nu_{\max}$，这个初值给出

$$
\frac12Y'(0)=2\pi^3 A^2\bigl(A-12\nu_{\max}k_0\bigr).
$$

因此，大到 $A>12\nu_{\max}k_0$ 的初始振幅仍可产生正的初始涡量增长。固定 $A$ 时，能量均衡确实加强抑制；固定最大黏度而提高 $A$ 时，此初值的拉伸按 $A^3$、耗散按 $A^2$ 增长。这个检验针对初始增长，有限时间内的演化另由完整方程决定。

空间变黏度时，记 $Z=\int|\nabla\boldsymbol\omega|^2\,d^3x$。在上述周期盒内，对逐分量扩散方程以 $-\nabla^2\mathbf u$ 作能量估计，可得

$$
\frac12Y'
\left(\inf_{\mathbf x}\nu-\frac{\|\nabla\nu\|_\infty}{k_0}\right) Z
\le C Y^{3/4}Z^{3/4}.
$$

$C$ 为三维插值估计常数。若括号内的量在演化中始终不低于 $D>0$，且 $Y(0)\le k_0D^2/(4C^2)$，利用 $Z\ge k_0^2Y$ 即可得到 $Y(t)\le Y(0)e^{-Dk_0^2t}$。这是小初值的充分条件。任意初值的研究需要进一步把方向场响应与 $\boldsymbol\omega\cdot(\boldsymbol\omega\cdot\nabla)\mathbf u$ 联系起来。
