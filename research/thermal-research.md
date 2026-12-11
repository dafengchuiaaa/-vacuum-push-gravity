# 热力学与热场研究

> 专题研究草稿。热致加速度与热容对数式仍待独立核验。现有量热数据缺少实测热场强度及同口径上限，不能用于核验按最大热场强度归一化的负载。

本文以能量表达温度，汇总热力学基准公式、热场加速度候选式和热噪声实验数据。空间斥力场（能量场）的符号沿用[统一符号与量纲](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/fcf5029a5c1b6ff3727363e36663c982dbb66882/research/model-symbols.md#热力与力场的符号和量纲)，量子能量式见[量子研究分支](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/codex/quantum-research/research/quantum-research.md)。

玻璃化的量热、热泳力和悬臂实验见[玻璃化量热与热力响应核验](glass-transition-thermal-response.md)。

## 一、单位制与基础算式

本专题采用自然单位 $c=\hbar=k_B=1$ 的记法，即以 $\mathrm{GeV}$ 计能量、质量和温度，以能量的倒数计长度和时间，以 $k_{B,\mathrm{SI}}$ 为单位表示熵。涉及实验值时保留 SI 单位。$k_{B,\mathrm{SI}}=1.380649\times10^{-23}\,\mathrm{J/K}$ 是 SI 定义常数。[BIPM 开尔文定义](https://www.bipm.org/en/si-base-units/kelvin)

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

## 二、导热强度与候选热致加速度

### 导热热流密度

用导热热流密度 $\mathbf q$ 表示能量传输的方向，用 $|\mathbf q|$ 表示导热强度，SI 单位为 $\mathrm{W/m^2}$。温度场 $T(\mathbf x,t)$ 描述介质的局部温度。在近局域热平衡的静止各向同性介质中，傅里叶定律为 $\mathbf q=-\kappa\nabla T$，其中 $\kappa$ 是热导率。各向异性介质用热导率张量。真空中的热辐射由辐射能量密度 $u$（$\mathrm{J/m^3}$）等辐射量描述。[传热学记号](https://bpb-us-e1.wpmucdn.com/sites.mit.edu/dist/6/1810/files/2024/04/AHTTv600.pdf#page=64)

球对称稳态下，若热源之外的介质没有体热源或热汇，则穿过任意同心球面的传热率 $P$ 相同，积分给出 $|\mathbf q|=P/(4\pi r^2)$。在 SI 中，$P/r^2$ 的单位是 $\mathrm{W/m^2}$，$\Delta U/r^2$ 的单位是 $\mathrm{J/m^2}$。在 $c=\hbar=1$ 时，两者的能量量纲分别是 $E^4$ 与 $E^3$。外部供热维持热源内能恒定时，$\Delta U=0$ 仍可伴随持续导热。要由内能变化确定导热功率，须另给包含外部供热与损失的能量平衡。

玻璃化量热对照用热容估算候选加速度的温度斜率。热泳对照使用温度梯度和热泳力。钨筒对照拟合探针加速度中的辐射项与内能项。这些数据对照各自使用上述观测量，尚无一组对导热热流密度做过独立定标并用它预测探针加速度。

### 热容比与分相定标

热容对照的输出量为定压热容 $C_p$（$\mathrm{J/K}$），按物质的量计时用摩尔定压热容 $C_{p,m}$（$\mathrm{J/(mol\,K)}$）。取同一相内的热容比 $K=C_p/C_{p,\mathrm{ref}}$，把它代入后文的对数关系，得到

$$
\ln\frac{C_{p,\mathrm{ref}}-C_p}{C_p}
=n_K\ln\frac{a}{a_K},
\qquad
C_p(a)=\frac{C_{p,\mathrm{ref}}}{1+(a/a_K)^{n_K}}.
$$

两个对数的输入均无量纲，解出的 $C_p$ 与参考热容单位相同。原对数式在 $0<C_p<C_{p,\mathrm{ref}}$ 时取有限值，端点按极限处理。实测热容可直接作为观测量，热学负载 $a$ 是当前热场强度与同一口径下最大热场强度之比，取无量纲值 $0\le a\le1$。最大热场强度须按材料、相态及测量条件定标。前向预测还需独立确定各状态的 $a$ 与本相参数 $a_K,n_K$。

固态储能从 0 K 积算至熔点固态侧，液态储能从熔点液态侧积算至汽化点液态侧，气态储能从给定压力的汽化点气态侧起算。相变潜热单列。各相的参考热容独立选取并注明温度。

### 候选热致加速度

在远离紧致热源的点源近似下，待检验的探针加速度贡献取幅值

$$
|g_{\rm th}|=\gamma_{\rm th}\frac{\Delta E}{r^2}.
$$

这里 $\Delta E=\Delta U>0$ 是同一静止热源两个状态间保留的内能增量，$r$ 是源心到测点的距离。探针加速度幅值和耦合系数的 SI 单位分别为 $\mathrm{m/s^2}$ 和 $\mathrm{m/kg}$。在 $c=\hbar=1$ 时，$[g_{\rm th}]=\mathrm{GeV}$，$[\gamma_{\rm th}]=\mathrm{GeV}^{-2}$。平方反比与耦合系数均需独立检验，公式本身只给出加速度幅值。

钨筒实验测得的铯原子加速度与热辐射导致的交流斯塔克能级位移梯度相容。在固定几何下，其温度曲线接近 $T^4$。检验随钨内能变化的额外加速度，须同时纳入热源和腔壁辐射、反射、残余气体和装置漂移。公开分箱图不足以独立定标 $\gamma_{\rm th}$。[Haslinger 等，图 2 与实验方法](https://doi.org/10.1038/s41567-017-0004-9)

### 热能作为空间斥力场的源

热能是总能动张量中能量的一部分。对空间斥力场的静态弱场模型，保留在源内的热能变化通过 $\int_V\delta_{21}T^{00}_{\rm tot}\,d^3x$ 进入源超额能量。若体积和组成固定、总热容为 $C_V$，热内能的变化可由 $\int_{T_1}^{T_2}C_V(T)\,dT$ 读出。使用候选局域读出时，场顺应率作用于测点的引力耦合。额外热致加速度的耦合系数 $\gamma_{\rm th}$ 需要独立定标。[共同能量源](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/ab3a613d07cc803ccd70f9bd6fb77dd08e687636/research/unified-field-natural-units.md#热场和高能粒子场的共同能量源) · [力变化预测](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/fcf5029a5c1b6ff3727363e36663c982dbb66882/research/model-symbols.md#从能量输入预测力的变化)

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

玻璃化量热中，固定组成和压强时用 $\Delta U=\Delta H-p\Delta V$ 由焓差求内能差。样品体积变化用于计算这一项的体积功。热学对照沿用上一节的归一化热场负载定义。有界曲线由独立定标的 $a$ 计算 $K(a)$，再与量热得到的热容比比较。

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
