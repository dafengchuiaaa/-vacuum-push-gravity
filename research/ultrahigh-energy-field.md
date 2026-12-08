# 超高能粒子场与引力耦合

本研究科目记录超高能粒子场的自由度、作用量和低能匹配规则。规范场、大一统希格斯场与附加动力学标量各有自己的动力学。与热场相接时，沿用[热力学与热场研究](thermal-research.md)的温度和辐射能量密度定义。空间斥力场（能量场）的符号沿用[物理公式总表](model-symbols.md)。

[三个数值算例](ultrahigh-energy-benchmarks.md)汇总规范耦合跑动、质子部分寿命和有限质量热场的计算。

## 一、单位与记号

采用四维时空、度规号差 $(-,+,+,+)$ 和自然单位 $c=\hbar=k_B=1$。温度按能量计，作用量 $S_{\rm act}$ 无量纲。

$$
S_{\rm act}=\int d^4x\,\sqrt{-g}\,\mathcal L,
\qquad [\mathcal L]=\mathrm{GeV}^4 .
$$

指标 $I,J,L$ 表示规范群生成元，避免与场负载 $a$ 混用。$g$ 为度规行列式，$g_{\rm GUT}$ 为规范耦合，$\mathcal R$ 为里奇标量，$D_\mu$ 为规范协变导数。

## 二、规范场与大一统希格斯场

非阿贝尔规范场采用正则归一化。

$$
\mathcal L_{\rm gauge}=-\frac14 F_{\mu\nu}^{I}F^{I\mu\nu}.
$$

$$
F_{\mu\nu}^{I}
=\partial_\mu A_\nu^{I}-\partial_\nu A_\mu^{I}
+g_{\rm GUT} f^{IJL} A_\mu^{J}A_\nu^{L}.
$$

$A_\mu^I$ 是规范势，$f^{IJL}$ 是所选规范群的结构常数。统一耦合可记为 $\alpha_{\rm GUT}=g_{\rm GUT}^2/(4\pi)$。

附件使用以下示例希格斯势。$\Phi$ 为大一统希格斯多重态，$v_{\rm GUT}$ 为其真空期望值的刻度。

$$
\mathcal L_{\rm H}
=-(D_\mu\Phi)^\dagger D^\mu\Phi-V_{\rm H}(\Phi).
$$

$$
V_{\rm H}(\Phi)=
\lambda_{\rm H}\left(\Phi^\dagger\Phi-\frac{v_{\rm GUT}^2}{2}\right)^2.
$$

规范群、希格斯表示及真空方向决定破缺后的对称性与重玻色子质量。附件中的 $M_{X,Y}=g_{\rm GUT}v_{\rm GUT}/\sqrt 2$ 是依赖表示与归一化的示例。$M_{\rm GUT}$、$v_{\rm GUT}$ 取 $10^{16}\,\mathrm{GeV}$ 量级及 $\alpha_{\rm GUT}\simeq1/25$ 也作为示例输入，具体值须由模型匹配给出。[PDG 大统一理论综述](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-guts.pdf)

## 三、重粒子退耦

在过程能量 $E\ll M_{X,Y}$ 时，附件用四费米子算符示意如何保留重粒子交换的低能影响。

$$
\mathcal L_{\rm eff}^{(6)}
=\frac{c_6}{M_{X,Y}^2}
  (\bar\psi_1\Gamma\psi_2)(\bar\psi_3\Gamma\psi_4).
$$

$\psi_i$ 为费米子场，$\Gamma$ 表示该算符的旋量结构，$c_6$ 为无量纲威尔逊系数。实际算符与系数由重粒子的电荷、耦合和匹配条件确定。$M_{X,Y}^{-2}$ 与引力耦合 $G$ 同量纲，这条量纲关系本身不给出两种耦合间的换算。[PDG 大统一理论综述](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-guts.pdf)

## 四、曲率耦合候选式

独立标量 $\phi$ 与希格斯场 $\Phi$ 可通过以下候选项影响曲率系数。

$$
\mathcal L_{\rm grav+\phi}
=\frac12 M_{\rm eff}^2\mathcal R
-\frac12 g^{\mu\nu}\partial_\mu\phi\,\partial_\nu\phi
-V_\phi(\phi).
$$

$$
M_{\rm eff}^2
=M_0^2-\xi_{\rm H}\Phi^\dagger\Phi-\xi_\phi\phi^2.
$$

在需要引力张量动能取正的背景上，要求 $M_{\rm eff}^2>0$。同一曲率系数可重新记为

$$
G_{\mathcal R}=\frac1{8\pi M_{\rm eff}^2}.
$$

这里 $G_{\mathcal R}$ 描述作用量的曲率项。与仓库的 $G(a)=c^2\gamma_g(a)$ 接轨，需要求出标量背景与局域弱场响应，再做低能匹配。今日观测定标 $G_0$ 给出的参考约化普朗克质量为 $(8\pi G_0)^{-1/2}\simeq2.435\times10^{18}\,\mathrm{GeV}$。若今天的非最小耦合项有贡献，常数参数 $M_0$ 也须通过匹配确定。[仓库弱场定标](model-symbols.md#弱场引力定标)

## 五、与热场的接口

热辐射能量密度 $\varepsilon_{\rm th}$、标量势和希格斯势都以 $\mathrm{GeV}^4$ 计。建立总能量账时，在同一背景和能量定义下计算各项贡献。若热浴的自由能已包含希格斯或其他高能场的热贡献，同一份贡献计一次。$\lambda_{\rm H}v_{\rm GUT}^4$ 给出势能刻度，实际相变潜热需由有限温度下的两相状态确定。

### 高能场作为空间斥力场的源

在局域正交标架中，正则规范场的动能项贡献 $\tfrac12\sum_I(\lVert\mathbf E^I\rVert^2+\lVert\mathbf B^I\rVert^2)$。规范场、标量和物质的总能量由 $T_{\rm tot}^{00}$ 给出，包含相互作用能时按同一作用量和参考背景记账。静态弱场使用同一个超额能量源积分。直接作用于带荷粒子的规范力由规范荷和相应耦合决定。由 $G_{\mathcal R}$ 到测点通用场强 $\gamma_g$ 的匹配仍需标量和度规的场方程。[共同能量源](unified-field-natural-units.md#热场和高能粒子场的共同能量源)

## 六、量纲索引

| 符号 | 含义 | 自然单位量纲 |
| --- | --- | --- |
| $S_{\rm act}$ | 作用量 | 无量纲 |
| $\mathcal L,V_{\rm H},V_\phi,\varepsilon_{\rm th}$ | 拉格朗日密度、势能密度、辐射能量密度 | $\mathrm{GeV}^4$ |
| $A_\mu^I$ | 规范势 | $\mathrm{GeV}$ |
| $F_{\mu\nu}^{I},\mathcal R$ | 规范场强、里奇标量 | $\mathrm{GeV}^2$ |
| $\Phi,\phi$ | 希格斯多重态、附加标量 | $\mathrm{GeV}$ |
| $\psi_i$ | 费米子场 | $\mathrm{GeV}^{3/2}$ |
| $v_{\rm GUT},M_{\rm GUT},M_{X,Y},M_0,M_{\rm eff},T$ | 真空期望值、质量与温度刻度 | $\mathrm{GeV}$ |
| $g_{\rm GUT},\alpha_{\rm GUT},\lambda_{\rm H},c_6,\xi_{\rm H},\xi_\phi$ | 规范耦合、自耦合、有效算符系数与曲率耦合 | 无量纲 |
| $G_{\mathcal R},G(a),G_0$ | 曲率耦合、空间推力模型引力强度、今日定标 | $\mathrm{GeV}^{-2}$ |
