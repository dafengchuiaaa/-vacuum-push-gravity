# 纳维–斯托克斯方程研究：场强、黏性与空腔界面

从整体能量的方向合成计算场强抵消份额，在相邻流层线性交换动量的假设下，得到不可压缩流体的黏性项。本文给出常黏度和变黏度方程、层间能量通量、涡量拉伸检验，以及把空腔表层张力接入流体方程的应力条件。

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

这确定流动动能转出的总量。第六节给出采用对称热量分配时各层整体能量 $U_i(t)$ 的交换律。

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
+\left(\inf_{\mathbf x}\nu-\frac{\|\nabla\nu\|_\infty}{k_0}\right) Z
\le C Y^{3/4}Z^{3/4}.
$$

$C$ 为三维插值估计常数。若括号内的量在演化中始终不低于 $D>0$，且 $Y(0)\le k_0D^2/(4C^2)$，利用 $Z\ge k_0^2Y$ 即可得到 $Y(t)\le Y(0)e^{-Dk_0^2t}$。这是小初值的充分条件。任意初值的研究需要进一步把方向场响应与 $\boldsymbol\omega\cdot(\boldsymbol\omega\cdot\nabla)\mathbf u$ 联系起来。

## 六、整体能量通量与变黏度反馈

设相邻等质量流层 $i,j$ 的流动动能为 $T_i=m|\mathbf u_i|^2/2$、$T_j=m|\mathbf u_j|^2/2$，整体能量为 $U_i,U_j$。交换力等量反向，取流动动能的净损耗平分为两侧内能。用各侧速度计算交换力做功，再加回分配的热量，得到整体能量从 $i$ 流向 $j$ 的通量

$$
J_{i\to j}=\frac{\chi_{ij}}{\tau}(T_i-T_j),\qquad
\chi_{ij}=\frac{U_i+U_j-|U_i-U_j|}{U_i+U_j+|U_i-U_j|},\qquad
\dot U_i\big|_{\rm 交换}=-\sum_{j\sim i}J_{i\to j}.
$$

$J_{i\to j}=-J_{j\to i}$，因此内部界面交换守恒整体能量。整体能量差决定交换强度，流动动能差决定这个交换通量的方向。平分耗散热是这里采用的能量分配假设。

对一对与外界隔绝的流层，设 $\Delta H$ 为两层内能差，$\Delta U=U_1-U_2$。这个分配方式保持 $\Delta H$，且

$$
\frac{d\Delta U}{dt}=-\frac{2\chi}{\tau}(\Delta U-\Delta H).
$$

初始内能相同时，$d=|\Delta U|/(U_1+U_2)$ 满足 $\dot d=-2\chi d/\tau$。消去 $d$，用第二节的 $K_1,K_{\rm 合}$ 计算 $\chi_0$，可得

$$
\tau\dot\chi=\chi(1-\chi^2),\qquad
\nu(t)=\frac{\ell^2}{\tau}
\left[1+(\chi_0^{-2}-1)e^{-2t/\tau}\right]^{-1/2},\quad 0<\chi_0\le1.
$$

这给出孤立两层的精确交换解。三维流动中，各界面共享流层的整体能量，须把各界面通量求和后再更新 $K$。

对第三节的逐分量扩散方程，记 $\mathcal S=\int\boldsymbol\omega\cdot S\boldsymbol\omega\,dV$，其中 $S=(\nabla\mathbf u+\nabla\mathbf u^\mathsf T)/2$ 是形变率张量。令 $\nu_j$ 为方向 $j$ 上的界面交换系数，则周期边界下有

$$
\frac12Y'=\mathcal S-\int\sum_j\nu_j W_j\,dV,\qquad
W_j=\partial_j\mathbf u\cdot\partial_j(-\nabla^2\mathbf u),\qquad
\nu_j=\nu_{\max}\frac{1-d_j}{1+d_j}.
$$

平均黏度相同的两种分布也可给出不同的涡量演化。以第五节初值、$k_0=1$ 为例，取各向同性的 $\nu_\pm(y)=\bar\nu\pm\epsilon\cos y$，两者均在允许区间内。符号积分给出 $\tfrac12Y'_\pm(0)=2\pi^3A^2(A-12\bar\nu\mp3\epsilon)$。在 $A=12\bar\nu$ 时，黏度的空间分布就可以改变初始增长的符号。

周期不可压缩条件还给出 $\mathcal S=-4\int\lambda_1\lambda_2\lambda_3\,dV$，其中 $\lambda_1\ge\lambda_2\ge\lambda_3$ 是 $S$ 的三个特征值。净拉伸的正贡献来自 $\lambda_2>0$ 的区域。令 $B=\|\max(\lambda_2,0)\|_2$、$\nu_0>0$ 为各方向黏度的共同下界，$G_\nu=\max_j\|\nabla\nu_j\|_\infty$。用 $\mathcal S\le C B Y^{1/4}Z^{3/4}$ 和逐分量扩散的积分估计，有

$$
\frac12Y'+\frac{\nu_0}{2}Z
\le\left(\frac{C B^4}{\nu_0^3}+\frac{G_\nu^2}{\nu_0}\right)Y .
$$

上式给出有限时间内控制 $Y$ 的充分条件。总动能耗散直接控制的是 $B^2$ 的时间积分；任意初值需要更强的拉伸估计。

## 七、方向压应力与空腔阈值

为让液体体相和空腔边界使用同一种应力，以下采用对称牛顿应力 $\boldsymbol{\sigma}_\ell=-p_{\rm abs}I+2\rho\nu S$。体相黏性项随之采用 $\rho^{-1}\nabla\cdot(2\rho\nu S)$。常密度、常黏度时，这与第三节的扩散项一致。空间变黏度时，两种体相算子各有对应的能量通量与涡量方程。

设体相整体能量密度 $\mathcal U$ 包含流动动能和内能，场力做功另列。在无独立导热通量的条件下，将黏性损耗计回内能，体相能量方程为

$$
\partial_t\mathcal U+\nabla\cdot
\left[(\mathcal U+p_{\rm abs})\mathbf u-2\rho\nu S\mathbf u\right]
=-\rho\,\mathbf u\cdot\nabla\Phi_g .
$$

通量中的应力功与界面采用同一个 $\boldsymbol{\sigma}_\ell$。

恒密度下，场力 $-\nabla\Phi_g$ 可与压强梯度在体相动量方程中合写为 $-\rho^{-1}\nabla(p_{\rm abs}+\rho\Phi_g)$。界面判据使用物理绝对压强 $p_{\rm abs}$。沿单位法向 $\mathbf n$ 的压应力和所有方向中最小的压应力为

$$
q_{\mathbf n}=p_{\rm abs}-2\rho\nu\,\mathbf n\cdot S\mathbf n,\qquad
q_{\min}=p_{\rm abs}-2\rho\nu\lambda_1 .
$$

采用候选空腔判据 $q_{\min}=p_{\rm cav}(K)$。其中 $p_{\rm cav}(K)$ 是液相的有效压应力下限，曲线仍需由场模型或定标给出。若 $\nu>0$ 且单相条件 $q_{\min}\ge p_{\rm cav}(K)$ 成立，则

$$
\lambda_2\le\lambda_1\le
\frac{p_{\rm abs}-p_{\rm cav}(K)}{2\rho\nu}.
$$

因此，若演化能维持正的黏度下界和有限的压力余量上界，就可限制单相区域的 $\lambda_2$。这两个界需要由体相和界面演化提供。

取常 $\nu$ 和均匀背景场，用周期流场
$\mathbf u=A(\sin kz+\cos ky,\,\sin kx+\cos kz,\,\sin ky+\cos kx)$
作初值检验。此流场满足 $\nabla\times\mathbf u=k\mathbf u$，绝对压强为 $p_*-\rho|\mathbf u|^2/2$，$p_*$ 是零流速位置的参考绝对压强。用恒等式 $|\mathbf u|^2+2|S|^2/k^2=6A^2$ 和 $\lambda_1^2\le 2|S|^2/3$，沿 $kx=ky=kz$ 的对角线可以达到最大压应力降。结果是

$$
\frac{p_*-\min q_{\min}}{\rho}
=
\begin{cases}
3A^2+\dfrac23\nu^2k^2, & \nu k\le3A/\sqrt2,\\[4pt]
2\sqrt2\,\nu Ak, & \nu k\ge3A/\sqrt2 .
\end{cases}
$$

若只看绝对压强，其最大下降为 $3\rho A^2$，与波数无关。方向压应力加入黏性应力后，即便这一静压降低于阈值，缩短波长也可使 $q_{\min}$ 达到候选空腔下限。这是单相解触及所设阈值的判据。

## 八、表层张力与空腔反馈

空腔形成后，以 $\mathbf n$ 为界面法向、$\kappa$ 为对球形空腔取正的曲率，取表面张力 $\sigma_s$ 在界面上均匀，并忽略泡内黏性应力。界面法向应力平衡为

$$
p_{\rm 泡}
-\bigl(p_{\rm abs}-2\rho\nu\,\mathbf n\cdot S\mathbf n\bigr)
=\sigma_s\kappa .
$$

球形空腔半径为 $R$ 时，$\kappa=2/R$。均匀 $\sigma_s$ 给出的表层能量为 $E_s=4\pi R^2\sigma_s$，因此 $dE_s/dV=2\sigma_s/R$。界面变形时，表层能量计入整体能量账。

在球对称、液体密度和黏度取常数、外部液体近似无限的条件下，径向动量与界面应力给出

$$
\rho\left(R\ddot R+\frac32\dot R^2\right)
=p_{\rm 泡}-p_\infty-\frac{2\sigma_s}{R}
-\frac{4\rho\nu}{R}\dot R .
$$

$p_\infty$ 为远处液压。起初静止、且 $p_{\rm 泡}>p_\infty$ 时，临界半径为 $R_c=2\sigma_s/(p_{\rm 泡}-p_\infty)$。低于它时起初收缩，高于它时起初膨胀。界面运动通过做功与能量通量改变附近的 $U_i$，进而更新 $K$、黏度和液体应力。

自然单位下 $[\sigma_s]=\mathrm{GeV}^3$、$[\kappa]=\mathrm{GeV}$，故 $\sigma_s\kappa$ 与压应力同为 $\mathrm{GeV}^4$。若由场模型计算表层张力，可以从平面平衡界面的法向与切向压应力差 $\sigma_s=\int(p_N-p_T)\,dn$ 入手。两侧的应力剖面、起泡条件和 $p_{\rm cav}(K)$ 的定标仍待建立。上述结果给出从单相流到移动空腔边界的候选模型，任意初值的全局光滑性仍待证明。
