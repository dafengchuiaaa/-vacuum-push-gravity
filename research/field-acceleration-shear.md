# 纳维–斯托克斯方程研究：场强、黏性与空腔界面

本文按 [Clay 官方题面](https://www.claymath.org/wp-content/uploads/2022/06/navierstokes.pdf) 的 A、B、C、D 四项整理常黏度研究。先给共用方程，再按全空间或周期域、全局光滑或有限时间爆破解读结果。变黏度场模型与空腔另列。原小节编号继续用于引用。

[共用方程](#共用方程与符号) · [A 全空间光滑](#a-全空间全局光滑) · [B 周期光滑](#b-周期全局光滑) · [C 全空间爆破](#c-全空间爆破) · [D 周期爆破](#d-周期爆破) · [变黏度与空腔](#变黏度场模型与空腔)

## 共用方程与符号

### 方程、压强和总动能

在 $\mathbb R^3$ 或周期域 $\mathbb T^3$ 上，取恒密度 $\rho>0$ 和恒定运动黏度 $\nu>0$。记 $\mathbf f$ 为单位质量外力，原方程为

$$
\partial_t\mathbf u+(\mathbf u\cdot\nabla)\mathbf u
=-\frac{\nabla p}{\rho}+\nu\Delta\mathbf u+\mathbf f,
\qquad \nabla\cdot\mathbf u=0,
\qquad \mathbf u|_{t=0}=\mathbf u_0.
$$

A、B 项取 $\mathbf f=0$，要求对任意合规光滑无散初值证明全局光滑。C、D 项允许合规的光滑外力，要求构造使全局光滑解不存在的初值和外力。本稿在 D 项研究无外力情形。周期无外力情形的压强取零空间平均，满足

$$
-\Delta p=\rho\sum_{i,j}\partial_i u_j\,\partial_j u_i
$$

此时总动能 $E=\int\rho|\mathbf u|^2/2\,d^3x$ 满足 $E'=-\rho\nu\|\nabla\mathbf u\|_2^2$。压力可以转移局部动能，对周期全场的总功为零。

原方程的未知量是速度和压强，光速是独立的物理限制。若能从原方程证明全场速度在任意有限时间区间内有统一上界，则可用已有的速度正则性判据。[第十二节](#十二能量外流给出的短层做功判据)的端点限制 $v<c$ 没有给出全场上界。[Clay 官方题面](https://www.claymath.org/wp-content/uploads/2022/06/navierstokes.pdf) · [Prodi–Serrin 正则性判据](https://ems.press/content/serial-article-files/43640?nt=1#page=1)

### 周期涡量的共用估计

记 $\boldsymbol\omega=\nabla\times\mathbf u$，$Y=\int|\boldsymbol\omega|^2\,d^3x$。周期边界和常黏度下，

$$
\frac12Y'=
\int\boldsymbol\omega\cdot(\boldsymbol\omega\cdot\nabla)\mathbf u\,d^3x
-\nu\int|\nabla\boldsymbol\omega|^2\,d^3x.
$$

### 十六、移动涡核的局部能量与逐尺度爆破判据

设 $\rho>0$、$\nu>0$ 为常数，$\mathbf u$ 在周期域上满足无外力不可压缩 NS。记 $e=\rho|\mathbf u|^2/2$，$S=(\nabla\mathbf u+\nabla\mathbf u^{\mathsf T})/2$。原动量方程与 $\rho\mathbf u$ 取内积，使用 $\nabla\cdot\mathbf u=0$，得到

$$
\partial_t e+\nabla\cdot[(e+p)\mathbf u-2\rho\nu S\mathbf u]
=-2\rho\nu\,S:S.
$$

取移动球 $B(t)=B_{r(t)}(X(t))$，记球面外法向为 $\mathbf n$、球面速度为 $\mathbf v_{\partial B}=\dot X+\dot r\,\mathbf n$。对球内动能 $E_B=\int_B e\,dx$ 应用输运定理，得到

$$
\begin{aligned}
\frac{dE_B}{dt}&=\Phi_B-\mathcal D_B,\\
\Phi_B&=\int_{\partial B}
[e(\mathbf v_{\partial B}-\mathbf u)-p\mathbf u+2\rho\nu S\mathbf u]\cdot\mathbf n\,dA,\\
\mathcal D_B&=2\rho\nu\int_B S:S\,dx.
\end{aligned}
$$

$\Phi_B$ 是经球面净输入的动能功率，依次计入相对球面的动能输运、压力功和黏性应力功。$\mathcal D_B$ 为球内黏性耗散。在 $E_B>0$、$r>0$ 时，由 $|B|\propto r^3$ 得

$$
\frac{d}{dt}\ln\frac{E_B}{|B|}
=\frac{\Phi_B-\mathcal D_B}{E_B}-3\frac{\dot r}{r}.
$$

这套局部能量账也用于 [D 项的逐尺度条件](#移动涡核的逐尺度条件)。

### 十八、沿流体轨迹的形变接力

设 $\dot X(t)=\mathbf u(X(t),t)$。记 $\mathsf J(t,s)$ 为沿该轨迹从时刻 $s$ 到 $t$ 的流映射导数，满足 $\partial_t\mathsf J(t,s)=(\nabla\mathbf u)(X(t),t)\mathsf J(t,s)$、$\mathsf J(s,s)=I$。流映射的链式法则给出

$$
\boxed{\mathsf J(t_3,t_1)=\mathsf J(t_3,t_2)\mathsf J(t_2,t_1).}
$$

沿同一轨迹，原涡量方程为 $\frac{d}{dt}\boldsymbol\omega(X(t),t)=(\nabla\mathbf u)\boldsymbol\omega+\nu\Delta\boldsymbol\omega$。左乘 $\mathsf J(t,s)^{-1}$ 积分，得到

$$
\boxed{
\boldsymbol\omega(X(t),t)
=\mathsf J(t,s)\boldsymbol\omega(X(s),s)
+\nu\int_s^t
\mathsf J(t,\tau)\Delta\boldsymbol\omega(X(\tau),\tau)\,d\tau.
}
$$

前一段形变所形成的涡量方向和幅值进入下一段，黏性扩散按同一流映射传递。上式沿同一条流体轨迹成立，可以用来计算沿途的拉伸继承。

### 十四、三轴叠加的八涡旋闭合几何

取波数 $k>0$、幅度系数 $C>0$，在边长 $2\pi/k$ 的周期盒中定义
$$
F(x,y,z)=\sin(kx)\sin(ky)\sin(kz),\qquad
\mathbf g_i=C\,\nabla F\times\mathbf e_i\quad(i=x,y,z),\qquad
\mathbf g=\sum_i\mathbf g_i=C\,\nabla F\times\mathbf b,\quad
\mathbf b=\mathbf e_x+\mathbf e_y+\mathbf e_z.
$$
三个分量沿三条穿过原点的坐标轴规定旋转方向。$F$ 无量纲，若 $\mathbf g$ 取加速度单位，则 $C$ 的量纲为加速度乘长度。合场可写成 $\mathbf g=C\nabla\times(F\mathbf b)$，所以 $\nabla\cdot\mathbf g=0$。例如，$g_x=C(\partial_yF-\partial_zF)$ 含因子 $\sin(kx)$，在 $x=0,\pm\pi/k$ 上法向分量为零。其余两个方向同理，三个坐标面将周期盒分成八个互不穿越的区域。

场线满足 $\mathbf g\cdot\nabla F=0$ 和 $\mathbf g\cdot\mathbf b=0$。因此它们沿 $F$ 的等值面与垂直于 $\mathbf b$ 的平面的交线运动。八格中心为
$$
\mathbf x_{\boldsymbol\sigma}
=\frac{\pi}{2k}(\sigma_x,\sigma_y,\sigma_z),\qquad
\sigma_x,\sigma_y,\sigma_z\in\{-1,1\}.
$$
在这些点，$F(\mathbf x_{\boldsymbol\sigma})=\sigma_x\sigma_y\sigma_z$，$\nabla F=0$，且 Hessian 为 $D^2 F=-k^2F\,I$。限制到通过该点且垂直于 $\mathbf b$ 的平面上，$F$ 有非退化极值，靠近该点的正则等值线是闭合回路。合场在格中心附近满足
$$
\mathbf g(\mathbf x_{\boldsymbol\sigma}+\boldsymbol\xi)
=Ck^2\sigma_x\sigma_y\sigma_z\,\mathbf b\times\boldsymbol\xi
+O(|\boldsymbol\xi|^2).
$$
以同一个 $\mathbf b$ 为旋向基准，$\sigma_x\sigma_y\sigma_z=+1$ 和 $-1$ 各有四格，所以得到四个正转、四个反转的局部闭合涡旋。坐标原点是八格的交界，$\mathbf g(0)=0$，它与八个格中心的位置不同。

这是周期三维向量场的闭合与旋向结论。合场在格中心有非零旋度，若将它解释为场力，需要从仓库的三维方向响应及实际源分布推出该结构，并验证它在后续演化中如何变化。无外力 NS 的有限时间爆破还需要证明，从符合题设的初始速度出发，解在某个有限时间内无法继续保持光滑。[三维方向响应](unified-field-natural-units.md#7三维矢量场与各向异性响应) · [Clay 官方题面](https://www.claymath.org/wp-content/uploads/2022/06/navierstokes.pdf)

### 十五、速度的有界表示、光速刻度与爆破判据

记 $v=|\mathbf u|$，取参考速度 $v_*>0$。将所设的「表层速度趋零、中心速度趋于无穷」写成速度读出 $K_v$。取与第一节相同的指数记号 $n_K>0$，定义

$$
K_v=\frac{(v/v_*)^{n_K}}{1+(v/v_*)^{n_K}},\qquad
v=v_*\left(\frac{K_v}{1-K_v}\right)^{1/n_K}.
$$

速度为零时取 $K_v=0$。这里的 $K_v$ 是由速度定义的无量纲量。第一节的场顺应率 $K(a)$ 按负载 $a$ 定义，局域候选读出取 $a=g/g_{\rm ref}$。若要把两个量定为相同，还需建立速度与场负载在演化中满足的关系。

以光速为速度单位，写 $w=v/c$。则

$$
K_v=\left[1+\left(\frac{v_*}{cw}\right)^{n_K}\right]^{-1},
\qquad
K_v\big|_{v=c}=\left[1+\left(\frac{v_*}{c}\right)^{n_K}\right]^{-1}.
$$

若在速度读出中选 $v_*=c$，光速对应 $K_v=1/2$。再取参考长度 $L_0$，令 $\mathbf x=L_0\mathbf y$、$t=(L_0/c)s$、$\mathbf u=c\mathbf w$、$p=\rho c^2P$，无外力、恒定黏度的原方程写为

$$
\partial_s\mathbf w+(\mathbf w\cdot\nabla_{\mathbf y})\mathbf w
=-\nabla_{\mathbf y}P+\frac{\nu}{cL_0}\Delta_{\mathbf y}\mathbf w,
\qquad \nabla_{\mathbf y}\cdot\mathbf w=0 .
$$

在此重标度中，$|\mathbf w|=1$ 是有限的速度刻度。[Clay 官方题面](https://www.claymath.org/wp-content/uploads/2022/06/navierstokes.pdf)

在 $v>0$ 处，对速度读出求导给出

$$
d\ln(v/v_*)=\frac{dK_v}{n_KK_v(1-K_v)}
=-\frac{1}{n_KK_v}\,d\ln(1-K_v).
$$

记 $\mathbf e=\mathbf u/v$ 为局部速度方向，$D_t=\partial_t+\mathbf u\cdot\nabla$ 为物质导数。将原动量方程投影到 $\mathbf e$，用 $\mathbf e\cdot\Delta\mathbf e=-|\nabla\mathbf e|^2$，得到

$$
D_t v=-\frac{\mathbf e\cdot\nabla p}{\rho}
+\nu\Delta v-\nu v|\nabla\mathbf e|^2.
$$

再用上面的速度换算，得到

$$
D_tK_v
=\nu\Delta K_v
+\nu\frac{1/n_K-1+2K_v}{K_v(1-K_v)}|\nabla K_v|^2
-n_KK_v(1-K_v)
\left(\frac{\mathbf e\cdot\nabla p}{\rho v}+\nu|\nabla\mathbf e|^2\right).
$$

在 $v>0$ 的 $K_v$ 局部空间峰值处，$\nabla K_v=0$、$\Delta K_v\le0$。该点的 $D_tK_v$ 为正，当且仅当

$$
-\frac{\mathbf e\cdot\nabla p}{\rho v}
>
\nu|\nabla\mathbf e|^2
+\nu\frac{-\Delta K_v}{n_KK_v(1-K_v)}.
$$

左侧是压强沿速度方向带来的相对增速。右侧是速度方向变化和峰值扩散的两项黏性贡献。

对当前周期算例，若能对符合题设的光滑初值证明存在有限 $T$ 使

$$
\limsup_{t\uparrow T}\ \sup_{\mathbf x}K_v(\mathbf x,t)=1,
$$

则原速度场在 $T$ 附近失去有限的统一上界，无法在周期域上光滑延续过 $T$。这给出无外力情形接到 D 项的判据。C 项对应全空间的题设。上面的换算与峰值判据已经推出，有限时间达到该极限仍需独立证明。尤其需要控制逐尺度的实际压力做功、黏性耗散和各轮用时。

### 周期速度峰、几何时钟与光滑延续

#### 几何时钟、速度时钟与逐轮间距

记 $M(t)=\|\mathbf u(t)\|_\infty$，几何尺度为涡核半径 $r(t)$。按 $ds_{\rm 几何}=\nu\,dt/r(t)^2$ 与 $ds_{\rm 速度}=M(t)^2\,dt/\nu$ 分别计时。第十五节的速度读出在 $v_*=c$ 时给出

$$
\frac{ds_{\rm 速度}}{ds_{\rm 几何}}
=\left(\frac{rc}{\nu}\right)^2
\left(\frac{K_{\max}}{1-K_{\max}}\right)^{2/n_K},
\qquad K_{\max}(t)=\sup_{\mathbf x} K_v(\mathbf x,t).
$$

若每轮半径乘 $\lambda$、实际用时乘 $\theta$、$1-K_{\max}$ 乘 $q$，其中 $0<\lambda,\theta,q<1$，且每轮内各量与其端点量级一致，则两种内部用时分别按 $\theta/\lambda^2$ 和 $\theta/q^{2/n_K}$ 的比例变化。条件 $q^{2/n_K}\le\theta<\lambda^2$ 使外部时间和几何时钟的总用时有限，速度时钟的总用时无穷。速度时钟若有限，对 $Y=\|\nabla\mathbf u\|_2^2=\|\boldsymbol\omega\|_2^2$，由原动量方程与 $-\Delta\mathbf u$ 取内积可得

$$
Y'(t)\le \frac{M(t)^2}{\nu}Y(t),
\qquad
Y(t)\le Y(t_0)\exp\!\bigl[s_{\rm 速度}(t)-s_{\rm 速度}(t_0)\bigr].
$$

周期 NS 的 $H^1$ 继续判据于是排除该时刻的爆破。各轮比例可以变化。实际应用时，

$$
q_j=\frac{1+(M(t_j)/c)^{n_K}}{1+(M(t_{j+1})/c)^{n_K}},
\qquad
1-K_{\max}(t_N)=\bigl[1-K_{\max}(t_0)\bigr]\prod_{j=0}^{N-1}q_j.
$$

只要 $t_N$ 收敛于有限时间且这串乘积趋零，速度峰便会失去有限上界。个别 $q_j>1$ 并不排除后续增长。

#### 从速度峰到光滑延续

在无外力、恒定正黏度下，速度峰处的黏性项对速率的贡献非正。由不可压缩条件，压强方程可写成 $-\Delta p/\rho=\partial_i\partial_j(u_i u_j)$。求压力梯度时，可在周期格林函数的三阶导数下将速度乘积换成相对于测点的速度差乘积，因为常数项和交叉项由不可压缩条件消去。以距离 $\ell$ 分开积分，近处由 $C\ell\|\nabla\mathbf u\|_\infty^2$ 控制，远处由 $CM^2/\ell$ 控制。取两项相当。周期盒中的平均速度为零，因而 $M\le Ck^{-1}\|\nabla\mathbf u\|_\infty$，可将分割距离限制在盒子尺度内。由此得到

$$
\frac{d}{dt}\ln M(t)\le C\|\nabla\mathbf u(t)\|_\infty
$$

在速度峰可微时成立，亦可用上右导数表述。对非零初速度，代入第十五节的速度读出并积分，

$$
\boxed{
\ln\frac{K_{\max}(T)}{1-K_{\max}(T)}
\le
\ln\frac{K_{\max}(0)}{1-K_{\max}(0)}
+ Cn_K\int_0^T \|\nabla\mathbf u(t)\|_\infty\,dt .
}
$$

若右端在有限候选时刻前有界，$M$ 也有界，[周期速度峰的继续估计](#几何时钟速度时钟与逐轮间距)保证解能光滑越过该时刻。若逐轮半径、实际用时及 $1-K_{\max}$ 分别按 $\lambda,\theta,q$ 缩小，并且各轮满足 $\|\nabla\mathbf u\|_\infty\le C M/r$，则该轮对时间积分的贡献由 $C(\theta/(\lambda q^{1/n_K}))^j$ 控制。因此 $\theta<\lambda q^{1/n_K}$ 足以排除这条接力的有限时间爆破。把这条判据用于具体八涡旋解，仍需验证实际时间、速度读数和梯度尺度满足这些条件。

#### 只用半径和实际时间的判据

在速度峰点附近，若本轮的梯度满足 $\|\nabla\mathbf u\|_\infty\le C M/r$，则距峰点至多 $cr$ 内的速度大小不低于 $M/2$，其中 $c>0$ 可取为固定常数。只把这部分动能计入[共用总动能账](#方程压强和总动能)，就有

$$
\rho M(t)^2 r(t)^3\le C E(0),
$$

其中 $E(0)$ 是初始总动能。代入上一小节的速度峰估计，得到

$$
\ln\frac{M(T)}{M(0)}
\le C\sqrt{\frac{E(0)}{\rho}}\int_0^T\frac{dt}{r(t)^{5/2}} .
$$

因此 $\int_0^T r(t)^{-5/2}\,dt<\infty$ 足以光滑越过有限时刻 $T$。若每轮半径和实际用时分别按 $\lambda$ 和 $\theta$ 缩小，且轮内半径保持该轮量级，则这个积分按 $\theta/\lambda^{5/2}$ 求和，得到

$$
\boxed{\theta<\lambda^{5/2}\quad\Longrightarrow\quad\text{光滑延续}.}
$$

也可以直接用原解的速度变化尺度 $r=M/\|\nabla\mathbf u\|_\infty$，必要时将其限制在周期盒尺度内。这样梯度关系由定义给出，不需要把它与几何涡核的半径视为同一个量。若该尺度满足 $r(t)\ge c(T-t)^\beta$ 且 $\beta<2/5$，同样排除在 $T$ 爆破。$\beta=2/5$ 时，上述积分的幂次上界为对数型，不能由这条估计判定。对于这里要求几何时钟有限的几何接力，若用的是同一个 $r$，则可能爆破的时间比例必须落在 $\lambda^{5/2}\le\theta<\lambda^2$ 内。

## A 全空间全局光滑

取 $\mathbb R^3$、无外力、恒密度 $\rho>0$、恒黏度 $\nu>0$。A 项要求任意满足题设衰减条件的光滑无散初值均有全局光滑解。本节在同一条推导中使用[共用动量方程](#方程压强和总动能)、[连续形变公式](#十八沿流体轨迹的形变接力)及[速度读出](#十五速度的有界表示光速刻度与爆破判据)。

### 整体动能与涡量的连续传递

记 $E=\tfrac{\rho}{2}\int|\mathbf u|^2\,d^3x$、$Y=\int|\boldsymbol\omega|^2\,d^3x$、$Z=\int|\nabla\boldsymbol\omega|^2\,d^3x$，以及整体涡量拉伸
$\mathcal T=\int\boldsymbol\omega\cdot S\boldsymbol\omega\,d^3x$。
直接用 $\mathbf u$ 和 $-\Delta\mathbf u$ 分别与原动量方程取内积。两种检验场都无散，故压力梯度在两次全空间积分中都消失。由此得到

$$
\boxed{
E'=-\rho\nu Y,\qquad
Y'=2(\mathcal T-\nu Z),\qquad
E''=2\rho\nu(\nu Z-\mathcal T).
}
$$

在 $Y>0$ 的非平凡演化上，$E$ 严格下降，可以用总动能来计时。把前两式相除，得到

$$
\frac{d\ln Y}{dE}
=-\frac{2}{\rho\nu}\frac{\mathcal T-\nu Z}{Y^2}.
$$

保留做功的正负号，对上式求积分，

$$
\ln\frac{Y(t)}{Y(t_0)}
=\frac{2}{\rho\nu}\int_{E(t)}^{E(t_0)}
\frac{\mathcal T-\nu Z}{Y^2}\,dE .
$$

若这个有符号积分在有限候选时刻前有统一上界，则 $Y$ 有上界，解可以光滑延续。对被积项取正部可得到一个充分条件，其有限性等价于 $\ln(-E')$ 的正变差有限。

### 能量时钟与净拉伸的正交分解

取 $H=\|\mathbf u\|_2^2=2E/\rho$。守恒账是 $E(t)+\rho\nu\int_0^tY(s)\,ds=E(0)$。在非平凡光滑段上，直接用实际动能 $E$ 作时钟，得到

$$
t-t_0=\frac1{\rho\nu}\int_{E(t)}^{E(t_0)}\frac{de}{Y(e)},
\qquad
\frac{d(1/Y)}{dE}=\frac{2(\mathcal T-\nu Z)}{\rho\nu Y^3}.
$$

这里 $Y(e)$ 是同一个解在动能为 $e$ 时的涡量平方积分。有限时间失去光滑性要求 $Y\to\infty$，即这笔有符号的净拉伸积分使 $1/Y$ 降到零。

记 $\mathbf L=\mathbf P(\mathbf u\times\boldsymbol\omega)$，其中 $\mathbf P$ 是全空间无散投影。用 $\nabla\cdot\boldsymbol\omega=0$ 分部积分，得到 $\mathcal T=\langle\mathbf L,\nabla\times\boldsymbol\omega\rangle$。取

$$
\mathbf R=\nabla\times\boldsymbol\omega-\frac YH\mathbf u .
$$

$\mathbf L$ 和 $\mathbf R$ 都与 $\mathbf u$ 正交。由于 $\langle\nabla\times\boldsymbol\omega,\mathbf u\rangle=Y$、$Z=\|\nabla\times\boldsymbol\omega\|_2^2$，有

$$
\mathcal T-\nu Z
=\langle\mathbf L,\mathbf R\rangle-\nu\|\mathbf R\|_2^2-\nu\frac{Y^2}{H}.
$$

最后一项与 $H'/H$ 精确相消，故

$$
\boxed{
\frac{d}{dt}\ln\frac YH
=
\frac{\|\mathbf L\|_2^2}{2\nu Y}
-\frac{2\nu}{Y}\left\|\mathbf R-\frac{\mathbf L}{2\nu}\right\|_2^2 .
}
$$

这是一条整体的有符号等式。等价地，可把右端乘 $-1/(\rho\nu Y)$ 写成对动能 $E$ 的导数。延续所需的是这笔净量的累计上界。

### 全空间低波数与动能衰减

题设的快速衰减与无散条件给出 $\widehat{\mathbf u}_0(0)=0$，且有限一阶矩给出 $|\widehat{\mathbf u}_0(\boldsymbol\xi)|\le C|\boldsymbol\xi|\int |x||\mathbf u_0(x)|\,dx$。在压力投影后的原方程中，非线性项是 $-\mathbf P\nabla\cdot(\mathbf u\otimes\mathbf u)$。用热半群积分，得到

$$
|\widehat{\mathbf u}(\boldsymbol\xi,t)|\le C|\boldsymbol\xi|\,B(t),
\qquad
B(t)=\int |x|\,|\mathbf u_0(x)|\,dx+\int_0^t H(s)\,ds .
$$

用 $1-e^{-a|\boldsymbol\xi|^2}\le a|\boldsymbol\xi|^2$ 代入动能积分，有 $H\le aY+C a^{-5/2}B^2$。配平两项消去积分参数 $a$，得 $Y\ge cH^{7/5}B^{-4/5}$。结合 $H'=-2\nu Y$、$B'=H$，

$$
\frac{dH^{3/5}}{dB}\le -c\nu B^{-4/5}.
$$

积分后，$B(t)$ 有只依赖初值和黏度的上界。代回又得到 $H(t)\le C(1+t)^{-5/2}$。这些估计在解的实际光滑存在区间内成立。它们控制总动能与低波数端，高波数集中仍需另作控制。

### 涡量方向差与相邻轨迹的连续传动

由全空间无散速度的涡量表示，记 $r=x-y$，可将有符号拉伸写为

$$
\boldsymbol\omega(x)\cdot S(x)\boldsymbol\omega(x)
=\frac{3}{4\pi}\int_{\mathbb R^3}
\frac{(\boldsymbol\omega(x)\cdot\widehat r)
[(\boldsymbol\omega(y)\times\boldsymbol\omega(x))\cdot\widehat r]}
{|r|^3}\,dy .
$$

平行涡量对的贡献为零。对两条轨迹 $X_a,X_b$，用第十八节原式写 $\omega_a=\mathsf J_a\eta_a$，其中 $\eta_a$ 包含初始涡量和拉回粒子标签后的黏性积分。由 $\det\mathsf J_a=1$，

$$
\begin{aligned}
\omega_a\times\omega_b
&=\mathsf J_a^{-\mathsf T}(\eta_a\times\eta_b)
+\omega_a\times[(\mathsf J_b-\mathsf J_a)\eta_b],\\
\mathsf J_b(t)-\mathsf J_a(t)
&=\int_0^t\mathsf J_b(t,s)
[\nabla\mathbf u(X_b(s),s)-\nabla\mathbf u(X_a(s),s)]
\mathsf J_a(s)\,ds .
\end{aligned}
$$

也可直接对叉积求导。令 $W(x,y)=\omega(x)\times\omega(y)$、$A(x)=\nabla\mathbf u(x)$，$D_{x,y}$ 为同时沿两条轨迹的物质导数。原涡量方程给出

$$
[D_{x,y}-\nu(\Delta_x+\Delta_y)]W
=-A(x)^{\mathsf T}W+\omega(x)\times[(A(y)-A(x))\omega(y)].
$$

在 $\iint |W|^2/|x-y|\,dx\,dy$ 的时间导数里，黏性项恰为
$-2\nu\iint (|\nabla_xW|^2+|\nabla_yW|^2)/|x-y|\,dx\,dy$。
核的拉普拉斯只在对角线有贡献，而 $W(x,x)=0$。这个加权量的耗散仍需与拉伸核的 $|x-y|^{-3}$ 权重接起来。

### 当前续算入口

A 项仍取任意合规全空间初值。主线从[实际动能时钟](#能量时钟与净拉伸的正交分解)出发，用相邻轨迹的连续传动估计有符号净拉伸。需要证明的是：在任意有限候选时刻前，$Y/H$ 的对数增长有统一上界。一个可检验的方向是保留无散非线性与黏性残差的抵消，或从相邻轨迹的实际梯度差推出对涡量方向差的控制。上述公式已给出精确代入，A 项的普遍延续结论仍待证明。

<details>
<summary>全场等式的辅助核验</summary>

### 全空间中可以出现动能负曲率

整体压力功为零不足以令 $E''\ge0$。这一点可从第五节的周期算例在全空间构造出来。取其单位振幅、单位波数速度 $\mathbf V$，对应的周期向量势可取

$$
\mathbf A=(0,-\cos x-\cos(x+y),\cos y),\qquad
\nabla\times\mathbf A=\mathbf V .
$$

取非零、非负、光滑紧支撑函数 $\chi$，令
$\mathbf V_L=\nabla\times[\chi(\mathbf x/L)\mathbf A(\mathbf x)]$。
这给出全空间光滑紧支撑、严格无散的速度形状。$\mathbf V_L=\chi(\mathbf x/L)\mathbf V+O(L^{-1})$，在这里所需的空间导数下仍有同阶误差。将慢变因子按周期格求平均，可得

$$
\mathcal T(\mathbf V_L)
=L^3\langle\mathcal T_{\rm 密度}(\mathbf V)\rangle\int\chi^3\,d^3x+O(L^2),
\qquad
Z(\mathbf V_L)
=L^3\langle|\nabla\boldsymbol\omega_{\mathbf V}|^2\rangle\int\chi^2\,d^3x+O(L^2).
$$

第五节的符号积分给出 $\langle\mathcal T_{\rm 密度}(\mathbf V)\rangle>0$，故充分大的 $L$ 使 $\mathcal T(\mathbf V_L)>0$。再取初速 $U\mathbf V_L$，整体拉伸按 $U^3$ 增长，而耗散按 $U^2$ 增长。只要 $U\mathcal T(\mathbf V_L)>\nu Z(\mathbf V_L)$，便有 $E''(0)<0$。这个全空间算例说明，A 项需要控制负曲率的累计量；不能由整体压力功为零推出总动能曲线始终凸。

### 两条全场等式允许的收缩与原动量方程的约束

取上一小节构造的一个固定紧支撑速度形状 $\mathbf V_L$，选 $L$ 充分大，使 $\mathcal T_*=\mathcal T(\mathbf V_L)>0$。记
$H_*=\|\mathbf V_L\|_2^2$、$Y_*=\|\nabla\times\mathbf V_L\|_2^2$ 和
$Z_*=\|\nabla(\nabla\times\mathbf V_L)\|_2^2$。
定义一条只用来检验全场等式的收缩速度场

$$
\mathbf u(\mathbf x,t)=\frac{a}{r(t)}\,\mathbf V_L\!\left(\frac{\mathbf x}{r(t)}\right),
\qquad
a=\nu\,\frac{Z_*+Y_*^2/H_*}{\mathcal T_*},
\qquad
r(t)^2=\frac{4\nu Y_*}{H_*}(T-t).
$$

由空间缩放直接得到

$$
E=\frac{\rho a^2H_*}{2}r,\qquad
Y=\frac{a^2Y_*}{r},\qquad
Z=\frac{a^2Z_*}{r^3},\qquad
\mathcal T=\frac{a^3\mathcal T_*}{r^3}.
$$

代入 $\dot r=-2\nu Y_*/(H_*r)$，可同时核对
$E'=-\rho\nu Y$ 和 $Y'=2(\mathcal T-\nu Z)$。
这条无散速度场在每个 $t<T$ 都光滑，也同时满足两条整体等式，但 $Y$ 在 $T$ 前无界。因此只从这两条整体等式继续消元，不能排除有限时间集中。

原动量方程给出了该收缩不具备的约束。以
$M_{ij}(t)=\int u_i u_j\,d^3x$ 记二次速度张量，压力满足
$-\Delta p=\rho\,\partial_i\partial_j(u_i u_j)$。
对三维压强核在速度支撑之外展开，令 $\mathbf n=\mathbf x/|\mathbf x|$，则

$$
p(\mathbf x,t)=\frac{\rho}{4\pi|\mathbf x|^3}
\bigl(3\,\mathbf n^{\mathsf T}M(t)\mathbf n-\operatorname{tr}M(t)\bigr)
+O(|\mathbf x|^{-4}).
$$

对这里的 $\mathbf V_L$，第一速度分量的平方积分为 $L^3$ 阶，而第二分量只来自截断函数的导数、平方积分为 $O(L)$，所以 $M$ 不是单位矩阵的倍数。压强在支撑外出现非零的方向项。若上面的速度场真沿紧支撑形状连续收缩，则在支撑外的时空邻域里 $\mathbf u$ 和它的导数全为零，原动量方程却要求 $\nabla p=0$。这个矛盾排除了该场作为 NS 解。虽然压力在全局能量账里相消，它在空间中的传动约束仍然有效。这个计算排除了这里的紧支撑收缩形状，尚未控制一般解中的非紧支撑集中。

</details>

<details>
<summary>局部能量矩和连续传动的补充推导</summary>

### 局部动能与连续形变

记 $q=|\mathbf u|^2/2$。原动量方程给出

$$
D_tq=-\frac{\mathbf u\cdot\nabla p}{\rho}
+\nu\Delta q-\nu|\nabla\mathbf u|^2,
\qquad
q=\frac{v_*^2}{2}\left(\frac{K_v}{1-K_v}\right)^{2/n_K}.
$$

总动能 $E=\rho\int q\,d^3x$ 随黏性耗散下降。局部压力功则由连续形变提供。沿同一轨迹，由
$\nabla\mathbf u=\dot{\mathsf J}\mathsf J^{-1}$ 和 $\det\mathsf J=1$ 得

$$
Q\equiv-\frac{\Delta p}{\rho}
=\operatorname{tr}\!\left[(\dot{\mathsf J}\mathsf J^{-1})^2\right]
=\operatorname{tr}\!\left[\ddot{\mathsf J}\mathsf J^{-1}\right].
$$

以上等式中的流映射导数均在同一个粒子标签上取值，$Q$ 在该粒子当前位置取值。以下取全空间泊松方程的衰减压强。

### 全空间能量矩与净做功

直接取 $F(t)=\int_{\mathbb R^3}q^3\,d^3x$。将局部动能式乘以 $\rho q^2$ 后积分，不可压缩使对流的全空间积分为零。得到

$$
\boxed{
\frac{\rho}{3}F'
=-\int_{\mathbb R^3}q^2\mathbf u\cdot\nabla p\,d^3x
-\rho\nu\int_{\mathbb R^3}q^2|\nabla\mathbf u|^2\,d^3x
-2\rho\nu\int_{\mathbb R^3}q|\nabla q|^2\,d^3x .
}
$$

由压强泊松式和速度无散条件，压力项可写成源点与受功点间的连续传递：

$$
-\int q^2\mathbf u\cdot\nabla p\,d^3x
=\frac{\rho}{4\pi}
\iint_{\mathbb R^3\times\mathbb R^3}
Q(\mathbf y)[q(\mathbf x)^2-q(\mathbf y)^2]\,
\frac{\mathbf u(\mathbf x)\cdot(\mathbf x-\mathbf y)}
{|\mathbf x-\mathbf y|^3}
\,d^3x\,d^3y .
$$

减去 $q(\mathbf y)^2$ 不改变等式，因为在固定源点 $\mathbf y$ 时，该项与无散速度配对后的积分为零。于是压力在全场的净功虽为零，在按局部动能加权后仍可留下净传递。

同一项也可写成 $2\int p q\,\mathbf u\cdot\nabla q\,d^3x$。与第二项黏性损失配平方，得到等价的能量账：

$$
\frac{\rho}{3}F'
+\rho\nu\int q^2|\nabla\mathbf u|^2\,d^3x
+2\rho\nu\int q\left|\nabla q-\frac{p\mathbf u}{2\rho\nu}\right|^2\,d^3x
=\frac{1}{\rho\nu}\int p^2q^2\,d^3x .
$$

### 由能量矩延续光滑解

对原动量方程用 $-\Delta\mathbf u$ 作内积，非线性项由
$\|\mathbf u\|_6\|\nabla\mathbf u\|_3\|\Delta\mathbf u\|_2$ 控制。利用
$\|\nabla\mathbf u\|_3\le C\|\nabla\mathbf u\|_2^{1/2}\|\Delta\mathbf u\|_2^{1/2}$
及杨氏不等式，得
$\tfrac{d}{dt}\|\nabla\mathbf u\|_2^2\le C\nu^{-3}\|\mathbf u\|_6^4\|\nabla\mathbf u\|_2^2$。
因此若在任意有限时段 $\int F^{2/3}\,dt<\infty$，即可继续光滑解。因为

$$
F=\frac{v_*^6}{8}
\int_{\mathbb R^3}\left(\frac{K_v}{1-K_v}\right)^{6/n_K}d^3x ,
$$

这也是用完整 $K_v$ 分布写出的延续条件。上面的平方恒等式进一步给出：只要 $\int_0^T\int p^2q^2\,d^3x\,dt<\infty$，$F$ 在有限时刻 $T$ 前便有上界。目前尚未从任意合规初值的原方程得到这条时空界。

此前的[末段动能耗散必要条件](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/95246bcf9088bb261c4454e418d920849c0601ef/research/field-acceleration-shear.md#消去分界波数后的能量判据)给出独立核对。固定速度水平的做功估计保留在[原推导记录](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/2fcc899c3993f2f43eee3d6d93e56a3bde8a3f16/research/field-acceleration-shear.md#对高速度区域的超额动能求导)。

</details>

## B 周期全局光滑

在 $\mathbb T^3$ 上，B 项同样取无外力。以下结果给出具体初值族、短时上界和全局光滑的充分条件，任意周期初值的一般结论仍待证明。

### 五、对涡量拉伸的检验

以下算例沿用[周期涡量的共用估计](#周期涡量的共用估计)。

为检验[流层能量相等时的最大黏度](#四能量差与层间距的极限)，取边长 $2\pi/k_0$ 的周期盒和一个初始速度场

$$
\mathbf u_0=A\bigl(-\sin(k_0y),\,0,\,\sin(k_0x)+\sin(k_0x+k_0y)\bigr),
\qquad k_0>0,\ A>0 .
$$

代入积分，拉伸项为 $2\pi^3A^3$，涡量梯度的平方积分为 $24\pi^3 k_0 A^2$。在 $d=0$ 对应的最大常黏度极限 $\nu=\nu_{\max}$，这个初值给出

$$
\frac12Y'(0)=2\pi^3 A^2\bigl(A-12\nu_{\max}k_0\bigr).
$$

因此，大到 $A>12\nu_{\max}k_0$ 的初始振幅仍可产生正的初始涡量增长。固定 $A$ 时，能量均衡确实加强抑制；固定最大黏度而提高 $A$ 时，此初值的拉伸按 $A^3$、耗散按 $A^2$ 增长。这个检验针对初始增长，有限时间内的演化另由完整方程决定。

### 常黏度的短时间拉伸上界

沿[周期涡量账](#周期涡量的共用估计)，记 $Y=\|\boldsymbol\omega\|_2^2$、$B=\|\max(\lambda_2,0)\|_2$。动能耗散给出的是 $\int_0^T B^2\,dt$ 的控制。第六节在恒定黏度下给出的拉伸估计需要 $\int_0^T B^4\,dt$ 有界，才能在任意有限区间上控制 $Y$。用 $B^2\le\|S\|_2^2=Y/2$ 可得 $Y'\le CY^3/\nu^3$。记 $Y_0=Y(0)>0$、$T_*=\nu^3/(2CY_0^2)$，则在光滑解存在且 $T<T_*$ 的区间内，

$$
Y(T)\le\frac{Y_0}{\sqrt{1-T/T_*}},\qquad
\int_0^T B^4\,dt\le\frac{\nu^3}{8C}\ln\frac{1}{1-T/T_*}.
$$

$T_*$ 是上述估计的有效时间界。对第五节的具体初值，速度形如 $\mathbf u=(U(y,t),0,w(x,y,t))$，原方程给出 $U_t=\nu U_{yy}$、$w_t+U w_x=\nu(w_{xx}+w_{yy})$，压力可以取空间常数。最大值原理给出 $\|\mathbf u(t)\|_\infty\le\sqrt5 A$。所以这组无外力初值的涡量即使起初增长，仍可全局光滑演化。

### 十九、等权八涡旋的振幅与全局光滑范围

令 $\mathbf y=k\mathbf x$、$s=\nu k^2t$、$\mathbf v=\mathbf u/(\nu k)$，记 $R=U/(\nu k)$。则 $\mathbf v$ 在边长 $2\pi$ 的周期盒上满足无外力、黏度为 $1$ 的不可压缩 NS。采用展开 $\mathbf v(\mathbf y,s)=\sum_{\mathbf m}\widehat{\mathbf v}_{\mathbf m}(s)e^{i\mathbf m\cdot\mathbf y}$，并在下文以欧氏范数取傅里叶系数的模。初值具有六个非零系数，波数长度均为 $\sqrt3$，每个系数的模为 $\sqrt2 R/4$。零模为零。初值在任意两个坐标同时平移 $\pi$ 时不变，光滑演化保持该对称性，因此可出现的波数三个分量同奇偶，最小非零波数长度为 $\sqrt3$。

#### 起步时的波数转移

将初值代入压力投影后的方程，得到

$$
\partial_s\mathbf v(0)+3\mathbf v(0)=
\frac{R^2}{4}
\begin{pmatrix}
\sin(2y_2)+\sin(2y_3)\\
\sin(2y_3)+\sin(2y_1)\\
\sin(2y_1)+\sin(2y_2)
\end{pmatrix}.
$$

新项只含波数长度 $2$ 的六个轴向分量。其动能占初始总动能的比例从 $(Rs)^2/4$ 起步。再求一次时间导数，长度 $\sqrt{11}$ 的分量开始出现，其动能占比从 $3(Rs)^4/64$ 起步。原初值方向上的速度投影相对于初始振幅为 $e^{-3s}-(Rs)^2/8+O(s^3)$。这些是局部时间展开，给出了向较高波数传输的起步系数。

令 $A=\sum_{\mathbf m\ne0}|\widehat{\mathbf v}_{\mathbf m}|$、$D=\sum_{\mathbf m\ne0}|\mathbf m|^2|\widehat{\mathbf v}_{\mathbf m}|$。初始分量的衰减和新分量的增长给出

$$
A(0)=\frac{3\sqrt2}{2}R,\qquad
A'(0^+)=\frac{3\sqrt2}{4}R(R-6).
$$

因此 $R<6$ 时 $A$ 起步下降，$R>6$ 时起步增长。直接估计非线性卷积给出 $A'+(1-A/\sqrt3)D\le0$，从而 $R<\sqrt{2/3}$ 足以使解全局光滑。下面利用压力投影进一步扩大这个范围。

#### 利用压力投影的统一振幅界

对每个 $\mathbf m\ne0$，记 $\mathbf P_{\mathbf m}$ 为投影到 $\mathbf m^\perp$ 的正交投影，$\mathbf e_{\mathbf m}=\mathbf m/|\mathbf m|$。卷积中 $\mathbf p+\mathbf q=\mathbf m$，且 $\mathbf p\cdot\widehat{\mathbf v}_{\mathbf p}=0$。将有序对 $(\mathbf p,\mathbf q)$ 与 $(\mathbf q,\mathbf p)$ 平均后，令 $\mathbf a=\widehat{\mathbf v}_{\mathbf p}$、$\mathbf b=\widehat{\mathbf v}_{\mathbf q}$，得到

$$
\left|
\frac{\mathbf P_{\mathbf m}
[(\mathbf a\cdot\mathbf m)\mathbf b+(\mathbf b\cdot\mathbf m)\mathbf a]}{2|\mathbf m|}
\right|
\le \frac{|\mathbf a\cdot\mathbf e_{\mathbf m}|\,|\mathbf P_{\mathbf m}\mathbf b|
+|\mathbf b\cdot\mathbf e_{\mathbf m}|\,|\mathbf P_{\mathbf m}\mathbf a|}{2}
\le \frac{|\mathbf a||\mathbf b|}{2}.
$$

最后一步对平行分量与垂直分量应用柯西–施瓦茨不等式。记

$$
X=\sum_{\mathbf m\ne0}\frac{|\widehat{\mathbf v}_{\mathbf m}|}{|\mathbf m|},
\qquad
L=\sum_{\mathbf m\ne0}|\mathbf m|\,|\widehat{\mathbf v}_{\mathbf m}|.
$$

则 $A^2\le XL$，且

$$
X'+L\le \frac12 A^2\le \frac12 XL.
$$

若 $X(0)<2$，则 $X$ 持续下降，且 $\int L\,ds$ 和 $\int A^2\,ds$ 在最大光滑存在区间上有限。由 $\|\mathbf v\|_\infty\le A$ 和[周期速度峰的继续估计](#几何时钟速度时钟与逐轮间距)，解全局光滑。初值满足 $X(0)=\sqrt{3/2}\,R$，因而 $R<\sqrt{8/3}$ 足以全局光滑。

在 $R=\sqrt{8/3}$ 时，$X(0)=2$。起步的长度 $\sqrt3$ 与长度 $2$ 两组分量给出

$$
X'(0^+)=-3X(0)+\frac{3\sqrt2}{8}R^2=-6+\sqrt2<0.
$$

因此端点同样进入 $X<2$ 的范围。可明确得到的充分条件是

$$
\boxed{U\le\sqrt{\frac83}\,\nu k}.
$$

$R=6$ 仍只对应 $A$ 的起步增减。

#### 周期全局光滑只需控制高波数

对一般周期初值，可先用随空间均值平移的坐标取速度的均值为零。沿用第十九节的无量纲变量，对任意固定分界波数 $N$，记

$$
X_{>N}=\sum_{|\mathbf m|>N}\frac{|\widehat{\mathbf v}_{\mathbf m}|}{|\mathbf m|},
\qquad
L_{>N}=\sum_{|\mathbf m|>N}|\mathbf m|\,|\widehat{\mathbf v}_{\mathbf m}|,
\qquad
A_{\le N}=\sum_{0<|\mathbf m|\le N}|\widehat{\mathbf v}_{\mathbf m}|.
$$

只对高波数求和，压力投影的配对估计仍给出
$X_{>N}'+L_{>N}\le\tfrac12(A_{\le N}+A_{>N})^2$。
由 $A_{>N}^2\le X_{>N}L_{>N}$，整理得

$$
X_{>N}'+(1-X_{>N}/2)L_{>N}
\le
A_{\le N}\sqrt{X_{>N}L_{>N}}+\tfrac12 A_{\le N}^2 .
$$

当 $X_{>N}<2$，将 $L_{>N}$ 和混合项配方。用 $1-X_{>N}/2$ 乘回去，右侧关于 $X_{>N}$ 的两项恰好抵消，留下

$$
\boxed{
\left(X_{>N}-\frac{X_{>N}^2}{4}\right)'
\le \frac12 A_{\le N}^2 .
}
$$

因此，只要某个时刻 $s_0$ 满足 $X_{>N}(s_0)<2$，并且到候选时刻 $S$ 有

$$
\frac12\int_{s_0}^S A_{\le N}^2\,ds
<
\left(1-\frac{X_{>N}(s_0)}2\right)^2,
$$

高波数部分就会与界值 $2$ 保持严格距离。回到配方前的不等式，留出一部分耗散项，可得 $\int L_{>N}\,ds<\infty$，从而 $\int A_{>N}^2\,ds<\infty$。合上低波数部分，[共用的继续估计](#几何时钟速度时钟与逐轮间距)保证解可光滑越过有限的 $S$。

记 $H=\sum_{\mathbf m}|\widehat{\mathbf v}_{\mathbf m}|^2$。总动能账还直接给出

$$
\frac12\int_{s_0}^S A_{\le N}^2\,ds
\le
\frac14\left(\sum_{0<|\mathbf m|\le N}|\mathbf m|^{-2}\right)
[H(s_0)-H(S^-)] .
$$

因此每个固定的 $N$ 所对应的低波数影响，在逼近有限时刻时都趋于零。如果最大光滑存在时间 $S$ 有限，则对任意固定 $N$ 必须有

$$
\liminf_{s\uparrow S}X_{>N}(s)\ge 2.
$$

否则总能在足够靠近 $S$ 的时刻找到一个有固定余量的 $X_{>N}<2$，并应用上述继续估计。这个结论允许低波数振幅任意大。总动能还控制高波数的时间平均，但该平均目前没有给出临近候选时刻的统一高波数余量。对一般周期初值，要在这条路线完成 B 项，需要证明能在同一个分界波数和同一时间区间内同时满足这两项条件。


还有一个不必固定分界波数的必要条件。记候选时刻前尚待耗散的动能差为 $h(s)=H(s)-H(S^-)$。格点按倍增壳层求和，有
$\sum_{0<|\mathbf m|\le N}|\mathbf m|^{-2}\le C N$ 以及
$\sum_{|\mathbf m|>N}|\mathbf m|^{-4}\le C/N$。
若 $S$ 是有限的最大光滑存在时间，则可在每个接近 $S$ 的 $s$ 选 $N$ 与 $h(s)^{-1}$ 同阶，并取比例常数充分小。此时低波数的剩余积分上界严格小于 $1$，可以取到不超过 $1/4$，故由继续条件反推 $X_{>N}(s)\ge 1$。另一方面，

$$
X_{>N}(s)^2
\le \frac{C}{N}\sum_{\mathbf m}|\mathbf m|^2|\widehat{\mathbf v}_{\mathbf m}(s)|^2 .
$$

所以 $h(s)\sum_{\mathbf m}|\mathbf m|^2|\widehat{\mathbf v}_{\mathbf m}(s)|^2$ 必须有统一正下界。用总动能等式从 $s$ 积分到 $S$，得到 $h(s)\ge c\sqrt{S-s}$。因此如果能直接从实际演化证明 $H(s)-H(S^-)=o(\sqrt{S-s})$，就可排除在 $S$ 爆破。

#### 两项起步近似扩大光滑范围

记 $\mathbf V$ 为 $R=1$ 时的初速度，$\mathcal N(\mathbf f,\mathbf h)=-\mathbf P[(\mathbf f\cdot\nabla)\mathbf h]$，$\mathbf W=\mathcal N(\mathbf V,\mathbf V)$ 为本节已算出的首批新分量。$\mathbf V$ 与 $\mathbf W$ 的拉普拉斯特征值分别为 $-3$ 和 $-4$。取

$$
\mathbf a(s)=R e^{-3s}\mathbf V+R^2 g(s)\mathbf W,
\qquad
g(s)=\int_0^s e^{-4(s-r)}e^{-6r}\,dr
=\frac{e^{-4s}-e^{-6s}}2 .
$$

这两个分量已经计入了初值与自身的非线性作用。将 $\mathbf a$ 代入方程，余项 $\mathbf r=\mathcal N(\mathbf a,\mathbf a)-(\partial_s-\Delta)\mathbf a$ 满足

$$
X(\mathbf r)\le R^3 e^{-3s}g(s)\,S+R^4g(s)^2\,Q,
$$

其中 $S=X(\mathcal N(\mathbf V,\mathbf W)+\mathcal N(\mathbf W,\mathbf V))$，$Q=X(\mathcal N(\mathbf W,\mathbf W))$。混合项在长度 $\sqrt3$ 与 $\sqrt{11}$ 的波数上分别有 $6$ 与 $18$ 个非零系数，系数平方和分别为 $3/64$ 与 $9/64$。因此

$$
S\le\frac{\sqrt6}{8}+\frac98\sqrt{\frac2{11}}<\frac45,
\qquad
Q\le\frac12 A(\mathbf W)^2=\frac9{16}.
$$

以下取 $0\le R\le2$、$0\le s\le1/8$。令 $B=X(\mathbf v-\mathbf a)$、$L_e=L(\mathbf v-\mathbf a)$。用上一小节的配对估计和 $A(\mathbf v-\mathbf a)^2\le B L_e$，得到

$$
B'+\left(1-\frac B2\right)L_e
\le A(\mathbf a)\sqrt{B L_e}+X(\mathbf r).
$$

由 $g(s)\le(1-e^{-3s})/3$ 得 $A(\mathbf a)\le3\sqrt2$。当 $B\le1/8$ 时，对右端的乘积用杨氏不等式，得到

$$
B'+\frac1{16}L_e\le\frac{36}{7}B+X(\mathbf r).
$$

再用 $B(0)=0$、$g(s)\le s$ 和 $e^{9/14}<2$，得到

$$
B(s)\le 2\left(\frac{S}{16}+\frac{Q}{96}\right)<\frac18.
$$

严格不等式维持了上面的假设。该估计还控制 $\int L_e\,ds$，从而控制 $\int A(\mathbf v-\mathbf a)^2\,ds$。因此[周期速度峰的继续估计](#几何时钟速度时钟与逐轮间距)保证解能到达 $s=1/8$。

此时，

$$
X(\mathbf a(1/8))\le
\sqrt6\,e^{-3/8}+\frac{3\sqrt2}{2}g(1/8)<\frac{15}{8}.
$$

最后一个不等式可用 $e^{-3/8}<7/10$ 和 $g(1/8)<7/100$ 得到。于是 $X(\mathbf v(1/8))<2$。等权八涡旋获得更大的全局光滑充分范围

$$
\boxed{U\le 2\nu k,\qquad \text{至迟在 }t=\frac1{8\nu k^2}\text{ 已进入 }X<2.}
$$

这个估计把未显式列出的全部波数放进同一个误差量 $B$。更高振幅仍需新的误差界或延续估计。

#### 加入混合项后的有限时间估计

记 $\mathcal C(\mathbf f,\mathbf h)=\mathcal N(\mathbf f,\mathbf h)+\mathcal N(\mathbf h,\mathbf f)$。对前一小节的两个分量作一次压力投影，得到

$$
\mathbf M=\mathcal C(\mathbf V,\mathbf W)=-\frac14\mathbf V+\mathbf Z,
\qquad \Delta\mathbf Z=-11\mathbf Z.
$$

其中 $\mathbf Z$ 含有 $18$ 个非零傅里叶系数，$\sum_{\mathbf m}|\widehat{\mathbf Z}_{\mathbf m}|^2=9/64$。将上一小节的近似 $x\mathbf V+y\mathbf W$ 中漏掉的 $xy\mathbf M$ 也积分进去，得到

$$
\begin{aligned}
\mathbf a&=\alpha\mathbf V+y\mathbf W+z\mathbf Z,\qquad \alpha=x-d,\qquad x=Re^{-3s},\\
y&=\frac{R^2}2(e^{-4s}-e^{-6s}),\\
d&=\frac{R^3}8e^{-3s}\left(\frac1{12}-\frac{e^{-4s}}4+\frac{e^{-6s}}6\right),\\
z&=\frac{R^3}8(e^{-7s}-2e^{-9s}+e^{-11s}).
\end{aligned}
$$

此时 $(\partial_s-\Delta)\mathbf a=x^2\mathbf W+xy\mathbf M$。

对 $\mathcal C$ 的各项，合成波数 $\mathbf m=\mathbf p+\mathbf q$ 上的系数由
$-i\mathbf P_{\mathbf m}[(\widehat{\mathbf f}_{\mathbf p}\cdot\mathbf m)\widehat{\mathbf h}_{\mathbf q}+(\widehat{\mathbf h}_{\mathbf q}\cdot\mathbf m)\widehat{\mathbf f}_{\mathbf p}]$ 求和。$\mathcal N(\mathbf f,\mathbf f)=\mathcal C(\mathbf f,\mathbf f)/2$。按此式计算有限卷积，以下小数均为向上取整的有理数。

| 量 | 上界 |
| --- | --- |
| $A(\mathbf V),A(\mathbf W),A(\mathbf Z)$ | $2.122,\ 1.061,\ 1.591$ |
| $X(\mathbf V),X(\mathbf W),X(\mathbf Z)$ | $1.225,\ 0.531,\ 0.480$ |
| $X(\mathbf M),X(\mathcal C(\mathbf V,\mathbf Z))$ | $0.786,\ 1.180$ |
| $X(\mathcal N(\mathbf W,\mathbf W)),X(\mathcal C(\mathbf W,\mathbf Z)),X(\mathcal N(\mathbf Z,\mathbf Z))$ | $0.133,\ 0.388,\ 0.301$ |

记 $A_*=2.122\alpha+1.061y+1.591z$。由上表，近似余项的 $X$ 范数上界为

$$
J=0.531d(x+\alpha)+0.786dy+1.180\alpha z+0.133y^2+0.388yz+0.301z^2.
$$

沿用两项估计的误差 $B=X(\mathbf v-\mathbf a)$ 和 $L_e=L(\mathbf v-\mathbf a)$。当 $B\le1/2$ 时，有

$$
B'+\frac1{64}L_e\le \frac{16}{47}A_*^2 B+J.
$$

令 $b'(s)=\tfrac{16}{47}A_*^2 b(s)+J(s)$、$b(0)=0$。只要在某个 $s_*$ 有

$$
\boxed{b(s_*)<\tfrac12,\qquad X(\mathbf a(s_*))+b(s_*)<2,}
$$

则 $b$ 的单调性保证整个起步区间内 $B\le b<1/2$，余项估计维持并使解达到 $s_*$。第二个不等式给出进入全局光滑区的时间 $t_*=s_*/(\nu k^2)$。这个判据可直接用于任意满足上述近似和余项估计的振幅。

<details>
<summary>一组已验证的短时计算</summary>

取验证振幅 $R=3.25$。在 $0\le R\le3.25$ 内，$\alpha$ 非负且 $x,d,\alpha,y,z$ 随 $R$ 单调不减，因为 $d/x\le R^2/96$，从而 $\partial_R\alpha\ge e^{-3s}(1-3R^2/96)>0$。因而同一组上界也覆盖较小振幅。

取 $s_j=j/80$，$0\le j\le32$。用 $b_0=0$ 及

$$
b_{j+1}=\exp\!\left(\frac{16}{47}\int_{s_j}^{s_{j+1}}A_*^2\,ds\right)
\left(b_j+\int_{s_j}^{s_{j+1}}J\,ds\right)
$$

给每个子区间内的误差作上界。$A_*^2$、$J$ 均为指数项的有限和。对每项积分 $\int_a^b e^{-ms}\,ds=(e^{-ma}-e^{-mb})/m$，用 $e^{-u}$ 的 $40$、$41$ 次泰勒多项式给上下界，并按该项系数的符号取积分端点。每步外层的正指数参数 $u$ 小于 $1$，用 $\sum_{j=0}^{20}u^j/j!+2u^{21}/21!$ 作上界，每步结果再向上取到 $10^{-12}$。所得误差上界为

| $s$ | $1/10$ | $1/5$ | $3/10$ | $2/5$ |
| --- | --- | --- | --- | --- |
| $B(s)$ 的上界 | $0.0248$ | $0.1376$ | $0.3084$ | $0.4692$ |

所有子区间的上界都小于 $1/2$，故误差估计持续成立，并控制 $\int L_e\,ds$。[周期速度峰的继续估计](#几何时钟速度时钟与逐轮间距)保证解达到 $s=2/5$。在该时刻，同一指数估计给出 $X(\mathbf a)<1.473$，从而 $X(\mathbf v)<1.943<2$。这组验算及其覆盖的较小振幅，至迟在 $t=2/(5\nu k^2)$ 已进入光滑区。

</details>

### 二十一、剪切背景上的三维全局光滑解

继续使用周期无外力、恒定正黏度的 NS，并按第十九节取 $\mathbf y=k\mathbf x$、$s=\nu k^2t$、$\mathbf v=\mathbf u/(\nu k)$。把 [D 项的剪切扰动](#剪切扰动的局部正功核验)中的单向剪切单独作为精确解：

$$
\mathbf a(s)=S e^{-s}(\cos y_2+\cos y_3,0,0).
$$

它与 $y_1$ 无关，故 $(\mathbf a\cdot\nabla)\mathbf a=0$。压强可取空间常数，速度按热方程衰减。$S$ 可以任意给定。现在叠加一个任意方向的平滑、无散、均值为零的三维扰动，写 $\mathbf v=\mathbf a+\mathbf w$。

令 $B=X(\mathbf w)$、$L_e=L(\mathbf w)$，沿用第十九节的傅里叶范数。压力投影后的非线性包括扰动的自作用和剪切与扰动的两个混合项。使用配对估计及 $A(\mathbf w)^2\le B L_e$，

$$
B'+(1-B/2)L_e\le A(\mathbf a)\sqrt{B L_e}.
$$

当 $0<B<2$ 时，对右端与耗散项配平方，得到

$$
\left(\ln B-\frac B2\right)'
\le \frac14 A(\mathbf a)^2.
$$

由于 $\ln B-B/2$ 在 $0<B<2$ 上严格递增，且在 $B=2$ 达到 $\ln 2-1$，因此对时间积分后得到如下全局光滑充分条件：

$$
\boxed{
0<B(0)<2,\qquad
\frac14\int_0^\infty A(\mathbf a(s))^2\,ds
<
\ln\frac{2}{B(0)}-1+\frac{B(0)}2 .
}
$$

在此条件下，$B$ 一直与 $2$ 保持严格距离。留出一部分耗散项再应用杨氏不等式，便有 $\int L_e\,ds<\infty$，从而 $\int A(\mathbf w)^2\,ds<\infty$。加上剪切自身的有限积分，得到 $\int\|\mathbf v\|_\infty^2\,ds<\infty$，[周期速度峰的继续估计](#几何时钟速度时钟与逐轮间距)保证全局光滑。若 $B$ 到零，之后由唯一性得到精确剪切解。

对上述剪切，$A(\mathbf a(s))=2|S|e^{-s}$，所以左端正好是 $S^2/2$。也可以取 $\mathbf w(0)=R\mathbf V$，其中 $\mathbf V$ 是第十四节八涡旋的无量纲速度形状。此时 $B(0)=\sqrt{3/2}|R|$。因充分条件右端随 $B(0)\to0^+$ 趋于无穷，任意给定的剪切幅度 $S$ 都允许非零且真正三维的八涡旋扰动。这里的任意振幅属于剪切背景。八涡旋扰动由相对于该背景的条件控制，固定剪切与涡旋比例、一起放大的情形仍需另行证明。

## C 全空间爆破

C 项在 $\mathbb R^3$ 上构造符合题设衰减条件的初值和外力。本稿目前的自主爆破计算在 [D 项的周期盒](#d-周期爆破)。以下按原记录列出同时覆盖 C、D 两项的公开工作。

### 公开爆破构造与本节估计

截至 2026 年 12 月 8 日，原题已有两条公开爆破路线：

- 2026 年 9 月 8 日，OpenAI 发布三维不可压缩 NS 的有外力爆破论文和 Lean 形式化，报告符合 Clay 的 C、D 两项。构造从静止出发，外力光滑，动能始终有界。Zhen Lei 和 Xiao Ren 随后发布了有外力结果的自包含简化证明。[OpenAI 公告](https://openai.com/index/navier-stokes-solution/) · [Lei 与 Ren 预印本](https://arxiv.org/abs/2611.41379)
- 2026 年 11 月 20 日，Levent Alpöge（Anthropic）和 Tristan Buckmaster（纽约大学）发布无外力爆破预印本和 Lean 代码，报告全空间与周期情形的构造。作者的公开仓库说明，区间算术证书及检验证书的计算尚未随仓库发布，打补丁后的 Lean 包在发布时也未重新构建。[作者发布仓库](https://github.com/tristanbuckmaster/navier-stokes) · [Terence Tao 的说明](https://terrytao.wordpress.com/2026/11/20/unforced-euler-singularity-unforced-navier-stokes-singularity-and-the-generalized-riemann-hypothesis/)

Clay 在 12 月 4 日更新中重申正在关注对 NS 声明的分析和检验，NS 题页仍标为 Active。[Clay 12 月 4 日更新](https://www.claymath.org/news/millennium-prize-problems-update/) · [Clay NS 题页](https://www.claymath.org/millennium/navier-stokes-equation/)

## D 周期爆破

本稿研究无外力的等权八涡旋及其扰动。初始局部正功和首轮下界已经得到，同一个解的无限轮接力仍待闭合。公开的 C、D 结果见 [C 项列出的文献](#公开爆破构造与本节估计)。

### 移动涡核的逐尺度条件

#### 逐尺度条件与有限时间发散

设 $t_j$ 是依次通过各尺度的时刻，$r_j=r(t_j)$、$E_j=E_B(t_j)$，且 $E_0>0$。若能对同一光滑演化给出固定常数 $0<\lambda,\theta<1$、$\lambda^3<\eta\le1$、$\tau>0$，使每一轮都满足

$$
r_{j+1}\le\lambda r_j,\qquad
\int_{t_j}^{t_{j+1}}\bigl(\Phi_B-\mathcal D_B\bigr)\,dt
\ge(\eta-1)E_j,\qquad
0<t_{j+1}-t_j\le\tau\theta^j,
$$

则由动能账得到 $E_{j+1}\ge\eta E_j$，进而

$$
\frac{E_j}{|B(t_j)|}
\ge
\frac{E_0}{|B(t_0)|}\left(\frac{\eta}{\lambda^3}\right)^j
\longrightarrow+\infty,\qquad
T=\lim_j t_j\le t_0+\frac{\tau}{1-\theta}<\infty.
$$

因 $\sup_{B(t_j)}|\mathbf u|^2\ge 2E_j/(\rho |B(t_j)|)$，速度在 $T$ 前失去有限上界。按第十五节的速度读出，这等价于沿该时间序列 $\sup_{\mathbf x}K_v(\mathbf x,t_j)\to1$。上述条件一旦从符合题设的无外力周期演化推出，就足以证明 D 项的有限时间爆破。逐轮能量下界与时间上界仍需从原方程建立。[Clay 官方题面](https://www.claymath.org/wp-content/uploads/2022/06/navierstokes.pdf#page=2)

#### 标量动能和 $K_v$ 无法单独确定压力送能方向

取第十四节同一初始几何的两种旋向 $\mathbf u_0$ 和 $-\mathbf u_0$。两者在每一点的 $e$ 与 $K_v$ 相同。周期压强取零空间平均。由[共用压强方程](#方程压强和总动能)可知两者的初始压强相同。对同一个固定球，压力输入 $-\int_{\partial B}p\,\mathbf u\cdot\mathbf n\,dA$ 在反转后变号，局部耗散 $\mathcal D_B$ 保持相同。

这个变号在第十四节的具体初值中确实给出不同的压力功。写 $\mathbf u_0=U\nabla_{(kx,ky,kz)}F\times\mathbf b$，其中 $\mathbf b=(1,1,1)$ 是第十四节的方向向量。代入压强方程可得

$$
\frac{p_0}{\rho}
=\frac{U^2}{16}\left(7-\left|Z-2\right|^2\right),\qquad
Z=e^{2ikx}+e^{2iky}+e^{2ikz}.
$$

在 $\mathbf x=(0,\pi/(4k),\pi/(2k))$，原旋向的压力功率密度为 $-\mathbf u_0\cdot\nabla p_0=-3\rho U^3k/(4\sqrt 2)$，反向初值给出相反的值。由连续性，该点附近足够小的球也具有相反的净压力功。由此可见，要从原方程证明逐轮能量下界，还需控制速度方向与压强梯度的相关性。

### 十七、三轴权重、穿面运动与时间配比

#### 三轴权重与初始分隔面

在第十四节的几何构造中，写方向权重 $\mathbf K_{\rm dir}=(K_x,K_y,K_z)$，令 $\mathbf g=C\nabla F\times\mathbf K_{\rm dir}$。三轴等权恢复原构造。这里的方向权重用于几何配比。

沿某个涡心 $\mathbf x_{\boldsymbol\sigma}$ 出发的单位方向 $\mathbf n$，设 $r$ 为离涡心的距离、$\sigma=\sigma_x\sigma_y\sigma_z$、$\mathbf n^{[3]}=(n_x^3,n_y^3,n_z^3)$。由 $F(\mathbf x_{\boldsymbol\sigma}+\boldsymbol\xi)=\sigma\prod_i\cos(k\xi_i)$ 展开，在方向权重光滑时有

$$
-\mathbf n\cdot\mathbf g(\mathbf x_{\boldsymbol\sigma}+r\mathbf n)
=\frac{C\sigma k^4r^3}{3}\,
\mathbf n\cdot\bigl(\mathbf n^{[3]}\times\mathbf K_{\rm dir}(\mathbf x_{\boldsymbol\sigma})\bigr)
+O(r^4).
$$

法向分量从三阶出现。对任意位置的 $\mathbf K_{\rm dir}$，$\mathbf g\cdot\nabla F=0$，因此改配比仍只在 $F$ 的等值面内改变场线方向。

将等权构造用作无外力周期 NS 的初始速度 $\mathbf u_0=U\nabla_{(kx,ky,kz)}F\times(1,1,1)$，则初始闭合面可在演化中出现穿面速度。以 $x=0$ 为例，面上 $u_{0,x}=0$，故初始法向对流项和黏性项均为零。由[D 项的压强闭式](#移动涡核的逐尺度条件)，

$$
\left.\partial_tu_x\right|_{t=0,\,x=0}
=-\left.\frac{\partial_xp_0}{\rho}\right|_{x=0}
=\frac{U^2k}{4}\bigl[\sin(2ky)+\sin(2kz)\bigr].
$$

这一项沿同一面有正有负。固定分隔面的初始闭合属于几何场，随后的局部动能输运由 NS 演化决定。

#### 原方程实际时间中的速度峰起步

对[第十四节的等权初值](#十四三轴叠加的八涡旋闭合几何)，$M(0)=\sqrt{2}U$。峰值出现在一个正弦因子为零、另外两个的绝对值均为一的位置。在这些点 $\nabla p_0=0$，且 $\Delta\mathbf u_0=-3k^2\mathbf u_0$，故 $M'(0^+)=-3\nu k^2M(0)$。

记 $Q=|\mathbf u|^2/2$。在代表点 $(0,\pi/(2k),\pi/(2k))$，原方程的傅里叶展开给出

$$
D_{\mathbf x}^2Q_0=U^2 k^2
\begin{pmatrix}-2&1&1\\1&-2&0\\1&0&-2\end{pmatrix},
\quad
\nabla_{\mathbf x}Q_t(0)=U^3 k^2(0,-1/2,1/2),\quad
Q_{tt}(0)=36\nu^2 k^4 U^2-U^4 k^2.
$$

沿移动峰值 $X(t)$ 使用 $\nabla Q(X(t),t)=0$，得到
$\frac{d^2}{dt^2}Q(X(t),t)=Q_{tt}-(\nabla Q_t)^{\mathsf T}(D^2Q)^{-1}\nabla Q_t$。对初始最大点计算该修正项，得到同一短时展开：

$$
\ln\frac{M(t)}{M(0)}
=-3\nu k^2t-\frac{3}{16}(Ukt)^2+O(t^3).
$$

因此最初一段 $M$ 下降、$1-K_{\max}$ 上升。原方程能否在后续反复推高速度峰，并使 $q_j$ 的乘积在有限实际时间内趋零，仍需证明。

### 涡心旋转与随流回路

#### 涡心旋转与随流面积

对第十四节的等权初值，以任一涡心为原点，速度关于中心反演为奇函数，并在三个坐标循环置换下协变。这两个对称性由光滑解的唯一性保持。涡心固定，涡量沿 $\widehat{\mathbf b}=\mathbf b/|\mathbf b|$。无穷小随流球在涡心的形变可用一个轴向尺度 $r_\parallel$ 和一个横向尺度 $r_\perp$ 描述。坐标循环置换使横截面内的线性流动为均匀伸缩与旋转的叠加，故两条横向半轴相等。不可压缩给出 $r_\parallel r_\perp^2$ 不变。

记 $\omega_\parallel=\widehat{\mathbf b}\cdot\boldsymbol\omega$，则轴向速度梯度为 $\dot r_\parallel/r_\parallel$。将涡量方程投影到该轴，并用横向面积与轴向尺度的关系，得到

$$
\frac{d}{dt}\omega_\parallel
=\frac{\dot r_\parallel}{r_\parallel}\omega_\parallel+\nu\Delta\omega_\parallel,
\qquad
\boxed{
\frac{d}{dt}\left(\omega_\parallel r_\perp^2\right)
=\nu r_\perp^2\Delta\omega_\parallel .
}
$$

这里 $\Delta\omega_\parallel$ 在涡心取值。在线性近似下，横截面的切向速度为 $u_{\rm 转}=\omega_\parallel r_\perp/2$，因此 $u_{\rm 转}r_\perp$ 与 $\omega_\parallel r_\perp^2$ 只差常数。涡量拉伸对 $\omega_\parallel$ 的放大与随流横向面积的缩小在这个乘积中抵消。

对有限的随流闭合曲线 $\mathcal C(t)$，同一关系的积分形式由原动量方程给出：

$$
\frac{d}{dt}\oint_{\mathcal C(t)}\mathbf u\cdot d\mathbf x
=\nu\oint_{\mathcal C(t)}\Delta\mathbf u\cdot d\mathbf x .
$$

压力梯度和由曲线运动产生的动能梯度沿闭合曲线的积分均为零。压力仍可在局部交换动能，也可以改变形变。

如果涡心在一段时间里保持为 $|\omega_\parallel|$ 的局部极大点，且 $\omega_\parallel$ 在那里非零，则 $\omega_\parallel\Delta\omega_\parallel\le0$，故 $|\omega_\parallel|r_\perp^2$ 在这段时间内不增长。涡心是否长期保持这一极值性质，以及环量能否通过黏性从邻域补入，仍需由原方程控制。这里约束的是涡心附近的旋转分量，有限距离处的总速度峰 $M$ 还含其他分量。

#### 用总动能约束黏性环量转移

在初始涡心周围取一组横向闭合回路，用一个光滑无散场 $\mathbf w_0$ 给它们分配权重。具体可在初始圆管的柱坐标中取 $\mathbf w_0=h(r_\perp,x_\parallel)\partial_\varphi\mathbf x$，其中 $h$ 在管内有紧支撑且与方位角无关。随流输运这个初始切向场，令 $\mathbf w(X(t),t)=\mathsf J(t,0)\mathbf w_0(X(0))$。不可压缩使 $\mathbf w$ 始终无散，且 $D_t\mathbf w=(\mathbf w\cdot\nabla)\mathbf u$。因此

$$
\mathcal I(t)=\int \mathbf u\cdot\mathbf w\,d^3x
$$

正是这组随流回路环量的加权积分，权重保留在初始回路标签上。对 $\mathcal I$ 求导，压力项和 $\mathbf w\cdot\nabla(|\mathbf u|^2/2)$ 都因 $\nabla\cdot\mathbf w=0$ 而消失，留下

$$
\mathcal I'(t)=-\nu\int \nabla\mathbf u:\nabla\mathbf w\,d^3x.
$$

用[共用总动能等式](#方程压强和总动能)和柯西–施瓦茨不等式，得到

$$
\boxed{
|\mathcal I(T)-\mathcal I(0)|
\le
\sqrt{\frac{E(0)-E(T)}{\rho}}\,
\left(\nu\int_0^T\|\nabla\mathbf w(t)\|_2^2\,dt\right)^{1/2}.
}
$$

这条上界不需要判定每一点的涡量扩散方向。在有限时间内，只要随流回路族的切向场满足 $\nabla\mathbf w\in L^2(dt\,d^3x)$，黏性能够补入的加权环量就有上界。

作为直接的几何检验，若管内形变为横向同比收缩、轴向同比伸长的仿射形变，设横向比例为 $\lambda(t)\le1$，则不可压缩给出轴向比例 $\lambda^{-2}$。$\mathbf w$ 是横向切向场，其横向导数的比例为 $\lambda/\lambda=1$，轴向导数的比例为 $\lambda/\lambda^{-2}=\lambda^3$。因此这样的收缩本身不会使 $\|\nabla\mathbf w\|_2$ 增长，有限时间内也不会让加权环量无界。实际等权八涡旋的有限管是否保持这一形变界，以及加权环量能否控制速度峰，仍需从原方程检验。

### 二十、无外力爆破的起步构造与接力条件

以下常黏度计算只使用周期、无外力的原动量方程。速度读出 $K_v$ 沿用第十五节。[变黏度交换模型](#变黏度界面交换的失黏检验)见独立部分。

#### 保留八格对称性的增能初值

令 $\mathbf y=k\mathbf x$，$\mathbf V=\nabla_{\mathbf y}F\times(1,1,1)$。记 $\mathbf P$ 为无散投影，$\mathbf W=-\mathbf P[(\mathbf V\cdot\nabla_{\mathbf y})\mathbf V]$。由起步的波数计算，

$$
\mathbf W=\frac14
\begin{pmatrix}
\sin(2y_2)+\sin(2y_3)\\
\sin(2y_3)+\sin(2y_1)\\
\sin(2y_1)+\sin(2y_2)
\end{pmatrix},
\qquad
\boxed{\mathbf u_0(\mathbf x)=U\,[\mathbf V(k\mathbf x)-\delta\mathbf W(k\mathbf x)]},
\qquad 0<\delta\ll1 .
$$

这是显式三维周期光滑无散场。三维旋转 $R(x,y,z)=(-y,-x,-z)$ 满足 $F(R\mathbf x)=-F(\mathbf x)$、$R\mathbf b=-\mathbf b$，故 $\mathbf V(R\mathbf x)=R\mathbf V(\mathbf x)$。偶数个半周期平移同样保持 $\mathbf V$。这些变换把任一初始格映到其余各格，而且无散投影和非线性项与这些变换相容，所以 $\mathbf W$ 和新初值继承这些对称性。光滑解保持该对称性。八个随流整格具有相同动能和耗散，公共界面上的功相消，故每格的净界面功率为零。固定坐标面可有穿流，随流格的能量账仍成立。

为计算新初值的速度峰，记 $\mathbf M=\mathcal C(\mathbf V,\mathbf W)$，其中 $\mathcal C$ 为第十九节的对称非线性。未扰动的速度峰都是非退化的，并彼此对称。具体地，令 $c_i=\cos(y_1+y_2+y_3-2y_i)$，则

$$
\mathbf V=\tfrac12(c_3-c_2,c_1-c_3,c_2-c_1).
$$

$|\mathbf V|^2$ 对每个 $c_i$ 严格凸，故最大点在 $c_i=\pm1$ 且符号不全相同处。换回 $\mathbf y$，即一个正弦为零、其余两个正弦的绝对值为一。周期盒上可用置换与半周期平移把这些峰互相映射。取置换矩阵 $P$ 及平移 $\pi\mathbf m$，其协变条件是 $\det(P)=(-1)^{m_1+m_2+m_3}$。代表峰点 $\mathbf y_*=(0,\pi/2,\pi/2)$ 的后两个坐标相同，因此可以在保持目标峰位置的同时选取置换的奇偶性。无散投影使新初值继承该组对称性。小扰动下，每个峰唯一延续，且由紧致性，所有全局峰仍在这些峰的邻域。

记 $H=D^2(|\mathbf V|^2/2)(\mathbf y_*)$、$\mathbf G=\nabla(\mathbf V\cdot\mathbf W)(\mathbf y_*)$。在代表峰点，原式给出

$$
\mathbf V=(0,-1,1),\quad \mathbf W=0,\quad
\mathbf M=(0,1/2,-1/2),\quad
\mathbf G=(0,-1/2,1/2),\quad H\mathbf G=-2\mathbf G .
$$

扰动峰点移到 $\mathbf y_*+\delta H^{-1}\mathbf G+O(\delta^2)$。将其代入压力投影后的非线性功率，利用
$\mathcal N(\mathbf V-\delta\mathbf W,\mathbf V-\delta\mathbf W)
=\mathbf W-\delta\mathbf M+O(\delta^2)$，得到

$$
(\mathbf V-\delta\mathbf W)\cdot
\mathcal N(\mathbf V-\delta\mathbf W,\mathbf V-\delta\mathbf W)
=
\delta\bigl(\mathbf G^{\mathsf T}H^{-1}\mathbf G-\mathbf V\cdot\mathbf M\bigr)+O(\delta^2)
=\tfrac34\delta+O(\delta^2).
$$

速度峰处的对流导数为零。用 $\Delta_{\mathbf y}\mathbf V=-3\mathbf V$、$\Delta_{\mathbf y}\mathbf W=-4\mathbf W$ 换回实际时间，得到

$$
\boxed{\left.\frac{d}{dt}\ln M\right|_{0^+}
=Uk\,[\tfrac38\delta+O(\delta^2)]-\nu k^2[3+O(\delta^2)].}
$$

因此先取充分小的正 $\delta$，再令 $U/(\nu k)$ 充分大，可使初始峰满足第十五节的压力正功不等式。峰点处 $\partial_t e(0)>0$，由连续性，在其附近选足够小的球，并令球边界初始速度为零，就有 $\Phi_B(0)-\mathcal D_B(0)=\int_B\partial_t e(0)\,d^3x>0$。

#### 从正功到第一轮的尺度下界

第十六节只需要实际用时可求和。去掉第十七节的有限几何时钟条件后，如果仍沿用其梯度尺度界，候选窗口是 $\lambda^{5/2}\le\theta<1$，包含 $\theta=\lambda^2$。按标准 NS 标度 $|\mathbf u|\sim\nu/r$、$\Delta t\sim r^2/\nu$，同量级归一化球内动能满足 $E_B\sim\rho\nu^2r$。故完全同形时的能量比例是 $\lambda$，而 $\lambda^2$ 可以作为较弱的目标下界。

令 $e_*$ 为新初值在代表峰点的动能密度。由初始严格正功和峰值的空间梯度为零，存在 $c,C>0$，使代表峰点 $\mathbf x_*$ 附近的小时间内有
$e(t,\mathbf x)\ge e_*+ct-C|\mathbf x-\mathbf x_*|^2$。
取足够大的固定 $\sigma$，使 $c\sigma/\nu>C$，再令 $t_1=\sigma r_0^2/\nu$。对充分小的 $r_0$，在 $B_{r_0}(\mathbf x_*)$ 上有 $e(t_1,\mathbf x)\ge e_*+c' r_0^2$，其中 $c'=c\sigma/\nu-C>0$。选择 $\lambda<1$ 且 $\lambda(e_*+c'r_0^2)>e_*$。从半径 $r_0$ 平滑改变取样球半径，到 $t_1$ 取 $\lambda r_0$，即可得到

$$
E_1>\lambda^2E_0,\qquad
\int_0^{t_1}(\Phi_B-\mathcal D_B)\,dt>(\lambda^2-1)E_0 .
$$

首轮由实际方程得到，且用时与 $r_0^2/\nu$ 成正比。此处选取的 $\lambda$ 可依赖 $r_0$。事实上，若从同一个光滑峰点出发，先固定 $\lambda<1$，再令 $r_0\to0$、$t_1=\sigma r_0^2/\nu$，则由 $e$ 连续且 $e_*>0$，$E_1/E_0\to\lambda^3$。因此不能只靠不断缩小同一个光滑峰点附近的取样球得到固定的 $\eta>\lambda^3$。尚未证明首轮末态缩放后仍满足同一个正功和邻域条件，也未给出从第二轮起统一的 $\lambda,\eta,\theta$。

#### 涡心精确拉伸与速度峰的累计正功

以一个涡心为原点，循环置换和中心反演在新初值中仍成立。涡心固定。记 $\widehat{\mathbf b}=\mathbf b/|\mathbf b|$，$s_\parallel=\widehat{\mathbf b}\cdot(\nabla\mathbf u)\widehat{\mathbf b}$。涡心速度梯度在轴向为 $s_\parallel$，在横向截面为均匀伸缩与转动的叠加，由不可压缩知横向伸缩率为 $-s_\parallel/2$。因此该点的流映射导数的三个奇异值为

$$
\boxed{
\exp\!\left(\int_s^t s_\parallel\,d\tau\right),\qquad
\exp\!\left(-\tfrac12\int_s^t s_\parallel\,d\tau\right),\qquad
\exp\!\left(-\tfrac12\int_s^t s_\parallel\,d\tau\right).
}
$$

这不要求一个有限管内仿射。沿任意轨迹，对任意非零方向 $\boldsymbol\xi$，$\frac{d}{dt}\ln|\mathsf J\boldsymbol\xi|=\mathbf n^{\mathsf T}S\mathbf n$，其中 $\mathbf n=\mathsf J\boldsymbol\xi/|\mathsf J\boldsymbol\xi|$。用 $S$ 的最小和最大特征值夹住右端，就得到该方向拉伸的两个指数界。新初值的 $s_\parallel(0)=\delta Uk$，因为 $\nabla_{\mathbf y}\mathbf W$ 在涡心的轴向特征值为 $-1$。$\nabla_{\mathbf y}\mathbf W$ 在该点对称，且 $\Delta_{\mathbf y}\mathbf W=-4\mathbf W$，故初始轴向涡量仍满足

$$
\omega_\parallel'(0)=(\delta Uk-3\nu k^2)\omega_\parallel(0).
$$

因此第一个小节的参数范围还可使涡心的轴向拉伸和涡量增长同时出现。拉伸能否持续取决于
$\dot s_\parallel=-s_\parallel^2-\partial_\parallel^2 p/\rho+\nu\Delta s_\parallel$
在涡心的积分。压强泊松方程只直接给压力 Hessian 的迹，轴向分量仍由三维解决定。对于可微时刻真实速度峰的增长，第十五节给出严格的累计账：

$$
\ln\frac{M(t_{j+1})}{M(t_j)}
=\int_{t_j}^{t_{j+1}}
\left[-\frac{\mathbf e\cdot\nabla p}{\rho M}
+\nu\left(\frac{\Delta v}{M}-|\nabla\mathbf e|^2\right)\right]_{\rm 峰点}dt .
$$

速度峰切换时可在几乎处处选代表该导数的峰点。若要维持标准尺度的峰值增益，每轮右端至少需要 $-\ln\lambda$。起步结果给出正号，尚未给出逐轮统一的这个下界。

#### 首段加速的回落与横向收缩

沿用上一构造，取 $\nu k/U=\delta^2$，以 $\tau=Ukt$ 计时。峰点的非退化性和对称性保证 $M$ 在统一的小时间内可以沿一个峰支求导。这里的余项可在 $\delta\to0^+$ 时一致控制：对高阶速度范数作局部能量估计，黏性项非正，非线性由该范数的平方控制，所以短时区间不必随 $\nu k/U$ 缩短。再用原方程和压强泊松式控制所需的时间导数。

第十七节无黏二阶系数给出未扰动峰的
$\partial_\tau^2\ln M(0)=-3/8$。
结合新初值的一阶增长，可在 $\tau=O(\delta)$ 内写成

$$
\partial_\tau\ln M=\tfrac38(\delta-\tau)+O((\delta+\tau)^2),
\qquad
\partial_\tau^2\ln M=-\tfrac38+O(\delta+\tau).
$$

所以第一段速度峰增长在 $\tau_*=\delta+O(\delta^2)$ 结束，且

$$
\ln\frac{M(\tau_*)}{M(0)}=\tfrac3{16}\delta^2+O(\delta^3).
$$

同一段时间内，计算一个代表涡心的横向随流尺度。未扰动时，设 $\xi$ 是以涡心为原点、沿 $\widehat{\mathbf b}$ 的无量纲坐标，[D 项的压强闭式](#移动涡核的逐尺度条件)给出
$p_0/(\rho U^2)=-3/8-(3/4)\cos(2\xi/\sqrt3)$。
因此涡心处的无量纲轴向压力二阶导数为 $1$。代入上一小节的轴向伸缩方程，再用新初值的 $s_\parallel(0)=\delta Uk$，得到

$$
\frac{s_\parallel(\tau)}{Uk}
=\delta-\tau+O((\delta+\tau)^2).
$$

由横向伸缩率为 $-s_\parallel/2$，在同一个 $\tau_*$ 有

$$
-\ln\frac{r_\perp(\tau_*)}{r_\perp(0)}
=\tfrac14\delta^2+O(\delta^3).
$$

这里分别记录全场速度峰的起步增长和涡心处的无穷小随流形变。两个量可能取自不同位置，不能用它们的乘积判定同一个聚焦核心的接力。

#### 用已验证的传递项同时推动峰值和横向收缩

上一构造 $\mathbf V-\delta\mathbf W$ 让速度峰起步上涨，但其非线性传递在初始时将能量从偶波数送回奇波数。沿用已验证的 $\mathbf V$ 产生 $\mathbf W=\mathcal N(\mathbf V,\mathbf V)$ 的关系，另取

$$
\begin{aligned}
\mathbf W_4(\mathbf y)&=\mathbf W(2\mathbf y),\\
\mathbf Q&=\mathcal N(\mathbf W,\mathbf W)
=-\tfrac18\bigl(\sin(2y_2+2y_3),\,
\sin(2y_3+2y_1),\,\sin(2y_1+2y_2)\bigr),\\
\mathbf B&=\mathbf W+\mathbf W_4+\mathbf Q,\qquad
\boxed{\mathbf u_0=U(\mathbf V+\delta\mathbf B)} .
\end{aligned}
$$

这三个增量均为无散场，保持八格旋转、平移、涡心反演和循环置换的对称性。$\mathbf V$ 的波数三个分量全奇，$\mathbf B$ 的波数三个分量全偶。对无量纲速度 $\mathbf u/U$，按 $\tau=Ukt$ 计时，偶波数部分初始收到的非线性能量功率恰为

$$
\big\langle \delta\mathbf B,\ \mathbf W+\delta^2\mathcal N(\mathbf B,\mathbf B)\big\rangle
=\delta\|\mathbf W\|_2^2>0.
$$

这里 $\mathbf W_4,\mathbf Q$ 的频率支持与 $\mathbf W$ 不交，且 $\mathbf B$ 的非线性自作用不给自己的总动能做净功。奇波数初始长度为 $\sqrt3$，上述接收分量的长度都更大。加上黏性后，偶波数动能的净增长率仍为正，只要 $\delta$ 充分小并且取 $\nu k/U=\delta^2$。

对每个扰动方向，仍在实际移动峰点计算压力功。用前文的 $H$、$\mathbf G$ 及 $\mathbf G_{\mathbf D}=\nabla(\mathbf V\cdot\mathbf D)(\mathbf y_*)$，峰点位移给出的贡献为
$-\mathbf G^{\mathsf T}H^{-1}\mathbf G_{\mathbf D}$。速度的三个增量在 $\mathbf y_*$ 都为零。有限卷积和峰点位移给出下表。最后两列均按无量纲变量计算。

| 扰动方向 $\mathbf D$ | $\mathbf V\cdot\mathcal C(\mathbf V,\mathbf D)(\mathbf y_*)$ | 峰点位移贡献 | $\partial_\tau\ln M$ 的一阶系数 | 涡心轴向梯度 |
| --- | ---: | ---: | ---: | ---: |
| $\mathbf W$ | $-1$ | $1/4$ | $-3/8$ | $-1$ |
| $\mathbf W_4$ | $2$ | $-1/2$ | $3/4$ | $2$ |
| $\mathbf Q$ | $7/22$ | $-1/8$ | $17/176$ | $-1/2$ |

因此在 $\tau=O(\delta)$ 内，沿用前一小节的同一短时估计，实际速度峰与涡心轴向伸缩率满足

$$
\partial_\tau\ln M
=\tfrac{83}{176}\delta-\tfrac38\tau+O((\delta+\tau)^2),
\qquad
\frac{s_\parallel}{Uk}
=\tfrac12\delta-\tau+O((\delta+\tau)^2).
$$

涡心第一段横向收缩到 $\tau_{\rm c}=\delta/2+O(\delta^2)$ 结束。速度峰在这一整段内上升。前向波数传递、全场峰值增长和涡心收缩在时间上并存。要检验这些变化是否组成同一个空间接力，应用[第十六节的移动球能量账](#十六移动涡核的局部能量与逐尺度爆破判据)，直接追踪同一个区域的净做功和单位体积动能。

#### 剪切扰动的局部正功核验

用户提供的 Gemini 构造取
$\mathbf u_0=U[\mathbf V+\epsilon(\cos y_2+\cos y_3,0,0)]$，
其中 $-1/\sqrt2<\epsilon<0$。该场无散。取 $\mathbf y_0=(0,\pi/2,\pi/2)$，则速度为 $U(0,-1,1)$，且 $\nabla_{\mathbf y}(|\mathbf u_0|^2/2)=0$。对 $|\mathbf u_0|^2/(2U^2)$ 求 Hessian，得

$$
\begin{pmatrix}
-2&1&1\\
1&\epsilon^2-2&\epsilon^2\\
1&\epsilon^2&\epsilon^2-2
\end{pmatrix}.
$$

其特征值为 $-2$ 及 $\epsilon^2-2\pm\sqrt{\epsilon^4+2}$，故 $\mathbf y_0$ 是严格局部速度峰。若直接使用 $|\mathbf u_0|^2/U^2$，特征值均乘 $2$。

压强泊松方程中，剪切扰动的自作用为零。写 $p_0/(\rho U^2)=P_0+\epsilon P_1$，其中 $P_0$ 是等权初值的无量纲压强，则取

$$
P_1=
\frac{\cos(y_1-y_2)-\cos(y_1-y_3)}2
+
\frac{\cos(2y_2)\cos(y_1-y_3)-\cos(2y_3)\cos(y_1-y_2)}6.
$$

逐项取拉普拉斯可复得压强泊松方程的交叉源。于是
$\nabla_{\mathbf x}p_0(\mathbf y_0/k)=\rho U^2 k(0,-2\epsilon/3,2\epsilon/3)$，
$\Delta_{\mathbf x}\mathbf u_0(\mathbf y_0/k)=Uk^2(0,3,-3)$。
由于峰点的动能梯度为零，

$$
\left.\partial_t\frac{|\mathbf u|^2}{2}\right|_{\mathbf y_0/k,\,0}
=\frac43|\epsilon|U^3k-6\nu k^2U^2>0
\quad\Longleftrightarrow\quad
\frac{U}{\nu k}>\frac{9}{2|\epsilon|}.
$$

因此 $D_tK_v>0$ 在该峰点成立，而且足够小的球在初始球面速度为零时满足 $\Phi_B(0)-\mathcal D_B(0)>0$。这组初值的 $\mathbf y_0$ 是局部峰。比如在 $(-\pi/2,0,\pi/2)$，速度平方为 $U^2[(1-\epsilon)^2+1]>2U^2$。附加剪切也破坏了 $R(x,y,z)=(-y,-x,-z)$ 的协变性，所以这项局部构造不能沿用等权八格的全等结论。

## 变黏度场模型与空腔

以下以场负载、能量交换和界面做功研究变黏度与空腔。各估计按其场读出、黏度和界面假设使用。

### 一、场负载、场顺应率与通用场强

沿用主仓库的现行定义。$a$ 是无量纲场负载，$K(a)$ 是无量纲场顺应率，$\gamma_g(a)$ 是有量纲通用场强，满足 $G(a)=c^2\gamma_g(a)$。在 $a>0$、$a_K>0$、$n_K>0$ 的支上，

$$
\int_{1/2}^{K}\frac{du}{u(1-u)}=\ln\frac{K}{1-K},\qquad
\ln\frac{1-K}{K}=n_K\ln\frac{a}{a_K},\qquad
K(a)=\frac{1}{1+(a/a_K)^{n_K}},\qquad
\frac{dK}{d\ln a}=-n_KK(1-K).
$$

$a_K$ 是 $K=1/2$ 的特征负载。$a\to0^+$ 时 $K\to1$，$a\to+\infty$ 时 $K\to0$。正负载可以大于 $1$。该式也可反解为 $a=a_K[(1-K)/K]^{1/n_K}$。

主仓库的局域候选读出采用 $g=\lVert\mathbf g\rVert$、$a=g/g_{\rm ref}$ 和 $\gamma_g(a)=\gamma_{g,0}K(a)$。$g_{\rm ref}>0$ 是参考加速度，$\gamma_{g,0}$ 是低负载极限场强。若正驱动与 $a/K(a)$ 成正比，对数响应系数为 $\mathcal S(a)=[1+n_K(1-K(a))]^{-1}$。这套局域关系需要物理定标。[现行符号与定标](model-symbols.md#场强与相对强度的换算)

采用 $c=\hbar=1$ 时，$a$、$K$、$\mathcal S$ 无量纲，$g$ 与 $g_{\rm ref}$ 的量纲为 $\mathrm{GeV}$，$\gamma_g$ 与 $G$ 的量纲为 $\mathrm{GeV}^{-2}$。流层整体能量 $U_i$ 的量纲为 $\mathrm{GeV}$，整体能量密度的量纲为 $\mathrm{GeV}^4$，运动黏度 $\nu$ 的量纲为 $\mathrm{GeV}^{-1}$。第二节中的黏度由抵消份额 $\chi$ 和交换尺度给出。[自然单位总表](unified-field-natural-units.md#四gev-量纲表)

### 二、由两层整体能量计算黏度

取两个到测点等距、推力方向相反的流层。两层整体能量 $U_1,U_2$ 采用同一个能量零点；沿用弱场原式时，先扣除各自区域的共同参考背景。取 $U_1\ge U_2\ge0$、$U_1>0$，把第一层作为未抵消的参考。两层方向能量的合成量沿第一层的方向，大小为 $\Delta U=U_1-U_2$。在同一参考场强、距离与弱场耦合下，按同一参考加速度将合成响应换算为有效负载 $a_{\rm 合}$。设总能量 $U_{\rm 总}=U_1+U_2$、相对能量差 $d=\Delta U/U_{\rm 总}$，则

$$
r_a\equiv\frac{a_{\rm 合}}{a_1}=\frac{U_1-U_2}{U_1}=\frac{2d}{1+d},
\qquad
\chi\equiv1-r_a=\frac{U_2}{U_1}=\frac{1-d}{1+d}.
$$

若交换两层编号，统一取 $d=|U_1-U_2|/(U_1+U_2)$，以能量较大的一层为参考。若两层到测点的距离不同，在点源近似下，合成步骤使用沿方向投影的 $U_i/r_i^2$；以下能量比公式取等距和共同弱场耦合条件。若比较时两态分别采用 $\gamma_g(a)=\gamma_{g,0}K(a)$，需按主仓库的能量输入响应式重新取比。[弱场及能动张量公式](unified-field-natural-units.md) · [两态力律取比](model-symbols.md#从能量输入预测力的变化)

将两个有效负载代入同一条有界顺应率曲线，得到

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

自然单位下 $[\ell]=[\tau]=\mathrm{GeV}^{-1}$，故 $[\nu]=\mathrm{GeV}^{-1}$。在这里，负载差通过抵消份额 $\chi=(a_1-a_{\rm 合})/a_1$ 进入黏度。$\chi$ 可由能量比或上述顺应率换算。$\ell^2/\tau$ 需要指定交换尺度或独立定标。

### 三、三维动量方程和动能账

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

### 四、能量差与层间距的极限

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

### 空间变黏度的小初值估计

空间变黏度时，记 $Z=\int|\nabla\boldsymbol\omega|^2\,d^3x$。在[第五节算例](#五对涡量拉伸的检验)的周期盒内，对逐分量扩散方程以 $-\nabla^2\mathbf u$ 作能量估计，可得

$$
\frac12Y'
+\left(\inf_{\mathbf x}\nu-\frac{\|\nabla\nu\|_\infty}{k_0}\right) Z
\le C Y^{3/4}Z^{3/4}.
$$

$C$ 为三维插值估计常数。若括号内的量在演化中始终不低于 $D>0$，且 $Y(0)\le k_0D^2/(4C^2)$，利用 $Z\ge k_0^2Y$ 即可得到 $Y(t)\le Y(0)e^{-Dk_0^2t}$。这是小初值的充分条件。任意初值的研究需要进一步把方向场响应与 $\boldsymbol\omega\cdot(\boldsymbol\omega\cdot\nabla)\mathbf u$ 联系起来。

### 六、整体能量通量与变黏度反馈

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

对第三节的逐分量扩散方程，记 $\mathcal T_\omega=\int\boldsymbol\omega\cdot S\boldsymbol\omega\,dV$，其中 $S=(\nabla\mathbf u+\nabla\mathbf u^\mathsf T)/2$ 是形变率张量。令 $\nu_j$ 为方向 $j$ 上的界面交换系数，则周期边界下有

$$
\frac12Y'=\mathcal T_\omega-\int\sum_j\nu_j W_j\,dV,\qquad
W_j=\partial_j\mathbf u\cdot\partial_j(-\nabla^2\mathbf u),\qquad
\nu_j=\nu_{\max}\frac{1-d_j}{1+d_j}.
$$

平均黏度相同的两种分布也可给出不同的涡量演化。以第五节初值、$k_0=1$ 为例，取各向同性的 $\nu_\pm(y)=\bar\nu\pm\epsilon\cos y$，两者均在允许区间内。符号积分给出 $\tfrac12Y'_\pm(0)=2\pi^3A^2(A-12\bar\nu\mp3\epsilon)$。在 $A=12\bar\nu$ 时，黏度的空间分布就可以改变初始增长的符号。

周期不可压缩条件还给出 $\mathcal T_\omega=-4\int\lambda_1\lambda_2\lambda_3\,dV$，其中 $\lambda_1\ge\lambda_2\ge\lambda_3$ 是 $S$ 的三个特征值。净拉伸的正贡献来自 $\lambda_2>0$ 的区域。令 $B=\|\max(\lambda_2,0)\|_2$、$\nu_0>0$ 为各方向黏度的共同下界，$G_\nu=\max_j\|\nabla\nu_j\|_\infty$。用 $\mathcal T_\omega\le C B Y^{1/4}Z^{3/4}$ 和逐分量扩散的积分估计，有

$$
\frac12Y'+\frac{\nu_0}{2}Z
\le\left(\frac{C B^4}{\nu_0^3}+\frac{G_\nu^2}{\nu_0}\right)Y .
$$

上式给出有限时间内控制 $Y$ 的充分条件。总动能耗散直接控制的是 $B^2$ 的时间积分；任意初值需要更强的拉伸估计。

### 七、方向压应力与空腔阈值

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

### 八、表层张力与空腔反馈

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

自然单位下 $[\sigma_s]=\mathrm{GeV}^3$、$[\kappa]=\mathrm{GeV}$，故 $\sigma_s\kappa$ 与压应力同为 $\mathrm{GeV}^4$。以下从场应力计算平界面张力，并给出相对论薄壁与液体的能量交换条件。

### 九、真空端、标量场与表层张力

在局部正则实标量模型中，先把其他场固定，取曲率系数 $F(\phi)=M_*^2-\xi_\phi\phi^2>0$、$\xi_\phi>0$。在近似均匀的弱场背景上，非相对论探针感受到张量引力及稳定标量交换。后者给出非负修正，并在 $F_\phi=0$ 时消失。故 $G_{\rm loc}\ge1/(8\pi M_*^2)$，在 $\phi=0$ 达到下限。本节沿用旧的引力强度线性归一化 $a_G=G_{\rm loc}/G_{\rm ref}$，用 $K_G=[1+(a_G/a_{G,K})^{n_G}]^{-1}$ 表示该定标下的有界曲线。$a_{G,K}$、$n_G$ 是该曲线的参数。代入得到

$$
a_{G,\min}=\frac1{8\pi M_*^2G_{\rm ref}},\qquad
K_{G,\max}=\frac1{1+(a_{G,\min}/a_{G,K})^{n_G}}.
$$

在标量交换可忽略的定标尺度上，局域匹配给出 $\phi^2(K_G)=(M_*^2/\xi_\phi)[1-a_{G,\min}/a_G(K_G)]$。这是一条局域弱场匹配。它把旧定标中的引力强度下界对应到 $K_{G,\max}$。在同一弱场条件下，若改用第一节的候选读出 $G(a)=c^2\gamma_{g,0}K(a)$，取 $c=\hbar=1$，同一个引力强度下界会换算成 $K(a)\ge [8\pi M_*^2\gamma_{g,0}]^{-1}$。此换算要求两处的局域引力强度已经匹配。

泡内取真空 $\phi=0$，液体侧标量值为 $\phi_\ell>0$。若 $V(0)$ 已包含泡内真空能密度，泡内压力为 $p_{\rm vac}=-V(0)$。在局域平直、静态平界面的标量近似下，取 $n$ 为沿法向的坐标。正则实标量的应力为

$$
p_N=\tfrac12(\partial_n\phi)^2-V,\qquad
p_T=-\tfrac12(\partial_n\phi)^2-V,\qquad
\sigma_s=\int(p_N-p_T)\,dn=\int(\partial_n\phi)^2\,dn .
$$

为计算共存界面的张力，取两端势能相同且都为极小值的最低阶候选势 $V(\phi)-V(0)=\lambda\phi^2(\phi_\ell-\phi)^2/2$，$\lambda>0$。静态法向应力守恒给出 $\partial_n\phi=\sqrt{\lambda}\,\phi(\phi_\ell-\phi)$。定义特征厚度 $L_s=(\sqrt{\lambda}\phi_\ell)^{-1}$，则

$$
\boxed{\sigma_s=\frac{\phi_\ell^2}{6L_s}
=\frac{M_*^2}{6\xi_\phi L_s}
\left[1-\frac{a_{G,\min}}{a_G(K_{G,\ell})}\right]} .
$$

第二个等号采用上述局域匹配。张力的数值还需要界面厚度或势的尺度。相共存势用于计算薄壁张力；若膨胀由两相真空能差驱动，以下将该张力作为薄壁近似的输入。

### 十、相对论薄壁运动与守恒接口

本节取 $c=1$。壁相对观测者沿法向以 $v=\dot R$ 运动，$\gamma_v=(1-v^2)^{-1/2}$。由正则标量壁的局域洛伦兹变换，法向观测厚度为 $L_{\rm obs}=L_s/\gamma_v$，单位面积的壁能为 $\gamma_v\sigma_s$。张力积分中的 $L_s$ 是壁静止系的厚度。

在平直时空、球形薄壁、张力取常数并忽略外部阻力的近似下，体积真空能差 $\Delta\varepsilon>0$ 驱动膨胀，总能量为

$$
E=4\pi R^2\sigma_s\gamma_v-\frac{4\pi}{3}R^3\Delta\varepsilon .
$$

取总能量为零且起初静止，得 $R_0=3\sigma_s/\Delta\varepsilon$，以及

$$
R(t)=\sqrt{R_0^2+t^2},\qquad
v=\frac{t}{R},\qquad
\gamma_v=\frac{R}{R_0},\qquad
L_{\rm obs}=L_s\frac{R_0}{R}.
$$

这条解的初始半径由零总能量条件选出。静态压力平衡半径由第八节的压差平衡给出。沿这条解，观测厚度随 $R^{-1}$ 缩小，单位面积壁能随 $R$ 增长。

对移动界面，穿过壁的场法向动量通量为

$$
T_\phi^{rr}-vT_\phi^{0r}
=\tfrac12(\partial_t\phi)^2+\tfrac12(\partial_r\phi)^2
+v\,\partial_t\phi\,\partial_r\phi-V(\phi).
$$

壁仅沿法向平移时，代入 $\partial_t\phi=-v\partial_r\phi$，上式化为静止系中的 $p_N$。球形薄壁与液体相接、液体无穿壁质量流且壁无独立热通量时，设 $q_\ell$ 为液体侧总法向压应力，则

$$
p_{\rm vac}-q_\ell=\sigma_s\left(\gamma_v^3\ddot R+\frac{2\gamma_v}{R}\right).
$$

记面积 $A_{\rm 壁}=4\pi R^2$。壁能变化率为 $A_{\rm 壁}(p_{\rm vac}-q_\ell)\dot R$，液体收到的功率为 $A_{\rm 壁}q_\ell\dot R$，真空能变化率为 $-A_{\rm 壁}p_{\rm vac}\dot R$。三项之和为零。液体收到的界面功计入其整体能量，随体相通量更新 $K$ 和黏度。

### 十一、压缩比例与保体积薄层

先取球对称同比压缩，初始半径 $R_0$、均匀初始超额能量密度 $\varepsilon_0$、初始向内速度 $H_{{\rm 压},0} R_0$，其中 $H_{{\rm 压},0}$ 为初始同比压缩率。若壳内能量守恒，且其真空反推加速度至少为 $\gamma_{\min}\Delta E/R^2$，其中 $\Delta E=4\pi\varepsilon_0R_0^3/3$，则单位惯性质量的做功满足

$$
\tfrac12 H_{{\rm 压},0}^2R_0^2
\ge \gamma_{\min}\Delta E\left(\frac1R-\frac1{R_0}\right),\qquad
\boxed{\frac{R}{R_0}\ge
\left(1+\frac{3H_{{\rm 压},0}^2}{8\pi\gamma_{\min}\varepsilon_0}\right)^{-1}} .
$$

上式给出与初始尺寸无关的最小压缩比例。在同比径向流中，法向速度梯度 $|v|/R$ 因此有上界。保体积变形还允许一个方向变薄、其他方向变长，需要分别计算法向能量运输。

设薄椭球半轴为 $(b,b,h)$，保体积条件为 $b^2h$ 恒定。取均匀超额能量密度 $\varepsilon$，按反平方核逐截面积分，短轴端点的反推大小在 $h/b\to0$ 时为

$$
g_\perp=
2\pi\gamma_g\varepsilon h\int_{-1}^{1}
\left[1-\frac{h(1-u)}
{\sqrt{h^2(1-u)^2+b^2(1-u^2)}}\right]du
\ \sim\ 4\pi\gamma_g\varepsilon h .
$$

这里取反推朝外，积分给出反平方核的幅值。保体积变形若维持各层整体能量及参考值，第二节的能量比可以保持不变，故 $K(h)$ 无须随几何变薄而下降。沿第九节的旧线性定标，$K_G\to0^+$ 时 $a_G\sim a_{G,K}K_G^{-1/n_G}$。若源能量密度保持有限正值且 $\gamma_g\propto a_G$，$K_G(h)\sim h^p$ 给出的法向做功在 $p\ge2n_G$ 时发散。这个判据使用旧线性定标。

### 十二、能量外流给出的短层做功判据

以下沿用第九节的旧线性定标，考虑参与反推的能量随流层变薄而流出。本节的 $h$ 表示两端之间的全厚度，与第十一节的半厚度相差常数因子 $2$。设 $\mathcal E$ 为所跟踪的能量密度，总能量守恒，$\mathbf J$ 为相对流体的能量通量。不可压缩条件给出 $D_t\mathcal E=-\nabla\cdot\mathbf J$。若另假设 $K_G$ 与 $\mathcal E$ 按固定能量密度定标成正比，压薄速率 $s_h=-D_t\ln h>0$，则下降速率与流出的关系为

$$
\frac{D_t\ln K_G}{D_t\ln h}=\frac{\nabla\cdot\mathbf J}{\mathcal E\,s_h}.
$$

取保体积对称薄层，两面各以速度 $v<c$ 向内收缩。假定侧边净相对通量为零、两端能量密度等于层内平均值，并且参与反推的能量在两端以速度 $c$ 单向流出。每一端相对移动边界的流出通量为 $(c+v)\mathcal E$。由于 $D_t h=-2v$，在这个外流极限内有

$$
\frac{d\ln K_G}{d\ln h}=1+\frac{c}{v}\ge2,\qquad
K_G(h)\le K_G(h_0)\left(\frac{h}{h_0}\right)^2 .
$$

这时第十一节法向反推里的源密度也要随 $K_G$ 一起更新。若 $\varepsilon\propto K_G$ 且 $\gamma_g\propto a_G(K_G)$，薄层极限给出 $g_\perp\sim hK_G^{1-1/n_G}$。对于 $K_G\sim h^p$，在 $0<n_G<1$ 下，压到 $h=0$ 的单位质量做功发散的条件为

$$
\boxed{p\left(\frac1{n_G}-1\right)\ge2.}
$$

因此在该外流模型下，$0<n_G\le\tfrac12$ 时，已得的平方下降界足以使做功屏障发散。若 $n_G=\tfrac12$ 且取 $K_G\propto h^2$ 的边界情形，发散是对数型。对于更大的 $n_G$，需要按上式核对实际外流速率。有限单位质量做功的过程在满足这些条件的薄层中达不到零厚度。

这个结果是条件性的。需要从三维场方程验证薄层两端的向外通量、侧边通量及源能量与 $K_G$ 的对应关系，同时核对 $K_G\to0$ 附近弱场反推的适用范围。现行候选读出采用 $\gamma_g(a)=\gamma_{g,0}K(a)$，其薄层做功需用该关系和相应源密度重新计算。球形压缩界、球形薄壁解和上述外流极限均有各自的假设。三维 NS 的公开爆破构造见第十三节。

### 十三、薄层判据核对与原题的拉伸估计

原题的常黏度拉伸估计见 [B 项的短时间上界](#常黏度的短时间拉伸上界)。

#### 现行场强读出下的薄层做功

第十一节的均匀源薄椭球近似给出 $g_\perp\sim 4\pi\gamma_g\varepsilon h$，其中 $h$ 为半厚度。若端点的反推幅值就是候选读出中的测点加速度，且全过程适用弱场近似，则代入 $a=g_\perp/g_{\rm ref}$、$\gamma_g(a)=\gamma_{g,0}K(a)$ 得

$$
\frac{a(h)}{K(a(h))}
\sim \frac{4\pi\gamma_{g,0}}{g_{\rm ref}}\,h\,\varepsilon(h),
\qquad G(a)=c^2\gamma_g(a).
$$

反推源 $\varepsilon$ 是扣除背景后的超额能量密度。第十二节的 $\mathcal E$ 是通量方程追踪的能量密度。取 $\varepsilon=\mathcal E$ 要求两处跟踪相同能量成分、采用相同背景扣除，且层平均值适用于均匀源近似。热内能、动能和可能储存的弹性能及其他势能分项扣背景，层内转化只改变各项分配，净外流才从层内总量扣除。若在保体积阶段源密度有界，由 $0<K<1$ 得 $g_\perp=O(h)$，这部分单位质量反推做功在零厚度端可积。第十二节的发散判据仍适用于它写明的旧定标和外流假设。[主仓局域候选读出](model-symbols.md#场强与相对强度的换算)

#### 单相薄层的条件厚度下界

第七节中，若沿途维持 $q_{\min}\ge p_{\rm cav}(K)$ 且 $\nu>0$，由不可压缩的 $\lambda_1+\lambda_2+\lambda_3=0$ 得

$$
-\mathbf n\cdot S\mathbf n
\le -\lambda_3\le 2\lambda_1
\le \frac{p_{\rm abs}-p_{\rm cav}(K)}{\rho\nu}.
$$

对称薄层的两个随流端点若沿法向靠近，单位距离的收缩率等于两端之间法向压缩率的线平均。设 $F(t)$ 为上式右端沿该线段的上界，则 $h(T)\ge h(0)\exp[-\int_0^T F(t)\,dt]$。故在单相条件持续成立的区间内，只要 $F$ 在有限时间内可积，薄层厚度就有严格正下界。第六节孤立两层、初始内能相等且 $\chi_0>0$ 的精确解，在固定交换尺度下给出 $\nu(t)\ge\nu(0)>0$。若压力余量也有上界 $M$，可取 $F(t)=M/(\rho\nu(t))$。写 $y(t)=\sqrt{1+(\chi_0^{-2}-1)e^{-2t/\tau}}$，即 $\nu(t)=\nu_{\max}/y(t)$，则

$$
\int_0^T F(t)\,dt
=\frac{M}{\rho\nu_{\max}}\left[
T+\tau\left(y(0)-y(T)+\ln\frac{1+y(T)}{1+y(0)}\right)
\right]
\le \frac{MT}{\rho\nu(0)}.
$$

由此得 $h(T)\ge h(0)\exp[-MT/(\rho\nu(0))]$。三维多方向交换下的黏度下界及单相条件的持续时间仍需验证。

第七节的周期算例还给出了压强作用方向的直接检验。沿 $x=y=z$ 的单位对角线法向，写 $q=kx=ky=kz$，则法向速度梯度为 $Ak(\cos q-\sin q)$，绝对压强的法向二阶导数为 $2\rho A^2k^2\sin(2q)$。在 $q=\pi/3$ 与 $q=2\pi/3$ 处，速度梯度均为负，压强的二阶导数却分别为正和负。压强对相邻点的加速度差因而分别加强和抵抗夹逼。第七节的高波数结果也允许光滑初值触及候选空腔阈值。该阈值是单相模型的适用条件。

### 变黏度界面交换的失黏检验

单独考虑第六节的封闭界面交换。假定有限个等质量层、每层至多 $N$ 个邻层、$\ell,\tau>0$ 固定，且沿用非负内能零点，满足 $U_i=T_i+H_i$、$H_i\ge0$、$U_i(0)>0$。在这个交换律中，耗散热分给两侧，每层收到的热量非负，所以 $T_i\le U_i$ 保持成立。由 $0\le\chi_{ij}\le1$，

$$
\dot U_i=-\sum_{j\sim i}\frac{\chi_{ij}}{\tau}(T_i-T_j)
\ge -\frac N\tau U_i.
$$

总整体能量守恒，故有

$$
U_i(t)\ge U_i(0)e^{-Nt/\tau},
\qquad
\nu_{ij}(t)=\frac{\ell^2}{\tau}\frac{\min(U_i,U_j)}{\max(U_i,U_j)}
\ge
\frac{\ell^2}{\tau}\frac{\min_i U_i(0)}{\sum_i U_i(0)}e^{-Nt/\tau}>0 .
$$

当 $U_i>U_j$ 时，该界面自身对 $d_{ij}'$ 的贡献为 $2\chi_{ij}(T_j-T_i)/[\tau(U_i+U_j)]$。若高总能量的一侧动能较小，界面交换确实会暂时拉大 $d_{ij}$。但有限个流层仅靠这条内部交换律，不能在有限时间把 $d$ 推到 $1$。若各层初始内能都有正下界，逐层内能不减还给出一个与时间无关的黏度下界。上述结论依赖固定交换尺度，不能直接控制三维连续极限。连续方程中的黏度空间梯度及涡量积分缺口仍在。

速度端直接用第十五节的 $D_t K_v=n_KK_v(1-K_v)D_t\ln v$，其中 $D_t v$ 由变黏度动量方程给出。场端则有 $D_t K(a)=-n_KK(a)[1-K(a)]D_t\ln a$。交换律给出了 $U_i$ 的演化和界面黏度，但没有给出方向场负载 $a$ 的演化，或它如何从同一三维源能量分布读出。将两个读出直接设成相等会额外要求 $a v=a_K v_*$。因此仍缺场负载的动力学匹配。
