# 空间推力模型的量子领域研究

能量吸引，空间排斥。$a$ 是归一化场强，$\gamma_g(a)$ 是同一场强的有量纲写法，$K$ 是场的密度系数。沿用 $G(a)=c^2\gamma_g(a)$，以下把既有量子公式写成场强与能量的形式。宇宙尺度因子另记作 $s$。[符号与单位](model-symbols.md)

## 一、薛定谔–牛顿方程

### 原式与能量式

设 $\Psi(\mathbf r,t)$ 是粒子在位置 $\mathbf r$、时刻 $t$ 的波函数，$m$ 是粒子质量，$c$ 是光速，$E_0=mc^2$ 是粒子静能。文献原式的 $G$ 是牛顿引力常数。能量式沿用本研究的 $G(a)=c^2\gamma_g(a)$。$a$ 是归一到 $0$–$1$ 的无量纲场强，$\gamma_g(a)$ 是有量纲场强，$K$ 是场的无量纲密度系数。这一式没有单独的 $K$ 项。

$$
I(\mathbf r,t)=\int_{\mathbb R^3}
\frac{|\Psi(\mathbf r',t)|^2}{|\mathbf r-\mathbf r'|}\,d^3\mathbf r'.
\tag{1.1}
$$

$\mathbf r'$ 是积分中的源位置，$\mathbb R^3$ 表示整个三维空间，分母是两点间距离，$d^3\mathbf r'$ 是源位置处的体积微元。以国际单位制计，位置和距离用米，体积微元用立方米。

$$
\begin{aligned}
i\hbar\,\frac{\partial\Psi}{\partial t}
&=\left[-\frac{\hbar^2}{2m}\nabla^2-Gm^2I\right]\Psi
&&\text{（文献原式）},\\[3pt]
i\hbar\,\frac{\partial\Psi}{\partial t}
&=\left[-\frac{\hbar^2c^2}{2E_0}\nabla^2
-\frac{\gamma_g(a)E_0^2}{c^2}I\right]\Psi
&&\text{（能量式）}.
\end{aligned}
\tag{1.2}
$$

$i$ 是虚数单位，$\hbar$ 是约化普朗克常数，单位为焦耳·秒。右边的方括号把动能和自引力势能合在一起作用于波函数。动能项对波函数求导，自引力项把该处的势能乘上波函数。系数下方用来写说明的横向大括号只是标注。[薛定谔–牛顿方程的基础，第（1）式](https://arxiv.org/html/1407.4370#S1)

### 动能、概率密度与自引力

**动能项。** 系数里的 $1/2$ 来自非相对论动能，即动量平方除以两倍质量。每个方向的量子动量算符是沿该方向求导再乘 $-i\hbar$，平方带出 $-\hbar^2$。三个方向的二阶导数相加就是拉普拉斯算符 $\nabla^2$。质量在分母，用 $1/m=c^2/E_0$ 换写，因此动能系数的分子多出一个 $c^2$。以国际单位制计，$m$ 用千克，$c$ 用米每秒，$E_0$ 用焦耳。两种写法的动能系数单位均为焦耳·米平方，二阶空间微分带入每平方米的因子，作用结果的单位是焦耳乘波函数的单位。

**从概率到静能密度。** $|\Psi|^2$ 是位置概率密度，单位是每立方米，全空间积分为 $1$，所以波函数的单位是 $\mathrm{m^{-3/2}}$。同一概率分布乘 $m$ 得到质量密度，乘 $E_0$ 得到静能密度，后者的单位为焦耳每立方米，全空间积分为 $E_0$。式（1.1）只含概率密度，积分 $I$ 的单位是每米。把源端的 $E_0$ 放进积分后，分子就是静能密度。

**自引力项。** 以无穷远处为引力势零点，每一小份正的源质量都产生负的引力势。越靠近源，势能越低，力指向源。这是本式里的「能量吸引」。空间排斥沿用模型背景表述，式（1.2）只显式写出吸引自作用。源端的质量乘概率密度，受作用端的质量把单位质量的引力势换成势能，两个质量因子分别来自这两个位置。

$$
G(a)m^2=(c^2\gamma_g(a))\left(\frac{E_0}{c^2}\right)
\left(\frac{E_0}{c^2}\right)=\frac{\gamma_g(a)E_0^2}{c^2}.
\tag{1.3}
$$

两个质量各带来分母的一个 $c^2$，引力强度的换写带来分子的一个 $c^2$，约去后分母剩下一个 $c^2$。$G$ 的单位为 $\mathrm{m^3\,kg^{-1}\,s^{-2}}$，$\gamma_g$ 的单位为 $\mathrm{m\,kg^{-1}}$。两种自引力系数的单位都是焦耳·米，乘 $I$ 后得到焦耳。方程使用当前位置的完整势能。计算整个分布的总自引力能时才乘 $1/2$，以免重复计算同一对位置。

能量式在同一时刻用一个 $\gamma_g(a)$ 计算波包内的自作用。若 $a$ 随时间演化，引力系数也随之演化。当前的波函数密度产生势，势再参与波函数的演化。这里给出的是确定性自作用，随机坍缩需要额外动力学。[源密度与自作用](https://arxiv.org/html/1407.4370#S2)

### 普朗克常数与普朗克长度的写法

普通普朗克常数 $h$ 和约化普朗克常数 $\hbar$ 只差一个 $2\pi$。每秒的周期数记为频率 $f$，每秒的相位弧度数记为角频率 $\omega$。相同的能量 $E$ 满足 $E=hf=\hbar\omega$，而 $\omega=2\pi f$，所以 $\hbar=h/(2\pi)$。时间求导带出的是角频率，因此方程左边用 $\hbar$。若用 $h$ 写，左边换成 $i(h/2\pi)\,\partial\Psi/\partial t$，动能项中的 $\hbar^2$ 对应换成 $h^2/(4\pi^2)$。

$\ell_{\rm P}(a)$ 是普朗克长度，单位是米。按[本页第四节](#四普朗克长度)的定义，$\ell_{\rm P}^2(a)=\hbar\gamma_g(a)/c$，故 $\hbar=c\ell_{\rm P}^2(a)/\gamma_g(a)$。代入能量式得

$$
i\frac{c\ell_{\rm P}^2(a)}{\gamma_g(a)}\,\frac{\partial\Psi}{\partial t}
=\left[-\frac{c^4\ell_{\rm P}^4(a)}{2E_0\gamma_g^2(a)}\nabla^2
-\frac{\gamma_g(a)E_0^2}{c^2}I\right]\Psi .
\tag{1.4}
$$

左边换入一次 $\hbar$，动能系数换入两次。动能分子的 $c^4$ 中，一个 $c^2$ 来自质量换成静能，另一个 $c^2$ 来自 $\hbar^2$ 的换写。沿用固定的 $\hbar$ 与 $c$ 时，场强越大，普朗克长度越大，按场强的平方根变化。此时 $\ell_{\rm P}^2(a)/\gamma_g(a)$ 恒定。要独立求出 $\hbar$，需要独立定标普朗克长度。

### 把倒三角直接算出来

$\nabla^2\Psi$ 表示沿三个直角坐标方向 $x,y,z$ 分别对波函数求两次导数，再相加。它的值随波包形状改变，所以通用方程保留这个算符。给定某一时刻的波包后，可以直接算出它在这一刻的值。

例如取波包在这一时刻为球对称高斯。$r=|\mathbf r|$ 是到波包中心的距离，$\sigma$ 是位置概率分布在任一坐标方向上的标准差。$A$ 是归一化常数，在三个空间方向上求导时是常数。

$$
\begin{aligned}
\Psi(\mathbf r)&=A\exp\left(-\frac{r^2}{4\sigma^2}\right),
\qquad A=(2\pi\sigma^2)^{-3/4},\\
\frac{\partial^2\Psi}{\partial x^2}
&=\left(\frac{x^2}{4\sigma^4}-\frac{1}{2\sigma^2}\right)\Psi,\\
\nabla^2\Psi&=\left(\frac{r^2}{4\sigma^4}-\frac{3}{2\sigma^2}\right)\Psi .
\end{aligned}
\tag{1.5}
$$

因此当时的动能项可以直接写成

$$
\frac{\hbar^2c^2}{2E_0}
\left(\frac{3}{2\sigma^2}-\frac{r^2}{4\sigma^4}\right)\Psi .
\tag{1.6}
$$

在静能、场强和波包形状相同的条件下，如果把波包的各方向宽度减半，平均动能增至四倍，自引力势能的绝对值增至两倍。动能随宽度的平方倒数变化，自引力势能随宽度的倒数变化。波包越窄，维持这种集中所需的动能上升得越快。在同样宽度和场强下，静能越大，自引力越强，自由展宽越慢。

### 把全式化成演化速率

全式同除以 $\hbar$ 后，左边只剩波函数的时间导数。

$
i\frac{\partial\Psi}{\partial t}
=-\frac{\hbar c^2}{2E_0}\nabla^2\Psi
-\frac{\gamma_g(a)E_0^2}{\hbar c^2}I(\mathbf r,t)\Psi .
\tag{1.7}
$

动能和自引力势能除以 $\hbar$ 后，都以每秒为单位，表示对相位演化速率的贡献。若从式（1.4）出发，除掉的是同一个量 $c\ell_{\rm P}^2(a)/\gamma_g(a)$。式（1.7）的动能系数里 $\hbar$ 在分子，自引力系数里 $\hbar$ 在分母，两项之间不能约分。

$I$ 是式（1.1）的简写。对每一小块源体积，把粒子出现在其中的概率除以它到计算位置的距离，再把所有小块的贡献相加。距离越近，同样大小的一份概率贡献越大。乘上原能量式的系数 $-\gamma_g(a)E_0^2/c^2$，才得到该位置的自引力势能。波函数决定静能怎样分布，静能分布决定势能，势能又参与波函数的演化。

## 二、惠勒–德威特方程

### 方程在说什么

联合量子态给每套「空间形状＋物质分布」一个振幅。几何微分、空间曲率、真空能量和物质能量这四项作用在同一个量子态上，结果加起来为零。

### 量纲怎么读

这里数的是**能量密度**。在光速和约化普朗克常数都取 1 的自然单位里，一段长度用 GeV⁻¹ 表示，一份体积用 GeV⁻³ 表示。能量除以体积，就是 GeV⁴。

- **几何微分项。** 取空间坐标有长度单位、度规分量无量纲的约定。对某位置的度规做一次泛函微分，会带入一个反体积，因为总变化要对各处的体积积分来求。做两次就是 GeV⁶。再乘有量纲场强（GeV⁻²），得到 GeV⁴。
- **空间曲率项。** 曲率的量纲是长度平方的倒数，即 GeV²。再乘场强的倒数（GeV²），得到 GeV⁴。
- **真空能量项和物质项。** 两者已经按能量密度写出，都是 GeV⁴。度规给出的体积因子在上述坐标约定下无量纲。

四项的量纲相同，因此可以在同一个局部约束里相加。

### 场强写法

沿用 $G(a)=c^2\gamma_g(a)$。文献原式取 $c=1$，因此用 $G(a)=\gamma_g(a)$ 替换几何约束里的 $G$，先保留 $\hbar$。

**式（2.1）**

```math
\left[\begin{aligned}
&-16\pi\hbar^2\gamma_g(a)\,\mathscr G_{ijkl}
  \frac{\delta^2}{\delta h_{ij}\delta h_{kl}}\\[3pt]
&-\frac{\sqrt h}{16\pi\gamma_g(a)}
  \left({}^{(3)}R-2\Lambda\right)\\[3pt]
&+\hat{\mathcal H}_{\rm matter}
\end{aligned}\right]\Psi=0 .
```

$h_{ij}$ 是三维空间度规，$h=\det(h_{ij})$，三维空间标量曲率写作 ${}^{(3)}R$，$\mathscr G_{ijkl}$ 是德威特超度规，$\Lambda$ 是原式的宇宙学常数，$\hat{\mathcal H}_{\rm matter}$ 是物质场的哈密顿量密度算符。$\Psi$ 是空间几何和物质场的联合量子态。[原方程及单位约定，第（1）式](https://arxiv.org/pdf/gr-qc/9409014#page=3)

### 能量写法

在式（2.1）中再取 $\hbar=1$。按原式的 $\Lambda$ 项定义等效真空能量密度 $\varepsilon_\Lambda(a)$，并用非约化普朗克能量 $E_{\rm P}(a)$ 换写场强。

**式（2.2）**

```math
\begin{gathered}
\varepsilon_\Lambda(a)=\frac{\Lambda}{8\pi\gamma_g(a)},\\[3pt]
E_{\rm P}^2(a)=\frac{1}{\gamma_g(a)}
\qquad(c=\hbar=1).
\end{gathered}
```

**式（2.3）**

```math
\left[\begin{aligned}
&-\frac{16\pi}{E_{\rm P}^2(a)}\mathscr G_{ijkl}
   \frac{\delta^2}{\delta h_{ij}\delta h_{kl}}\\[3pt]
&-\frac{E_{\rm P}^2(a)}{16\pi}\sqrt h\,{}^{(3)}R\\[3pt]
&+\sqrt h\,\varepsilon_\Lambda(a)+\hat{\mathcal H}_{\rm matter}
\end{aligned}\right]\Psi=0 .
```

几何二阶微分项乘 $\gamma_g(a)$，空间曲率项乘 $1/\gamma_g(a)$。拆开式（2.1）中曲率括号后，$-2\Lambda$ 与括号外的负号相乘，得到正的 $\sqrt h\,\varepsilon_\Lambda(a)$。若物质项已包含同一份真空能量，应只计一次。

式（2.1）和式（2.3）把场强明确写进引力系数，几何微分仍只对三维空间度规作用。若把 $a$ 也作为量子态的独立变量，需要由主线作用量确定场强的共轭动量、它与几何动量的耦合及相应的约束项。

### 宇宙学项的能量写法

令 $\varepsilon_{\rm vac}(a)$ 表示真空能量密度。若真空贡献满足压强等于负的能量密度，可把宇宙学项写成场强与真空能量密度的乘积。这里保留光速 $c$。

**式（2.4）**

```math
\begin{aligned}
\Lambda(a)
&=\frac{8\pi G(a)}{c^4}\,\varepsilon_{\rm vac}(a)\\[3pt]
&=\frac{8\pi}{c^2}\,\gamma_g(a)\,\varepsilon_{\rm vac}(a).
\end{aligned}
```

代回场方程，把真空项移到右边。$R_{\mu\nu}$ 是时空里奇张量，$R$ 是四维时空标量曲率，$g_{\mu\nu}$ 是时空度规。$T_{\mu\nu}$ 是尚未计入上式真空贡献的物质应力–能量张量。

**式（2.5）**

```math
\begin{aligned}
R_{\mu\nu}-\frac12 Rg_{\mu\nu}
&=\frac{8\pi\gamma_g(a)}{c^2}\\[-1pt]
&\quad\times\left[T_{\mu\nu}
-\varepsilon_{\rm vac}(a)g_{\mu\nu}\right].
\end{aligned}
```

若场强与真空能量密度的乘积恒定，式（2.4）给出常数 $\Lambda$。若乘积演化，右边带场强系数的总源仍须满足协变守恒。这一步给出宇宙学项的换写，$\varepsilon_{\rm vac}(a)$ 的演化须由主线动力学确定。

## 三、场熵定律（候选）

### 熵与有界场密度

令 $U$ 为内能，$V$ 为物理体积，$a$ 为归一化场强。$\Omega(U,V,a)$ 是在给定宏观条件和边界条件下可区分的微观场状态数。候选定律把熵的系数写成与无量纲场密度 $K(a)$ 成正比，并沿用同一条有界曲线。

**式（3.1）**

```math
\begin{gathered}
S_{\rm 场}=B(a)\ln\Omega(U,V,a),\\[3pt]
B(a)=k_B\frac{K(a)}{K(a_{\rm ref})}.
\end{gathered}
```

**式（3.2）**

```math
K(a)=\frac{1}{1+(a/a_K)^{n_K}}.
```

$a_K$ 是 $K=1/2$ 时的场强，$n_K$ 是曲线指数。$a_{\rm ref}$ 是参考场强，$K(a_{\rm ref})$ 须非零。$k_B$ 是参考定标用的玻尔兹曼常数，$B(a)$ 是随场强变化的候选熵系数。以国际单位制写，两者的单位都为焦耳每开尔文。[现行符号与有界曲线](model-symbols.md) · [热力学核验记录](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/codex/thermal-research/research/thermal-research.md#三有界场密度与候选熵)

### 熵变、温度和压强

对式（3.1）求全微分，在 $a>0$ 时得到

**式（3.3）**

```math
dS_{\rm 场}
=B(a)\,d\ln\Omega
-n_K(1-K)\,S_{\rm 场}\frac{da}{a}.
```

第一项来自状态数变化，第二项来自熵系数沿有界曲线变化。若 $U,V,a$ 可作为独立状态变量，并采用平衡热力学的熵表象，温度 $T$ 和压强 $p$ 分别由固定场强的能量偏导与体积偏导确定。

**式（3.4）**

```math
\begin{aligned}
\frac{1}{T}
&=B(a)\left(\frac{\partial\ln\Omega}{\partial U}\right)_{V,a},\\[3pt]
\frac{p}{T}
&=B(a)\left(\frac{\partial\ln\Omega}{\partial V}\right)_{U,a}.
\end{aligned}
```

两式相除，在温度对应的偏导非零时，公共系数 $B(a)$ 约掉。

**式（3.5）**

```math
p=
\frac{(\partial\ln\Omega/\partial V)_{U,a}}
     {(\partial\ln\Omega/\partial U)_{V,a}}.
```

场强仍可通过微观状态数影响压强。若实际过程约束使 $a$ 随 $U$ 或 $V$ 改变，沿该约束求导时须计入对应的场强变化项。微观状态的计数规则和系数随场强变化的关系仍待检验。黑洞应用还需要给出事件视界及其附近的场状态如何计数。

### 三、贝肯斯坦–霍金黑洞熵

以下是广义相对论的黑洞熵对照。

取视界耦合 $G_{\rm H}=c^2\gamma_{\rm H}$。在贝肯斯坦–霍金面积律适用时，

$$
\frac{S_{\rm BH}}{k_B}
=\frac{cA}{4\hbar\gamma_{\rm H}}
=\frac A4\left(\frac{E_{{\rm P},\rm H}}{\hbar c}\right)^2,\qquad
E_{{\rm P},\rm H}=\sqrt{\frac{\hbar c^3}{\gamma_{\rm H}}}.
$$

若再取 Schwarzschild 的球对称面积关系，设黑洞总质能为 $E=Mc^2$，则 $r_{\rm H}=2\gamma_{\rm H}E/c^2$、$A=4\pi r_{\rm H}^2$，从而

$$
\frac{S_{\rm BH}}{k_B}=4\pi\left(\frac{E}{E_{{\rm P},\rm H}}\right)^2.
$$

候选强场理论的视界面积和熵律须由其作用量确定。[仓库的视界熵条件](2026-12-06-nine-questions.md#第五题德西特量子引力与全息) · [Wald 熵公式](https://arxiv.org/abs/gr-qc/9307038)

## 四、普朗克长度

$$
\ell_{\rm P}(a)=\sqrt{\frac{\hbar\gamma_g(a)}c}
=\frac{\hbar c}{E_{\rm P}(a)},\qquad
E_{\rm P}(a)=\sqrt{\frac{\hbar c^3}{\gamma_g(a)}} .
$$

场强越大，普朗克长度越大，普朗克能量越小。这给出特征尺度。空间是否离散由量子动力学决定。[仓库的普朗克尺度](2026-12-06-nine-questions.md#第七题跨普朗克审查与沼泽地约束)

## 五、霍金辐射温度

继续采用无自转、无电荷的 Schwarzschild 对照。用 $E=Mc^2$ 和 $G_{\rm H}=c^2\gamma_{\rm H}$ 改写 $GM$，得到

$$
T_{\rm H}=\frac{\hbar c^3}{8\pi k_B\gamma_{\rm H}E},
\qquad
k_BT_{\rm H}=\frac{E_{{\rm P},\rm H}^2}{8\pi E}.
$$

在同一视界场强下，温度与总能量成反比。若强场几何改动，温度应由相应视界的表面引力重新确定。[霍金辐射原文](https://doi.org/10.1007/BF02345020)

## 六、引力束缚态与膨胀的能级修正

取超额能量为 $\Delta E$ 的固定点源，轻粒子质量为 $m$。在静态弱场、周围场强近似均匀时，吸引势为 $-m\gamma_g(a)\Delta E/r$。类氢能级和束缚尺度为

$$
E_n=-\frac{m[\gamma_g(a)\Delta E]^2}{2\hbar^2 n^2},
\qquad
b=\frac{\hbar^2}{m\gamma_g(a)\Delta E}.
$$

若均匀背景还给出相对加速度 $\mathcal A r$，对应的局部潮汐势是 $-m\mathcal A r^2/2$。在潮汐项较弱且测量期间近似恒定时，基态的 $\langle r^2\rangle=3b^2$，一阶能级修正为

$$
\Delta E_1=-\frac32m\mathcal A b^2,\qquad
\mathcal A=\frac{\ddot s}{s}.
$$

取纯 $\Lambda$ 背景的 $\mathcal A=\Lambda c^2/3$，可还原其局部潮汐结果。[仓库弱场式](model-symbols.md#弱场引力定标) · [类氢能级](https://ocw.mit.edu/courses/8-04-quantum-physics-i-spring-2016/resources/more-on-the-hydrogen-atom-degeneracies-and-orbits/) · [局部潮汐公式](https://arxiv.org/pdf/0810.2712#page=8)

## 七、膨胀背景上的量子波动

取平直均匀背景上的无质量、最小耦合标量探针。令 $P(s)=\gamma_{g,\rm bg}(s)\varepsilon_{\rm tot}(s)$，即背景场强乘总能量密度，仓库的背景关系为 $H^2=8\pi P/3$。用共形时间 $d\eta=dt/s$，把模式写为 $u_k=s\phi_k$，撇号表示对 $\eta$ 求导。代入 $s''/s=s^2(2H^2+\dot H)$ 后，

$$
u_k''+\left[c^2k^2-\frac{4\pi}{3}s^2
\left(4P+\frac{dP}{d\ln s}\right)\right]u_k=0.
$$

$P$ 恒定时，方括号中的膨胀项为 $-2s^2H^2$。$P\propto s^{-4}$ 时这一项抵消。实际波动谱需要给定 $P(s)$ 和量子初态。[仓库平直背景方程](model-symbols.md#背景膨胀与共动能量账) · [量子模式方程对照](https://csnsdoc.ihep.ac.cn/article/doi/10.1088/1674-1137/44/9/095104)

## 八、萨哈罗夫感生引力的能量尺度

波数积分 $\hbar c\int k\,dk$ 在 SI 中的单位是焦耳每米。曲率项采用与之同量纲的系数 $c^4/(16\pi G)=c^2/(16\pi\gamma_g)$。将紫外截断波数 $k_{\rm UV}$ 写成截断能量 $E_{\rm UV}=\hbar c\,k_{\rm UV}$，则

$$
\hbar c\int_0^{k_{\rm UV}}k\,dk=\frac{E_{\rm UV}^2}{2\hbar c}.
$$

在只保留主导单圈感生项的近似下，用 $C_i$ 记第 $i$ 类场的系数，吸收积分因子、自由度和曲率耦合，得到

$$
\frac{\hbar c^3}{16\pi\gamma_g}
=\frac{E_{\rm P}^2}{16\pi}
\simeq\sum_i C_i E_{{\rm UV},i}^2.
$$

也就是说，感生场强的倒数对应各量子场截断能量平方的加权和。权重和符号依赖场的种类、曲率耦合与所用的正则化。若先用由 $G$ 定义的 $\ell_{\rm P}$ 设定截断，再反求 $G$，这只是在核对尺度。独立定标需要由模型另外给出截断能量和场谱。[单圈感生引力与截断](https://arxiv.org/pdf/gr-qc/0204062#page=7)

## 九、牛顿势的长程量子修正

令 $E_i=m_ic^2$ 为两物体的静能，在局部近似恒定的场强 $\gamma_g(a)$ 下，改写 Bjerrum-Bohr、Donoghue 和 Holstein 给出的低能散射势：

$$
V(r)=-\frac{\gamma_g(a)E_1E_2}{c^2 r}
\left[
1+\frac{3\gamma_g(a)(E_1+E_2)}{rc^2}
+\frac{41}{10\pi}\frac{\hbar\gamma_g(a)}{r^2c}
\right].
$$

括号中的第二项是经典相对论修正，随 $1/r$ 减小。第三项是单圈量子修正，也可写成 $\dfrac{41}{10\pi}[\ell_{\rm P}(a)/r]^2$。这保留了原有效场论的散射势定义和系数。若空间场有额外的传播或相互作用，单圈项须由对应理论重新求出。[原论文式（44）](https://arxiv.org/pdf/hep-th/0211072#page=16)

## 十、卡西米尔能量与引力源

零温、理想平行导体板的间距为 $d$。减去无板真空背景后，板间的能量密度和应力为

$$
\Delta\varepsilon_{\rm Cas}=-\frac{\pi^2\hbar c}{720d^4},\qquad
\Delta\langle T_{\hat\mu\hat\nu}\rangle_{\rm Cas}
=\Delta\varepsilon_{\rm Cas}\,\operatorname{diag}(1,-1,-1,3).
$$

对角分量依次是能量密度、两个平行板面的压强和垂直板面的压强，采用局部正交坐标。真空应力随方向而异。[Brown 和 Maclay 的板间应力](https://doi.org/10.1103/PhysRev.184.1272)

在半经典场方程的线性响应对照中，若局部场强近似固定，则卡西米尔部分对曲率源项的贡献为

$$
\left(\delta\mathcal G_{\hat\mu\hat\nu}\right)_{\rm Cas}
=\frac{8\pi\gamma_g(a)}{c^2}\Delta\langle T_{\hat\mu\hat\nu}\rangle_{\rm Cas}
=-\frac{\pi^3}{90}\frac{\ell_{\rm P}^2(a)}{d^4}
\,\operatorname{diag}(1,-1,-1,3),
$$

其中 $\delta\mathcal G_{\hat\mu\hat\nu}$ 表示相对于背景的爱因斯坦张量扰动。计算整个装置的引力响应还需加入板和支架的能量与应力。板间能量密度随 $d^{-4}$ 变化，积分得到的单位面积能量随 $d^{-3}$ 变化。[完整卡西米尔装置的引力计算](https://doi.org/10.1103/PhysRevD.76.025004)

## 十一、弱场输运与静态极限

### 沿射线传播

源项沿用静态能量账，$\delta\varepsilon=\varepsilon_{\rm tot}-\varepsilon_{\rm vac}$。在局域弱场中，假设源造成的推力减弱以速率 $v$ 沿直线传播。$\hat{\mathbf n}$ 沿传播方向，$\ell$ 为从测点回溯的路径长度。取远端无入射扰动的边界条件，推迟的能量柱密度为

$$
\Sigma_E(t,\mathbf x,\hat{\mathbf n})
=\int_0^\infty
\delta\varepsilon(t-\ell/v,\mathbf x-\ell\hat{\mathbf n})\,d\ell .
\tag{11.1}
$$

沿传播方向求导时，积分中的输运算符等于 $-\partial_\ell$。远端边界项为零，测点端留下源项，得到

$$
\frac{1}{v}\frac{\partial\Sigma_E}{\partial t}
+\hat{\mathbf n}\cdot\nabla\Sigma_E=\delta\varepsilon .
\tag{11.2}
$$

输运项和源项的 SI 单位都是 $\mathrm{J/m^3}$。传播方向的推力减小，因此净加速度由柱密度的一阶角矩取负得到

$$
\mathbf g(t,\mathbf x)=-\gamma_g(a)
\int_{4\pi}\hat{\mathbf n}\,\Sigma_E(t,\mathbf x,\hat{\mathbf n})\,d\Omega .
\tag{11.3}
$$

### 静态平方反比

静态时，式（11.1）不再依赖推迟时间。以 $\mathbf y=\mathbf x-\ell\hat{\mathbf n}$ 换元，体积微元为 $d^3y=\ell^2\,d\ell\,d\Omega$，式（11.3）回到仓库的静态弱场积分。对于超额总能量为 $\Delta E$ 的点源，距离 $r$ 处的加速度朝向源心，其大小为

$$
g(r)=\frac{\gamma_g(a)\Delta E}{r^2}
=\frac{G(a)\Delta E}{c^2r^2}.
\tag{11.4}
$$

平方反比适用于在同一背景读出 $\gamma_g(a)$ 的局域线性弱场。各背景的 $G(a)=c^2\gamma_g(a)$ 保留其演化。若局域负载随位置显著改变场强，需要同时计入 $\gamma_g(a)$ 的空间变化。

有限速率下的直线传播是候选动力学假设。$v$ 尚未确定，是否等于光速 $c$ 仍待推导。扰动的能量、动量和独立传播模式也需要动力学确定。[弱场输运符号与量纲](model-symbols.md#弱场输运符号)
