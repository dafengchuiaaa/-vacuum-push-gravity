<div align="center">

# 物理公式 · 统一符号总表

**变 G 主线 / 有界 K 储能 / 距离与增长 / 强场支线**

![Units](https://img.shields.io/badge/units-GeV-7c3aed)
![Audit](https://img.shields.io/badge/audit-dimension%20checked-16a34a)
![Scope](https://img.shields.io/badge/scope-current%20%2B%20archive-1f6feb)

</div>

[原始引力式](#弱场引力定标) · [场负载与顺应率](#场强与相对强度的换算) · [历史储能密度](#有界剩余强度与密度峰) · [背景膨胀与总能量密度](#背景膨胀与共动能量账) · [观测接口通用关系](#观测接口通用关系) · [小题狂做 · 哈勃张力](2026-12-06-nine-questions.md#第一题哈勃张力)

[距离与似然](#距离声学尺度与拟合) · [结构增长](#线性结构增长) · [局域黑洞](#球对称黑洞临界面) · [中子星强场](#中子星强场支线) · [待验证猜想](#待验证的能量交换与边界猜想) · [符号与单位](#符号单位与原稿对照) · [历史模型附录](#附录历史模型与文献对照)

[热力与力场的符号和量纲](#热力与力场的符号和量纲)

> [!IMPORTANT]
> **能量吸引，空间排斥。** 空间斥力场（能量场）是同一个场。$a$ 是无量纲场负载，$K(a)$ 是无量纲场顺应率，$\gamma_g(a)$ 是有量纲的通用场强。$G(a)=c^2\gamma_g(a)$。对数响应系数 $\mathcal S(a)$ 定义见[现行局域读出](#场强与相对强度的换算)。
>
> $$
> \Delta E=Mc^2,\qquad
> |\mathbf g|=\frac{G(a)M}{r^2}
> =\gamma_g(a)\frac{\Delta E}{r^2},\qquad
> \gamma_g(a)=\frac{G(a)}{c^2}.
> $$
>
> 点源弱场给出 $\gamma_g=g r^2/\Delta E$，其中 $g=\lVert\mathbf g\rVert$。现行宇宙尺度因子写作 $s=(1+z)^{-1}$，今天为 $s=1$。下文注明历史口径的背景公式仍沿用当时的尺度记号 $a$。历史列车算例也有自己的场强归一化。[历史背景拟合](2026-12-06-bounded-k.md#沿膨胀方向写状态曲线)

> **单位制：** 本页主表默认 $c=\hbar=1$，以能量 GeV 为基准。场强 $[\gamma_g]=\mathrm{GeV}^{-2}$，牛顿耦合 $[G]=\mathrm{GeV}^{-2}$，能量 $[\Delta E]=\mathrm{GeV}$，长度 $[r]=\mathrm{GeV}^{-1}$，加速度 $[\mathbf g]=\mathrm{GeV}$。SI 单位只在需要与观测数据对照时保留。

## 仓库内容分类与阅读路径

| 类别 | 主要内容 | 阅读入口 |
|---|---|---|
| 变 $G$ 理论主线 | 场负载 $a$、顺应率 $K(a)$、通用场强 $\gamma_g(a)$ 与对数响应 $\mathcal S(a)$ | [局域读出](#场强与相对强度的换算)、[弱场定标](#弱场引力定标) |
| 大一统公式总表 | 变 $G$、热辐射、规范场、方向场与 GeV 量纲 | [自然单位、变 G 与方向场](unified-field-natural-units.md) |
| 热场与高能粒子场 | 热内能、规范场和标量场的共同能量源及各自的候选动力学 | [共同能量源](unified-field-natural-units.md#热场和高能粒子场的共同能量源) |
| 历史观测对照 | 旧拟合固定 $G=G_0$，其中常数背景采用观测定标的 $\Lambda$；现行背景引力随历元演化 | [README](../README.md)、[背景能量账](2026-12-04-space-field.md) |
| 既有储能对照 | 有界储能刻度 $K$、$\eta_X=2K$、密度曲线、距离与增长预测；数值结果属于恒定 $G$ 对照 | [有界 $K$](2026-12-06-bounded-k.md) |
| 强场支线 | v2.2 有质量 DEF 标量—张量理论、中子星静态算例与观测边界 | [README 中子星支线](../README.md#中子星支线-v22有质量-def-的最小作用量) |
| 开放猜想 | 自由态/束缚相转移、真空相变壳、暗成分能量交换 | [空间场骨架](2026-12-04-space-field.md)、[README 开放猜想](../README.md#open-questions) |
| 历史拟合档案 | 驱动—弛豫、自由峰位、体积增长幂律、动态推力、方案 A、变 $G$ 组合 | [历史模型附录](#附录历史模型与文献对照) |
| 局域弱场档案 | 指数衰减律、四状态差分、双圆盘与日食条件上限；指数律已弃用 | [弱场叠加](../weak-field-superposition.md) |
| 复算资产 | 双盘脚本与 SVG、单超新星对照脚本、历史 BAO 复算脚本；原始多维拟合脚本未纳入本仓库 | [双盘脚本](../dual_disk.py)、[单星脚本](supernova_check.py)、[径向 BAO 反推](variable_g_check.py) |
| 交接与题库 | 会话交接与第一至第三十四题“小题狂做”；各卷均附分类目录 | [12 月 6 日交接](2026-12-06-handoff.md)、[小题狂做](2026-12-06-nine-questions.md)、[进阶题](2026-12-06-boss-questions.md) |

## 符号统一约定与核查结论

- **哈勃距离统一为 $D_H=c/H$。** 旧稿的 $R_H$ 只保留在查档列，不再作为现行公式符号；$D_H$ 用于径向 BAO，$D_H(0)=c/H_0$ 用于物理尺度对照。
- **引力强度按 $G=c^2\gamma_g$ 换算。** 论文的 $G_0$ 为今天的局域参考定标，今天的背景定标记作 $G_{\rm bg}(1)$，其中 $1$ 指 $s=1$。历史背景公式注明使用 $G_0$ 的场合。裸引力耦合 $G_*$ 用于 DEF 支线。
- **$X$ 是储能成分的通用标记。** 常数 $\Lambda$ 对照行满足 $\Omega_{X,0}=\Omega_{\Lambda,0}$、$\varepsilon_X=\varepsilon_\Lambda$；其他行不得作此替换。
- **共形因子与加速度分开。** 无下标的 $\mathcal A(\chi)$ 是 DEF 共形因子，$\mathcal A_{\rm J}=F_{\rm J}^{-1/2}$ 是 Jordan 共形因子；$\mathcal A_{\rm bg}$、$\mathcal A_{\rm loc}$、$\mathcal A_\Lambda$、$\mathcal A_{\rm push}$ 均为相对加速度或加速度贡献。
- **量纲核查结果：** 弱场、有界 $K$、GR 背景、距离、增长、球壳与双盘公式的量纲彼此一致；已补全符号表和逐公式字符注释。
- **DEF 归一化已核对：** 当前作用量把 $\chi$ 定义为无量纲标量场，因此 $\beta_s$ 也是无量纲耦合，$\beta_s=-5$ 的写法与作用量一致。若改取 canonical 标量场，则须同时重写动能项和耦合归一化；本次不改变原物理定义。

## 热力与力场的符号和量纲

已有物理量优先沿用学界常用记号。同一公式里遇到重名时，用下标说明物理含义。模型新增的量在首次出现时列出定义、量纲、适用条件和定标方法。量纲一致只说明式子可比较，物理关系仍由推导或独立数据检验。

| 符号 | 含义与用法 | SI 单位 |
|---|---|---|
| $T(\mathbf x,t)$、$\nabla T$ | 温度场、温度梯度。能量单位中的温度为 $k_BT_{\rm SI}$ | $\mathrm{K}$、$\mathrm{K/m}$ |
| $\mathbf q_{\rm th}$、$\kappa_{\rm th}$ | 热流密度、热导率。各向同性傅里叶定律为 $\mathbf q_{\rm th}=-\kappa_{\rm th}\nabla T$。下标 ${\rm th}$ 指传导热流 | $\mathrm{W/m^2}$、$\mathrm{W/(m\,K)}$ |
| $k_B$、$\beta$ | 玻尔兹曼常数、统计力学中的逆能量温度 $\beta=1/(k_BT_{\rm SI})$ | $\mathrm{J/K}$、$\mathrm{J^{-1}}$ |
| $S$、$\Omega$、$P_i$ | 熵、可访问的微观状态数、微观状态概率。等概率时 $S_{\rm SI}=k_{B,\rm SI}\ln\Omega$，一般概率分布用 $S_{\rm SI}=-k_{B,\rm SI}\sum_i P_i\ln P_i$ | $\mathrm{J/K}$、无量纲、无量纲 |
| $U$、$H$、$G_{\rm Gibbs}$ | 内能、焓、吉布斯自由能。固定压强时 $\Delta U=\Delta H-p\Delta V$。下标 ${\rm Gibbs}$ 用来与引力强度 $G(a)$ 区分 | $\mathrm{J}$ |
| $\mathbf F$、$\mathbf E$、$\mathbf g$ | 机械力、电场强度、引力加速度。电力为 $q\mathbf E$，引力为 $m\mathbf g$；此处标量 $q$ 是试探电荷 | $\mathrm{N}$、$\mathrm{N/C}$、$\mathrm{m/s^2}$ |
| $\phi$ | 静电势，$\mathbf E=-\nabla\phi$。对静电力，试探电荷的势能为 $q\phi$ | $\mathrm V$ |
| $\nabla(1/T)$、$A$ | 非平衡热力学的传热驱动力，以及玻璃结构变量 $\xi$ 的热力学亲和力 $A=-(\partial G_{\rm Gibbs}/\partial\xi)_{T,p}$ | $\mathrm{K^{-1}m^{-1}}$；$\xi$ 无量纲时 $A$ 以 $\mathrm J$ 计 |
| $\mathbf F_T$、$S_T$ | 热泳有效力、索雷特系数。在所引胶体实验的模型下，$z$ 分量为 $F_{T,z}=-k_BT_{\rm SI}S_T\,\partial_z T_{\rm SI}$ | $\mathrm N$、$\mathrm{K^{-1}}$ |
| $\tau_\alpha$、$\Delta G^\ddagger$ | 玻璃的结构松弛时间、重排的有效活化自由能。$\Delta G^\ddagger/(k_BT_{\rm SI})$ 是无量纲能垒 | $\mathrm s$、$\mathrm J$（每次重排） |

以上记号见[传热学](https://bpb-us-e1.wpmucdn.com/sites.mit.edu/dist/6/1810/files/2024/04/AHTTv600.pdf#page=64)、[电场定义](https://openstax.org/books/university-physics-volume-2/pages/5-4-electric-field)、[传热驱动力](https://doi.org/10.1007/s11669-024-01139-2)、[热泳实验式（10）、（13）](https://arxiv.org/abs/1412.6339)、[玻璃结构变量与亲和力](https://doi.org/10.1016/j.jnoncrysol.2007.07.042)及[玻璃松弛的有效活化自由能](https://pmc.ncbi.nlm.nih.gov/articles/PMC5848698/)。

用能量比表示无量纲驱动有现成例子。等离子体的 $\Gamma=E_{\rm C}/(k_BT_{\rm SI})$ 比较库仑能和热能。磁流体的朗之万参数 $\xi=\mu_0mH/(k_BT_{\rm SI})$ 比较磁能和热能，其中 $m$ 是粒子磁矩，$H$ 是磁场强度。磁矩相同且相互作用可忽略时，归一化磁化强度为 $M/M_s=\coth\xi-1/\xi$，可用实测磁化曲线检验。$K(a)$ 的数学形式与归一化的 Hill 抑制曲线相同，具体应用中的驱动量、响应量和参数各自由该系统确定。[等离子体耦合参数](https://doi.org/10.1063/5.0204226) · [磁流体磁化实验](https://doi.org/10.1021/acsomega.0c00964) · [Hill 抑制曲线](https://www.graphpad.com/guides/prism/latest/curve-fitting/reg_dr_inhibit_variable.htm)

在本模型中，$a$、$a_K$、$n_K$ 和 $K(a)$ 均无量纲。玻璃化试算用 $[U-U(0)]/(Nk_BT_{\rm SI})$ 作为热场负载的候选读出，$U(0)$ 是同一材料的共同 $0\,\mathrm K$ 内能基准，$N$ 是所选结构单元数。分子和分母均为焦耳。这个比值与有量纲的候选热力响应系数 $\gamma_{\rm th}$ 分开书写。后者在 $g_{\rm th}=\gamma_{\rm th}\Delta E/r^2$ 中的单位为 $\mathrm{m/kg}$，自然单位下为 $\mathrm{GeV^{-2}}$。验证玻璃化中的 $K(a)$ 还需独立确定如何从可测响应约束 $K$。[热力学与热场研究](thermal-research.md#二热场与热力加速度) · [有界曲线与局域定标](#场强与相对强度的换算)

## 弱场引力定标

**先用能量密度算引力。** 在静态弱场中，从局域总能量密度扣除均匀背景，就得到源的超额能量密度。每条射线的能量柱密度 $\Sigma_E$ 使来自该方向的单位质量推力减弱 $\gamma_g\Sigma_E$。各方向的均匀背景推力相消，剩余贡献相加得到引力加速度。一般历元应写 $\gamma_g(a)$ 与 $G(a)$；本节为紧凑省略宗量，均指同一历元。今天的局域参考定标记作 $G_0$。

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

**本块字符注释。**

| 字符 | 含义 | 量纲或单位 |
|---|---|---|
| $\mathbf x,\mathbf y$ | 探测器位置、源积分点位置 | GeV⁻¹ |
| $\hat{\mathbf n},s$ | 从探测器指向源的单位方向、沿射线的距离 | 无量纲、GeV⁻¹ |
| $\varepsilon_{\rm tot},\varepsilon_{\rm vac},\delta\varepsilon$ | 总能量密度、均匀背景密度、源超额能量密度 | GeV⁴ |
| $\Sigma_E$ | 沿射线的能量柱密度 | GeV³ |
| $\Delta E$ | 源区超额总能量 | GeV |
| $\mathbf g_{\rm lin}$ | 线性极限引力加速度 | GeV |
| $\gamma_g,G,c$ | 通用场强、引力耦合、光速 | GeV⁻²、GeV⁻²、1 |
| $d^3y$ | 源空间体积微元 | GeV⁻³ |

对近似点源，距离 $r$ 从源中心量起，加速度朝向源。普通砝码的超额能量主要是静质量能 $\Delta E\simeq Mc^2$，因此可用扭秤的 $GM/r^2$ 定标：

$$
|\mathbf g|\simeq\frac{\gamma_g(a)\Delta E}{r^2}
=\frac{G(a)\Delta E}{c^2r^2},\qquad
G(a)=\gamma_g(a)c^2,\qquad \Gamma_{\rm lab}\equiv G_0/c^2\simeq6.71\times10^{-39}\ {\rm GeV}^{-2}.
$$

其中 $r$ 为源心到探测器的距离（GeV⁻¹），$M$ 为普通砝码质量（GeV），$\Delta E\simeq Mc^2$ 为超额能量（GeV）；$|\mathbf g|$ 为加速度幅值（GeV）。由 $|\mathbf g|=\gamma_g(a)\Delta E/r^2$ 可得 $\gamma_g(a)=|\mathbf g|r^2/\Delta E$，单位为 GeV⁻²；$G(a)=\gamma_g(a)c^2$ 在自然单位下与 $\gamma_g(a)$ 同单位、同数值。

$G=c^2\gamma_g$ 适用于同一环境。扭秤定标其所处环境的有效场强 $\Gamma_{\rm lab}$。极限场强 $\gamma_{g,0}$ 和今天的背景耦合各需相应定标。

## 场强与相对强度的换算

修订稿第 2 节把 $K(a)$ 定义为无量纲场顺应率，早期大一统稿称为场密度系数。对 $0<K<1$，积分恒等式与对数赔率的构成假设分别为

$$
\int_{1/2}^{K}\frac{du}{u(1-u)}=\ln\frac{K}{1-K},
\qquad
\ln\frac{1-K}{K}=n_K\ln\frac{a}{a_K}.
$$

第二式给出 $K(a)=1/[1+(a/a_K)^{n_K}]$，其中 $a>0$，$a_K>0$，$n_K$ 为无量纲斜率。具体环境中的 $a$ 由该环境的场强定标确定。$K$ 表示场对负载的响应，物质的质量密度和源区的超额能量密度各按其物理定义计量。

在新版稿件的局域候选读出中，用测点加速度大小定义负载，并用顺应率调制通用场强：

$$
g=\lVert\mathbf g\rVert,\qquad a=\frac{g}{g_{\rm ref}},\qquad
K(a)=\frac{1}{1+(a/a_K)^{n_K}},\qquad
\gamma_g(a)=\gamma_{g,0}K(a).
$$

$g_{\rm ref}>0$ 为参考加速度，$a_K>0$ 为特征负载，$g_K=a_Kg_{\rm ref}$ 与 $g$ 同量纲。$n_K>0$ 时，有界曲线随 $a>0$ 递减。$a_K$ 处 $K=1/2$，是 $K$ 关于 $\ln a$ 的拐点。$a\to0^+$ 时 $K\to1$，$a\to\infty$ 时 $K\to0$。$\gamma_{g,0}$ 是此局域读出下的低负载极限场强。这组读出关系需要物理定标。历史线性换算 $\gamma_g=a\gamma_{\rm ref}$ 所用的 $a$ 是按场强归一化的状态量。

对与 $a/K(a)$ 成正比的正驱动，固定 $a_K,n_K$，对数响应为

$$
\mathcal S(a)=\left[\frac{d\ln[a/K(a)]}{d\ln a}\right]^{-1}
=\frac{1}{1+n_K[1-K(a)]}.
$$

从低负载到高负载，$\mathcal S$ 分别趋于 $1$ 与 $(1+n_K)^{-1}$，在 $K=1/2$ 处取 $(1+n_K/2)^{-1}$。

背景定标用 $G_{\rm bg}(s)=c^2\gamma_{g,\rm bg}(s)$，相对值用 $G_{\rm bg}(s)/G_{\rm bg}(1)$。若在背景支采用同形的顺应率候选曲线，可写 $K_z(z)=[1+((1+z_K)/(1+z))^{n_z}]^{-1}$，其中 $z_K,n_z$ 属于背景支。用局域读出校准背景演化需要给出两支的匹配关系。

### 从能量输入预测力的变化

在单一正能量紧致源主导测点响应、源距与试体质量固定时，设初态源超额能量为 $E_1$，电功或热容量测给出的净输入为 $\Delta E$，末态为 $E_1+\Delta E>0$。取向外径向力为正，令 $x=|F_{r,2}|/|F_{r,1}|$。两态的力律取比，得到

$$
1+\frac{\Delta E}{E_1}
=x\,\frac{1+(x a_1/a_K)^{n_K}}{1+(a_1/a_K)^{n_K}},
\qquad F_{r,2}-F_{r,1}=(x-1)F_{r,1}.
$$

此式消去 $\gamma_{g,0}$。给定初态及预先确定的 $a_K,n_K$，正支上的 $x$ 唯一。小输入时 $x-1\simeq\mathcal S(a_1)\Delta E/E_1$。例如取 $a_1=a_K$、$n_K=1$，当源超额能量翻倍时 $x=(\sqrt{17}-1)/2\simeq1.562$。这是给定参数的单极预测。

## 有界剩余强度与密度峰

本节记录历史背景拟合。此处 $a$ 指宇宙尺度因子 $s=(1+z)^{-1}$，今天 $s=1$。曲线用 $K$ 表示有界储能刻度，拟合的尺度 $a_K$ 满足 $K(a_K)=1/2$，$n_K$ 控制变化快慢。

$$
\begin{gathered}
\int_{1/2}^{K}\frac{du}{u(1-u)}=\ln\frac{K}{1-K},\qquad
\frac{K}{1-K}=\left(\frac{a_K}{a}\right)^{n_K},\qquad K(a)=\frac{1}{1+(a/a_K)^{n_K}},\\
z_K=a_K^{-1}-1,\qquad x_K=\ln a_K,\qquad
K(\lambda a_K)+K(a_K/\lambda)=1\quad(\lambda>0).
\end{gathered}
$$

**本块字符注释。** $K,u$ 为无量纲状态变量；$a,a_K,\lambda$ 为无量纲尺度比；$n_K$ 为无量纲演化指数；$z_K$ 为红移；$x_K=\ln a_K$ 为无量纲对数尺度。$\ln[K/(1-K)]$ 与 $\ln[(a_K/a)^{n_K}]$ 均无量纲。

**恒定 $G$ 下的储能对照。** 本节原拟合用 $K(a)$ 给储能变化定形，同时固定 $G$。以下 $\varepsilon_X$ 是历史计算中以能量密度入账的记号。它的拟合参数和密度峰属于旧口径。

同一共动区域的物理体积 $V=V_0a^3$，自由态储能为 $U$，实际储能密度为 $\varepsilon_X=U/V$（GeV⁴）。储能拟合采用 $\eta_X=d\ln U/d\ln V=2K$ 作为刻度。单独守恒时 $p_X=-2K\varepsilon_X$。取 $x=\ln a$，

$$
\begin{gathered}
\frac{d\ln\varepsilon_X}{d\ln a}=3(2K-1),\qquad
\frac{\varepsilon_X(a)}{\varepsilon_{X,0}}=
\left[\frac{\cosh(n_Kx_K/2)}{\cosh(n_K(x-x_K)/2)}\right]^{6/n_K}.
\end{gathered}
$$

**本块字符注释。** $V,V_0$ 为物理体积（GeV⁻³），$U$ 为实际储能（GeV），$\varepsilon_X$ 为储能密度（GeV⁴），$\eta_X=d\ln U/d\ln V$ 与 $p_X$ 分别为无量纲斜率与压强（GeV⁴），$x=\ln a$、$x_K=\ln a_K$ 均为无量纲对数尺度。$d\ln\varepsilon_X/d\ln a$ 与指数 $6/n_K$ 均无量纲，因此密度比为无量纲量。

由此可查今天的密度与峰值的比例。密度峰在 $a_K$，对应红移 $z_K$，峰顶有 $d\eta_X/d\ln(1+z)=n_K/2$。同一个密度解也可以用峰值密度来写：

$$
\varepsilon_X(a)=\varepsilon_X(a_K)
\left(\frac{a_K}{a}\right)^3[2(1-K(a))]^{6/n_K},\qquad
\varepsilon_{X,0}=\varepsilon_X(a_K)a_K^3[2(1-K(1))]^{6/n_K}.
$$

此处 $\varepsilon_X(a_K)$ 是峰位储能密度（GeV⁴），$a_K$ 与 $K(1)$ 无量纲，故右侧与 $\varepsilon_{X,0}$ 同为 GeV⁴。

用这条曲线计算 GeV⁴ 的密度时，直接用已给定的 $\varepsilon_{X,0}$，也可以用已给定的 $\varepsilon_X(a_K)$。这两个写法描述同一条曲线。[储能刻度、密度解与参数](2026-12-06-bounded-k.md)

## 背景膨胀与共动能量账

点表示对共动固有时间 $t$ 求导，下标 $0$ 表示今天，$x=\ln a$。$U_{\max}$ 是同一共动区域的储能容量上限。

**总能量密度取模型给出的总量。** $\varepsilon_{\rm tot}$ 表示该方程所包含的全部能量密度，旧储能对照用 $\varepsilon_X$ 记录自由态能量密度。模型若直接给出 $\varepsilon_{\rm tot}(a)$，就用这一总量计算，各组成只记一次。局域引力式里的 $\delta\varepsilon$ 是源相对于均匀背景多出的能量密度。

$$
\begin{gathered}
a=(1+z)^{-1},\quad H=\dot a/a,\quad E=H/H_0,\quad
\mathcal A_{\rm bg}=\ddot a/a=\dot H+H^2,\quad q=-1-d\ln H/dx,\\
V=V_0a^3,\quad \dot V=3HV,\quad U=\varepsilon_X V,\quad
M_X=U/c^2,\quad 0\le\varepsilon_X\le U_{\max}/V,\quad U/\dot V=\varepsilon_X/(3H),\\
\eta_X=\frac{d\ln U}{d\ln V},\quad \alpha_X=\frac{d\ln\varepsilon_X}{d\ln V}=\eta_X-1 .
\end{gathered}
$$

**本块字符注释。** 点号表示对共动固有时间 $t$（GeV⁻¹）求导；$H,H_0$ 为 GeV；$E,q,\eta_X,\alpha_X$ 无量纲；$\mathcal A_{\rm bg}$ 为 GeV²；$V,V_0$ 为 GeV⁻³；$U,U_{\max}$ 为 GeV；$M_X$ 为 GeV；$\varepsilon_X$ 为 GeV⁴。$U/\dot V$ 的单位为 GeV³，与 $\varepsilon_X/(3H)$ 一致。

转折红移 $z_{\rm acc}$ 由 $q(z_{\rm acc})=0$ 求得。固定体积注能时，响应比值为 $(\Delta U/V)/\Delta\mathcal A_{\rm loc}$，其中局部相对加速度 $\mathcal A_{\rm loc}=\ddot L/L$，$L$ 为局部距离。此比值以 GeV² 计；换算到实用单位为 $1\ \mathrm{GeV}^2=9.03\times10^{-12}\ \mathrm{kg/m}$。

**平直背景的计算式。**
$$
H^2(a)=\frac{8\pi}{3}\gamma_{g,\rm bg}(a)\varepsilon_{\rm tot}(a),\qquad
\frac{H^2(a)}{H_0^2}
=\frac{\gamma_{g,\rm bg}(a)}{\gamma_{g,\rm bg}(1)}
 \frac{\varepsilon_{\rm tot}(a)}{\varepsilon_{\rm tot}(1)}.
$$
总密度按实际计入的能量逐项记账。完整动力学还需确定各成分的演化与交换。

**标准 GR 背景对照与既有拟合的计算式。** 这一组方程采用恒定 $G=G_0$，是现有距离拟合的对照实现，不是变 $G$ 理论主线。$\rho_i$ 是质量密度或质量当量密度，$\varepsilon_i=\rho_i c^2$ 是能量密度。下式总量包含所有引力源，真空项只计一次，曲率项独立列出。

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

**本块字符注释。** $\rho_{\rm crit},\rho_i,\varepsilon_{\rm crit},\varepsilon_i,\varepsilon_{\rm tot},p_i,p_{\rm tot},p_\Lambda$ 均为 GeV⁴；$\Omega_i,\Omega_{k,0},\Omega_{\Lambda,0},w_i$ 无量纲；$\Lambda$ 为 GeV²；$\mathcal A_{\rm bg},\mathcal A_\Lambda$ 为 GeV²，$H$ 为 GeV。$\varepsilon_\Lambda=\Lambda c^4/(8\pi G)$ 与 $\mathcal A_\Lambda=\Lambda c^2/3$ 各自的量纲标注自洽，但二者分别为 GeV⁴ 与 GeV²，并非同量纲量。

以上物质和辐射的独立幂律用于标准背景对照，各自遵循单独守恒。$\Omega_{k,0}<0$ 对应正空间曲率。共用拟合表的 $X$ 列若用于常数 $\Lambda$ 行，该行的 $\Omega_{X,0}$ 即 $\Omega_{\Lambda,0}$。

**单独守恒的均匀储能。** 向外的背景贡献要求 $\varepsilon_X+3p_X<0$。

$$
\dot U=-p_X\dot V,\qquad p_X=-\eta_X\varepsilon_X,\qquad
w_X=p_X/\varepsilon_X=-\eta_X=-1-\alpha_X,\qquad d\ln\varepsilon_X/dx=-3(1+w_X).
$$

其中 $p_X,\varepsilon_X$ 为 GeV⁴，$w_X,\eta_X,\alpha_X$ 均无量纲；$\dot U=-p_X\dot V$ 两侧均为 GeV²。

平直时上面的密度方程写为

$$
H^2(a)=\frac{8\pi G}{3c^2}\varepsilon_{\rm tot}(a).
$$

本式 $G$ 为 GeV⁻²，$\varepsilon_{\rm tot}$ 为 GeV⁴，$c=1$，右侧为 GeV²，与 $H^2$ 一致。

这是均匀宇宙的 GR 背景方程。原始引力能量积分用于局域弱场。中间的联系由背景动力学给出。局域换算 $G(a)=c^2\gamma_g(a)$ 保留同一历元的引力响应。[GR 背景与共动能量账](2026-12-04-space-field.md)

## 观测接口通用关系

本页集中列出小题狂做反复使用的相对关系。它们只把同一场强、背景方程或传播关系代入特定观测，不代替各题所需的完整热史、扰动方程与联合似然。记 $G_0=G_{\rm bg}(1)$，以 $G_{\rm loc}$ 表示局域定标环境的引力。局域平均场强及其与背景的关系仍待确定。

### 背景定标与早期膨胀响应

同一历元的引力与场强按上述公式换算。早期 $H(a)$ 需要该历元的背景场强与总能量密度；核合成和拖曳还需相应热史。[第十一题](2026-12-06-follow-up-questions.md#只用模型原式能确定的量)

### 距离积分与传播响应

$$
\begin{gathered}
I(z)=\int_0^z\frac{dz'}{E(z')},\qquad
D_M=\frac{c}{H_0}I(z),\qquad D_H=\frac{c}{H_0E(z)},\\
\frac{D_M(z)}{r_d}=\frac{c}{H_0r_d}I(z),\qquad
\frac{D_H(z)}{r_d}=\frac{c}{H_0r_dE(z)},\qquad
D_{\Delta t}=(1+z_l)\frac{D_lD_s}{D_{ls}}.
\end{gathered}
$$

在均匀张量传播对照中，若振幅按 $(aM_{\rm eff})^{-1}$ 衰减，则

$$
\frac{d_L^{\rm GW}(z)}{d_L^{\rm EM}(z)}=\frac{M_{\rm eff}(0)}{M_{\rm eff}(z)},
\qquad
\frac{h_{\rm varG}(z)}{h_{\rm constG}(z)}
=\frac{d_L^{\rm EM}(z)}{d_L^{\rm GW}(z)}.
$$

应变比固定源本征振幅与电磁光度距离，等于引力波距离比的倒数。[强透镜时间延迟](2026-12-06-boss-questions.md#第二十四题强引力透镜时间延迟) · [标准警笛](2026-12-06-follow-up-questions.md#第十五题引力波振幅阻尼与标准警笛距离比) · [纳赫兹引力波背景](2026-12-06-boss-questions.md#第二十八题纳赫兹随机引力波背景)

### 线性增长与巡天窗口

令 $x=\ln a$、撇号为 $d/dx$。在亚视界、平滑储能、可忽略各向异性应力的近似下，线性物质增长满足

$$
D''+\left(2+\frac{d\ln H}{dx}\right)D'
=\frac32\Omega_m(a)D,
\qquad
f=\frac{D'}{D},\qquad
S_8=\sigma_{8,0}\sqrt{\frac{\Omega_{m,0}}{0.3}}.
$$

式中 $\Omega_m(a)=8\pi G_{\rm bg}(a)\bar\rho_m(a)/(3H^2(a))$。若背景与泊松源用同一个均匀耦合，且物质独立守恒，显式的引力因子可在源项中约消。这是条件性的增长计算，实际局域扰动和物质交换仍须由模型给出。

### 加性 ISW 温度源

若已获得同一模型的晚期 Weyl 势，可按度规传播对照计算 ISW。采用带符号的 $\Phi_W=(\Phi+\Psi)/2$，其中过密区的牛顿势 $\Psi<0$。温度场是原初涨落与附加源项之和：

$$
\begin{gathered}
\frac{\Delta T}{T_0}(\hat{\mathbf n})
=\left(\frac{\Delta T}{T_0}\right)_{\rm prim}(\hat{\mathbf n})
+\frac{\Delta T_{\rm ISW}}{T_0}(\hat{\mathbf n}),\\
\frac{\Delta T_{\rm ISW}}{T_0}(\hat{\mathbf n})
=\frac{2}{c^2}\int_{a_{\rm rec}}^1
\left.
\frac{\partial\Phi_W(\mathbf x,a)}{\partial\ln a}
\right|_{\mathbf x=\mathbf x_\gamma(a,\hat{\mathbf n})}\,d\ln a .
\end{gathered}
$$

积分先在固定共动位置对势取时间偏导，再沿光子轨迹 $\mathbf x_\gamma$ 取样。固定空间模板且 $\Phi_W\propto gD/a$ 时，偏导项可近似写成 $[\partial_{\ln a}\ln g+f(a)-1]\Phi_W$，其中 $g=G_{\rm bg}(a)/G_0$ 是无量纲相对引力耦合，$f(a)$ 是增长速率。若另定义 $A_{\rm HPA}$，它描述角功率积分后的低 $\ell$ 方差响应，不能乘在原初温度场上冒充 ISW 源项。[宇宙偶极异常](2026-12-06-boss-questions.md#第二十五题宇宙偶极异常) · [CMB 大角尺度异常](2026-12-06-boss-questions.md#第三十四题cmb-大角尺度异常)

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

**本块字符注释。** $I,z,z',\Omega_{k,0}$ 无量纲；$D_C,D_M,D_A,D_L,D_H,D_V$ 均为 GeV⁻¹（观测常用 Mpc）；$S_k$ 为无量纲曲率函数；$\mu_{\rm SN}$ 为星等；$t_{\rm LB}$ 为回望时间（GeV⁻¹）。$D_V=(zD_M^2D_H)^{1/3}$ 的量纲为 GeV⁻¹。

哈勃距离统一用 $D_H=c/H$，亦称哈勃半径；$D_H(0)=c/H_0$ 是今天的物理尺度。Pantheon+ 非标定超新星用 $D_L=(1+z_{\rm HEL})D_M(z_{\rm HD})$，造父星标定条目改用标定距离。BAO 使用 $D_M/r_d$、$D_H/r_d$、$D_V/r_d$。两个红移间的体积增长率之比为

$$
\frac{\dot V(z_{\rm late})}{\dot V(z_{\rm early})}=
\frac{(D_H/r_d)(z_{\rm early})}{(D_H/r_d)(z_{\rm late})}
\left(\frac{1+z_{\rm early}}{1+z_{\rm late}}\right)^3 .
$$

$D_H/r_d$ 与两个 $(1+z)$ 因子均无量纲，故该式为无量纲体积增长率之比；$z_{\rm early}$ 表示较早红移，$z_{\rm late}$ 表示较晚红移。

**标准早期声学刻度。** $c_s$ 为光子—重子流体声速。$r_s(z)$ 为声视界，$r_d$ 取拖曳红移 $z_d$，CMB 角尺度取复合红移 $z_{\rm rec}$。

$$
\begin{gathered}
r_s(z)=\int_z^\infty\frac{c_s(z')}{H(z')}\,dz',\quad r_d=r_s(z_d),\qquad
h=\frac{H_0}{100\ {\rm km\,s^{-1}\,Mpc^{-1}}},\quad \omega_i=\Omega_{i,0}h^2,\\
R_{\rm CMB}=\sqrt{\Omega_{m,0}}\,H_0D_M(z_{\rm rec})/c,\quad
\ell_A=\pi D_M(z_{\rm rec})/r_s(z_{\rm rec}),\quad \omega_b=\Omega_{b,0}h^2 .
\end{gathered}
$$

**本块字符注释。** $c_s$ 为无量纲声速，光子—重子流体中约 $1/\sqrt{3}$；$r_s,r_d,D_M$ 为 GeV⁻¹；$z,z_d,z_{\rm rec}$ 无量纲；$h,\omega_i,\omega_b,R_{\rm CMB},\ell_A$ 均无量纲。$r_s=\int c_s/H\,dz$ 的单位为 GeV⁻¹，$R_{\rm CMB}$ 与 $\ell_A$ 的分子分母均为 GeV⁻¹。

**似然与对比。** 残差向量 $\Delta\mathbf d$、协方差 $\mathbf C$ 给出 $\chi^2=\Delta\mathbf d^{\mathsf T}\mathbf C^{-1}\Delta\mathbf d$。令 $\mathbf C=\mathbf L\mathbf L^{\mathsf T}$，对超新星共同零点用 $\mathbf u=\mathbf L^{-1}\Delta\mathbf d$、$\mathbf v=\mathbf L^{-1}\mathbf 1$ 后，剖面 $\chi^2=\mathbf u^{\mathsf T}\mathbf u-(\mathbf u^{\mathsf T}\mathbf v)^2/(\mathbf v^{\mathsf T}\mathbf v)$。忽略数据集间交叉协方差时总 $\chi^2$ 为分项和，$\Delta\chi^2=\chi^2_{\rm model}-\chi^2_{\rm ref}$。超新星与 BAO 的共用参数代价为 $\chi^2_{\rm joint,min}-\chi^2_{\rm SN,min}-\chi^2_{\rm BAO,min}$。独立高斯近似下，两项哈勃率估计之差以 $|H_{0,1}-H_{0,2}|/\sqrt{\sigma_{H_0,1}^2+\sigma_{H_0,2}^2}$ 换算为合并标准差。

**本块字符注释。** $\Delta\mathbf d$ 为残差向量，$\mathbf C$ 为协方差矩阵，$\mathbf L$ 为 Cholesky 因子，$\mathbf u,\mathbf v$ 为白化后的向量，$\mathbf 1$ 为全 1 向量；$\chi^2,\Delta\chi^2$ 与合并标准差个数均无量纲。$\sigma_{H_0,1},\sigma_{H_0,2}$ 与 $H_0$ 同单位，故合并标准差表达式无量纲。

[Hogg 距离定义](https://arxiv.org/abs/astro-ph/9905116) · [Planck 距离先验](https://arxiv.org/abs/1808.05724) · [本仓库的拟合口径](2026-12-05-relaxation.md) · [哈勃张力](2026-12-06-nine-questions.md#第一题哈勃张力)

## 线性结构增长


恒定 $G$、无压单流体、亚视界且储能平滑时，$D$ 为线性增长因子，撇号是 $d/dx$。$\sigma_8$ 是半径 $8h^{-1}\mathrm{Mpc}$ 的球形平滑尺度上线性物质涨落的均方根。

$$
D''+(2+d\ln H/dx)D'=\tfrac32\Omega_m(a)D,\quad f=D'/D,\quad
\sigma_8(a)=\sigma_{8,\rm ini}\frac{D(a)}{D(a_{\rm ini})},\quad
f\sigma_8=f(a)\sigma_8(a),\quad S_8=\sigma_{8,0}\sqrt{\Omega_{m,0}/0.3}.
$$

**本块字符注释。** $x=\ln a$ 无量纲，撇号为 $d/dx$；$D,D',D'',f,\Omega_m,\sigma_8,S_8$ 均无量纲；$a_{\rm ini}$ 为无量纲初始尺度因子。$\sigma_{8,\rm ini}$ 与 $\sigma_{8,0}$ 是同口径初始与今日聚集振幅。

记录中的相对增长比较以相同 $D=D'=a$ 和同一初始振幅起步。[有界曲线增长](2026-12-06-bounded-k.md#平滑储能近似下的增长)

## 球对称黑洞临界面


**球面与光束。** $R$ 是面积半径，$M_{\rm MS}$ 是球内总 Misner–Sharp 质量，$\tau$ 为球壳固有时间，$\ell$ 为径向固有距离。

$$
\mathcal C=\frac{2GM_{\rm MS}}{c^2R},\qquad v_R=\frac{dR}{d\tau},\qquad
B_R=\frac{\partial R}{\partial\ell},\qquad B_R^2=1+v_R^2/c^2-\mathcal C .
$$

**本块字符注释。** $R,\ell$ 为 GeV⁻¹；$M_{\rm MS}$ 为 GeV；$\tau$ 为 GeV⁻¹；$v_R$ 无量纲；$\mathcal C,B_R$ 无量纲。$v_R\pm cB_R$ 均无量纲，表示两束光的面积变化符号。

在 $B_R>0$ 的区域，未来向外及向内的两束光的面积变化符号分别由 $v_R+cB_R$、$v_R-cB_R$ 决定。$\mathcal C=1$ 时 $cB_R=|v_R|$，其中 $v_R<0$ 对应外向临界而内向仍收缩。恒定 $G$ 时 $d\ln\mathcal C/d\tau=d\ln M_{\rm MS}/d\tau-d\ln R/d\tau$。沿球对称边缘面有 $R_{\rm h}=2GM_{\rm MS,h}/c^2$。[球壳检验及其范围](2026-12-05-relaxation.md)

**Schwarzschild 尺度换算。** 取 $R=2GM/c^2$、辅助几何体积 $V_{\rm geom}=4\pi R^3/3$。

$$
\frac{d(Mc^2)}{dR}=\frac{c^4}{2G},\quad
\varepsilon_{\rm BH,inc}=\frac{d(Mc^2)}{dV_{\rm geom}}=\frac{c^4}{8\pi GR^2},\quad
\frac{Mc^2}{V_{\rm geom}}=3\varepsilon_{\rm BH,inc},\quad
\varepsilon_{\rm BH,inc}(D_H)=\varepsilon_{\rm crit}/3 .
$$

**本块字符注释。** $M$ 为 GeV，$R,V_{\rm geom}$ 为 GeV⁻¹、GeV⁻³，$D_H$ 为 GeV⁻¹，$t_0$ 为 GeV⁻¹；$d(Mc^2)/dR$ 为 GeV²，$\varepsilon_{\rm BH,inc},\varepsilon_{\rm crit},\varepsilon_\Lambda$ 为 GeV⁴，$w_X,\Omega_\Lambda$ 无量纲。$R=c^2/\sqrt{8\pi G\varepsilon_{\rm BH,inc}}$ 右侧为 GeV⁻¹。

因此 $\varepsilon_\Lambda/\varepsilon_{\rm BH,inc}(D_H)=3\Omega_\Lambda(a)$。也可代入年龄尺度 $R=ct_0$ 或由目标微商反解 $R=c^2/\sqrt{8\pi G\varepsilon_{\rm BH,inc}}$。若另取 $R\propto a$，则尺度量按 $a^{-2}$ 演化，解释为单独守恒流体时对应 $w_X=-1/3$。此计算给出临界能量的体积微商。[尺度比较和前提](2026-12-04-handoff.md)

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

**本块字符注释。** 自然单位 $c=\hbar=1$ 下，$g_{\mu\nu},\tilde g_{\mu\nu},\mathcal A,\Phi,\Psi,\chi,\chi_s,\beta_s$ 均无量纲；$\mathcal R,\Lambda,m_\chi^2$ 为 GeV²；$G_*$ 为 GeV⁻²；$T_*,\tilde\varepsilon,\tilde p$ 为 GeV⁴。于是 $\Box_g\chi$ 与 $(m_\chi^2-4\pi G_*\beta_sT_*)\chi$ 均为 GeV²，量纲一致；$R_E,\tilde R,\bar\lambda_\chi$ 为 GeV⁻¹，$\nu_{\rm th}$ 为 GeV，$c_T=1$。

> [!NOTE]
> **DEF 归一化说明。** 当前作用量采用无量纲标量 $\chi$，动能项为 $-2g^{\mu\nu}\partial_\mu\chi\partial_\nu\chi$，所以 $\beta_s$ 无量纲。若改为 canonical 标量场，必须同时重写动能项和物质耦合归一化；不能只改 $\beta_s$ 的单位。本次核查保留原定义。

## 待验证的能量交换与边界猜想

若能量净流入该区域，区域方程右侧增加对应的功率 $QV$。首页另列的交换模型以 $Q>0$ 表示能量从暗能量流向冷暗物质，有 $\dot\varepsilon_c+3H\varepsilon_c=Q$、$\dot\varepsilon_{\rm DE}+3H(1+w_{\rm DE})\varepsilon_{\rm DE}=-Q$。束缚相猜想给出 $U_{\rm bound}=N_bE_b$、$\varepsilon_{\rm bound}=U_{\rm bound}/V$；若单元数 $N_b$ 与单元能量 $E_b$ 恒定，则 $\varepsilon_{\rm bound}\propto a^{-3}$。[空间场与能量账](2026-12-04-space-field.md) · [暗成分交换模型](../README.md)

**球形薄界面猜想。** $A_{\rm surf}=4\pi R^2$、$dW=\sigma_{\rm surf}\,dA_{\rm surf}$，故 $dW/dV_{\rm geom}=2\sigma_{\rm surf}/R$。准静态压平衡满足 $(p_{\rm in}-p_{\rm out})R_{\rm crit}=2\sigma_{\rm surf}$。$\sigma_{\rm surf}$ 是界面张力，$\sigma_{\rm crit}$ 是构想中成洞前的临界压缩载荷。[薄界面和定标条件](2026-12-04-space-field.md)

**本块字符注释。** $Q$ 为单位体积单位时间的能量交换率（GeV⁵），$QV$ 为功率（GeV²）；$N_b$ 无量纲，$E_b,U_{\rm bound}$ 为 GeV，$\varepsilon_{\rm bound}$ 为 GeV⁴。$A_{\rm surf}$ 为 GeV⁻²，$W$ 为 GeV，$\sigma_{\rm surf}$ 为 GeV³，$R,R_{\rm crit}$ 为 GeV⁻¹，$p_{\rm in},p_{\rm out},\sigma_{\rm crit}$ 为 GeV⁴；$(p_{\rm in}-p_{\rm out})R_{\rm crit}$ 与 $2\sigma_{\rm surf}$ 均为 GeV³。

## 符号、单位与原稿对照

公认物理量采用宇宙学、引力与观测常用写法。项目自定义量统一按下表及所在公式的定义使用。旧记号保留供查档。外部数据字段继续沿用发布名称。[历史模型专用符号](#附录专用符号)

| 统一符号 | 含义 | 自然单位（$c=\hbar=1$） | 旧稿查档 |
|---|---|---|---|
| $s,z,t,H,H_0,E,q$ | 宇宙尺度因子、红移、宇宙时、哈勃率、今天的哈勃率、无量纲哈勃率、减速参数 | $s,z,E,q$ 无量纲；$t$ 为 GeV⁻¹；$H,H_0$ 为 GeV | 历史背景公式以 $a$ 写尺度因子 $s$ |
| $a,a_K,n_K$ | 无量纲场负载、半顺应率负载、顺应率曲线指数 | 无量纲 | 局域候选读出 $a=g/g_{\rm ref}$ |
| $K(a),\mathcal S(a)$ | 场顺应率、对数响应系数 | 无量纲 | $\mathcal S$ 与历史背景密度形状 $S$ 用不同符号 |
| $g_{\rm ref},g_K$ | 参考加速度、半顺应率加速度 | GeV | $g_K=a_Kg_{\rm ref}$ |
| $K_z(z),z_K,n_z$ | 背景候选顺应率、半顺应率红移、背景曲线指数 | 无量纲 | 背景支独立定标 |
| $G_0,G_{\rm bg}(1),\bar G(s),c,\Lambda$ | 今日局域参考引力强度、今日背景引力强度、相对背景引力强度、光速、宇宙学常数 | $G_0,G_{\rm bg}(1)$ 为 GeV⁻²；$\bar G(s)$ 无量纲；$c=1$；$\Lambda$ 为 GeV² | 历史背景对照也有以 $G_0$ 记背景今值的写法 |
| $\gamma_g(a),\gamma_{g,0},\Gamma_{\rm lab},G(a)$ | 通用场强、候选局域极限场强、实验室读出、局域引力强度 | 自然单位下均为 GeV⁻²；$G(a)=c^2\gamma_g(a)$ | 极限场强与实验室定标的含义不同 |
| $S(a),R_X(a)$ | BAO 历史对照中的平直背景密度形状、储能密度比 | 均为无量纲；$S(a)=\Omega_{m,0}a^{-3}+\Omega_{X,0}R_X(a)$ | $S(a)$ 不与增长因子 $D$ 或曲率函数 $S_k$ 混用；三者分别由参数、下标区分 |
| $\varepsilon_i,\rho_i,p_i,w_i$ | 能量密度、质量密度或质量当量密度、压强、状态方程参数 | $\varepsilon_i,\rho_i,p_i$ 为 GeV⁴；$w_i$ 无量纲 | $\epsilon,\varepsilon,u$ 曾混用；能量交换式的 $\rho$ 原指能量密度 |
| $\varepsilon_{\rm tot},\delta\varepsilon,\Delta E$ | 总能量密度、弱场中高于均匀背景的能量密度、源的超额总能量 | GeV⁴、GeV⁴、GeV | 弱场原稿用 $u_{\rm tot},\delta u,E$ |
| $\varepsilon_X,U,U_{\max},V,V_0,M_X,U_{\rm tot}$ | 旧储能对照中的能量密度、实际储能、容量上限、共动区域物理体积、今天体积、储能质量当量、总储能 | GeV⁴、GeV、GeV、GeV⁻³、GeV⁻³、GeV、GeV | $\varepsilon,\epsilon,\varepsilon_{\rm 自由},m$；$U_{\max}$ 只指上限，不是实际值 |
| $\varepsilon_{\rm vac},\varepsilon_\Lambda$ | 局部推力假设的背景真空能密度、GR 常数项等效能量密度 | 均为 GeV⁴ | $u_0$；两者相等需要额外引力化条件 |
| $\Omega_i(a),\Omega_{i,0},\omega_i,h$ | 历元密度占比、当前占比、物理密度参数、无量纲哈勃常数 | 均为无量纲 | $\Omega_m,\Omega_{m0},\Omega_{X0},\Omega_k$ 在拟合表常写作今值 |
| $\mathcal A_{\rm bg},\mathcal A_{\rm loc},\mathcal A_\Lambda$ | 平均净相对加速度、局部相对加速度、宇宙学常数贡献 | 均为 GeV² | $A,A_{\rm net},k_0$ |
| $K,\eta_X,\alpha_X,a_K,z_K,n_K,x,x_K$（历史储能） | 有界储能刻度、储能对数体积斜率、密度对数体积斜率、半值尺度、半值红移、演化指数、对数尺度因子、半值对数尺度 | 无量纲 | 此处 $a_K,n_K$ 属于历史背景计算 |
| $\sigma_{\rm drive},\sigma_{\rm surf},\sigma_{\rm crit}$ | 体积驱动系数、界面张力、临界压缩载荷 | GeV⁴、GeV³、GeV⁴ | 张力曾用 $\gamma$，与引力响应各有独立定义 |
| $\mathbf g$ | 局部引力加速度 | GeV | $\mathbf a$ |
| $D_C,D_M,D_A,D_L,D_H,D_V,r_d,r_s$ | 视线、横向、角直径、光度、哈勃、体积平均距离、拖曳声视界、声视界 | 均为 GeV⁻¹（观测常用 Mpc） | $D_H$ 为径向 BAO 与物理哈勃半径的统一符号；旧稿 $R_H$ 已归并 |
| $R_{\rm CMB},\ell_A,\omega_b$ | CMB 距离移位参数、声学多极尺度、重子物理密度参数 | 均为无量纲 | 距离先验原写 $R$；球面计算的 $R$ 是面积半径 |
| $D,f,\sigma_8,S_8$ | 线性增长因子、对数增长率、聚集振幅、按物质密度缩放的聚集振幅 | 均为无量纲 | $D$ 在旧稿另有其他含义 |
| $R,R_{\rm h},\mathcal C,M_{\rm MS},v_R,B_R,V_{\rm geom},\varepsilon_{\rm BH,inc}$ | 面积半径、边缘面半径、紧致度、球内质量、径向速度、径向导数、几何体积、临界能量微商 | GeV⁻¹、GeV⁻¹、无量纲、GeV、无量纲、无量纲、GeV⁻³、GeV⁴ | 球壳原用 $R,R_h,C,M,v,B$；能量微商原为 $\varepsilon_{\rm 尺度}$ |
| $\mathcal R,\mathcal A,\mathcal A_{\rm J}$ | Ricci 标量、DEF 共形因子、Jordan 共形因子 | $\mathcal R$ 为 GeV²；$\mathcal A,\mathcal A_{\rm J}$ 无量纲 | $R,A$；共形因子不作加速度 |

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

本块除 $\varepsilon_X$ 为 GeV⁴ 外，$\eta_X,g_{\rm pk},b_{\rm pk},x,z_{\rm pk}$ 与密度比均无量纲；$b_{\rm pk}>0$ 保证峰位红移有限。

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

本块 $x_V,E,\Omega_{m,0},\Omega_{k,0},\Omega_{X,0},q,n_{\dot V},n_{\rm resp}$ 均无量纲；$U/U_0$、$\varepsilon_X/\varepsilon_{X,0}$ 与 $F_\sigma$ 的比值均无量纲。$F_\sigma$ 的绝对量纲未定，但公式只使用其比值。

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
y=\varepsilon_X/\varepsilon_{\rm crit,0},\quad s_{\rm drv}=\sigma_{\rm drive}/\varepsilon_{\rm crit,0},\quad
\gamma_{\rm rel}=\Gamma/(3H_0),\quad dy/dx=3s_{\rm drv}-3(1+\gamma_{\rm rel}/E)y .
\end{gathered}
$$

**本块字符注释。** $U$ 为 GeV，$\varepsilon_X,\sigma_{\rm drive},p_X$ 为 GeV⁴；$\dot U$ 为 GeV²，$\dot V$ 为 GeV⁻²；$\Gamma,\Gamma_{\rm eff},H,\Theta$ 为 GeV；$f_{\rm load},\gamma_{\rm rel},y,s_{\rm drv},E,\Omega_{m,0},\Omega_{k,0},x$ 均无量纲。$dy/dx$ 与 $3s_{\rm drv}$ 均无量纲。

上式归一化常数模型的无辐射背景有 $E^2=\Omega_{m,0}a^{-3}+\Omega_{k,0}a^{-2}+y$、早期有限分支 $y\to s_{\rm drv}$，去除 $H\gg\Gamma$ 时的近似齐次分量 $C_Xa^{-3}$。恒定 $\Gamma$ 时的弛豫时间为 $\Gamma^{-1}$，累积贡献乘 $e^{-\Gamma\Delta t}$。从红移 $2.33$ 到今天的密度降幅为 $\delta_X=1-\varepsilon_X(z=0)/\varepsilon_X(z=2.33)$。

[历史拟合、换样本与常数弛豫增长对照](2026-12-05-relaxation.md)

### 单参数解冻与 Mirage

**文献对照。** Linder 对照使用 $1+w_X(a)=(1+w_{X,0})a^3[3/(1+2a^3)]^{2/3}$、$w_{X,0}\ge-1$。Mirage 的文献定义为 $w_X(a)=w_{X,0}+w_a(1-a)$、$w_a=-3.66(1+w_{X,0})$。两者的密度由流体守恒式求出。本块 $a,w_X,w_{X,0},w_a$ 均无量纲。[常数、载荷和解冻记录](2026-12-05-relaxation.md) · [Mirage 定义](https://doi.org/10.1103/PhysRevD.111.023532)

### 动态推力与方案 A

**动态推力已停止推进。** 独立守恒密度正比于 $H^2$ 的写法，在平直、无辐射、无压物质单独守恒下给出 $E^2=a^{-3}$。该独立守恒写法已在上述假设下排除。直接向加速度方程加项的历史模型已搁置，归档公式为

$$
\mathcal A_{\rm bg}=-4\pi G\rho_m/3+\mathcal A_{\rm push,0}E^2,\quad
\beta_{\rm push}=\mathcal A_{\rm push,0}/H_0^2,\quad
C_m=\frac{\Omega_{m,0}}{1+2\beta_{\rm push}},\quad
E^2=C_m a^{-3}+(1-C_m)a^{-2(1-\beta_{\rm push})}.
$$

本块 $\mathcal A_{\rm bg},\mathcal A_{\rm push,0}$ 为 GeV²，$\rho_m$ 为 GeV⁴，$G$ 为 GeV⁻²；$\beta_{\rm push},C_m,E,a$ 均无量纲。$\mathcal A_{\rm push,0}/H_0^2$ 为无量纲比值。

方案 A 已归档，近期才开启的主张已放弃，较早饱和仍与原拟合相容。计算取平直距离几何，积分齐次项 $C_{\rm push}/a^2$ 为零，半幅红移 $z_{\rm on}=a_{\rm on}^{-1}-1$。

$$
\begin{gathered}
\mathcal A_{\rm push}(a)=\frac{\mathcal A_{\rm push,\infty}}{1+(a_{\rm on}/a)^{3n_{\rm on}}},\quad
F_{\rm push}=2a^{-2}\int_0^a a'\mathcal A_{\rm push}(a')\,da',\\
H^2=H_0^2\Omega_{m,0}a^{-3}+F_{\rm push},\qquad w_{\rm push}=-(1+2\mathcal A_{\rm push}/F_{\rm push})/3 .
\end{gathered}
$$

本块 $\mathcal A_{\rm push},F_{\rm push},H^2$ 为 GeV²；$a,a_{\rm on},z_{\rm on},n_{\rm on},\Omega_{m,0},w_{\rm push}$ 无量纲。积分号内 $a'\mathcal A_{\rm push}(a')da'$ 为 GeV²，故 $F_{\rm push}$ 与 $H^2$ 同单位。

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

**本块字符注释。** $a_{\rm dir}$ 为 GeV，$\Sigma_E,\Sigma_m$ 为 GeV³，$\kappa_E,\kappa_m$ 为 GeV⁻³，$\gamma_g,G$ 为 GeV⁻²，$\mathbf g$ 为 GeV。$\kappa_E\Sigma_E$ 与 $\kappa_m\Sigma_m$ 均无量纲，故指数项合法。

减弱量的二阶展开为 $a_{\rm dir,0}-a_{\rm dir}=\gamma_g\Sigma_E-q_{\rm sh}\Sigma_E^2+O(a_{\rm dir,0}(\kappa_E\Sigma_E)^3)$，其中 $q_{\rm sh}=a_{\rm dir,0}\kappa_E^2/2$，故 $\kappa_E=2q_{\rm sh}/\gamma_g$、$a_{\rm dir,0}=\gamma_g^2/(2q_{\rm sh})$。$q_{\rm sh}$ 的单位为 GeV⁻⁵。

旧模型另假设背景方向推力与真空能量密度成正比。由 $\gamma_g=a_{\rm dir,0}\kappa_E$，在给定衰减系数时，斥力场强也与真空能量密度成正比。沿用线性响应中用 $\chi$ 表示响应系数的惯例，记 $\chi_{\rm vac}$ 为**单位真空能量密度对应的斥力场强**。

$$
\gamma_g=\chi_{\rm vac}\varepsilon_{\rm vac},\qquad
\varepsilon_{\rm vac}=\frac{\gamma_g}{\chi_{\rm vac}}.
$$

$\chi_{\rm vac}$ 的自然单位为 GeV⁻⁶，SI 单位为 $\mathrm{m^2\,s^2/kg^2}$。若再将此真空能按 GR 宇宙学常数项计入，得到 $\Lambda=8\pi\gamma_g^2/(c^2\chi_{\rm vac})$，单位为 GeV²。$\chi_{\rm vac}$ 尚无独立定标。[原始推导](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/4b65e9c/README.md#3-从背景推力走到宇宙学常数) · [线性响应记号](https://edu.itp.phys.ethz.ch/hs10/stat/lecture_notes.pdf#page=114)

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

**本块字符注释。** $g_{11,z},g_{10,z},g_{01,z},g_{00,z},\Delta g_z$ 均为 GeV；$\Sigma_{m,1},\Sigma_{m,2},\Sigma_{m,b}$ 为 GeV³；$\hat{\mathbf n},\hat{\mathbf z}$ 无量纲；$d\Omega$ 为立体角微元（sr，无量纲）。$G\kappa_m\Sigma_{m,1}\Sigma_{m,2}$ 的单位为 GeV。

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

**本块字符注释。** $R_i,t_i,d_i,L_i$ 为 GeV⁻¹；$\rho_i,\Sigma_{\perp,i},\Sigma_{m,i}$ 为 GeV⁴、GeV³、GeV³；$M_i$ 为 GeV；$\mu,\theta,\theta_*$ 无量纲；$\Delta g_z,g_{i,\rm lin}$ 为 GeV。方括号中的 $t_i+\sqrt{d_{i,-}^2+R_i^2}-\sqrt{d_{i,+}^2+R_i^2}$ 为 GeV⁻¹，乘以 $G\rho_i$ 后为 GeV。

脚本以 $\mu=d_{i,\pm}/\sqrt{d_{i,\pm}^2+R_i^2}$ 分割积分区间，在 $\Sigma_{m,b}=0$ 下计算精确交叉项的幅值。两盘均在正轴方向时，由 $1-e^{-x}\le\min(1,x)$ 得 $|\Delta g_z|\le G\int\min(\Sigma_{m,1},\Sigma_{m,2})(\hat{\mathbf n}\cdot\hat{\mathbf z})\,d\Omega\le g_{\rm far,lin}$。日食类比用 $d\mathbf g_\odot=G\Sigma_{m,\odot}\hat{\mathbf n}\,d\Omega$、$d\mathbf g_{\rm cross}\simeq-\kappa_m\Sigma_{m,\rm Moon}d\mathbf g_\odot$。在原实验响应和潮汐处理可移用的条件下，$\kappa_m\lesssim2.6\times10^{-16}\ \mathrm{m^2/kg}$、$\kappa_E\lesssim2.9\times10^{-33}\ \mathrm{m^2/J}$、$|\Delta g_z|\lesssim1.23\times10^{-22}\ \mathrm{m/s^2}$。[弱场、日食与双盘记录](../weak-field-superposition.md) · [脚本](../dual_disk.py) · [信号曲线](../dual-disk-constraints.svg)

### v2.3 标量–高斯–博内

**已搁置。** 自然单位下 $m_{\rm eff}^2=m_\chi^2+\xi\mathcal R-\alpha_{\rm GB}\mathcal G_{\rm GB}$。$\xi$ 是 Ricci 耦合，$\alpha_{\rm GB}$ 是 GB 耦合，$\mathcal G_{\rm GB}$ 是 GB 不变量。近 de Sitter 取 $\mathcal R\simeq12H^2$、$\mathcal G_{\rm GB}\simeq24H^4$；平直辐射主导有 $\mathcal G_{\rm GB}=-24H^4$。忽略宇宙学背景的 Schwarzschild 无质量极限给出线性起点 $\sqrt{\alpha_{\rm GB,crit}}\simeq0.852\,GM/c^2$。自然单位下 $m_{\rm eff}^2,m_\chi^2,\mathcal R$ 为 GeV²，$\mathcal G_{\rm GB}$ 为 GeV⁴，$\xi$ 无量纲，$\alpha_{\rm GB}$ 为 GeV⁻²，$\sqrt{\alpha_{\rm GB}}$ 为 GeV⁻¹。[参数限制与适用前提](../README.md)

### v3.0 环境屏蔽

**已搁置此标准屏蔽与近期百分比级变引力的组合。** Jordan 表象用 $F_{\rm J}=1-s_{\rm J}a^{n_{\rm J}}$，$s_{\rm J}$ 和 $n_{\rm J}$ 分别是振幅和形状指数。$\mathcal A_{\rm J}=F_{\rm J}^{-1/2}$ 为共形因子，$G/F_{\rm J}$ 为背景有效引力耦合。在归档的环境屏蔽条件下，$|\Delta\ln\mathcal A_{\rm J}|\lesssim10^{-6}$ 对应 $|\Delta G/G|\lesssim2\times10^{-6}$ 的典型量级。本块 $F_{\rm J},\mathcal A_{\rm J},s_{\rm J},n_{\rm J},a$ 均无量纲，$G/F_{\rm J}$ 与 $G$ 同单位。[拟合与适用条件](../README.md)

### 附录专用符号

| 统一符号 | 含义 | 自然单位（$c=\hbar=1$） | 旧稿查档 |
|---|---|---|---|
| $\mathcal A_{\rm push},\mathcal A_{\rm push,0},\mathcal A_{\rm push,\infty},F_{\rm push},a_{\rm on},z_{\rm on},n_{\rm on}$ | 历史动态推力贡献、当前值、饱和值、积分项、方案 A 半幅尺度、半幅红移、开启指数 | GeV²、GeV²、GeV²、GeV²、无量纲、无量纲、无量纲 | $k,F,a_*,z_*,n$ |
| $n_{\dot V},n_{\rm resp},g_{\rm pk},b_{\rm pk},z_{\rm pk}$ | 背景幂指数、固定驱动响应指数、自由峰位偏移、斜率、峰位红移 | 均为无量纲 | 幂律原用 $n,m$，自由峰位原用 $g,b$ |
| $x_V,C_X,C_m,\beta_{\rm push},y,s_{\rm drv}$ | 体积增长比、齐次项系数、物质项系数、推力比、归一化储能密度、归一化驱动 | 均为无量纲 | $C_Xa^{-3}$ 为被移除的早期齐次分量 |
| $\Gamma,\Gamma_0,\Gamma_{\rm eff},\gamma_{\rm rel},f_{\rm load},\Theta$ | 常数弛豫率、载荷率尺度、有效率、无量纲率、储能载荷比例、膨胀标量 | GeV、GeV、GeV、无量纲、无量纲、GeV | 载荷 $F$ 改为 $f_{\rm load}$；今天有效率为 $\Gamma_0 f_{\rm load}(0)$ |
| $a_{\rm dir},a_{\rm dir,0}$ | 方向推力、背景方向推力，均按单位惯性质量和单位立体角计 | GeV、GeV | $A,A_0$ |
| $\chi_{\rm vac}$ | 旧模型中单位真空能量密度对应的斥力场强 | GeV⁻⁶ | [原始推导](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/4b65e9c/README.md#3-从背景推力走到宇宙学常数) |
| $\Sigma_E,\Sigma_m,\Sigma_\perp,\kappa_E,\kappa_m,\Delta g_z$ | 能量柱密度、质量柱密度、薄盘面密度、能量/质量衰减系数、四状态交叉加速度 | GeV³、GeV³、GeV³、GeV⁻³、GeV⁻³、GeV | $\Sigma,C,\sigma_i,\kappa,h,D_z$ |
| $q_{\rm sh}$ | 指数衰减二阶项系数 | GeV⁻⁵ | 原式未列入符号表；满足 $q_{\rm sh}=a_{\rm dir,0}\kappa_E^2/2$；勿与减速参数 $q$ 混用 |
| $R_i,t_i,d_i,\rho_i,L_i,\mu,\theta,\theta_*,M_i,g_{i,\rm lin}$ | 盘半径、厚度、中心距、密度、射线路径、方向余弦、极角、共同半角、盘质量、线性加速度 | GeV⁻¹、GeV⁻¹、GeV⁻¹、GeV⁴、GeV⁻¹、无量纲、无量纲、无量纲、GeV、GeV | $\Sigma_{\perp,i}=\rho_i t_i$ 为面密度 |
| $\delta_X$ | 指定红移间的储能密度降幅 | 无量纲 | $D$ |
| $\mathcal G_{\rm GB},F_{\rm J}$ | GB 不变量、Jordan 引力调制 | GeV⁴、无量纲 | Jordan 引力调制曾写作 $F$ |
| $\xi,\alpha_{\rm GB},m_{\rm eff}$ | Ricci 耦合、GB 耦合、有效质量 | 无量纲、GeV⁻²、GeV | $\sqrt{\alpha_{\rm GB}}$ 为 GeV⁻¹ |
| $s_{\rm J},n_{\rm J}$ | Jordan 调制振幅、形状指数 | 均为无量纲 | $F_{\rm J}=1-s_{\rm J}a^{n_{\rm J}}$ |
