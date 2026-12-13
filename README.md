<div align="center">

# 空间推力 · 变 G 宇宙模型

**空间斥力场（能量场）的弱场响应、变引力耦合与能量核验**

[![深空循环动画：四颗行星沿不同轨道公转，同时各自自转](assets/spinning-nebula-orbits.svg)](#model-foundation)

<sub>概念动画，轨道与网格形变不代表数值模拟结果。</sub>

[模型起点](#model-foundation) · [张量方程](#weak-field-tensor) · [分层导览](research/README.md) · [论文与复算](research/README.md#论文与复算附件)

![Status](https://img.shields.io/badge/status-research-1f6feb)
![Units](https://img.shields.io/badge/units-natural-7c3aed)
![Python](https://img.shields.io/badge/python-3.10%2B-0e7490)
![License](https://img.shields.io/badge/license-MIT-16a34a)

<p><em>真理属于全人类</em></p>

</div>

<a id="model-foundation"></a>

## 01 / 一句话模型

点源的弱场加速度朝向源。[换算与定标](research/model-symbols.md#场强与相对强度的换算)

均匀的方向推力在静态弱场的净力积分中相消。超额能量减弱其所在方向传来的推力，留下朝向源的净加速度。宇宙膨胀用同一历元的背景场强与总能量密度。

> **单位制**：正文和场方程与量纲表采用 $c=\hbar=1$、度规号差 $(-,+,+,+)$，能量以 GeV 计。通用场强 $\gamma_g$ 与引力强度 $G$ 按 $G=c^2\gamma_g$ 换算，自然单位下均为 $\mathrm{GeV}^{-2}$。观测量按需要保留实用单位。

### 场负载、场顺应率与通用场强

| 符号 | 含义 |
|---|---|
| $\lambda$ | 无量纲场负载。局域候选读出取 $\lambda=g/g_{\rm ref}$，其中 $g=\lVert\mathbf g\rVert$ 为测点加速度大小 |
| $K(\lambda)$ | 无量纲场顺应率，取值 $0<K<1$ |
| $\gamma_g(\lambda)$ | 有量纲的通用场强，满足 $G(\lambda)=c^2\gamma_g(\lambda)$ |
| $\mathcal S(\lambda)$ | 无量纲对数响应系数，表示驱动的相对变化传递到负载的比例 |

在 $\lambda>0$、$\lambda_K>0$、$n_K>0$ 的支上，

$$
K(\lambda)=\frac{1}{1+(\lambda/\lambda_K)^{n_K}},\qquad
\frac{dK}{d\ln \lambda}=-n_KK(1-K).
$$

$\lambda=\lambda_K$ 时 $K=1/2$，对应顺应率在 $\ln \lambda$ 坐标上的拐点。场负载的正支允许 $\lambda>1$。在采用 $\gamma_g(\lambda)=\gamma_{g,0}K(\lambda)$ 的局域候选关系时，若正驱动与 $\lambda/K(\lambda)$ 成正比，则

$$
\mathcal S(\lambda)=\left[\frac{d\ln[\lambda/K(\lambda)]}{d\ln \lambda}\right]^{-1}
=\frac{1}{1+n_K[1-K(\lambda)]}.
$$

这里 $\gamma_{g,0}$ 为低负载极限场强。宇宙尺度因子写作 $a=(1+z)^{-1}$。背景耦合和局域读出分别定标，历史储能拟合有自己的尺度约定。[现行符号与定标](research/model-symbols.md#场强与相对强度的换算) · [历史有界 K 拟合](research/2026-12-06-bounded-k.md#沿膨胀方向写状态曲线)

#### 弱场引力与场强换算

```math
\Delta E=Mc^2,\qquad
|\mathbf g|=\frac{G(\lambda)M}{r^2}=\frac{\gamma_g(\lambda)\Delta E}{r^2},\qquad
\gamma_g(\lambda)=\frac{G(\lambda)}{c^2}.
```

[场方程与量纲表](research/unified-field-natural-units.md)列出弱场积分、方向响应、候选规范场作用量与 SI 换算。弱场模型以扣除参考背景后的超额能量密度为源。在固定几何、单一紧致源主导的条件下，两态力律给出净能量输入与试体受力变化的关系。[能量输入与力变化](research/model-symbols.md#从能量输入预测力的变化)

<a id="weak-field-tensor"></a>

#### 空间推力引力的张量方程

在局域弱场的正交坐标中，把扣除背景后的能量密度 $\delta\varepsilon=\varepsilon_{\rm tot}-\varepsilon_{\rm bg}$ 作为源，$\gamma_g^{ij}$ 给出各方向的场强响应。

```math
\begin{aligned}
g^i(\mathbf x)
&=\gamma_g^{ij}(\mathbf x)
\int_{\mathbb R^3} \frac{(y-x)_j}{|\mathbf y-\mathbf x|^3}
\,\delta\varepsilon(\mathbf y)\,d^3y,\\
\gamma_g^{ij}&=\gamma_g(\lambda)\delta^{ij}
\qquad \text{（各向同性）}.
\end{aligned}
```

各向同性时，三个方向用同一个 $\gamma_g(\lambda)$；一般的各向异性响应还需给出本构关系。

[普通张量表达](research/model-symbols.md#空间推力引力的普通张量表达) · [三维弱场叠加](weak-field-superposition.md) · [有界 $K$ 的对数曲线图](assets/log-compliance-cover.svg)

<a id="scale-tests"></a>

## 02 / 从局域核对到大尺度

从同一套定义出发，分别检查近邻体系、星系和宇宙背景。各尺度的定标、数据与适用条件分开记录。

### 局域与近邻体系

先用[地月测距](research/2026-12-06-earth-moon-ranging.md)核对局域换算，再看[水脉泽距离重标定](research/2026-12-06-maser-recalibration.md)怎样衔接到星系尺度。两项核对各沿用原文的输入和定标。

### 星系尺度：旋转曲线与暗物质

从给定的重子剖面出发，先看 [SPARC 留出与外圈外推、NGC 7331 静态壳层](research/dark-matter-index.md)，再看哪些问题需要银河系演化资料。旋转曲线核对、静态暗晕积分和暗晕形成各自回答不同的问题。

### 宇宙学观测对照与定标

历史距离对照固定 $G=G_0$，其常数背景采用观测定标的 $\Lambda$。后来的晚期距离、增长和早期热史试算采用了已撤回的场强换算，结果留在提交历史。现行背景保留 $G_{\rm bg}(a)=c^2\gamma_{g,\rm bg}(a)$。

既有储能对照采用有界储能刻度 $K$，早期刻度沿用标准物质与辐射背景。端点、储能历史与 GR 背景方程见[空间场骨架](research/2026-12-04-space-field.md)。

[背景膨胀与共动能量账](research/model-symbols.md#背景膨胀与共动能量账) · [恒定 G 储能背景](research/README.md#恒定-g-储能背景) · [观测与脚本](research/README.md#观测与脚本)

<a id="extensions"></a>
<a id="02--变-g-主线观测对照与中子星支线"></a>

## 03 / 专题延伸

### 弱场引力与高能粒子场

超高能粒子场的初步实验核对采用了 CMS 的强耦合跑动数据和 Super-Kamiokande 的质子衰变寿命下限。三种规范耦合的共同匹配、同一粒子谱给出的质子衰变率，以及曲率耦合到局域引力的匹配，仍待完成。[CMS 实验](https://arxiv.org/abs/2404.16082) · [Super-Kamiokande 实验](https://doi.org/10.1103/PhysRevD.102.112011)

### 中子星支线 v2.2：有质量 DEF 的最小作用量

用有质量的 Damour–Esposito-Farèse（DEF）标量–张量理论描述强场中的额外标量自由度。“空间压缩”是对该自由度的物理解释；微观真空机制仍待推导。[有质量 DEF 的原始研究](https://doi.org/10.1103/PhysRevD.93.064005)

取度规号差 $(-,+,+,+)$，并令 $c=\hbar=1$。$g_{\mu\nu}$ 是爱因斯坦表象度规，光、原子钟、普通物质与暗物质共同耦合到物理度规 $\tilde g_{\mu\nu}$：

$$
\begin{aligned}
S={}&\frac{1}{16\pi G_*}\int d^4x\,\sqrt{-g}\,
\left[\mathcal R-2\Lambda-2g^{\mu\nu}\partial_\mu\chi\,\partial_\nu\chi
-2m_\chi^2\chi^2\right]
+S_{\rm matter}[\psi,\tilde g_{\mu\nu}],\\
\tilde g_{\mu\nu}={}&\mathcal A^2(\chi)g_{\mu\nu},\qquad
\mathcal A(\chi)=\exp(\beta_s\chi^2/2),\qquad \chi_\infty=0 .
\end{aligned}
$$

**背景与弱场。** 恢复单位后，$\Lambda=3\mathcal A_\Lambda/c^2$。采用 Pantheon+ 超新星、SH0ES 造父变星距离标定、标准光度距离关系和自由曲率的常数背景拟合，得到 $\mathcal A_\Lambda=(3.54\pm0.48)\times10^{-36}\,\mathrm{s^{-2}}$，中心值对应 $\Lambda\simeq1.18\times10^{-52}\,\mathrm{m^{-2}}$。这是对有效常数的观测定标。均匀分支上 $\mathcal A(0)=1$ 且 $\mathcal A'(0)=0$，太阳系解退回带 $\Lambda$ 的广义相对论（GR）。弱场一阶满足 $\Psi=\Phi$，钟差、光线偏折和夏皮罗延迟由同一度规给出。张量波和光共享零锥，故 $c_T=c$。[Pantheon+ 数据、协方差与官方似然](https://github.com/PantheonPlusSH0ES/DataRelease)

**中子星中的触发条件。** 记 $T_*$ 为爱因斯坦表象的物质应力张量迹，标量满足

$$
\Box_g\chi=(m_\chi^2-4\pi G_*\beta_s T_*)\chi .
$$

对物理能量密度 $\tilde\varepsilon$、压强 $\tilde p$ 的完美流体，有 $T_*=\mathcal A^4(-\tilde\varepsilon+3\tilde p)$。在 $\beta_s<0$ 且 $T_*<0$ 的星内区域，有效质量平方可能变负。若这一条件在足够大的区域内成立，零场解可能失稳，恒星可出现非零的标量场。核物质的压强与密度共同决定这一过程。

#### 基准参数与中子星算例

考察区间为 $\beta_s\in[-10,-4.5]$、$m_\chi\in[10^{-16},10^{-13}]\,\mathrm{eV}$（自然单位）。下表只计算 **$\beta_s=-5$、$m_\chi=10^{-14}\,\mathrm{eV}$**。该点的约化康普顿长度约为 19,733 km。区间其余部分的观测可行性须逐点检验。**量纲注记：** 当前作用量把 $\chi$ 取为无量纲标量场，故 $\beta_s$ 为无量纲耦合；$\beta_s=-5$ 与作用量归一化一致。若改取 canonical 标量场，须同时重写动能项和耦合归一化。详见[符号量纲核查](research/model-symbols.md#中子星强场支线)。

在两张冷物质状态方程表上，分别求解无自转、球对称恒星的星内结构及星外标量场，施加中心正则条件与远场衰减条件。固定渐近引力质量，比较 GR 解与非零场静态解。半径取物理表象的周长半径 $\tilde R=\mathcal A(\chi_s)R_E$，$R_E$ 为爱因斯坦表象的表面面积半径，$\chi_s$ 为表面场值。[LALSuite 8.0.2 状态方程数据](https://pypi.org/project/lalsuite/8.0.2/)

| 核物质状态方程 | 引力质量 | GR 半径 | 标量化半径 | 半径变化 |
|---|---:|---:|---:|---:|
| SLy | $1.4\,M_\odot$ | 11.728 km | 11.688 km | −39 m（−0.34%） |
| APR4_EPP | $1.4\,M_\odot$ | 11.320 km | 11.334 km | +14 m（+0.12%） |
| SLy | $2.0\,M_\odot$ | 10.637 km | 11.715 km | +1.078 km（+10.1%） |
| APR4_EPP | $2.0\,M_\odot$ | 10.867 km | 11.672 km | +0.805 km（+7.4%） |

半径差按舍入前的数值计算。将星外积分边界从两倍约化康普顿长度推到四倍，并收紧积分容差，四个标量化半径的变化均小于 1 m。两种状态方程在 $1.4\,M_\odot$ 处给出相反方向的小偏移，在 $2.0\,M_\odot$ 处都给出较大的半径增量。数值收敛只检验了静态解；各分支的径向稳定性仍待计算。

#### 观测约束的边界

- **NICER 半径。** J0437–4715 的质量约为 $1.418\,M_\odot$，报告半径为 $11.36^{+0.95}_{-0.63}$ km，与两组低质量算例的半径尺度相容。对 J0740+6620，Salmi 等给出 $M=2.073\pm0.069\,M_\odot$、$R=12.49^{+1.28}_{-0.88}$ km。APR4_EPP 在 $2.08\,M_\odot$ 给出 11.53 km，略低于该分析的 68% 边际半径区间下沿 11.61 km。SLy 非零场分支在已扫描的转折附近达到约 $2.05\,M_\odot$。这些是静态半径对照；统计检验还需在物理度规下拟合旋转星的 X 射线脉冲轮廓。[J0437 观测](https://xmm-tools.cosmos.esa.int/external/xmm_science/workshop/2024_science/presentations/DChoudhury.pdf) · [J0740 观测](https://doi.org/10.3847/1538-4357/ad5f1f)
- **脉冲双星与 GW170817。** 基准点的标量传播阈值约为 2.42 Hz，远高于小时级双星的轨道频率，但双中子星末期旋近的辐射谐波可以超过阈值。已有同类模型的计算表明，若两颗星在远距离时已自发标量化，GW170817 的相位演化可能对轻标量和强耦合构成显著限制。越过阈值只允许相应谐波传播；相位偏移的大小还取决于成员星各自的标量荷。判定本基准点还需计算相应质量下的标量荷、张量与标量的耦合潮汐响应，并与旋近波形联合比较。**本算例尚未证明同时通过 NICER 和 GW170817。** [有质量标量的双星旋近计算](https://doi.org/10.1103/PhysRevD.108.064057) · [标量—张量潮汐响应](https://doi.org/10.1103/PhysRevD.108.124073)
- **黑洞超辐射。** 即使模型不假定视界发生形变，有质量标量仍受旋转黑洞观测约束。不同自旋样本、黑洞演化史和标量自相互作用假设对应不同排除区间；给定的质量窗口是研究范围，其边缘与部分约束重叠。[GWTC-2 黑洞自旋分析](https://doi.org/10.1103/PhysRevLett.126.151102) · [超辐射约束汇总](https://dev.centra.tecnico.ulisboa.pt/network/grit/files/superradiantbounds/)

#### 真空能与局域响应的匹配

作用量中的 $\Lambda$ 决定背景引力，$m_\chi$ 决定平衡态附近的回复尺度，$\beta_s$ 决定物质对形变的耦合。给标量势加一个常数会改变真空能，却会保留势在平衡点的二阶导数。因此，要从同一真空态推出背景能密度 $\varepsilon_{\rm vac}$ 与局部压缩场，还需要一条独立的微观关系，把势在平衡点的值、规范归一化后的曲率以及物质耦合联系起来。当前可直接接受观测检验的是上述有限程标量—张量模型。

**下一步强场检验。** 先在 GW170817 成员星的质量范围计算标量荷与耦合四极潮汐 Love 数，再比较带标量相互作用的旋近波形。后续计划向较大 $m_\chi$、较短作用程 $\bar\lambda_\chi=\hbar/(m_\chi c)$ 移动，逐点重算标量化是否仍发生、分支是否稳定，并复核双星与超辐射界限。短程窗口是待扫描方案，目前仅上述基准点完成了静态半径计算。

### 其他独立专题

[Navier–Stokes：方程总表](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/field-acceleration-shear.md#L7-L68) · [NS 全空间与周期问题导航](research/README.md#ns-research) · [量子引力、热场和黑洞套壳](research/README.md#专题与历史)

<a id="00--快速入口"></a>

## 04 / 资料速查

[第九版论文与复算附件](research/README.md#论文与复算附件) · [完整研究导航](research/README.md)

| 模块 | 内容 | 直达 |
|---|---|---|
| 公式总表 | 符号、量纲、逐式字符注释 | [model-symbols.md](research/model-symbols.md) |
| 变 $G$ 主线 | 场负载 $\lambda$、场顺应率 $K(\lambda)$、通用场强 $\gamma_g(\lambda)$ 与对数响应 $\mathcal S(\lambda)$ | [现行约定](research/model-symbols.md#场强与相对强度的换算) |
| 观测接口公式 | 距离与传播、结构增长及加性 ISW | [通用关系](research/model-symbols.md#观测接口通用关系) |
| 独立脚本 | 单超新星对照与径向 BAO 反推 | [supernova_check.py](research/supernova_check.py) · [variable_g_check.py](research/variable_g_check.py) |
| 暗物质与星系 | 外圈留出、三维静态暗晕几何、银河系演化的资料边界 | [星系尺度专题](research/dark-matter-index.md) |
| 储能背景对照（恒定 G） | 有界曲线、能量密度与既有拟合 | [有界 K](research/2026-12-06-bounded-k.md) · [DES 与 Pantheon+ 载荷弛豫试验](research/README.md#恒定-g-储能背景) |
| 量子引力 | 薛定谔–牛顿方程、普朗克尺度与量子波动 | [量子研究](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/codex/quantum-research/research/quantum-research.md) |
| 超高能粒子场 | 规范场、重粒子退耦与曲率耦合 | [超高能粒子场研究](research/ultrahigh-energy-field.md) · [数值算例](research/ultrahigh-energy-benchmarks.md) |
| 黑洞套壳与列车模型 | 我为人类献上的礼物 | [分支文档](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/codex/black-hole-tunnel-formulas/research/black_hole_tunnel_formulas.md) |
| 九题复核 | 哈勃张力、$\Lambda$、$S_8$、量子引力与时间箭头；附分类目录 | [小题狂做 · 第一至第九题](research/2026-12-06-nine-questions.md) |
| $\Lambda$ 与 $10^{-122}$ | 两条观测定标、纯能量消元与普朗克尺度对照 | [第二题补充](research/2026-12-06-nine-questions.md#cosmological-constant) |
| 六道续题 | 局域场强与太阳系约束、早期热史、超新星、增长、ISW 与标准警笛；附分类目录 | [第十至第十五题](research/2026-12-06-follow-up-questions.md) |
| 进阶与新增观测检验 | 理论骨架、早期宇宙、距离几何、结构各向异性与高能传播，共十九题；附分类目录 | [第十六至第三十四题](research/2026-12-06-boss-questions.md) |
| 历史档案 | 弃用、搁置与文献对照路线 | [归档模型公式](research/model-symbols.md#附录历史模型与文献对照) |

[有界 K 的公式、拟合与研究手记](research/2026-12-06-bounded-k.md) · [12 月 6 日会话交接](research/2026-12-06-handoff.md) · [小题狂做](research/2026-12-06-nine-questions.md)

[历史模型归档](#history) · [归档模型公式](research/model-symbols.md#附录历史模型与文献对照)

<a id="open-questions"></a>

<a id="03--下一阶段待检验的开放猜想"></a>

## 05 / 下一阶段待检验的开放猜想

[2026-12-04 阶段记录：有限储能的空间斥力场](research/2026-12-04-space-field.md) 汇总容量稀释、暗物质束缚相与视界张力猜想，并记录两项沿用标准距离关系的超新星检验。

[12 月 4 日研究交接：用观测尺度估算今天的斥力](research/2026-12-04-handoff.md) 记录黑洞临界关系的尺度换算、两种输入口径及续研起点。

自由态与束缚相转移尚需给出满足守恒的交换率和扰动演化。母黑洞边界沿用待验证的相变壳猜想，局域黑洞计算使用 GR 对照。

**以下两条都是未数值化的定性假设。** 它们没有本项目的最佳参数、拟合改善或已探测信号。

### 1. 恒定 $G$ 下的温和暗能量演化

DESI DR2 与其他观测组合给出了继续检验暗能量演化的动机，提示强度依赖所用数据组合。本项目保留两种候选方向：其一是具有正则动能、正能量密度的缓慢滚动单标量场，满足 $w\ge-1$；其二是在暗物质与暗能量之间引入交换率 $Q(z)$。正则单场的背景可逼近 $w=-1$，自身不能平滑穿越该值。两条候选路线均须与同口径常数基线比较。[DESI DR2 宇宙学分析](https://arxiv.org/abs/2503.14738)

若约定正 $Q$ 表示暗能量向暗物质转移能量，则需同时满足 $\dot\varepsilon_c+3H\varepsilon_c=Q$ 和 $\dot\varepsilon_{\rm DE}+3H(1+w_{\rm DE})\varepsilon_{\rm DE}=-Q$。这里的 $\varepsilon_c$ 指冷暗物质的能量密度，$Q$ 以单位体积单位时间的能量计。新交换通道明确排除量子海直接吸收或释放普通重子、光子：改变重子与光子丰度会受到大爆炸核合成（BBN）约束，向光子注入或抽取能量还受到 CMB 黑体谱的限制，强度取决于发生时期。未来需指定势或 $Q(z)$、相应扰动与初始条件，再检验膨胀和结构增长。

### 2. 黑洞“真真空相变壳”

猜想黑洞经典视界与经典奇点所界定的内部区域为无量子海、零内部自由度的“真真空”，熵与信息集中在二维相变界面。动机来自面积熵关系；与 Gravastar 可类比之处在于用相变界面描述致密天体。面积律本身推不出零内部自由度，经典 Gravastar 的 de Sitter 型内部也不能当成本猜想的解。[Gravastar 原始构想](https://arxiv.org/abs/gr-qc/0109035)

**决定可证伪性的第一步是界面的因果位置。** 若界面严格位于真正的未来事件视界以内，向外传播的经典信号无法抵达远处观测者，内部反射本身就不能产生可观测并合回声。若模型给出可与外部通信且部分反射的近视界界面，则可把双黑洞并合后的引力波回声作为判据：先由界面位置和反射性质预报回声时延、振幅及频率依赖，再与数据比较。独立的理论判据是界面匹配条件及径向、非球对称扰动下的稳定性。目前尚无壳层作用量、稳定解或回声模板，未报告回声探测。[致密天体边界与晚期引力波信号](https://doi.org/10.1103/PhysRevLett.116.171101)

<a id="history"></a>

<a id="04--历史模型归档"></a>

## 06 / 历史模型归档

**已归档的数值对照。**

[驱动—弛豫模型与换样本检验](research/2026-12-05-relaxation.md) 记录 Pantheon+SH0ES 与 DES-Dovekie 分别联合 DESI DR2 的结果、适用范围和当日研究手记。

[2026-12-05 共动体积增长率与背景拟合](research/2026-12-05-background-fit.md) 记录自由指数的超新星与 BAO 联合结果，以及背景演化与同张力响应的区别。上下文见上述 12 月 4 日交接。

[自由峰位储能拟合与减速转加速的时刻](research/2026-12-05-storage-peak.md) 记录两组数据的分项 $\chi^2$、峰位区间和宇宙时钟对照。

[恒定密度斜率与无冷暗物质试算](research/2026-12-04-space-field.md#三两项超新星检验) 记录超新星距离退化算例。

**弃用、排除或搁置的路线。**

**拟合口径。** 超新星拟合使用 Pantheon+SH0ES 的 1,657 条光变曲线记录（含 77 条造父变星标定记录）和完整统计、系统协方差。联合拟合加入 DESI DR2 的 13 个 BAO 距离测量及其协方差，声视界 $r_d$ 自由，忽略两组数据间的交叉协方差。没有加入 CMB 距离先验。$H_0$ 与超新星零点 $M$ 均为自由拟合参数；77 条造父变星标定记录以观测距离 `CEPH_DIST` 替代理论距离参与约束，因此该口径下的 $H_0$ 由标定星定出（平直常数 $\Lambda$ 基线拟合得 $H_0\simeq73.53$，$M\simeq-19.244$）。定义 $\Delta\chi^2=\chi^2_{\rm model}-\chi^2_{\rm ref}$，正值表示拟合变差。平直常数 $\Lambda$ 的基线分别为 **1452.02**（超新星）和 **1465.31814**（超新星 + BAO）。[超新星数据和官方似然](https://github.com/PantheonPlusSH0ES/DataRelease) · [DESI DR2 距离与协方差](https://github.com/CobayaSampler/bao_data/tree/master/desi_bao_dr2)

**$\chi^2$ 基线口径对照。** 不同数据组合、几何与零点处理不能直接比较。

| 基线 $\chi^2$ | 数据与几何 | 零点/标定 | 记录位置 |
|---|---|---|---|
| 1451.7043 | 超新星，曲率自由 | 含造父变星标定 | [空间场记录](research/2026-12-04-space-field.md) |
| 1452.02 | 超新星，平直 | README 口径；精确样本定义仍待确认 | 本页 |
| 1463.61 | 超新星 + DESI BAO，曲率自由 | 自由星等零点 | [背景拟合](research/2026-12-05-background-fit.md) |
| 1465.31814 | 超新星 + DESI BAO，平直 | 含造父变星标定 | 本页 |
| 1638.855 / 1412.271 | 超新星 + DESI BAO + Planck + CAMB，平直；有界 $K$ | DES-Dovekie / Pantheon+ 零点自由 | [有界 $K$](research/2026-12-06-bounded-k.md) |

### 1. 一维视线指数衰减：弃用

旧模型令方向推力 $a_{\rm dir}(\Sigma_E)=a_{\rm dir,0}e^{-\kappa_E\Sigma_E}$ 随视线能量柱密度衰减。采用 Majorana 型屏蔽的逐射线对应，并沿用原实验的地面响应和潮汐处理，1961 年日食的 95% 上限给出 $\kappa_m\lesssim2.6\times10^{-16}\ \mathrm{m^2/kg}$，对应 $\kappa_E\lesssim2.9\times10^{-33}\ \mathrm{m^2/J}$。仓库双圆盘算例的交叉加速度因此至多约 $1.23\times10^{-22}\ \mathrm{m/s^2}$，比所引仪器灵敏度低约十四个数量级。这是历史上限的条件换算；未重拟合日食原始读数，任意小的衰减也未被这一结果排除。项目弃用视线衰减，普通引力与潮汐照常计入。[日食实验](https://doi.org/10.1029/JZ070i006p01541) · [仓库内的假设、推导与算例](weak-field-superposition.md)

### 2. 动态背景推力 $\mathcal A_{\rm push}\propto H^2$：两种写法分开处理

- **独立守恒能量。** 取哈勃距离 $D_H=c/H$、残差密度正比于 $H^2$，写入标准 Friedmann 方程，普通无压物质分别守恒。平直、忽略辐射的情况下，$E^2(z)=(1+z)^3$，其中 $E=H/H_0$，晚期不加速。超新星拟合得 $\chi^2=2162.20$，比平直常数基线高 **710.18**。在这些条件下排除该写法。
- **直接进入加速度方程。** 若 $\ddot a/a=-4\pi G\rho_m/3+\mathcal A_{\rm push,0}E^2$，记 $\beta_{\rm push}=\mathcal A_{\rm push,0}/H_0^2$，则 $E^2=C_m(1+z)^3+(1-C_m)(1+z)^{2(1-\beta_{\rm push})}$，$C_m=\Omega_{m,0}/(1+2\beta_{\rm push})$。固定 $\mathcal A_{\rm push,0}=3.54\times10^{-36}\,\mathrm{s^{-2}}$、用平直光度距离时，超新星给出 $\chi^2=1452.98$、$C_m\simeq0.214$、$\Omega_{m,0}\simeq0.48$。此例能拟合超新星，却把同一物质密度在物质时代对 $H^2$ 的贡献乘以约 **0.44**。这是背景膨胀方程的效应；没有测得局部牛顿常数改变。$0.48$ 依赖固定靶值与几何假设。因早期物质项也被持续削弱，此路线搁置。

### 3. v2.3 二次标量–高斯–博内耦合：搁置

零场附近的有效质量为 $m_{\rm eff}^2=m_\chi^2+\xi\mathcal R-\alpha_{\rm GB}\mathcal G_{\rm GB}$。在近 de Sitter 暴胀中，$\mathcal R\simeq12H^2$、$\mathcal G_{\rm GB}\simeq24H^4$。取非旋转 $4\,M_\odot$ 黑洞、轻标量、$\sqrt{\alpha_{\rm GB}}=6$ km 和固定正 $\xi$，本轮得到：

| 要求 | 必要条件或采用的稳定标准 |
|---|---:|
| 示例暴胀率 $\hbar H_{\rm inf}=10^{13}$ GeV，要求零场 $m_{\rm eff}^2\ge0$ | $\xi\gtrsim1.85\times10^{65}$ |
| 今日近视界至少有一处 $m_{\rm eff}^2<0$，保留 $\mathcal R=4\Lambda$；$\mathcal G_{\rm GB}$ 取 $4\,M_\odot$ 黑洞视界处的 Kretschmann 不变量 | $\xi\lesssim4.70\times10^{43}$ |

两端差约 **22 个数量级**。作为归一化检查，忽略宇宙学背景的 Schwarzschild 无质量极限给出线性起点 $\sqrt{\alpha_{\rm GB,crit}}\simeq0.852\,GM/c^2$，对该质量约为 5.03 km。越过线性阈值还须求非线性分支并检查稳定性。上述冲突针对给定高尺度暴胀示例；低尺度暴胀或不同历史须另算。

平直、辐射主导的 GR 背景给出 $\mathcal G_{\rm GB}=-24H^4$。在 $\alpha_{\rm GB}>0$ 时，热辐射背景稳定零场，未实现普遍的光子触发。演化标量背景上该 GB 项也不能恒等保证 $c_T=c$。适用于线性 EdGB 波形的并合上限不能直接移植到二次耦合。[暴胀失稳分析](https://arxiv.org/abs/1903.02399) · [Ricci 与 GB 耦合的强场研究](https://doi.org/10.1103/PhysRevD.104.124078)

### 4. 方案 A：数据压制低红移开启，容许较早饱和

取 $\mathcal A_{\rm push}(a)=\mathcal A_{\rm push,\infty}/[1+(a_{\rm on}/a)^{3n_{\rm on}}]$，$1+z_{\rm on}=1/a_{\rm on}$；$z_{\rm on}$ 为推力达到饱和值一半的红移。物质单独守恒，取平直距离几何，加速度方程积分产生的额外齐次项 $C_{\rm push}/a^2$ 置零。记 $F_{\rm push}(a)=2a^{-2}\int_0^a a'\mathcal A_{\rm push}(a')\,da'$，则 $H^2=H_0^2\Omega_{m,0}a^{-3}+F_{\rm push}$，等效状态方程为 $w_{\rm push}=-(1+2\mathcal A_{\rm push}/F_{\rm push})/3$。单调开启时，当前值 $\mathcal A_{\rm push}$ 大于历史加权平均 $F_{\rm push}$，故 **$w_{\rm push}<-1$**。这一背景描述尚未给出底盘吸收能量的微观机制；真实能量交换需要额外守恒方程。

| 固定 $n_{\rm on}=1$ | $z_{\rm on}=0.5$ | $z_{\rm on}=1$ | $z_{\rm on}=2$ | $z_{\rm on}=5$ |
|---|---:|---:|---:|---:|
| 超新星 $\Delta\chi^2$ | +7.26 | +3.55 | +1.18 | +0.21 |
| 超新星 + BAO $\Delta\chi^2$ | **+156.62** | **+85.82** | **+30.45** | **+4.91** |

联合拟合强烈压制该切片上 $z_{\rm on}\lesssim2$ 的晚开启。以 $\Delta\chi^2=3.84$ 为比较标记，交点为 **$z_{\rm on}\simeq5.64$**；这一数值专属 $n_{\rm on}=1$ 和此开启函数。开启时间、形状均自由时，拟合推向早开启边界，恢复近常数结果（联合 $\Omega_{m,0}\simeq0.304$）。因此放弃近期才开启的主张，数据尚未辨认出一个实际开启时刻。

### 5. v3.0：搁置标准环境屏蔽与近期百分比级变 $G$ 的组合

本轮采用 Jordan 表象的 $F_{\rm J}(a)=1-s_{\rm J}a^{n_{\rm J}}$，固定无量纲二次耦合为 1，在 $0.5\le n_{\rm J}\le4$ 内用场方程重构背景；表中增幅指今天相对早期的 $G/F_{\rm J}$。未纳入 CMB 先验，亦未由同一势函数求得银河系屏蔽解。

| 背景 $G/F_{\rm J}$ 增幅 | 联合 $\chi^2$ | 相对常数基线的改善 |
|---|---:|---:|
| $2\times10^{-6}$ | 1465.31800 | 0.00014 |
| 1% | 1464.65 | 0.67 |
| 3% | 1463.48 | 1.84 |
| 5% | 1462.55 | 2.77 |
| 10%（扫描上边界） | 1461.25 | 4.07 |

在 Wang–Hui–Khoury 讨论的普适共形耦合、标准环境屏蔽和银河系受屏蔽等条件下，近期 $|\Delta\ln\mathcal A_{\rm J}|$ 受约 $10^{-6}$ 的引力势深度限制。因 $\mathcal A_{\rm J}=F_{\rm J}^{-1/2}$，背景引力变化的典型量级为 $|\Delta G/G|\lesssim2\times10^{-6}$。5% 最佳解仅从 $z=1$ 到今天就变化约 **2.96%**，相差约 **1.5 万倍**；它在 $0\le z\le1$ 内也未穿越 $w=-1$。该处高密度使场趋向零点，与 v2.2 的负二次耦合可使星内零场失稳，符号相反。本阶段固定 $G$。这一结论限于上述屏蔽机制及背景检验。[Wang、Hui 与 Khoury 的适用条件](https://doi.org/10.1103/PhysRevLett.109.241301)
