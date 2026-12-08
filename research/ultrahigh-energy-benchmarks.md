# 超高能粒子场 · 三个数值小测试

用[超高能粒子场算式](ultrahigh-energy-field.md)和[热力学与热场研究](thermal-research.md)的单位约定复算。下列算例分别检验一圈跑动、质子部分寿命的质量标度，以及有限质量粒子对热能和熵的贡献。各算例的参数见对应章节。

## 一、三种规范耦合

在 $m_Z=91.1876\,\mathrm{GeV}$ 取 $\hat\alpha_{\rm em}^{-1}=127.930$、$\sin^2\hat\theta_W=0.23129$、$\alpha_s=0.1180$。按大统一归一化，初始逆耦合分别是 $(59.0046,29.5889,8.4746)$，顺序为超荷、弱、强。[电弱定标](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-standard-model.pdf) · [强耦合输入](https://arxiv.org/html/2404.16082#S6)

$$
\alpha_i^{-1}(Q)=\alpha_i^{-1}(m_Z)-\frac{b_i}{2\pi}\ln\frac Q{m_Z},
\qquad (b_1,b_2,b_3)=(41/10,-19/6,-7).
$$

加一个无色、零超荷的 Majorana 弱三重态，质量为 $M_\Sigma$。在 $Q>M_\Sigma$ 只对 $\alpha_2^{-1}$ 加上 $-(4/3)\ln(Q/M_\Sigma)/(2\pi)$。以三种逆耦合的最大值减最小值为差距，在 $m_Z\le Q\le10^{19}\,\mathrm{GeV}$ 求其最小值。计算采用一圈系数和阶跃阈值，略去其余阈值与高阶修正。[大统一跑动公式](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-guts.pdf#page=9) · [一圈新增场系数](https://doi.org/10.1088/1742-6596/631/1/012084)

| 粒子内容 | 最接近能量 $Q$（$\mathrm{GeV}$） | $(\alpha_1^{-1},\alpha_2^{-1},\alpha_3^{-1})$ | 最小差距 |
| --- | ---: | --- | ---: |
| 标准模型 | $2.4095\times10^{14}$ | $(40.3404,44.0044,40.3404)$ | 3.6640 |
| 加 $2\,\mathrm{TeV}$ 弱三重态 | $2.4095\times10^{14}$ | $(40.3404,38.5900,40.3404)$ | 1.7504 |
| 调质量到 $7.6427\times10^6\,\mathrm{GeV}$ | $2.4095\times10^{14}$ | $(40.3404,40.3404,40.3404)$ | 约 0 |

第三行的质量是用三条曲线相交的条件反求的。一圈近似的交点耦合为 $\alpha_{\rm GUT}\simeq1/40.34$。

## 二、重玻色子质量与质子部分寿命

取分支中的示例输入 $v_{\rm GUT}=10^{16}\,\mathrm{GeV}$、$\alpha_{\rm GUT}=1/25$。由 $g_{\rm GUT}=\sqrt{4\pi\alpha_{\rm GUT}}$ 和示例质量式 $M_X=g_{\rm GUT}v_{\rm GUT}/\sqrt2$ 得 $M_X=5.0133\times10^{15}\,\mathrm{GeV}$。

部分寿命采用文献中翻转 $SU(5)$ 的式 (31)，固定 $|(U_l)_{11}|=1$，取其 $\alpha_5=0.04$。在这个对照下，

$$
\tau(p\to e^+\pi^0)=7.0549\times10^{35}
\left(\frac{M_X}{10^{16}\,\mathrm{GeV}}\right)^4\,\mathrm{yr}.
$$

| $M_X$（$\mathrm{GeV}$） | 部分寿命（年） |
| ---: | ---: |
| $4.0000\times10^{15}$ | $1.8061\times10^{34}$ |
| $5.0133\times10^{15}$ | $4.4563\times10^{34}$ |
| $1.0027\times10^{16}$（示例质量翻倍） | $7.1300\times10^{35}$ |

质量翻倍使部分寿命变为 16 倍。Super-Kamiokande 的该通道寿命下限为 $2.4\times10^{34}$ 年（90% 置信度），在这组固定参数下对应 $M_X>4.2947\times10^{15}\,\mathrm{GeV}$。该寿命对照使用本节的耦合与混合参数；第一节的弱三重态算例尚未匹配到同一个衰变模型。[翻转 SU(5)，式 (31)](https://link.springer.com/article/10.1140/epjc/s10052-021-09896-x) · [Super-Kamiokande](https://doi.org/10.1103/PhysRevD.102.112011)

## 三、跨过电子质量尺度的热能与熵

同一固定体积中只取光子及处于热平衡的电子–正电子对，化学势取零。用自然单位，电子质量 $m_e=0.51099895\,\mathrm{MeV}$，温度取 $T_1=0.35\,\mathrm{MeV}$、$T_2=0.70\,\mathrm{MeV}$。设 $q=|\mathbf p|/T$、$w=\sqrt{q^2+(m_e/T)^2}$，两种电荷和自旋合计四个费米自由度。

$$
\frac{\varepsilon}{T^4}=\frac{\pi^2}{15}
+\frac{2}{\pi^2}\int_0^\infty\frac{q^2w}{e^w+1}\,dq.
$$

$$
\frac{p}{T^4}=\frac{\pi^2}{45}
+\frac{2}{3\pi^2}\int_0^\infty\frac{q^4}{w(e^w+1)}\,dq.
$$

用 $U=\varepsilon V$ 和 $S=(\varepsilon+p)V/T$，体积在比值中约去。数值积分给出 $U_2/U_1=17.3683$、$S_2/S_1=8.8349$。若自由度固定，两个比值分别为 16 和 8。[有限质量热平衡能量密度与压强](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-bbang-cosmology.pdf#page=10)

复算时用一圈分段直线和独立数值最小化对照耦合交点，用质量四次幂和寿命下限反解交叉核对第二节，第三节用复合 Simpson 积分和自适应积分交叉核对。两种积分给出的能量比和熵比在上述报告精度内一致。
