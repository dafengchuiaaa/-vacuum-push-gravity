# 空间推力模型的量子领域研究

能量吸引，空间排斥。$a$ 是归一化场强，$\gamma_g(a)$ 是同一场强的有量纲写法，$K$ 是场的密度系数。沿用 $G(a)=c^2\gamma_g(a)$，以下把既有量子公式写成场强与能量的形式。宇宙尺度因子另记作 $s$。[符号与单位](model-symbols.md)

## 一、薛定谔–牛顿方程

粒子静能为 $E_0=mc^2$，波函数的概率积分为一。原式的 $Gm^2=\gamma_g(a)E_0^2/c^2$，因此

$$
i\hbar\frac{\partial\Psi}{\partial t}=
\left[-\frac{\hbar^2c^2}{2E_0}\nabla^2
-\frac{\gamma_g(a)E_0^2}{c^2}
\int\frac{|\Psi(\mathbf r',t)|^2}{|\mathbf r-\mathbf r'|}\,d^3\mathbf r'
\right]\Psi.
$$

静能密度是 $E_0|\Psi|^2$。积分给出这个密度对波函数的自引力势。方程本身描述确定性自作用，随机坍缩需要额外动力学。[薛定谔–牛顿方程的基础](https://arxiv.org/abs/1407.4370)

## 二、惠勒–德威特方程

原式取 $c=1$，因此 $G=\gamma_g$。用真空能量密度 $\varepsilon_\Lambda=\Lambda/(8\pi\gamma_g)$ 改写宇宙学常数项。再取 $\hbar=1$，用非约化普朗克能量 $E_{\rm P}=\gamma_g^{-1/2}$ 表示场强。在原式的算符顺序下，

$$
\left[
-\frac{16\pi}{E_{\rm P}^2}\mathscr G_{ijkl}
   \frac{\delta^2}{\delta h_{ij}\delta h_{kl}}
-\frac{E_{\rm P}^2}{16\pi}\sqrt h\,{}^{(3)}R
+\sqrt h\,\varepsilon_\Lambda+\hat{\mathcal H}_{\rm matter}
\right]\Psi=0 .
$$

$\mathscr G_{ijkl}$ 是原式的德威特超度规，几何算符沿用原式。这个换写保留原方程的耦合条件。要让场强参与量子演化，需从相应作用量重建约束。若物质项已包含真空能量，应只计一次。[原方程及单位约定](https://arxiv.org/pdf/gr-qc/9409014#page=3)

## 三、贝肯斯坦–霍金黑洞熵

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
