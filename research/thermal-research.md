# 热力学与热场研究

本文以能量表达温度，汇总热力学基准公式、热场加速度候选式和热噪声实验数据。斥力场符号沿用[物理公式总表](model-symbols.md)，量子能量式见[量子研究分支](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/codex/quantum-research/research/quantum-research.md)。

## 一、单位制与基础算式

主表采用自然单位 $c=\hbar=k_B=1$ 的记法，即以 $\mathrm{GeV}$ 计能量、质量和温度，以能量的倒数计长度和时间，以 $k_{B,\mathrm{SI}}$ 为单位表示熵。涉及实验值时保留 SI 单位。$k_{B,\mathrm{SI}}=1.380649\times10^{-23}\,\mathrm{J/K}$ 是固定的单位换算常数；下文的模型候选熵系数单独记为 $k_b$。[BIPM 开尔文定义](https://www.bipm.org/en/si-base-units/kelvin)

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

## 三、有界场密度与候选熵

$a$ 是归一化场强系数，$K$ 是场的无量纲密度系数，$a_K$ 是 $K=1/2$ 对应的场强，$n_K$ 是无量纲指数。原式如下。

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

旧背景拟合中同形曲线使用宇宙尺度因子，并曾采用 $dU/U=2K\,dV/V$ 的储能刻度假设。其参数和储能关系对应背景拟合的定义。[《有界 K》原始记录](2026-12-06-bounded-k.md)

候选场熵写为 $S=k_b(a)\ln\Omega(U,V,a)$。$k_b$ 是无量纲熵系数，$\Omega$ 是给定宏观条件下的可区分微观状态数。微观计数规则及 $k_b$ 与 $K$ 的定量关系待确定。全微分为

$$
dS=k_b\,d\ln\Omega+\ln\Omega\,dk_b.
$$

若 $U,V,a$ 可独立变化，且自然单位下采用熵表象定义温度与压强，固定 $a$ 时有 $1/T=k_b\,\partial_U\ln\Omega$ 和 $p/T=k_b\,\partial_V\ln\Omega$。温度对应的偏导非零时，共同乘子约去，得到

$$
p=\frac{\partial_V\ln\Omega}{\partial_U\ln\Omega}.
$$

若过程约束使 $a$ 随 $U$ 或 $V$ 变化，需先代入约束再求偏导，保留 $\Omega$ 和 $k_b$ 各自随 $a$ 变化的贡献。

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

两篇论文用实测热噪声谱与量子电压参考谱的比值，结合电阻及温度定标得到表中数值。报告值的相对差为 $4.93$ ppm，按两组误差不相关估算，合成标准不确定度约 $5.67$ ppm。这组数据没有热力加速度、热源到响应点的距离或模型场强系数 $a$，目前只能用于核对已发表的热噪声读数。热噪声能量尺度与热场加速度式中源能量的联系仍待建立。[联合实验 §4.5](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=923355) · [NIST 实验](https://www.nist.gov/publications/boltzmann-constant-determination-based-johnson-noise-thermometry)
