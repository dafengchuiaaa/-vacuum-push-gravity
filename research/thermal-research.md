# 热力学与热场研究

本文以能量表达温度，汇总热力学基准公式、热场加速度候选式和热噪声实验数据。空间斥力场（能量场）的符号沿用[统一符号与量纲](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/fcf5029a5c1b6ff3727363e36663c982dbb66882/research/model-symbols.md#热力与力场的符号和量纲)，量子能量式见[量子研究分支](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/codex/quantum-research/research/quantum-research.md)。

玻璃化的量热、热泳力和悬臂实验见[玻璃化量热与热力响应核验](glass-transition-thermal-response.md)。

## 一、单位制与基础算式

主表采用自然单位 $c=\hbar=k_B=1$ 的记法，即以 $\mathrm{GeV}$ 计能量、质量和温度，以能量的倒数计长度和时间，以 $k_{B,\mathrm{SI}}$ 为单位表示熵。涉及实验值时保留 SI 单位。$k_{B,\mathrm{SI}}=1.380649\times10^{-23}\,\mathrm{J/K}$ 是 SI 定义常数。[BIPM 开尔文定义](https://www.bipm.org/en/si-base-units/kelvin)

| 自然单位中的量 | 对应 SI 数值 |
| --- | --- |
| $1\,\mathrm{GeV}$ 能量 | $1.602176634\times10^{-10}\,\mathrm J$ |
| $1\,\mathrm{GeV}$ 温度 | 约 $1.16045\times10^{13}\,\mathrm K$ |
| $1\,\mathrm{GeV}^{-1}$ 长度 | 约 $1.97327\times10^{-16}\,\mathrm m$ |
| $1\,\mathrm{GeV}^{-1}$ 时间 | 约 $6.58212\times10^{-25}\,\mathrm s$ |

令 $\Theta=k_{B,\mathrm{SI}}T_{\rm SI}$ 为以能量计的温度。自然单位式用 $T$ 表示同一能量尺度。SI 的逆能量温度 $1/\Theta$ 与欧氏时间周期 $\hbar/\Theta$ 分别以 $\mathrm{J}^{-1}$ 和秒计，在 $\hbar=1$ 时都写作 $1/T$。普通频率 $f$ 和角频率 $\omega$ 的换算分别为 $E=hf=\hbar\omega$，$\omega=2\pi f$。

| 物理量 | 自然单位算式 | 量纲 |
| --- | --- | --- |
| 特征热能 | $E_{\rm th}=T$ | $\mathrm{GeV}$ |
| 玻尔兹曼权重 | $P_i\propto\exp(-E_i/T)$ | 无量纲 |
| 统计熵 | $S=-\sum_i P_i\ln P_i$ | 无量纲 |
| 热力学第一定律 | $dU=T\,dS-p\,dV+\mu\,dN$ | $\mathrm{GeV}$ |
| 亥姆霍兹自由能 | $F=U-TS$ | $\mathrm{GeV}$ |
| 热辐射能量密度 | $\varepsilon_{\rm th}=(\pi^2/30)g_*T^4$ | $\mathrm{GeV}^4$ |
| 热辐射压强 | $p_{\rm th}=\varepsilon_{\rm th}/3$ | $\mathrm{GeV}^4$ |
| 热辐射熵密度 | $s_{\rm th}=(2\pi^2/45)g_{*s}T^3$ | $\mathrm{GeV}^3$ |
| 热辐射数密度 | $n_{\rm th}=(\zeta(3)/\pi^2)g_{*n}T^3$ | $\mathrm{GeV}^3$ |

$U$ 为内能，$V$ 为体积，$p$ 为压强，$\mu$ 为化学势，$N$ 为粒子数，$P_i$ 为状态概率，$E_i$ 为状态能量。统计熵也可在密度算符的本征值上用同一求和式。热辐射各式针对处于热平衡、化学势可忽略的超相对论组分。各组分同温时，能量和熵的费米自由度权重为 $7/8$，粒子数为 $3/4$，玻色自由度均取 $1$。化学势不可忽略时用 $Ts=\varepsilon+p-\sum_i\mu_i n_i$。局部使用平衡公式时，需要局部热平衡。

$E_{\rm th}$ 是温度对应的能量尺度。若给定热场能量密度和区域，区域内的总热能为

$$
U_{\rm th}=\int_V \varepsilon_{\rm th}(\mathbf x)\,d^3x .
$$

## 二、热场与热力加速度

### 温度场与热传导

温度场记为 $T(\mathbf x,t)$，温度梯度记为 $\nabla T$，热流密度记为 $\mathbf q_{\rm th}$。在近局域热平衡的各向同性介质中，傅里叶定律为 $\mathbf q_{\rm th}=-\kappa_{\rm th}\nabla T$，其中 $\kappa_{\rm th}$ 是热导率。[传热学记号](https://bpb-us-e1.wpmucdn.com/sites.mit.edu/dist/6/1810/files/2024/04/AHTTv600.pdf#page=64) · [公式总表中的张量形式](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/ab3a613d07cc803ccd70f9bd6fb77dd08e687636/research/unified-field-natural-units.md#8四维方向规范场强与热流)

### 候选热力加速度

仓库的局域弱场点源式为 $|\mathbf g|\simeq\gamma_g(a)\Delta E/r^2$。沿用其点源形式，把响应场换成热场，可写出候选式。

$$
g_{\rm 热}=\gamma_{\rm 热}\frac{\Delta E}{r^2}.
$$

$$
\gamma_{\rm 热}=\frac{g_{\rm 热}r^2}{\Delta E},
\qquad
\Delta E=\frac{g_{\rm 热}r^2}{\gamma_{\rm 热}}.
$$

$g_{\rm 热}$ 为热力加速度，$\gamma_{\rm 热}$ 为有量纲热场强，$\Delta E$ 为源能量差，$r$ 为热源中心到响应测点的距离。两条反解各要求分母非零。以焦耳和米计时，$\gamma_{\rm 热}$ 的单位为 $\mathrm{m/kg}$；在 $c=\hbar=1$ 时，$[r]=\mathrm{GeV}^{-1}$、$[g_{\rm 热}]=\mathrm{GeV}$、$[\gamma_{\rm 热}]=\mathrm{GeV}^{-2}$。热场是否遵循 $1/r^2$、能量如何进入实验源项以及如何测量响应，仍需独立检验。

### 热能作为空间斥力场的源

热能是总能动张量中能量的一部分。对空间斥力场的静态弱场模型，保留在源内的热能变化通过 $\int_V\delta_{21}T^{00}_{\rm tot}\,d^3x$ 进入源超额能量。若体积和组成固定、总热容为 $C_V$，热内能的变化可由 $\int_{T_1}^{T_2}C_V(T)\,dT$ 读出。使用候选局域读出时，场顺应率作用于测点的引力耦合。上面的候选热力加速度另用 $\gamma_{\rm 热}$，求取它需要直接给出热力响应。[共同能量源](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/ab3a613d07cc803ccd70f9bd6fb77dd08e687636/research/unified-field-natural-units.md#热场和高能粒子场的共同能量源) · [力变化预测](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/fcf5029a5c1b6ff3727363e36663c982dbb66882/research/model-symbols.md#从能量输入预测力的变化)

## 三、场顺应率与统计熵

$a$ 为无量纲场负载，$K(a)$ 为场顺应率，$a_K$ 是 $K=1/2$ 对应的特征负载，$n_K$ 为曲线指数。局域弱场的候选读出与对数响应系数 $\mathcal S(a)$ 见[现行约定](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/fcf5029a5c1b6ff3727363e36663c982dbb66882/research/model-symbols.md#场强与相对强度的换算)。有界曲线的表达式为

$$
\int_{1/2}^{K}\frac{du}{u(1-u)}
=\ln\frac{K}{1-K}.
$$

$$
\ln\frac{1-K(a)}{K(a)}
=n_K\ln\frac{a}{a_K}.
$$

$$
K(a)=\frac{1}{1+(a/a_K)^{n_K}}.
$$

玻璃化量热中，固定组成和压强时用 $\Delta U=\Delta H-p\Delta V$ 由焓差求内能差。样品体积变化用于计算这一项的体积功。热场应用仍需给出内能与场负载 $a$ 的定标关系。有界曲线给出定标后由 $a$ 计算的 $K(a)$。验证曲线需要独立约束场顺应率的观测量。

旧背景拟合中同形曲线使用宇宙尺度因子，并曾采用 $dU/U=2K\,dV/V$ 的储能刻度假设。其参数和储能关系对应背景拟合的定义。[《有界 K》原始记录](2026-12-06-bounded-k.md)

### 标准统计熵

在微观状态等概率的微正则系综中，$\Omega$ 是给定宏观约束下可访问的微观状态数，采用玻尔兹曼熵。对一般的微观状态概率 $P_i$，采用吉布斯统计熵。

$$
S_{\rm SI}=k_{B,\rm SI}\ln\Omega,
\qquad
S_{\rm SI}=-k_{B,\rm SI}\sum_i P_i\ln P_i.
$$

自然单位下分别写作 $S=\ln\Omega$ 和 $S=-\sum_i P_i\ln P_i$。对平衡态，在粒子数及其余外部参数固定时，$1/T=(\partial S/\partial U)_{V,N}$，$p/T=(\partial S/\partial V)_{U,N}$。[MIT 统计物理讲义，第 3 讲](https://ocw.mit.edu/courses/res-8-010-introduction-to-statistical-physics-summer-2018/mitres_8_010su18_lec3.pdf#page=2)

## 四、热噪声实验

在经典低频、窄带近似下，电阻的单边开路噪声电压谱密度记为 $S_R$。焦耳形式为

$$
E_{\rm 噪}=\frac{S_R}{4R}.
$$

标准约翰逊–奈奎斯特关系给出 $E_{\rm 噪}=k_{B,\mathrm{SI}}T_{\rm SI}$。匹配负载的可用噪声功率为 $P_{\rm noise}=E_{\rm 噪}\Delta f$。其中 $R$ 为电阻，$\Delta f$ 为以赫兹计的带宽；若在 $\hbar=1$ 的能量单位下使用角频率带宽，则 $P_{\rm noise}=T\Delta\omega/(2\pi)$，功率量纲为 $\mathrm{GeV}^2$。[NIST 测量方程](https://nvlpubs.nist.gov/nistpubs/jres/122/jres.122.046.pdf#page=2)

| 2017 年实验 | 论文报告值（$10^{-23}\,\mathrm{J/K}$） |
| --- | --- |
| NIM/NIST 联合实验 | $1.3806497\pm0.0000037$ |
| NIST 博尔德实验 | $1.3806429\pm0.0000069$ |

两篇论文用实测热噪声谱与量子电压参考谱的比值，结合电阻及温度定标得到表中数值。报告值的相对差为 $4.93$ ppm，按两组误差不相关估算，合成标准不确定度约 $5.67$ ppm。这组数据没有热力加速度、热源到响应点的距离或确定场负载 $a$ 所需的测点信息，目前只能用于核对已发表的热噪声读数。热噪声能量尺度与热场加速度式中源能量的联系仍待建立。[联合实验 §4.5](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=923355) · [NIST 实验](https://www.nist.gov/publications/boltzmann-constant-determination-based-johnson-noise-thermometry)
