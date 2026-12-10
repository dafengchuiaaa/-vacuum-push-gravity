# 大一统公式总表：自然单位、变 G 与方向场

以 $c=\hbar=k_B=1$、能量单位 $\mathrm{GeV}$ 书写空间推力引力、热力学与热辐射、超高能规范场与对称性破缺。三类公式共用量纲与能量密度记账口径。统一动力学的检验还需要给定耦合、场方程和观测定标。

## 一、作用量与候选耦合

取四维时空、度规号差 $(-,+,+,+)$。$g$ 是度规行列式，$R$ 是里奇标量，$S_{\rm act}$ 为无量纲作用量，各拉格朗日密度均为 $\mathrm{GeV}^4$。

$$
S_{\rm act}=\int d^4x\,\sqrt{-g}\,
\bigl(\mathcal L_{\rm grav}+\mathcal L_{\rm gauge}+\mathcal L_{\rm scalar}+\mathcal L_{\rm int}\bigr).
$$

### （1）引力曲率项

$$
\mathcal L_{\rm grav}=\frac12 M_{\rm eff}^2 R=\frac{R}{16\pi G_{\mathcal R}},\qquad
G_{\mathcal R}=\frac{1}{8\pi M_{\rm eff}^2},\qquad
M_{\rm eff}^2=M_0^2-\xi_\phi\phi^2-\xi_{\rm H}\Phi^\dagger\Phi.
$$

$M_0$ 为作用量中的常数质量参数，$M_{\rm eff}$ 为有效约化普朗克质量，$\phi$ 为实标量，$\Phi$ 为带规范荷的标量多重态，$\xi_\phi$ 和 $\xi_{\rm H}$ 为无量纲非最小耦合。采用张量动能为正的分支时取 $M_{\rm eff}^2>0$。$G_{\mathcal R}$ 是曲率项的耦合。它与局域测得的 $G=c^2\gamma_g$ 及宇宙背景耦合的关系有待匹配。[超高能粒子场研究](ultrahigh-energy-field.md#四曲率耦合候选式)

### （2）规范场、标量与对称性破缺

$$
\begin{aligned}
F_{\mu\nu}^{A}&=\partial_\mu A_\nu^A-\partial_\nu A_\mu^A
+g_{\rm gauge}f^{ABC}A_\mu^BA_\nu^C,\\
\mathcal L_{\rm gauge}&=-\tfrac14 F_{\mu\nu}^{A}F^{A\,\mu\nu},\\
\mathcal L_{\rm scalar}&=-\tfrac12 g^{\mu\nu}\partial_\mu\phi\,\partial_\nu\phi
-g^{\mu\nu}(D_\mu\Phi)^\dagger D_\nu\Phi-\mathcal V(\phi,\Phi),\\
\mathcal V_{\rm H}(\Phi)&=\lambda_{\rm H}\left(\Phi^\dagger\Phi-\tfrac12 v_0^2\right)^2 .
\end{aligned}
$$

$A_\mu^A$ 是规范势，$A,B,C$ 是规范群指标，$f^{ABC}$ 是结构常数，$g_{\rm gauge}$ 是规范耦合，$D_\mu$ 是规范协变导数。式子用于各规范因子，阿贝尔因子的结构常数项为零。$\mathcal V$ 为标量势能密度，$\mathcal V_{\rm H}$ 为其中的希格斯势示例，$\lambda_{\rm H}$ 为自耦合，$v_0$ 为真空期望值的质量刻度。

### （3）低能有效接触作用

$$
\mathcal L_{\rm eff}^{(6)}
=C_{\rm eff}(\bar\psi_1\Gamma\psi_2)(\bar\psi_3\Gamma\psi_4),
\qquad [C_{\rm eff}]=[G_F]=[G_{\mathcal R}]=\mathrm{GeV}^{-2}.
$$

$\psi_i$ 为费米子场，$\Gamma$ 表示双线性的矩阵结构及相应指标缩并。$G_F$ 是费米常数。远低于重媒介质量 $M_{X,Y}$ 时，可用质量维数为六的算符描述其低能效应，$C_{\rm eff}$ 具有 $M_{X,Y}^{-2}$ 的量纲，并含实际耦合与匹配系数。

## 二、引力源、热辐射与背景能量账

### （4）弱场引力与有界 K

$$
\begin{aligned}
\mathbf g_{\rm lin}(\mathbf x)&=\gamma_g(a)\int
\delta\varepsilon(\mathbf y)\frac{\mathbf y-\mathbf x}{|\mathbf y-\mathbf x|^3}\,d^3y,\\
\Delta E&=\int_{\rm source}\delta\varepsilon\,d^3y,\qquad
|\mathbf g|\simeq\frac{\gamma_g(a)\Delta E}{r^2},\qquad G(a)=c^2\gamma_g(a),\\
\int_{1/2}^K\frac{du}{u(1-u)}&=\ln\frac{K}{1-K},\qquad
\ln\frac{1-K}{K}=n_K\ln\frac{a}{a_K},\qquad
K(a)=\frac{1}{1+(a/a_K)^{n_K}} .
\end{aligned}
$$

$\mathbf x$、$\mathbf y$ 分别为测点和源积分点，$r$ 为点源近似下的源心距离。$a$ 为无量纲场负载，$\gamma_g$ 为有量纲通用场强，$K(a)$ 为无量纲场顺应率。$a_K$ 对应 $K=1/2$ 的位置，$n_K>0$ 为对数赔率曲线的斜率。在局域候选读出中，$a=g/g_{\rm ref}$、$\gamma_g(a)=\gamma_{g,0}K(a)$，其中 $g=\lVert\mathbf g\rVert$，$g_K=a_Kg_{\rm ref}$，$\gamma_{g,0}$ 为低负载极限场强。积分式可在给定测点使用其通用场强。空间变化的耦合与标量势的相容性需按方向场方程检验。[现行符号与弱场定标](model-symbols.md#场强与相对强度的换算)

在该静态弱场源项的建模口径下，$\delta\varepsilon=\varepsilon_{\rm tot}-\varepsilon_{\rm bg}$ 是扣除均匀背景之后的超额能量密度，$\Sigma_E=\int\delta\varepsilon\,d\ell$ 是沿视线的能量柱密度。这里的 $\varepsilon_{\rm bg}$ 指所选局域参考背景，仓库弱场原式用 $\varepsilon_{\rm vac}$ 记这项。静质量、热能与场势能可按超额能量记账。积分中的核为 $\mathrm{GeV}^2$，体积元为 $\mathrm{GeV}^{-3}$，乘上能量密度与场强后的加速度为 $\mathrm{GeV}$。相对论性热源、能流或应力的完整引力响应需要能动张量。

与 $a/K(a)$ 成正比的正驱动有对数响应 $\mathcal S(a)=[1+n_K(1-K(a))]^{-1}$。单一紧致源主导时，它等于加速度大小对源超额能量的对数斜率，取导时固定源距和曲线参数。有限能量输入的力预测见[两态力律取比](model-symbols.md#从能量输入预测力的变化)。

### 热场和高能粒子场的共同能量源

对同一源区，在同一局域正交标架和参考背景下取超额能量密度。按互不重复的贡献拆分总能动张量，再代入空间斥力场（能量场）的静态弱场源项：

$$
\begin{aligned}
\delta\varepsilon
&=\sum_\alpha\left[\varepsilon_\alpha-\varepsilon_{\alpha,\rm bg}\right],
\qquad \varepsilon_{\rm tot}=T_{\rm tot}^{00},\\
E_{\rm ex}&=\int_V \delta\varepsilon\,d^3x,
\qquad g_r=-\frac{\gamma_g(a)E_{\rm ex}}{r^2}.
\end{aligned}
$$

$\alpha$ 可包含热内能、规范场、标量场、物质和相互作用。已计入热能的粒子或辐射在总能量中只计一次。热场与高能粒子场由此进入同一个引力源项。在局域乘法读出中，同一测点的各项共用由测点负载确定的通用场强。直接热力加速度和规范力分别依赖各自的动力学；相对论性应力、能流与曲率响应需使用其完整场方程。

[热力学与热场](thermal-research.md) · [超高能粒子场与引力耦合](ultrahigh-energy-field.md) · [高能数值算例](ultrahigh-energy-benchmarks.md)

### （5）平衡热辐射与第一定律

$$
\begin{aligned}
\varepsilon_{\rm th}&=\frac{\pi^2}{30}g_*T^4,\qquad
p_{\rm th}=\frac{\varepsilon_{\rm th}}{3},\\
n_{\rm th}&=\frac{\zeta(3)}{\pi^2}g_{*n}T^3,\qquad
s_{\rm th}=\frac{2\pi^2}{45}g_{*s}T^3,\\
Ts_{\rm th}&=\varepsilon_{\rm th}+p_{\rm th}-\sum_i\mu_i n_i,\qquad
\beta=\frac1T,\qquad dU=T\,dS-p\,dV+\sum_i\mu_i\,dN_i .
\end{aligned}
$$

$T$ 是温度，$g_*,g_{*n},g_{*s}$ 分别计能量、粒子数和熵的有效自由度。前三类密度的幂律系数适用于化学势可忽略的热平衡超相对论组分。$\beta$ 是逆温度，也是热平衡配分函数的虚时间周期。$U,S,V$ 为内能、熵和物理体积，$\mu_i,n_i,N_i$ 为第 $i$ 种成分的化学势、数密度和粒子数。热密度与相变能量密度都用 $\mathrm{GeV}^4$；相变潜热的数值须按相变热力学确定。[热力学与热场研究](thermal-research.md)

### （6）宇宙背景

本文用 $s=(1+z)^{-1}$ 表示宇宙尺度因子，今天为 $s=1$。在共动观测者系中按物理体积记能量密度，成分的划分须避免重复计入热能或真空势能。

$$
\varepsilon_{\rm tot}(s)=\varepsilon_{\rm m}(s)+\varepsilon_{\rm th}(s)
+\varepsilon_X(s)+\varepsilon_{\rm vac}(s).
$$

各项依次为物质、热辐射、储能和真空能量密度。若采用原稿给出的平直背景关系，可写成

$$
H^2(s)=\frac{8\pi}{3}\gamma_{g,\rm bg}(s)\varepsilon_{\rm tot}(s),
\qquad
E_H^2(s)\equiv\frac{H^2(s)}{H_0^2}
=\frac{\gamma_{g,\rm bg}(s)}{\gamma_{g,\rm bg}(1)}
\frac{\varepsilon_{\rm tot}(s)}{\varepsilon_{\rm tot}(1)} .
$$

$H$ 为哈勃率，$H_0=H(1)$，$E_H$ 为归一化哈勃率。这是候选背景闭合式的归一化关系。场强是随系统状态变化的变量；背景计算需明确其演化关系与定标。从（1）的变曲率耦合作用量得到平直均匀背景方程时，$3M_{\rm eff}^2H^2=T_{00}-3H\,d(M_{\rm eff}^2)/dt$。若要将上面的简式作为该作用量的预测，须用完整的能动张量与能量联立关系说明曲率系数的导数项如何计入。共用一份总能量账本身不决定背景耦合与曲率耦合的关系；匹配时不预设两者相同或不同。

## 三、方向场的三个层级

### （7）三维矢量场与各向异性响应

在空间均匀、各向同性的静态弱场耦合下，（4）的保守加速度可写成

$$
\mathbf g=-\nabla\Phi_g,\qquad
\nabla^2\Phi_g=4\pi\gamma_g(a)\,\delta\varepsilon,\qquad [\Phi_g]=1 .
$$

空间坐标以 $\mathrm{GeV}^{-1}$ 计，$\partial_i$ 以 $\mathrm{GeV}$ 计。梯度给出局部变化方向，拉普拉斯与 $\gamma_g\delta\varepsilon$ 均为 $\mathrm{GeV}^2$。势形式要求加速度可由标量势描述。

原稿提出的各向异性弱场响应可写为

$$
g^i(\mathbf x)=\gamma_g^{ij}(\mathbf x)
\int \delta\varepsilon(\mathbf y)\,
\frac{(y-x)_j}{|\mathbf y-\mathbf x|^3}\,d^3y .
$$

$i,j$ 为三维空间指标，$\gamma_g^{ij}$ 是方向响应张量，量纲为 $\mathrm{GeV}^{-2}$。取 $\gamma_g^{ij}=\gamma_g\delta^{ij}$ 可恢复各向同性积分。一般张量响应可以带旋度，方向系数的构成关系及其与标量势的相容条件待定。

### （8）四维方向、规范场强与热流

$A_\mu^A$ 是时空协变矢量，$\mu=0,1,2,3$。式（2）的 $F_{\mu\nu}^A$ 为反对称张量。相对于给定局域正交参考系，$F_{0i}^A$ 对应电型分量，$F_{ij}^A$ 对应磁型分量。阿贝尔方程可写作 $\partial_\mu F^{\mu\nu}=J^\nu$（平直时空），其中 $J^\nu$ 为电荷四流，量纲为 $\mathrm{GeV}^3$。非阿贝尔式使用规范协变导数。

介质局域静止系中的熵四流可写作 $S^\mu=(s_{\rm th},\mathbf J_S)$。温度场记为 $T(\mathbf x,t)$，热流密度记为 $\mathbf q_{\rm th}$。近局域热平衡的傅里叶热传导可用

$$
q_{\rm th}^i=-\kappa_{\rm th}^{ij}\partial_j T,\qquad
\mathbf q_{\rm th}=-\kappa_{\rm th}\nabla T\quad\text{（各向同性）}.
$$

$\mathbf J_S$ 是熵流密度，$\kappa_{\rm th}^{ij}$ 是热导率张量。热流密度为单位时间穿过单位面积的能量，故 $[\mathbf q_{\rm th}]=\mathrm{GeV}^4$，而 $[\nabla T]=\mathrm{GeV}^2$、$[\kappa_{\rm th}^{ij}]=\mathrm{GeV}^2$。下标 ${\rm th}$ 标出总能流中的传导热流。此式取局域静止系的近似，完备的相对论输运仍须指定动力学。[傅里叶定律](https://web.mit.edu/course/16/16.unified/www/FALL/thermodynamics/notes/node116.html)

### （9）能动张量与变耦合引力

在号差 $(-,+,+,+)$ 的局域正交参考系中，使用上指标写能流的符号约定。$\varepsilon_{\rm tot}$ 为该系测得的能量密度，$q^i$ 为能流密度，$p$ 为各向同性压强，$\pi^{ij}$ 为无迹剪切应力。

$$
T^{00}=\varepsilon_{\rm tot},\qquad T^{0i}=T^{i0}=q^i,\qquad
T^{ij}=p\,\delta^{ij}+\pi^{ij}.
$$

下指标写法满足 $T_{0i}=-q_i$。能流与压强、剪切应力各分量均为 $\mathrm{GeV}^4$；$q^i$ 可包含热流。爱因斯坦张量 $\mathcal G_{\mu\nu}=R_{\mu\nu}-\tfrac12g_{\mu\nu}R$ 的量纲为 $\mathrm{GeV}^2$。

对（1）的标量依赖曲率项，取 $T_{\mu\nu}$ 来自其余作用量项，度规方程的形式为

$$
M_{\rm eff}^2\mathcal G_{\mu\nu}
=T_{\mu\nu}+\nabla_\mu\nabla_\nu M_{\rm eff}^2-g_{\mu\nu}\Box M_{\rm eff}^2 ,
\qquad \Box=g^{\alpha\beta}\nabla_\alpha\nabla_\beta .
$$

两侧量纲为 $\mathrm{GeV}^4$。当曲率系数的导数项消失时，取 $\mathcal G_{\mu\nu}=8\pi G_{\mathcal R}T_{\mu\nu}$，两侧量纲为 $\mathrm{GeV}^2$。独立采用原稿的乘积型方程 $\mathcal G_{\mu\nu}=8\pi G_{\rm eff}T_{\mu\nu}$ 时，必有 $\nabla^\mu(G_{\rm eff}T_{\mu\nu})=0$；若 $G_{\rm eff}$ 随时空变化，需给出满足此约束的守恒或交换机制。曲率耦合与局域推力的匹配仍是（1）的独立问题。

离散计算可在给定网格尺度及边界条件后，用 NumPy 的梯度与张量缩并计算方向场。导数应使用实际网格间距，张量缩并遵循重复上下指标求和约定。

## 四、GeV 量纲表

| 量纲 | 代表物理量 |
| --- | --- |
| $\mathrm{GeV}^4$ | 拉格朗日密度 $\mathcal L$、能量密度 $\varepsilon,\delta\varepsilon$、标量势 $\mathcal V$、压强 $p$、能动张量 $T_{\mu\nu}$、热流密度 $\mathbf q_{\rm th}$ |
| $\mathrm{GeV}^3$ | 能量柱密度 $\Sigma_E$、熵密度与熵流 $s_{\rm th},S^\mu$、粒子数密度 $n_i$、规范电荷流 $J^\mu$、费米子双线性 $\bar\psi\psi$ |
| $\mathrm{GeV}^2$ | 曲率 $R$、爱因斯坦张量 $\mathcal G_{\mu\nu}$、规范场强 $F_{\mu\nu}^A$、能标平方 $M_{\rm eff}^2,v_0^2$、热导率 $\kappa_{\rm th}^{ij}$、噪声功率 $P_{\rm noise}$、相对加速度 $\ddot s/s$ 或单位长度的潮汐加速度 |
| $\mathrm{GeV}^{3/2}$ | 正则归一化费米子场 $\psi$ |
| $\mathrm{GeV}$ | 能量 $E,\Delta E,U$、亥姆霍兹自由能 $F_{\rm th}=U-TS$、质量 $M,m_{\rm H},M_{X,Y}$、温度与化学势 $T,\mu_i$、正则场 $A_\mu^A,\phi,\Phi$、导数 $\partial_\mu$、加速度 $\mathbf g$、哈勃率 $H,H_0$、频率刻度 $\Delta f$ |
| $1$ | 作用量 $S_{\rm act}$、熵 $S$、粒子数 $N_i$、度规 $g_{\mu\nu}$、弱场势 $\Phi_g$、$a,K,n_K,s,z,E_H$、有效自由度及各无量纲耦合 |
| $\mathrm{GeV}^{-1}$ | 长度 $r,\ell$、物理坐标 $\mathbf x,\mathbf y$、时间 $t$、寿命 $\tau_p$、逆温度 $\beta$ |
| $\mathrm{GeV}^{-2}$ | 引力耦合 $G,G_0,G_{\mathcal R}$、通用场强 $\gamma_g$、极限场强 $\gamma_{g,0}$、方向响应 $\gamma_g^{ij}$、接触耦合 $G_F,C_{\rm eff}$ |
| $\mathrm{GeV}^{-3}$ | 空间体积 $V$、参考体积 $V_0$ 与体积元 $d^3y$ |
| $\mathrm{GeV}^{-4}$ | 四维体积元 $d^4x$，在此坐标单位下 $\sqrt{-g}$ 无量纲 |

## 五、SI 换算与今日定标

| 自然单位刻度 | SI 对应量 |
| --- | --- |
| $1\,\mathrm{GeV}$ 的能量 | $1.602176634\times10^{-10}\,\mathrm{J}$ |
| $1\,\mathrm{GeV}$ 的温度 | $1.160451812\times10^{13}\,\mathrm{K}$，通过 $k_B T$ 换算 |
| $1\,\mathrm{GeV}^{-1}$ 的长度 | $1.973269804\times10^{-16}\,\mathrm{m}$，通过 $\hbar c$ 换算 |
| $1\,\mathrm{GeV}^{-1}$ 的时间 | $6.582119569\times10^{-25}\,\mathrm{s}$，通过 $\hbar$ 换算 |

取今天的局域参考定标 $G_0\simeq6.708831\times10^{-39}\,\mathrm{GeV}^{-2}$，得参考约化普朗克质量 $(8\pi G_0)^{-1/2}\simeq2.435323\times10^{18}\,\mathrm{GeV}$。候选局域读出中的极限场强 $\gamma_{g,0}$、背景耦合及作用量参数 $M_0$ 各需相应定标或匹配。
