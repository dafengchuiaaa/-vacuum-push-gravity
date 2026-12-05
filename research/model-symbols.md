# 物理公式与统一符号总表

[原始引力式](#弱场引力定标) · [$K(a)$ 与储能密度](#有界剩余强度与密度峰) · [背景膨胀与总能量密度](#背景膨胀与共动能量账) · [哈勃张力的计算入口](#哈勃张力的计算入口)

[距离与似然](#距离声学尺度与拟合) · [结构增长](#线性结构增长) · [局域黑洞](#球对称黑洞临界面) · [中子星强场](#中子星强场支线) · [待验证猜想](#待验证的能量交换与边界猜想) · [符号与单位](#符号单位与原稿对照) · [历史模型附录](#附录历史模型与文献对照)

## 弱场引力定标

**先用能量密度算引力。** 在静态弱场中，从局域总能量密度扣除均匀背景，就得到源的超额能量密度。每条射线的能量柱密度 $\Sigma_E$ 使来自该方向的单位质量推力减弱 $\gamma_g\Sigma_E$。各方向的均匀背景推力相消，剩余贡献相加得到引力加速度。

$$
\begin{aligned}
\delta\varepsilon(\mathbf y)&=\varepsilon_{\rm tot}(\mathbf y)-\varepsilon_{\rm vac},\\
\Sigma_E(\mathbf x,\hat{\mathbf n})&=\int_0^\infty \delta\varepsilon(\mathbf x+s\hat{\mathbf n})\,ds,\qquad
\Delta E=\int_{\rm source}\delta\varepsilon\,d^3y,\\
\mathbf g_{\rm lin}(\mathbf x)&=\gamma_g\int\delta\varepsilon(\mathbf y)
\frac{\mathbf y-\mathbf x}{|\mathbf y-\mathbf x|^3}\,d^3y\\
&=\frac{G}{c^2}\int\delta\varepsilon(\mathbf y)
\frac{\mathbf y-\mathbf x}{|\mathbf y-\mathbf x|^3}\,d^3y .
\end{aligned}
$$

对近似点源，距离 $r$ 从源中心量起，加速度朝向源。普通砝码的超额能量主要是静质量能 $\Delta E\simeq Mc^2$，因此可用扭秤的 $GM/r^2$ 定标：

$$
|\mathbf g|\simeq\frac{\gamma_g\Delta E}{r^2}
=\frac{G\Delta E}{c^2r^2},\qquad
G=\gamma_g c^2,\qquad \gamma_g\simeq7.43\times10^{-28}\ {\rm m/kg}\quad\text{（今天）}.
$$

$G=\gamma_g c^2$ 是同一历元的系数换算。考虑时间演化时，写作 $G(a)=c^2\gamma_g(a)$。指数衰减律及真空密度比例假设见[历史附录](#视线指数衰减与双圆盘)。[能量推力原始推导](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/4b65e9c/README.md#1-由总能量分布计算净推力)

## 有界剩余强度与密度峰

**$K$ 是空间剩余强度系数。** 它没有单位，取值范围为 $0\le K\le1$。相同额外驱动下，$K$ 越大，空间越难被推动。$a$ 是宇宙尺度因子，今天 $a=1$，且 $a=(1+z)^{-1}$。拟合曲线的 $a_K$ 满足 $K(a_K)=1/2$，$n_K>0$ 控制变化快慢。

$$
\begin{gathered}
\int_{1/2}^{K}\frac{du}{u(1-u)}=\ln\frac{K}{1-K},\qquad
\frac{K}{1-K}=\left(\frac{a_K}{a}\right)^{n_K},\qquad K(a)=\frac{1}{1+(a/a_K)^{n_K}},\\
z_K=a_K^{-1}-1,\qquad x_K=\ln a_K,\qquad
K(\lambda a_K)+K(a_K/\lambda)=1\quad(\lambda>0).
\end{gathered}
$$

**再算储能密度。** 同一共动区域的物理体积 $V=V_0a^3$，自由态储能为 $U$，实际储能密度为 $\varepsilon_X=U/V$（J/m³）。储能拟合采用 $\eta_X=d\ln U/d\ln V=2K$ 作为刻度。单独守恒时 $p_X=-2K\varepsilon_X$。取 $x=\ln a$，

$$
\begin{gathered}
\frac{d\ln\varepsilon_X}{d\ln a}=3(2K-1),\qquad
\frac{\varepsilon_X(a)}{\varepsilon_{X,0}}=
\left[\frac{\cosh(n_Kx_K/2)}{\cosh(n_K(x-x_K)/2)}\right]^{6/n_K}.
\end{gathered}
$$

由此可查今天的密度与峰值的比例。密度峰在 $a_K$，对应红移 $z_K$，峰顶有 $d\eta_X/d\ln(1+z)=n_K/2$。同一个密度解也可以用峰值密度来写：

$$
\varepsilon_X(a)=\varepsilon_X(a_K)
\left(\frac{a_K}{a}\right)^3[2(1-K(a))]^{6/n_K},\qquad
\varepsilon_{X,0}=\varepsilon_X(a_K)a_K^3[2(1-K(1))]^{6/n_K}.
$$

以原 DES-Dovekie 参数为例，$K(1)=0.4241$，今天的储能密度为峰值的 $0.9226$ 倍。用这条曲线计算 J/m³ 的密度时，直接用已给定的 $\varepsilon_{X,0}$，也可以用已给定的 $\varepsilon_X(a_K)$。这两个写法描述同一条曲线。[储能刻度、密度解与参数](2026-12-06-bounded-k.md)

## 背景膨胀与共动能量账

点表示对共动固有时间 $t$ 求导，下标 $0$ 表示今天，$x=\ln a$。$U_{\max}$ 是同一共动区域的储能容量上限。

**总能量密度取模型给出的总量。** $\varepsilon_{\rm tot}$ 表示该方程所包含的全部能量密度，$\varepsilon_X$ 专指上节的自由态储能密度。模型若直接给出 $\varepsilon_{\rm tot}(a)$，就用这一总量计算，各组成只记一次。局域引力式里的 $\delta\varepsilon$ 是源相对于均匀背景多出的能量密度。

$$
\begin{gathered}
a=(1+z)^{-1},\quad H=\dot a/a,\quad E=H/H_0,\quad
\mathcal A_{\rm bg}=\ddot a/a=\dot H+H^2,\quad q=-1-d\ln H/dx,\\
V=V_0a^3,\quad \dot V=3HV,\quad U=\varepsilon_X V,\quad
M_X=U/c^2,\quad 0\le\varepsilon_X\le U_{\max}/V,\quad U/\dot V=\varepsilon_X/(3H),\\
\eta_X=\frac{d\ln U}{d\ln V},\quad \alpha_X=\frac{d\ln\varepsilon_X}{d\ln V}=\eta_X-1 .
\end{gathered}
$$

转折红移 $z_{\rm acc}$ 由 $q(z_{\rm acc})=0$ 求得。固定体积注能时，响应比值为 $(\Delta U/V)/\Delta\mathcal A_{\rm loc}$，其中局部相对加速度 $\mathcal A_{\rm loc}=\ddot L/L$，$L$ 为局部距离。此比值以 kg/m 计。

**标准 GR 背景对照与既有拟合的计算式。** 这一组方程采用恒定 $G$。$\rho_i$ 是质量密度或质量当量密度，$\varepsilon_i=\rho_i c^2$ 是能量密度。下式总量包含所有引力源，真空项只计一次，曲率项独立列出。

$$
\begin{gathered}
\rho_{\rm crit}=\frac{3H^2}{8\pi G},\qquad \varepsilon_{\rm crit}=\rho_{\rm crit}c^2,\qquad
\Omega_i(a)=\frac{\varepsilon_i(a)}{\varepsilon_{\rm crit}(a)},\qquad
E^2(a)=\sum_i\frac{\varepsilon_i(a)}{\varepsilon_{\rm crit,0}}+\Omega_{k,0}a^{-2},\\
\mathcal A_{\rm bg}=-\frac{4\pi G}{3c^2}(\varepsilon_{\rm tot}+3p_{\rm tot}),\qquad
\dot\varepsilon_{\rm tot}+3H(\varepsilon_{\rm tot}+p_{\rm tot})=0,\\
\varepsilon_m=\varepsilon_{m,0}a^{-3},\quad \varepsilon_r=\varepsilon_{r,0}a^{-4},\quad
p_\Lambda=-\varepsilon_\Lambda,\quad
\varepsilon_\Lambda=\frac{\Lambda c^4}{8\pi G},\quad
\mathcal A_\Lambda=\frac{\Lambda c^2}{3}=\Omega_{\Lambda,0}H_0^2 .
\end{gathered}
$$

以上物质和辐射的独立幂律用于标准背景对照，各自遵循单独守恒。$\Omega_{k,0}<0$ 对应正空间曲率。共用拟合表的 $X$ 列若用于常数 $\Lambda$ 行，该行的 $\Omega_{X,0}$ 即 $\Omega_{\Lambda,0}$。

**单独守恒的均匀储能。** 向外的背景贡献要求 $\varepsilon_X+3p_X<0$。

$$
\dot U=-p_X\dot V,\qquad p_X=-\eta_X\varepsilon_X,\qquad
w_X=p_X/\varepsilon_X=-\eta_X=-1-\alpha_X,\qquad d\ln\varepsilon_X/dx=-3(1+w_X).
$$

平直时上面的密度方程写为

$$
H^2(a)=\frac{8\pi G}{3c^2}\varepsilon_{\rm tot}(a).
$$

这是均匀宇宙的 GR 背景方程。原始引力能量积分用于局域弱场。中间的联系由背景动力学给出。局域换算 $G(a)=c^2\gamma_g(a)$ 保留同一历元的引力响应。[GR 背景与共动能量账](2026-12-04-space-field.md)

## 哈勃张力的计算入口

| 要算的量 | 计算式 | 代入时采用的量 |
|---|---|---|
| 今天的哈勃常数 | $H_0=H(1)$。用平直 GR 背景时，$H_0=\sqrt{8\pi G_0\varepsilon_{\rm tot}(1)/(3c^2)}$ | 今天实测的 $G_0$、该背景今天的总能量密度 |
| 模型的拖曳声视界 | $r_d=\displaystyle\int_{z_d}^{\infty}c_s(z)/H(z)\,dz$ | 同一模型的早期膨胀率、声速和拖曳红移 |
| 两个红移的膨胀率比 | $H(z_2)/H(z_1)=(D_H/r_d)(z_1)/(D_H/r_d)(z_2)$ | 同一套径向 BAO 数据，共同的 $r_d$ 在比值里约掉 |

**核对今天的绝对量。** 常数 $\Lambda$ 对照里，$\varepsilon_\Lambda=\Lambda c^4/(8\pi G)$。原记录的 $\varepsilon_\Lambda\simeq5.69\times10^{-10}\ {\rm J/m^3}$ 与 $\Omega_{\Lambda,0}=0.62506$ 来自同一次含 SH0ES 标定的拟合。两者相除得到当时的临界能量密度约 $9.10\times10^{-10}\ {\rm J/m^3}$，代回得到约 $73.43\ {\rm km\,s^{-1}\,Mpc^{-1}}$。这一步复核原拟合的换算。[原定标记录](2026-12-04-handoff.md#已算到哪里)

**仓库既有拟合。** DES-Dovekie 储能背景的 $H_0=67.57\ {\rm km\,s^{-1}\,Mpc^{-1}}$ 与 $r_d=147.075\ {\rm Mpc}$ 来自同一套采用标准早期刻度的拟合。用项目模型自己计算声学标尺时，按上表用该模型的早期 $H(z)$、$c_s(z)$ 和 $z_d$ 积分。[第 1 题的既有结果](2026-12-06-nine-questions.md#第一题的数值结果)

## 距离、声学尺度与拟合


**距离与回望时间。** 视线共动距离 $D_C=(c/H_0)I$，其中 $I(z)=\int_0^z dz'/E(z')$。平直时 $D_M=D_C$；$\Omega_{k,0}>0$ 时 $S_k=\sinh$，$\Omega_{k,0}<0$ 时 $S_k=\sin$。

$$
\begin{gathered}
D_H(z)=c/H(z),\quad
D_M(z)=\frac{c}{H_0}\frac{S_k(\sqrt{|\Omega_{k,0}|}\,I)}{\sqrt{|\Omega_{k,0}|}}\quad(\Omega_{k,0}\ne0),\\
D_A=D_M/(1+z),\quad D_L=(1+z)D_M,\quad D_V=(zD_M^2D_H)^{1/3},\quad
\mu_{\rm SN}=5\log_{10}(D_L/{\rm Mpc})+25,\quad
t_{\rm LB}(z)=\int_0^z\frac{dz'}{(1+z')H(z')} .
\end{gathered}
$$

哈勃半径用 $R_H=c/H$，数值等于径向 BAO 用的哈勃距离 $D_H$。Pantheon+ 非标定超新星用 $D_L=(1+z_{\rm HEL})D_M(z_{\rm HD})$，造父星标定条目改用标定距离。BAO 使用 $D_M/r_d$、$D_H/r_d$、$D_V/r_d$。两个红移间的体积增长率之比为

$$
\frac{\dot V(z_{\rm late})}{\dot V(z_{\rm early})}=
\frac{(D_H/r_d)(z_{\rm early})}{(D_H/r_d)(z_{\rm late})}
\left(\frac{1+z_{\rm early}}{1+z_{\rm late}}\right)^3 .
$$

**标准早期声学刻度。** $c_s$ 为光子—重子流体声速。$r_s(z)$ 为声视界，$r_d$ 取拖曳红移 $z_d$，CMB 角尺度取复合红移 $z_{\rm rec}$。

$$
\begin{gathered}
r_s(z)=\int_z^\infty\frac{c_s(z')}{H(z')}\,dz',\quad r_d=r_s(z_d),\qquad
h=\frac{H_0}{100\ {\rm km\,s^{-1}\,Mpc^{-1}}},\quad \omega_i=\Omega_{i,0}h^2,\\
R_{\rm CMB}=\sqrt{\Omega_{m,0}}\,H_0D_M(z_{\rm rec})/c,\quad
\ell_A=\pi D_M(z_{\rm rec})/r_s(z_{\rm rec}),\quad \omega_b=\Omega_{b,0}h^2 .
\end{gathered}
$$

**似然与对比。** 残差向量 $\Delta\mathbf d$、协方差 $\mathbf C$ 给出 $\chi^2=\Delta\mathbf d^{\mathsf T}\mathbf C^{-1}\Delta\mathbf d$。令 $\mathbf C=\mathbf L\mathbf L^{\mathsf T}$，对超新星共同零点用 $\mathbf u=\mathbf L^{-1}\Delta\mathbf d$、$\mathbf v=\mathbf L^{-1}\mathbf 1$ 后，剖面 $\chi^2=\mathbf u^{\mathsf T}\mathbf u-(\mathbf u^{\mathsf T}\mathbf v)^2/(\mathbf v^{\mathsf T}\mathbf v)$。忽略数据集间交叉协方差时总 $\chi^2$ 为分项和，$\Delta\chi^2=\chi^2_{\rm model}-\chi^2_{\rm ref}$。超新星与 BAO 的共用参数代价为 $\chi^2_{\rm joint,min}-\chi^2_{\rm SN,min}-\chi^2_{\rm BAO,min}$。独立高斯近似下，两项哈勃率估计之差以 $|H_{0,1}-H_{0,2}|/\sqrt{\sigma_{H_0,1}^2+\sigma_{H_0,2}^2}$ 换算为合并标准差。

[Hogg 距离定义](https://arxiv.org/abs/astro-ph/9905116) · [Planck 距离先验](https://arxiv.org/abs/1808.05724) · [本仓库的拟合口径](2026-12-05-relaxation.md) · [哈勃常数比较](2026-12-06-nine-questions.md)

## 线性结构增长


恒定 $G$、无压单流体、亚视界且储能平滑时，$D$ 为线性增长因子，撇号是 $d/dx$。$\sigma_8$ 是半径 $8h^{-1}\mathrm{Mpc}$ 的球形平滑尺度上线性物质涨落的均方根。

$$
D''+(2+d\ln H/dx)D'=\tfrac32\Omega_m(a)D,\quad f=D'/D,\quad
\sigma_8(a)=\sigma_{8,\rm ini}\frac{D(a)}{D(a_{\rm ini})},\quad
f\sigma_8=f(a)\sigma_8(a),\quad S_8=\sigma_{8,0}\sqrt{\Omega_{m,0}/0.3}.
$$

记录中的相对增长比较以相同 $D=D'=a$ 和同一初始振幅起步。[有界曲线增长](2026-12-06-bounded-k.md#平滑储能近似下的增长)

## 球对称黑洞临界面


**球面与光束。** $R$ 是面积半径，$M_{\rm MS}$ 是球内总 Misner–Sharp 质量，$\tau$ 为球壳固有时间，$\ell$ 为径向固有距离。

$$
\mathcal C=\frac{2GM_{\rm MS}}{c^2R},\qquad v_R=\frac{dR}{d\tau},\qquad
B_R=\frac{\partial R}{\partial\ell},\qquad B_R^2=1+v_R^2/c^2-\mathcal C .
$$

在 $B_R>0$ 的区域，未来向外及向内的两束光的面积变化符号分别由 $v_R+cB_R$、$v_R-cB_R$ 决定。$\mathcal C=1$ 时 $cB_R=|v_R|$，其中 $v_R<0$ 对应外向临界而内向仍收缩。恒定 $G$ 时 $d\ln\mathcal C/d\tau=d\ln M_{\rm MS}/d\tau-d\ln R/d\tau$。沿球对称边缘面有 $R_{\rm h}=2GM_{\rm MS,h}/c^2$。[球壳检验及其范围](2026-12-05-relaxation.md)

**Schwarzschild 尺度换算。** 取 $R=2GM/c^2$、辅助几何体积 $V_{\rm geom}=4\pi R^3/3$。

$$
\frac{d(Mc^2)}{dR}=\frac{c^4}{2G},\quad
\varepsilon_{\rm BH,inc}=\frac{d(Mc^2)}{dV_{\rm geom}}=\frac{c^4}{8\pi GR^2},\quad
\frac{Mc^2}{V_{\rm geom}}=3\varepsilon_{\rm BH,inc},\quad
\varepsilon_{\rm BH,inc}(R_H)=\varepsilon_{\rm crit}/3 .
$$

因此 $\varepsilon_\Lambda/\varepsilon_{\rm BH,inc}(R_H)=3\Omega_\Lambda(a)$。也可代入年龄尺度 $R=ct_0$ 或由目标微商反解 $R=c^2/\sqrt{8\pi G\varepsilon_{\rm BH,inc}}$。若另取 $R\propto a$，则尺度量按 $a^{-2}$ 演化，解释为单独守恒流体时对应 $w_X=-1/3$。此计算给出临界能量的体积微商。[尺度比较和前提](2026-12-04-handoff.md)

## 中子星强场支线


**v2.2 有质量 DEF。** 自然单位 $c=\hbar=1$，度规号差为 $(-,+,+,+)$。$g_{\mu\nu}$ 是爱因斯坦表象度规，$\tilde g_{\mu\nu}$ 是物理度规，$g$ 是前者的行列式。$\mathcal R$ 为 Ricci 标量，$G_*$ 为裸引力耦合，$\psi$ 泛指物质场。

$$
\begin{aligned}
S={}&\frac{1}{16\pi G_*}\int d^4x\,\sqrt{-g}
\left[\mathcal R-2\Lambda-2g^{\mu\nu}\partial_\mu\chi\,\partial_\nu\chi-2m_\chi^2\chi^2\right]+S_{\rm matter}[\psi,\tilde g_{\mu\nu}],\\
\tilde g_{\mu\nu}={}&\mathcal A^2(\chi)g_{\mu\nu},\quad
\mathcal A(\chi)=e^{\beta_s\chi^2/2},\quad \chi_\infty=0,\quad
\Box_g\chi=(m_\chi^2-4\pi G_*\beta_s T_*)\chi,\\
T_*={}&\mathcal A^4(-\tilde\varepsilon+3\tilde p),\quad
\tilde R=\mathcal A(\chi_s)R_E,\quad
\bar\lambda_\chi=\hbar/(m_\chi c),\quad \nu_{\rm th}=m_\chi c^2/(2\pi\hbar).
\end{aligned}
$$

$\chi$ 是标量场，$\chi_s$ 是表面场值，$m_\chi$ 为标量质量，$\beta_s$ 为物质耦合，$T_*$ 为爱因斯坦表象物质应力张量迹。$\tilde\varepsilon,\tilde p$ 为物理表象能量密度、压强，$R_E,\tilde R$ 为两表象的恒星半径。均匀零场分支上 $\mathcal A(0)=1$、$\mathcal A'(0)=0$，弱场一阶 $\Phi=\Psi$ 且张量波速 $c_T=c$；最后两项为恢复单位后的约化康普顿长度和传播频率阈值。[强场算例及观测约束](../README.md)

## 待验证的能量交换与边界猜想

若能量净流入该区域，区域方程右侧增加对应的功率 $QV$。首页另列的交换模型以 $Q>0$ 表示能量从暗能量流向冷暗物质，有 $\dot\varepsilon_c+3H\varepsilon_c=Q$、$\dot\varepsilon_{\rm DE}+3H(1+w_{\rm DE})\varepsilon_{\rm DE}=-Q$。束缚相猜想给出 $U_{\rm bound}=N_bE_b$、$\varepsilon_{\rm bound}=U_{\rm bound}/V$；若单元数 $N_b$ 与单元能量 $E_b$ 恒定，则 $\varepsilon_{\rm bound}\propto a^{-3}$。[空间场与能量账](2026-12-04-space-field.md) · [暗成分交换模型](../README.md)

**球形薄界面猜想。** $A_{\rm surf}=4\pi R^2$、$dW=\sigma_{\rm surf}\,dA_{\rm surf}$，故 $dW/dV_{\rm geom}=2\sigma_{\rm surf}/R$。准静态压平衡满足 $(p_{\rm in}-p_{\rm out})R_{\rm crit}=2\sigma_{\rm surf}$。$\sigma_{\rm surf}$ 是界面张力，$\sigma_{\rm crit}$ 是构想中成洞前的临界压缩载荷。[薄界面和定标条件](2026-12-04-space-field.md)

## 符号、单位与原稿对照

公认物理量采用宇宙学、引力与观测常用写法。项目自定义量统一按下表及所在公式的定义使用。旧记号保留供查档。外部数据字段继续沿用发布名称。[历史模型专用符号](#附录专用符号)

| 统一符号 | 定义与单位 | 旧稿查档 |
|---|---|---|
| $a,z,t,H,H_0,E,q$ | 尺度因子、红移、宇宙时、哈勃率、今天的哈勃常数、无量纲哈勃率、减速参数。$H$ 的量纲为 s⁻¹，常以 km/s/Mpc 报告 | 弱场原稿用 $E$ 表示源能量，现为 $\Delta E$ |
| $G,c,\Lambda$ | 牛顿引力常数（m³/kg/s²）、光速（m/s）、宇宙学常数（m⁻²） | $\Lambda_0$ 原指常数 $\Lambda$；讨论变 $G$ 时 $G_0$ 专指今天 |
| $\varepsilon_i,\rho_i,p_i,w_i$ | 能量密度（J/m³）、质量密度或质量当量密度（kg/m³）、压强（Pa）、状态方程参数 | $\epsilon,\varepsilon,u$ 曾混用；能量交换式的 $\rho$ 原指能量密度 |
| $\varepsilon_{\rm tot},\delta\varepsilon,\Delta E$ | 总能量密度、弱场中高于均匀背景的能量密度（J/m³）、源的超额总能量（J） | 弱场原稿用 $u_{\rm tot},\delta u,E$ |
| $\varepsilon_X,U,U_{\max},V,M_X$ | 储能密度（J/m³）、实际储能和容量（J）、同一共动区域的物理体积（m³）、储能质量当量（kg） | $\varepsilon,\epsilon,\varepsilon_{\rm 自由},m$ |
| $\varepsilon_{\rm vac},\varepsilon_\Lambda$ | 局部推力假设的背景真空能密度、GR 常数项的等效能量密度（J/m³） | $u_0$；两者相等需要额外引力化条件 |
| $\Omega_i(a),\Omega_{i,0},\omega_i,h$ | 历元密度占比、当前占比、物理密度参数、无量纲哈勃常数 | $\Omega_m,\Omega_{m0},\Omega_{X0},\Omega_k$ 在拟合表常写作今值 |
| $\mathcal A_{\rm bg},\mathcal A_{\rm loc},\mathcal A_\Lambda$ | 平均净相对加速度、局部相对加速度、宇宙学常数贡献（均为 s⁻²） | $A,A_{\rm net},k_0$ |
| $K,\eta_X,\alpha_X,a_K,z_K,n_K$ | 有界剩余强度、储能和密度的对数体积斜率、半强度尺度及红移、有界演化指数 | $K,r,\alpha,a_*,z_*,n$；固定体积注能试验曾用 $K$ 表示有量纲响应比值 |
| $\sigma_{\rm drive},\sigma_{\rm surf},\sigma_{\rm crit}$ | 体积驱动系数（J/m³）、界面张力（J/m²）、临界压缩载荷（Pa） | 张力曾用 $\gamma$，与引力响应各有独立定义 |
| $\mathbf g,\gamma_g$ | 局部引力加速度（m/s²）、引力响应（m/kg） | $\mathbf a,\gamma$ |
| $D_C,D_M,D_A,D_L,D_H,D_V,r_d,r_s,R_H$ | 视线、横向、角直径、光度、哈勃、体积平均距离、拖曳声视界、声视界、物理哈勃半径（常用 Mpc） | $D_H$ 用于 BAO，$R_H$ 用于物理哈勃半径，均为 $c/H$ |
| $R_{\rm CMB},\ell_A,\omega_b$ | CMB 距离移位参数、声学多极尺度、重子物理密度参数 | 距离先验原写 $R$；球面计算的 $R$ 是面积半径 |
| $D,f,\sigma_8,S_8$ | 线性增长因子、对数增长率、聚集振幅、按物质密度缩放的聚集振幅 | $D$ 在旧稿另有其他含义 |
| $R,R_{\rm h},\mathcal C,M_{\rm MS},v_R,B_R,V_{\rm geom},\varepsilon_{\rm BH,inc}$ | 面积半径及边缘面半径（m）、紧致度、球内质量（kg）、径向速度（m/s）、径向导数、几何体积（m³）、临界能量微商（J/m³） | 球壳原用 $R,R_h,C,M,v,B$；能量微商原为 $\varepsilon_{\rm 尺度}$ |
| $\mathcal R,\mathcal A$ | Ricci 标量、共形因子 | $R,A$ |

[PDG 天体物理常数与参数](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-astrophysical-constants.pdf) · [Planck 2018 参数论文](https://doi.org/10.1051/0004-6361/201833910)

## 附录：历史模型与文献对照

这里保留旧模型的公式、数值记录和适用条件。归档、弃用、搁置及文献对照分别标在各节开头。

[常数与载荷弛豫](#驱动与弛豫) · [自由峰位](#自由峰位储能) · [体积增长幂律](#体积增长幂律) · [动态推力与方案 A](#动态推力与方案-a) · [指数衰减与双圆盘](#视线指数衰减与双圆盘) · [附录专用符号](#附录专用符号)

### 自由峰位储能

**历史拟合对照。** $g_{\rm pk}$ 和 $b_{\rm pk}$ 分别为零点偏移与对数红移斜率。若 $b_{\rm pk}>0$，则

$$
\eta_X(z)=1-g_{\rm pk}+b_{\rm pk}\ln(1+z),\qquad
\frac{\varepsilon_X(a)}{\varepsilon_{X,0}}=e^{-3g_{\rm pk}x-\tfrac32 b_{\rm pk}x^2},\qquad z_{\rm pk}=e^{g_{\rm pk}/b_{\rm pk}}-1 .
$$

[峰位和减速转加速结果](2026-12-05-storage-peak.md)

### 恒定密度斜率与无暗物质试算

**历史试算。** 常数 $\alpha_X$ 给出 $\varepsilon_X/\varepsilon_{X,0}=a^{3\alpha_X}$、$w_X=-1-\alpha_X$。无独立冷暗物质的距离退化算例取 $E^2=0.05a^{-3}+\Omega_{k,0}a^{-2}+\Omega_{X,0}a^{3\alpha_X}$、$\Omega_{k,0}=1-0.05-\Omega_{X,0}$。[数值记录](2026-12-04-space-field.md)

### 体积增长幂律

**历史拟合对照。** $n_{\dot V}$ 为沿背景的拟合指数，$n_{\rm resp}$ 为同驱动条件下的储能响应指数。$F_\sigma$ 是未定的驱动张力依赖函数。

$$
\begin{gathered}
x_V=\dot V/\dot V_0=a^3E,\quad U/U_0=x_V^{n_{\dot V}},\quad
\varepsilon_X/\varepsilon_{X,0}=a^{3(n_{\dot V}-1)}E^{n_{\dot V}},\\
E^2=\Omega_{m,0}a^{-3}+\Omega_{k,0}a^{-2}+\Omega_{X,0}a^{3(n_{\dot V}-1)}E^{n_{\dot V}},\quad E(1)=1,\\
-q=\frac{-\Omega_m(a)+(2n_{\dot V}-1)\Omega_X(a)}{2-n_{\dot V}\Omega_X(a)},\qquad
\frac{U}{U_0}=x_V^{n_{\rm resp}}\frac{F_\sigma(\sigma_{\rm drive})}{F_\sigma(\sigma_{\rm drive,0})},\qquad
\frac{d\ln U}{d\ln x_V}=n_{\rm resp}+\frac{d\ln F_\sigma}{d\ln x_V}.
\end{gathered}
$$

[幂律拟合记录](2026-12-05-background-fit.md)

### 驱动与弛豫

**已归档。** 常数弛豫和物质载荷弛豫均保留作历史数值及算法对照。有界储能主线采用前文的储能刻度。

常数模型取 $\Gamma_{\rm eff}=\Gamma$，载荷模型取 $\Gamma_{\rm eff}=\Gamma_0 f_{\rm load}$。载荷分母只含储能与按 $a^{-3}$ 稀释的物质，$\Omega_X(a)$ 则以全临界密度归一化。$\Theta=3H$ 是背景膨胀标量。

$$
\begin{gathered}
\dot U=\sigma_{\rm drive}\dot V-\Gamma_{\rm eff}U,\quad
\dot\varepsilon_X+(3H+\Gamma_{\rm eff})\varepsilon_X=3H\sigma_{\rm drive},\\
p_X=-\sigma_{\rm drive}+\Gamma_{\rm eff}\varepsilon_X/\Theta,\qquad
f_{\rm load}=\frac{\varepsilon_X}{\varepsilon_X+\rho_m c^2},\\
y=\varepsilon_X/\varepsilon_{\rm crit,0},\quad s=\sigma_{\rm drive}/\varepsilon_{\rm crit,0},\quad
\gamma_{\rm rel}=\Gamma/(3H_0),\quad dy/dx=3s-3(1+\gamma_{\rm rel}/E)y .
\end{gathered}
$$

上式归一化常数模型的无辐射背景有 $E^2=\Omega_{m,0}a^{-3}+\Omega_{k,0}a^{-2}+y$、早期有限分支 $y\to s$，去除 $H\gg\Gamma$ 时的近似齐次分量 $C_Xa^{-3}$。恒定 $\Gamma$ 时的弛豫时间为 $\Gamma^{-1}$，累积贡献乘 $e^{-\Gamma\Delta t}$。从红移 $2.33$ 到今天的密度降幅为 $\delta_X=1-\varepsilon_X(z=0)/\varepsilon_X(z=2.33)$。

[历史拟合、换样本与常数弛豫增长对照](2026-12-05-relaxation.md)

### 单参数解冻与 Mirage

**文献对照。** Linder 对照使用 $1+w_X(a)=(1+w_{X,0})a^3[3/(1+2a^3)]^{2/3}$、$w_{X,0}\ge-1$。Mirage 的文献定义为 $w_X(a)=w_{X,0}+w_a(1-a)$、$w_a=-3.66(1+w_{X,0})$。两者的密度由流体守恒式求出。[常数、载荷和解冻记录](2026-12-05-relaxation.md) · [Mirage 定义](https://doi.org/10.1103/PhysRevD.111.023532)

### 动态推力与方案 A

**动态推力已停止推进。** 独立守恒密度正比于 $H^2$ 的写法，在平直、无辐射、无压物质单独守恒下给出 $E^2=a^{-3}$。该独立守恒写法已在上述假设下排除。直接向加速度方程加项的历史模型已搁置，归档公式为

$$
\mathcal A_{\rm bg}=-4\pi G\rho_m/3+\mathcal A_{\rm push,0}E^2,\quad
\beta_{\rm push}=\mathcal A_{\rm push,0}/H_0^2,\quad
C_m=\frac{\Omega_{m,0}}{1+2\beta_{\rm push}},\quad
E^2=C_m a^{-3}+(1-C_m)a^{-2(1-\beta_{\rm push})}.
$$

方案 A 已归档，近期才开启的主张已放弃，较早饱和仍与原拟合相容。计算取平直距离几何，积分齐次项 $C_{\rm push}/a^2$ 为零，半幅红移 $z_{\rm on}=a_{\rm on}^{-1}-1$。

$$
\begin{gathered}
\mathcal A_{\rm push}(a)=\frac{\mathcal A_{\rm push,\infty}}{1+(a_{\rm on}/a)^{3n_{\rm on}}},\quad
F_{\rm push}=2a^{-2}\int_0^a a'\mathcal A_{\rm push}(a')\,da',\\
H^2=H_0^2\Omega_{m,0}a^{-3}+F_{\rm push},\qquad w_{\rm push}=-(1+2\mathcal A_{\rm push}/F_{\rm push})/3 .
\end{gathered}
$$

[动态推力与方案 A 的数值记录](../README.md)

### 视线指数衰减与双圆盘

**指数衰减律已弃用。** $\hat{\mathbf n}$ 从探测器指向源，$s$ 是局部射线距离，$d\Omega$ 是立体角微元，$d^3y=s^2ds\,d\Omega$。$a_{\rm dir}$ 是单位惯性质量、单位立体角的方向推力，向量指向 $-\hat{\mathbf n}$。

$$
\begin{gathered}
\Sigma_E(\mathbf x,\hat{\mathbf n})=\int_0^\infty\delta\varepsilon(\mathbf x+s\hat{\mathbf n})\,ds,\quad
\Sigma_m=\Sigma_E/c^2,\quad \kappa_m=\kappa_Ec^2,\\
da_{\rm dir}/d\Sigma_E=-\kappa_Ea_{\rm dir},\quad
a_{\rm dir}=a_{\rm dir,0}e^{-\kappa_E\Sigma_E}=a_{\rm dir,0}e^{-\kappa_m\Sigma_m},\\
\mathbf g=a_{\rm dir,0}\int_{4\pi}(1-e^{-\kappa_m\Sigma_m})\hat{\mathbf n}\,d\Omega,\quad
\gamma_g=a_{\rm dir,0}\kappa_E,\quad G=a_{\rm dir,0}\kappa_m .
\end{gathered}
$$

减弱量的二阶展开为 $a_{\rm dir,0}-a_{\rm dir}=\gamma_g\Sigma_E-q_{\rm sh}\Sigma_E^2+O(a_{\rm dir,0}(\kappa_E\Sigma_E)^3)$，其中 $q_{\rm sh}=a_{\rm dir,0}\kappa_E^2/2$，故 $\kappa_E=2q_{\rm sh}/\gamma_g$、$a_{\rm dir,0}=\gamma_g^2/(2q_{\rm sh})$。若另假设 $a_{\rm dir,0}=b_{\rm vac}\varepsilon_{\rm vac}$，则 $\varepsilon_{\rm vac}=\gamma_g/(b_{\rm vac}\kappa_E)$。再令此真空能以 GR 常数项引力化，得到 $\Lambda=8\pi\gamma_g^2/(c^2b_{\rm vac}\kappa_E)$。这一步尚无独立定标，具体指数衰减律已弃用。[原始推导](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/4b65e9c/README.md)

**两源四状态。** $\Sigma_{m,1}$、$\Sigma_{m,2}$ 是两源沿同一方向的质量柱密度，$\Sigma_{m,b}$ 是固定背景。$g_z$ 是朝源实验轴的分量。

$$
\begin{aligned}
\Delta g_z&=g_{11,z}-g_{10,z}-g_{01,z}+g_{00,z}\\
&=-a_{\rm dir,0}\int_{4\pi}e^{-\kappa_m\Sigma_{m,b}}
(1-e^{-\kappa_m\Sigma_{m,1}})(1-e^{-\kappa_m\Sigma_{m,2}})
(\hat{\mathbf n}\cdot\hat{\mathbf z})\,d\Omega\\
&\simeq-G\kappa_m\int_{4\pi}\Sigma_{m,1}\Sigma_{m,2}(\hat{\mathbf n}\cdot\hat{\mathbf z})\,d\Omega .
\end{aligned}
$$

**圆盘几何与线性加速度。** 盘 $i$ 的半径、厚度、轴向中心距、质量密度分别为 $R_i,t_i,d_i,\rho_i$，近远端 $d_{i,\pm}=d_i\pm t_i/2$。令 $\mu=\cos\theta$、$\theta_*=\min_i\arctan(R_i/d_i)$。

$$
\begin{gathered}
M_i=\pi R_i^2t_i\rho_i,\quad
\Sigma_{\perp,i}=\rho_i t_i,\quad
\Sigma_{m,i}^{\rm thin}=\Sigma_{\perp,i}/\cos\theta,\quad
\Delta g_z^{\rm thin}\simeq-2\pi G\kappa_m\Sigma_{\perp,1}\Sigma_{\perp,2}\ln(\sec\theta_*),\\
L_i(\mu)=\max\left[0,\min\left(\frac{d_{i,+}}{\mu},\frac{R_i}{\sqrt{1-\mu^2}}\right)-\frac{d_{i,-}}{\mu}\right],\qquad
\Sigma_{m,i}(\mu)=\rho_i L_i(\mu),\\
g_{i,\rm lin}=2\pi G\rho_i\left[t_i+\sqrt{d_{i,-}^2+R_i^2}-\sqrt{d_{i,+}^2+R_i^2}\right].
\end{gathered}
$$

脚本以 $\mu=d_{i,\pm}/\sqrt{d_{i,\pm}^2+R_i^2}$ 分割积分区间，在 $\Sigma_{m,b}=0$ 下计算精确交叉项的幅值。两盘均在正轴方向时，由 $1-e^{-x}\le\min(1,x)$ 得 $|\Delta g_z|\le G\int\min(\Sigma_{m,1},\Sigma_{m,2})(\hat{\mathbf n}\cdot\hat{\mathbf z})\,d\Omega\le g_{\rm far,lin}$。日食类比用 $d\mathbf g_\odot=G\Sigma_{m,\odot}\hat{\mathbf n}\,d\Omega$、$d\mathbf g_{\rm cross}\simeq-\kappa_m\Sigma_{m,\rm Moon}d\mathbf g_\odot$。在原实验响应和潮汐处理可移用的条件下，$\kappa_m\lesssim2.6\times10^{-16}\ \mathrm{m^2/kg}$、$\kappa_E\lesssim2.9\times10^{-33}\ \mathrm{m^2/J}$、$|\Delta g_z|\lesssim1.23\times10^{-22}\ \mathrm{m/s^2}$。[弱场、日食与双盘记录](../weak-field-superposition.md) · [脚本](../dual_disk.py) · [信号曲线](../dual-disk-constraints.svg)

### v2.3 标量–高斯–博内

**已搁置。** 自然单位下 $m_{\rm eff}^2=m_\chi^2+\xi\mathcal R-\alpha_{\rm GB}\mathcal G$。$\xi$ 是 Ricci 耦合，$\alpha_{\rm GB}$ 是 GB 耦合，$\mathcal G$ 是 GB 不变量。近 de Sitter 取 $\mathcal R\simeq12H^2$、$\mathcal G\simeq24H^4$；平直辐射主导有 $\mathcal G=-24H^4$。忽略宇宙学背景的 Schwarzschild 无质量极限给出线性起点 $\sqrt{\alpha_{\rm GB,crit}}\simeq0.852\,GM/c^2$。[参数限制与适用前提](../README.md)

### v3.0 环境屏蔽

**已搁置此标准屏蔽与近期百分比级变引力的组合。** Jordan 表象用 $F_{\rm J}=1-s_{\rm J}a^{n_{\rm J}}$，$s_{\rm J}$ 和 $n_{\rm J}$ 分别是振幅和形状指数。$\mathcal A=F_{\rm J}^{-1/2}$ 为共形因子，$G/F_{\rm J}$ 为背景有效引力耦合。在归档的环境屏蔽条件下，$|\Delta\ln\mathcal A|\lesssim10^{-6}$ 对应 $|\Delta G/G|\lesssim2\times10^{-6}$ 的典型量级。[拟合与适用条件](../README.md)

### 附录专用符号

| 统一符号 | 定义与单位 | 旧稿查档 |
|---|---|---|
| $\mathcal A_{\rm push},F_{\rm push},a_{\rm on},z_{\rm on},n_{\rm on}$ | 历史动态推力贡献和积分项（s⁻²）、方案 A 的半幅尺度及红移、开启指数 | $k,F,a_*,z_*,n$ |
| $n_{\dot V},n_{\rm resp},g_{\rm pk},b_{\rm pk},z_{\rm pk}$ | 背景幂指数、固定驱动下的响应指数、自由峰位的偏移和斜率、自由峰位 | 幂律原用 $n,m$，自由峰位原用 $g,b$ |
| $\Gamma,\Gamma_0,\Gamma_{\rm eff},\gamma_{\rm rel},f_{\rm load},\Theta$ | 常数弛豫率、载荷率尺度、有效率（s⁻¹）、无量纲率、储能载荷比例、膨胀标量（s⁻¹） | 载荷 $F$ 改为 $f_{\rm load}$。今天有效率为 $\Gamma_0 f_{\rm load}(0)$ |
| $a_{\rm dir},a_{\rm dir,0},b_{\rm vac}$ | 方向推力和其背景值（单位惯性质量、单位立体角）、背景推力与能量密度的比例（m²/kg） | $A,A_0,b$ |
| $\Sigma_E,\Sigma_m,\Sigma_\perp,\kappa_E,\kappa_m,\Delta g_z$ | 能量柱密度（J/m²）、质量柱密度和薄盘面密度（kg/m²）、衰减系数（m²/J 及 m²/kg）、四状态轴向交叉加速度（m/s²） | $\Sigma,C,\sigma_i,\kappa,h,D_z$ |
| $\delta_X$ | 指定红移间的储能密度降幅 | $D$ |
| $\mathcal G,F_{\rm J}$ | GB 不变量、Jordan 引力调制 | Jordan 引力调制曾写作 $F$ |
