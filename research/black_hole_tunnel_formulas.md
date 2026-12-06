# 基于 Vacuum Push Gravity 框架的黑洞套壳隧道公式体系（修订版）

> **模型定位**：以仓库的[符号与公式总表](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/main/research/model-symbols.md)为定标，研究黑洞内部套壳、列车内部小黑洞的加速度贡献及隧道尺度。文中球对称临界尺度、局部源场、假定运动方程和历史参数对照各有适用条件。

## 一、符号与单位约定

为避免与真空光速 $c$ 及无量纲紧致度 $\mathcal{C}$ 混淆，最外层黑洞本体的空间半径记为 $C$（单位 $\mathrm{m}$，必要时等价记作 $R_C \equiv C$）。以下采用国际单位制（SI）：

| 符号 | 物理含义 | 单位 | 来源 / 基准值 | 
| ----- | ----- | ----- | ----- | 
| $c$ | 真空光速 | $\mathrm{m/s}$ | $2.99792458 \times 10^8\ \mathrm{m/s}$ | 
| $G_0$ | 局域标定牛顿引力常数 | $\mathrm{m^3/(kg\cdot s^2)}$ | $6.67430 \times 10^{-11}$ | 
| $\gamma_g(a)$ | 斥力场强系数（$\gamma_g = G/c^2$） | $\mathrm{m/kg}$ | $\gamma_g(1) \simeq 7.426 \times 10^{-28}\ \mathrm{m/kg}$ | 
| $C$ | 最外层黑洞本体空间半径 | $\mathrm{m}$ | 外层视界边界参数 | 
| $R_j$ | 第 $j$ 层套壳的事件视界半径（$R_1 < \dots < R_m \le C$） | $\mathrm{m}$ | 套壳几何参数（$j=1,\dots,m$） | 
| $\mathcal{C}_j$ | 球对称第 $j$ 层的紧致度 $2G(a)M_j/(c^2R_j)$ | 无量纲 | $\mathcal C_j=1$ 给出相应的球对称临界面尺度 |
| $c_{\rm sjl}$ | 假定的单层内部特征传播速度 | $\mathrm{m/s}$ | 本文算例取 $c_{\rm sjl}=\xi c$、$\xi=2$ |
| $E_{\rm train}$ | 列车内部总能量（能量均衡改变前后守恒） | $\mathrm{J}$ | 列车本体能量参数 | 
| $E_{\rm s}(a)$ | 列车内小黑洞的能量 | $\mathrm J$ | 由选定半径单独定标；$E_{\rm train}$ 是列车的能量尺度 |
| $d_{\rm foc}$ | 列车参考中心到聚焦黑洞中心的距离 | $\mathrm{m}$ | 聚焦黑洞的外缘贴到列车边界时，$d_{\rm foc}=R_{\rm train}-r_{\rm BH}$ |
| $r_{\rm BH}$ | 列车内部小黑洞的选定半径 | $\mathrm m$ | 优先取小半径，给列车留出空间 |
| $K(a)$ | 有界状态系数（$0\le K\le1$） | 无量纲 | $K(a)=[1+(a/a_K)^{n_K}]^{-1}$ |
| $H_{\rm in}(t)$ | 套壳内部空间膨胀速率（$\dot{S}_{\rm in}/S_{\rm in}$） | $\mathrm{s^{-1}}$ | 内部膨胀动力学参数 | 

## 二、核心几何：球对称临界面与多层套壳设定

本文设定旅行者起初就在最外层黑洞内部，并以临界面作为套壳边界。套壳的存在和因果结构需要多层强场解。

### 1. 球对称临界尺度与张力记账

沿用仓库的球对称临界关系，在同一历元 $a$ 采用当时的场强：

$$
\mathcal C_j=\frac{2G(a)M_j}{c^2R_j}=1,\qquad
M_j=\frac{R_j}{2\gamma_g(a)},\qquad
E_j=\frac{c^2R_j}{2\gamma_g(a)}.
$$

将 $E_j$ 除以球面面积可得能量面密度。若另取有效界面张力为该面密度的一半，则单轴参考力为

$$
\sigma_{E,j}=\frac{c^2}{8\pi\gamma_g(a)R_j},\qquad
\sigma_{{\rm surf},j}=\frac{\sigma_{E,j}}{2},\qquad
F_z(a)=2\pi R_j\sigma_{{\rm surf},j}=\frac{c^2}{8\gamma_g(a)}.
$$

$F_z$ 在给定历元与 $R_j$ 无关。今天定标得 $F_z(1)\simeq1.513\times10^{43}\ \mathrm{N}$。界面张力与能量面密度的比例是本节采用的设定。

### 2. 套壳旅行的层级增益（有效特征速度与张力叠加）

取单层内部特征速度 $c_{\rm sjl}=\xi c$，并假定每进一步进入一层，特征速度再乘 $\xi$。若张力标度按特征速度的平方缩放，则

$$
c_{{\rm eff},m}=\xi^m c,\qquad
F_{{\rm BH},m}(a)=\xi^{2m}F_z(a).
$$

算例取 $\xi=2$。两条缩放关系是套壳设定，能否用于传播及受力须由强场解确定。

## 三、小黑洞、距离定义与局部引力

在列车内设置一个小黑洞，作为加速度源。黑洞半径独立选定，设计上优先取小，以保留列车内部空间。将小黑洞中心记作 $\mathbf y_{\rm BH}$，列车几何参考中心记作 $\mathbf x_0$。

### 1. 聚焦黑洞中心到列车参考中心的距离

在球形列车的几何计算中，列车外半径为 $R_{\rm train}$，聚焦黑洞半径为 $r_{\rm BH}$。两球内部相切时，取最大中心间距：

$$
d_{\rm foc}=|\mathbf y_{\rm BH}-\mathbf x_0|
=R_{\rm train}-r_{\rm BH}.
\tag{1}
$$

直径 $1\ \mathrm m$ 的列车取 $d_{\rm foc}=0.5\ \mathrm m-r_{\rm BH}$。若聚焦黑洞的半径达到 $0.5\ \mathrm m$，偏置空间缩到零；若还要更大，聚焦黑洞无法放入。$d_{\rm foc}=0$ 时没有从参考中心指向聚焦中心的唯一方向，点源式也无法在该处使用。

### 2. 点源式里的距离与加速度

仓库的弱场式给出位置 $\mathbf x$ 处的场：

$$
\mathbf g_{\rm lin}(\mathbf x)=\gamma_g(a)\int
\delta\varepsilon(\mathbf y)\frac{\mathbf y-\mathbf x}{|\mathbf y-\mathbf x|^3}\,d^3y.
$$

点源近似中的 $d=|\mathbf y_{\rm BH}-\mathbf x|$ 是**聚焦源中心到测量点的距离**。取测量点 $\mathbf x=\mathbf x_0$ 时，才有 $d=d_{\rm foc}$。在源外弱场、可忽略源的空间尺寸时，取小黑洞能量在测量点产生的贡献，得到

$$
\mathbf g_{\rm foc}(\mathbf x_0)\simeq
\gamma_g(a)\frac{E_{\rm s}(a)}{d_{\rm foc}^2}\hat{\mathbf n},
\qquad
\hat{\mathbf n}=\frac{\mathbf y_{\rm BH}-\mathbf x_0}{d_{\rm foc}}.
\tag{2}
$$

式（2）给出探测点的局部源场。列车整体运动须另求列车与场之间的动量交换。在测量点靠近小黑洞视界或处于视界内时，不能用式（2）外推加速度。

## 四、宇宙时期系数与假定的响应增益

历史储能计算采用有界状态系数

$$
K(a)=\frac{1}{1+(a/a_K)^{n_K}},\qquad n_K>0,\qquad
\eta_X(a)\equiv\frac{d\ln U}{d\ln V}=2K(a).
$$

这里 $a=(1+z)^{-1}$ 是宇宙尺度因子，$a_K$ 为转折点。早期 $K\to1$，储能的对数体积斜率趋于 2；晚期 $K\to0$，斜率趋于零。该背景储能刻度的局域适用性需由隧道内部动力学给出。

### 2. 假定的增益因子 $\Phi_K(a)$

为了单独比较反比例响应的影响，本算例另设 $\Phi_K(a)=1/K(a)$：

$$
\Phi_K(a)=1+(a/a_K)^{n_K}.
$$

转折点 $\Phi_K=2$，早期趋于 1，晚期随 $a$ 增大。该假设下，式（2）乘增益后的强度仍含 $\gamma_g(a)/K(a)$。判断净响应如何随历元变化，需要保留 $\gamma_g(a)$，并确定背景与局域场强之间的映射。

### 3. 历史参数对照

下表仅按[历史拟合](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/main/research/2026-12-06-bounded-k.md)的中心值代入 $K(a)$ 函数。DES-Dovekie 取 $n_K=0.8671$、$z_K=0.4229$；Pantheon+ 取 $n_K=0.7269$、$z_K=0.4289$。这些数值来自固定 $G$ 的历史拟合。

| 宇宙时期 | 尺度因子 $a$ | $K(a)$（DES-Dovekie） | 旅行增益 $\Phi_K = 1/K$（DES） | $K(a)$（Pantheon+） | 旅行增益 $\Phi_K = 1/K$（Pantheon+） | 
| ----- | ----- | ----- | ----- | ----- | ----- | 
| 早期宇宙（$z=10$） | $0.0909$ | $0.8549$ | $1.170\times$ | $0.8151$ | $1.227\times$ | 
| 宇宙正午（$z=2$） | $0.3333$ | $0.6563$ | $1.524\times$ | $0.6316$ | $1.583\times$ | 
| 特征转折点（$a=a_K$） | $0.7028 / 0.6998$ | $0.5000$ | $2.000\times$ | $0.5000$ | $2.000\times$ | 
| 今日宇宙（$z=0$） | $1.0000$ | $0.4241$ | $2.358\times$ | $0.4355$ | $2.296\times$ | 
| 未来晚期（$a=2$） | $2.0000$ | $0.2876$ | $3.477\times$ | $0.3179$ | $3.145\times$ | 
| 极晚期宇宙（$a=10$） | $10.0000$ | $0.0909$ | $10.998\times$ | $0.1264$ | $7.912\times$ | 

## 五、指定驱动下的航程方程

为考察套壳缩放和膨胀项对航程的影响，将式（2）的幅值乘以 $\xi^{2m}/K(a)$，作为形式动力学中指定的驱动项。运动方程还采用 $H_{\rm in}\mathbf v_{\rm train}$ 的耦合假设。

### 1. 有效运动方程

$$
\mathbf{a}_{\rm travel}(a, m, t) = \frac{\xi^{2m}}{K(a)}\, \gamma_g(a)\, \frac{E_{\rm s}(a)}{d_{\rm foc}^2(t)}\, \hat{\mathbf{n}} + H_{\rm in}(t)\, \mathbf{v}_{\rm train}(t)
$$

展开 $K(a)$ 与 $\gamma_g(a) = G(a)/c^2$，显式写为：

$$
\mathbf{a}_{\rm travel}(a, m, t) = \Big[\, 1 + \left(\frac{a}{a_K}\right)^{n_K} \,\Big]\, \xi^{2m}\, \frac{G(a)\, E_{\rm s}(a)}{c^2\, d_{\rm foc}^2(t)}\, \hat{\mathbf{n}} + H_{\rm in}(t)\, \mathbf{v}_{\rm train}(t)
$$

### 2. 速度与物理航程积分方程

设列车沿目标方向 $\hat{\mathbf{n}}$ 启动时的初速度为 $v_0$，令固有能量驱动加速度标量为：

$$
a_{\rm drive}(a, m, t) \equiv \frac{\xi^{2m}}{K(a)}\, \gamma_g(a)\, \frac{E_{\rm s}(a)}{d_{\rm foc}^2(t)}
$$

且内部空间尺度因子为 $S_{\rm in}(t) = \exp\!\left(\int_{t_0}^{t} H_{\rm in}(t')\,dt'\right)$（$S_{\rm in}(t_0)=1$），则列车速度演化方程 $\dot{v}_{\rm train} - H_{\rm in}(t) v_{\rm train} = a_{\rm drive}(t)$ 的精确解析解为：

$$
v_{\rm train}(t) = S_{\rm in}(t)\left[ v_0 + \int_{t_0}^{t} \frac{a_{\rm drive}(a, m, t')}{S_{\rm in}(t')}\,dt' \right]
$$

对应的位移为 $r_{\rm phys}(t)=\int_{t_0}^{t}v_{\rm train}(t')\,dt'$。取 $H_{\rm in}$、$a_{\rm drive}$ 为常量，且 $v_0=0$、$H_{\rm in}\ne0$，得到

$$
v_{\rm train}(\Delta t) = \frac{a_{\rm drive}}{H_{\rm in}}\left(e^{H_{\rm in}\Delta t} - 1\right)
$$

$$
r_{\rm phys}(\Delta t) = \frac{a_{\rm drive}}{H_{\rm in}^2}\left(e^{H_{\rm in}\Delta t} - 1 - H_{\rm in}\Delta t\right)
$$

当 $H_{\rm in}=0$ 时，直接得 $v_{\rm train}=a_{\rm drive}\Delta t$ 和 $r_{\rm phys}=a_{\rm drive}\Delta t^2/2$。这也是 $|H_{\rm in}\Delta t|\ll1$ 时的首项。指数行为属于所选运动方程的解。

### 3. 套壳空间的参考穿行时标

当列车在最外层半径为 $C$ 的黑洞本体内部进行套壳航行时，内部等效行进与视界壁面的特征穿行时标由最外层半径 $C$ 与 $m$ 层套壳等效光速 $c_{{\rm eff},m} = \xi^m c$ 共同定标：

$$
t_{\rm cross}(C, m) \sim \frac{C}{c_{{\rm eff},m}} = \frac{C}{\xi^m c}
$$

实际穿行路径、视界位置和内部传播时标须由多层时空几何给出。

## 六、待建立的物理关系

1. 小黑洞的局部源场如何延伸到列车所处的强场区域，以及列车与场之间如何交换动量。
2. 多层临界面的因果结构，以及 $\xi^m$ 和 $\xi^{2m}$ 能否描述传播与张力。
3. 背景 $K(a)$ 与局域场强的映射，以及 $1/K(a)$ 是否参与局部响应。

## 七、列车体积与参考能量标度

取球形目标体积 $V_{\rm train}$ 及种子体积 $V_0$，对应半径分别为 $R_{\rm train}$ 和 $R_0$。本节先固定历元 $a$，再比较不同体积。

### 1. 裸球对称临界尺度

$$
E_{\rm BH}(V_{\rm train},a)
=\frac{c^2}{2\gamma_g(a)}
 \left(\frac{3V_{\rm train}}{4\pi}\right)^{1/3}.
$$

这是该历元的球对称紧致度临界能量。

### 2. 假定局部沿用体积储能律时的能量标度

若局域过程沿用 $d\ln U=2K(a)\,d\ln V$，并取初始储能 $E_0(a)=E_{\rm BH}(V_0,a)$，则末态储能为

$$
E_{\rm lim}(V_{\rm train},a)=E_0(a)
\left(\frac{V_{\rm train}}{V_0}\right)^{2K(a)},\qquad
E_0(a)=\frac{c^2R_0}{2\gamma_g(a)}.
$$

相应储能增量为 $E_{\rm lim}-E_0$。末态等效储能密度为

$$
\varepsilon_{\rm lim}
=\varepsilon_0(a)\left(\frac{V_{\rm train}}{V_0}\right)^{2K(a)-1},
\qquad
\varepsilon_0(a)=\frac{3c^2}{8\pi\gamma_g(a)R_0^2}.
$$

由此可清晰看出 $K(a)$ 如何直接统治“储能随目标体积变化的快慢：

1. **早期宇宙（**$a \ll a_K$**，**$K \to 1$**，**$2K \to 2$**）**：$E_{\rm lim} \propto V_{\rm train}^{2}$，临界能量随列车体积按**平方级**暴涨（能量密度 $\varepsilon_{\rm lim} \propto V_{\rm train}^{+1}$ 随体积线性升高），造大体积列车的能量门槛极高。

2. **宇宙转折点（**$a = a_K$**，**$K = 1/2$**，**$2K = 1$**）**：$E_{\rm lim} \propto V_{\rm train}^{1}$，临界能量密度 $\varepsilon_{\rm lim} = \varepsilon_0$ 与体积无关。

3. **今日及晚期（$K<1/2$）**：在各固定历元，末态储能随体积亚线性增长。历史拟合给出今日 $2K(1)\simeq0.848$（DES-Dovekie）或 $0.871$（Pantheon+）。跨历元比较能量还要计入 $E_0(a)$ 的变化。

### 3. 两种体积标度的等幂点

在上述相同种子能量的记账中，比较 $E_{\rm lim}\propto V_{\rm train}^{2K(a)}$ 和 $E_{\rm BH}\propto V_{\rm train}^{1/3}$，得到

$$
2K(a_{\rm cross}) = \frac{1}{3} \implies K(a_{\rm cross}) = \frac{1}{6} \implies a_{\rm cross} = a_K \cdot 5^{1/n_K}
$$

对 $V_{\rm train}>V_0$，$K>1/6$ 时储能曲线较高，$K<1/6$ 时球对称几何临界曲线较高。按历史参数，等幂点为 $a\simeq4.497$（DES-Dovekie）或 $a\simeq6.406$（Pantheon+）。

### 4. 两项参考尺度的包络

若把两项参考条件施加到同一个能量预算，可取两项的较大者作为共同的参考下限

$$
E_{\rm ref}(V_{\rm train},a)=
\max\!\big[E_{\rm BH}(V_{\rm train},a),\,E_{\rm lim}(V_{\rm train},a)\big].
$$

实际建造能量还需要明确储能来源、几何及能量收支。

## 八、径向力模型中的平衡半径与紧致度半径

### 1. 两个半径相等时的形式尺度

取给定历元的径向力模型，令 $k(a)$ 为线性径向系数。对 $k(a)>0$，有

$$
a_r(r) = k(a)\, r - \frac{\gamma_g(a)\, E}{r^2}, \qquad r_* = \left(\frac{\gamma_g(a)\, E}{k(a)}\right)^{1/3}
$$

在同一历元取球对称紧致度半径 $R_H=2\gamma_g(a)E/c^2$。若在这个径向力模型中另要求 $a_r(R_H)\le0$，则 $R_H\le r_*$。设两半径相等并代入 $\gamma_g(a)E=c^2 R_H/2$，得到

$$
R_{\rm eq}(a)=\frac{c}{\sqrt{2k(a)}}.
$$

该交点对应的能量为

$$
E_{\rm eq}(a)=\frac{c^2R_{\rm eq}(a)}{2\gamma_g(a)}
=\frac{c^3}{2\gamma_g(a)\sqrt{2k(a)}}.
$$

是否存在事件视界以及视界的最大尺寸，需要强场时空和光线的因果判据。将 $c$ 替换为 $\xi^m c$ 还需要证明内部特征速度适用于同一临界条件。

### 2. 历史储能背景中的推斥项对照

采用背景加速方程的对照形式，并取单独守恒时的压强 $p_X=-2K\varepsilon_X$，真空储能项给出下列 $k_X$。其中 $\gamma_g$ 指背景场强，$\varepsilon_X$ 的曲线来自固定 $G$ 的历史储能解。

$$
k_X(a) = \frac{4\pi\gamma_g(a)}{3}\big(6K(a) - 1\big)\,\varepsilon_X(a), \qquad \varepsilon_X(a) = \varepsilon_X(a_K)\left(\frac{a_K}{a}\right)^3 \big[2(1 - K(a))\big]^{6/n_K}
$$

若在径向力比较中仅取 $k=k_X$，且 $k_X>0$，则

$$
R_{\rm eq}^{(X)}(a)=
\frac{c}{\sqrt{\frac{8\pi\gamma_g(a)}{3}\bigl(6K(a)-1\bigr)\varepsilon_X(a)}}.
$$

- 历史曲线的 $\varepsilon_X$ 在 $a_K$ 达峰。此时 $6K-1$ 已随 $a$ 下降，$k_X$ 的极值要用整个乘积 $\gamma_g(a)(6K(a)-1)\varepsilon_X(a)$ 判断。
- 当 $K\to(1/6)^+$ 时，若 $\gamma_g$ 和 $\varepsilon_X$ 有限，这个单项的 $k_X$ 趋零，形式交点移向无穷远。$K\le1/6$ 时，该项不给出有限的向外力平衡交点。总背景的 $k$ 还取决于其余贡献。
- 按文中采用的今日 $\Lambda$ 参考值 $k_{\Lambda,0}=3.535\times10^{-36}\ \mathrm{s^{-2}}$ 单独代入，$R_{\rm eq}(1)\simeq1.1275\times10^{26}\ \mathrm m$，约 $119.2$ 亿光年。

### 3. 内部储能与球对称临界能量的交点

固定历元 $a$。若 $U(R)=U_0(R/R_0)^{6K(a)}$，且 $0<f_0=U_0/E_H(R_0,a)<1$，对 $E_H(R,a)=c^2R/[2\gamma_g(a)]$ 求交，得到

$$
R_{\rm stor}=R_0 f_0^{-1/(6K(a)-1)},\qquad K(a)>1/6 .
$$

当 $K\to(1/6)^+$ 时交点移向无穷远。$K\le1/6$ 时在 $R\ge R_0$ 没有交点。

## 九、球对称临界尺度与量子局域化尺度的交点

以下用 $E_H=c^2R/[2\gamma_g(a)]$ 与约化局域化尺度 $\hbar c/E$ 的交点估计量子尺度，实际成洞边界需要强场量子动力学。

### 1. 裸尺度

在同一历元，球对称临界能量与式中采用的张力参考标度满足

$$
E_H(R_H,a)=\frac{c^2R_H}{2\gamma_g(a)}=4F_z(a)R_H
$$

令 $R_H=\hbar c/E_H$，得到

$$
R_{\rm q,0}(a)=\sqrt{\frac{2\hbar\gamma_g(a)}{c}},\qquad
E_{\rm q,0}(a)=\sqrt{\frac{\hbar c^3}{2\gamma_g(a)}}.
$$

取今日场强，分别为 $2.286\times10^{-35}\ \mathrm m$ 和 $1.383\times10^9\ \mathrm J$。

### 2. 另加 $1/K$ 局域耦合时的对照

若假设临界面关系也采用 $\gamma_{g,\rm eff}(a)=\gamma_g(a)/K(a)$，沿用同一量子局域化条件，得到

$$
R_{\rm q}(a)=\sqrt{\frac{2\hbar\gamma_g(a)}{K(a)c}}
=\frac{R_{\rm q,0}(a)}{\sqrt{K(a)}},\qquad
E_{\rm q}(a)=\sqrt{K(a)}\,E_{\rm q,0}(a).
$$

若进一步假定套壳的 $c_{{\rm eff},m}$ 同时适用于临界能量式及局域化尺度，且保持 $\gamma_g(a)$ 的定义，则形式半径为

$$
R_{\rm q}^{(m)}(a)=\sqrt{\frac{2\hbar\gamma_g(a)}{K(a)\xi^m c}}
=R_{\rm q}(a)\xi^{-m/2}.
$$

### 3. 今日数值代入

采用历史拟合的今日 $K(1)$，并用今日场强定标（$m=0$）：

* **DES-Dovekie（**$K(1) = 0.4241$**）**：

  * 量子交点半径 $3.510\times10^{-35}\ \mathrm m$。
  * 量子交点能量 $9.008\times10^8\ \mathrm J$，比同一今日场强下的裸尺度低约 $34.9\%$。

* **Pantheon+（$K(1)=0.4355$）**

  * 量子交点半径 $3.464\times10^{-35}\ \mathrm m$。
  * 量子交点能量 $9.128\times10^8\ \mathrm J$。

跨历元比较取决于 $R_{\rm q}\propto\sqrt{\gamma_g(a)/K(a)}$ 与 $E_{\rm q}\propto\sqrt{K(a)/\gamma_g(a)}$。


---

## 十、直径 1 米、长 1 光年的形式算例

取列车外半径 $R=0.5\ \mathrm m$，隧道参考长度 $L=9.4607\times10^{15}\ \mathrm m$。球形列车的几何体积为 $V_{\rm train}=4\pi R^3/3\simeq0.5236\ \mathrm{m^3}$。若以圆柱计算隧道参考体积，$V_{\rm tun}=\pi R^2L\simeq7.4304\times10^{15}\ \mathrm{m^3}$，则两者之比为 $q=3L/(4R)\simeq1.4191\times10^{16}$。

### 1. 能量参考尺度

按同历元球对称临界关系定标列车参考能量 $E_{\rm train}(a)=c^2R/[2\gamma_g(a)]$。在第七节的储能假设下，取

$$
E_{\rm build}(a)=E_{\rm train}(a)q^{2K(a)},\qquad
\Delta U(a)=E_{\rm build}(a)-E_{\rm train}(a).
$$

若另取每单位长壁面参考能量为 $2K(a)F_z(a)$，则

$$
E_{\rm wall}(a)=2K(a)F_z(a)L,\qquad F_z(a)=\frac{c^2}{8\gamma_g(a)}.
$$

$E_{\rm build}$ 为末态储能，$\Delta U$ 为储能增量。$E_{\rm wall}$ 是另设的线性记账尺度，圆柱形视界的能量需要由对应几何求得。下表仅把两式中的能量系数定标在今日，以衡量改变 $K$ 的作用。一般历元的两列能量还要乘 $\gamma_g(1)/\gamma_g(a)$。

### 2. 小黑洞的选型区间与加速度标度

设 $r_{\min}(a)$ 为该历元可形成的小黑洞的实际最小半径。对于半径 $R=0.5\ \mathrm m$ 的列车，要装得下并留出偏置距离，选型区间为

$
r_{\min}(a)\le r_{\rm BH}<R.
$

若 $r_{\min}(a)>R$，最小黑洞也放不进列车。若两者恰好相等，偏置距离为零。若还要求列车参考中心位于小黑洞视界外，则选型范围上端进一步收紧为 $R/2$。

本算例取 $K(a_*)=1/6$，其中 $a_*$ 是两种体积标度的等幂历元。按 $G(a)=c^2\gamma_g(a)$ 换算，再采用第九节的 $1/K$ 局域耦合，列车算例采用的有效引力系数为

$
G_{\rm eff}(a_*)=\frac{G(a_*)}{K(a_*)}
=6G(a_*)
=\bigl(4.00458\times10^{-10}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}\bigr)
 \frac{G(a_*)}{G_0}.
$

数值系数由 $6G_0=6\times6.67430\times10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$ 得出。用 $G_0$ 单独作列车算例的参考输入时，$G_{\rm eff}$ 等于该系数，量子交点半径为 $5.60\times10^{-35}\ \mathrm m$，小于列车半径 $0.5\ \mathrm m$。若计算目标历元的实际场强，保留上式中的 $G(a_*)/G_0$。此时量子交点半径为

$
R_{\rm q}(a_*)=\sqrt{\frac{12\hbar\gamma_g(a_*)}{c}}
=\bigl(5.60\times10^{-35}\ \mathrm m\bigr)
 \sqrt{\frac{\gamma_g(a_*)}{\gamma_g(1)}}.
$

系数中的 $\gamma_g(1)$ 只用于今日定标。若用这个交点估计最小半径，装入并保留偏置要求 $R_{\rm q}(a_*)<0.5\ \mathrm m$，等价于 $\gamma_g(a_*)/\gamma_g(1)<7.98\times10^{67}$。实际最小半径仍待强场量子动力学确定。数值对照表的其他 $K$ 行用来比较储能标度。

选定小黑洞半径 $r_{\rm BH}$ 后，外缘贴列车边界时取

$$
d_{\rm foc}=R-r_{\rm BH}=0.5\ \mathrm m-r_{\rm BH}.
$$

若采用同一历元的球对称临界关系作尺度换算，小黑洞的能量及其对参考中心的局部弱场加速度幅值为

$$
E_{\rm s}(a)=\frac{c^2r_{\rm BH}}{2\gamma_g(a)},\qquad
g_{\rm foc}\simeq\frac{\gamma_g(a)E_{\rm s}(a)}{(R-r_{\rm BH})^2}
=\frac{c^2r_{\rm BH}}{2(R-r_{\rm BH})^2}.
$$

$E_{\rm s}$ 与 $E_{\rm train}$ 各有对应尺度。半径越小，小黑洞占用的空间越小，参考中心处的局部加速度也越小。在 $r_{\rm BH}\ll R$ 时，$g_{\rm foc}\simeq c^2r_{\rm BH}/(2R^2)$。测量点处于小黑洞外还要求 $r_{\rm BH}<R/2=0.25\ \mathrm m$；使用弱场近似需要 $r_{\rm BH}/d_{\rm foc}\ll1$，并须考虑列车整体所处的环境。

在第五节的指定运动方程下，取 $\xi=2$、$m=1$、$H_{\rm in}=0$，从静止出发且不设速度上限，形式穿行时间随所选半径变化：

$$
a_{\rm drive}=\frac4{K(a)}g_{\rm foc},\qquad
t_{\rm acc}=\sqrt{\frac{2L}{a_{\rm drive}}}
=(R-r_{\rm BH})\sqrt{\frac{K(a)L}{c^2r_{\rm BH}}}.
$$

本算例保留 $r_{\rm BH}$ 为设计参数。若采用单层 $2c$ 的速度上限，$L/(2c)=0.5$ 年是穿行时间的下限。

### 3. 能量数值对照

取今日能量定标 $E_{\rm train}(1)\simeq3.0256\times10^{43}\ \mathrm J$，$2F_z(1)L\simeq2.8625\times10^{59}\ \mathrm J$。两列对应隧道参考储能和壁面记账能量。表中转折点、今日与等幂点的 $K$ 取历史曲线数值。

| 对照位置 | $K$ | 末态参考储能 $E_{\rm build}$ | 壁面参考能量 $E_{\rm wall}$ |
| :--- | :--- | :--- | :--- |
| 转折点 | $0.5000$ | $4.294\times10^{59}\ \mathrm J$ | $1.431\times10^{59}\ \mathrm J$ |
| 今日 DES-Dovekie 对照 | $0.4241$ | $1.517\times10^{57}\ \mathrm J$ | $1.214\times10^{59}\ \mathrm J$ |
| 两种体积标度等幂 | $1/6$ | $7.325\times10^{48}\ \mathrm J$ | $4.771\times10^{58}\ \mathrm J$ |
| 晚期参数示例 | $0.0500$ | $1.247\times10^{45}\ \mathrm J$ | $1.431\times10^{58}\ \mathrm J$ |