# 基于 Vacuum Push Gravity 框架的黑洞套壳隧道公式体系（修订版）

> **模型定位**：以仓库的[符号与公式总表](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/main/research/model-symbols.md)为定标，研究黑洞内部套壳、列车内部小黑洞的加速度贡献及隧道尺度。文中球对称临界尺度、局部源场、假定运动方程和历史参数对照各有适用条件。

## 一、符号与单位约定

本文采用的立场是**能量吸引，空间排斥**。$a$ 是归一到 $0\le a\le1$ 的无量纲场强系数，$\gamma_g$ 是同一场强的有量纲写法，$K$ 表示场的密度系数。历史背景拟合使用的宇宙尺度因子在本页记为 $s=(1+z)^{-1}$。

| 符号 | 物理含义 | 单位 | 来源 / 基准值 | 
| ----- | ----- | ----- | ----- | 
| $c$ | 真空光速 | $\mathrm{m/s}$ | $2.99792458 \times 10^8\ \mathrm{m/s}$ | 
| $G_0$ | 今日引力强度的定标 | $\mathrm{m^3/(kg\cdot s^2)}$ | $G_0=c^2\gamma_{g,0}$ |
| $a$ | 归一化场强系数 | 无量纲 | $0\le a\le1$ |
| $\gamma_g(a)$ | 同一场强的有量纲写法 | $\mathrm{m/kg}$ | 引力强度为 $G(a)=c^2\gamma_g(a)$ |
| $C$ | 最外层黑洞本体空间半径 | $\mathrm{m}$ | 外层视界边界参数 | 
| $R_j$ | 第 $j$ 层套壳的事件视界半径（$R_1 < \dots < R_m \le C$） | $\mathrm{m}$ | 套壳几何参数（$j=1,\dots,m$） | 
| $\mathcal{C}_j$ | 球对称第 $j$ 层的紧致度 $2G(a)M_j/(c^2R_j)$ | 无量纲 | $\mathcal C_j=1$ 给出相应的球对称临界面尺度 |
| $c_{\rm sjl}$ | 假定的单层内部特征传播速度 | $\mathrm{m/s}$ | 本文算例取 $c_{\rm sjl}=\xi c$、$\xi=2$ |
| $E_{\rm train}$ | 列车的能量尺度 | $\mathrm J$ | 由列车本体确定 |
| $E_{\rm s}(a)$ | 列车内小黑洞的能量 | $\mathrm J$ | 由选定半径单独定标；$E_{\rm train}$ 是列车的能量尺度 |
| $d_{\rm foc}$ | 列车参考中心到聚焦黑洞中心的距离 | $\mathrm{m}$ | 聚焦黑洞的外缘贴到列车边界时，$d_{\rm foc}=R_{\rm train}-r_{\rm BH}$ |
| $r_{\rm BH}$ | 列车内部小黑洞的选定半径 | $\mathrm m$ | 优先取小半径，给列车留出空间 |
| $K(a)$ | 场的密度系数 | 无量纲 | $0\le K\le1$；$K(a)=[1+(a/a_K)^{n_K}]^{-1}$ |
| $H_{\rm in}(t)$ | 套壳内部空间膨胀速率（$\dot{S}_{\rm in}/S_{\rm in}$） | $\mathrm{s^{-1}}$ | 内部膨胀动力学参数 | 

## 二、核心几何：球对称临界面与多层套壳设定

本文设定旅行者起初就在最外层黑洞内部，并以临界面作为套壳边界。套壳的存在和因果结构需要多层强场解。

### 1. 球对称临界尺度与张力记账

沿用仓库的球对称临界关系，使用所选环境的场强：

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

在同一场强下，$F_z$ 与 $R_j$ 无关。今天的参考力为 $F_z(a_0)\simeq1.513\times10^{43}\ \mathrm N$，其中 $a_0$ 表示用于该对照的今日场强。界面张力与能量面密度的比例是本节采用的设定。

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

## 四、场强与场的密度系数

以归一化场强 $a$ 为自变量。取 $K(a_K)=1/2$，设对数赔率随 $\ln(a/a_K)$ 线性变化，则

$$
K(a)=\frac{1}{1+(a/a_K)^{n_K}},\qquad
\frac{1-K(a)}{K(a)}=\left(\frac{a}{a_K}\right)^{n_K},\qquad n_K>0.
$$

这里 $a_K$ 是 $K=1/2$ 时的归一化场强。在 $K=1/6$ 的状态，$a_*=a_K\,5^{1/n_K}$，须满足 $a_*\le1$。若把零场强和参考场强 $\gamma_{\rm ref}$ 分别定为 $a=0$ 和 $a=1$ 并作线性归一化，则 $\gamma_{g,*}=a_*\gamma_{\rm ref}$。引力强度按 $G_*=c^2\gamma_{g,*}$ 换算。

### 历史宇宙学拟合

[历史拟合](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/main/research/2026-12-06-bounded-k.md)采用宇宙尺度因子作为自变量。本页用 $s=(1+z)^{-1}$ 和 $s_K$ 表示该拟合的尺度及转折尺度。下表的 $K_{\rm bg}(s)$ 来自恒定 $G$ 的储能对照，其参数用于 $s$ 曲线。

| 宇宙时期 | 尺度因子 $s$ | $K_{\rm bg}(s)$（DES-Dovekie） | $K_{\rm bg}(s)$（Pantheon+） |
| --- | --- | --- | --- |
| 早期宇宙（$z=10$） | $0.0909$ | $0.8549$ | $0.8151$ |
| 宇宙正午（$z=2$） | $0.3333$ | $0.6563$ | $0.6316$ |
| 特征转折点（$s=s_K$） | $0.7028$ / $0.6998$ | $0.5000$ | $0.5000$ |
| 今日宇宙（$z=0$） | $1$ | $0.4241$ | $0.4355$ |
| 未来晚期（$s=2$） | $2$ | $0.2876$ | $0.3179$ |
| 极晚期（$s=10$） | $10$ | $0.0909$ | $0.1264$ |

## 五、指定驱动下的航程方程

为考察假定的套壳缩放和膨胀项，将式（2）的幅值乘以 $\xi^{2m}$ 作为形式动力学的指定驱动项。运动方程另采用 $H_{\rm in}\mathbf v_{\rm train}$ 的耦合假设。

### 1. 有效运动方程

$$
\mathbf a_{\rm travel}(a,m,t)
=\xi^{2m}\gamma_g(a)\frac{E_{\rm s}(a)}{d_{\rm foc}^2(t)}\hat{\mathbf n}
+H_{\rm in}(t)\mathbf v_{\rm train}(t).
$$
### 2. 速度与物理航程积分方程

设列车沿目标方向 $\hat{\mathbf{n}}$ 启动时的初速度为 $v_0$，令固有能量驱动加速度标量为：

$$
a_{\rm drive}(a,m,t)=\xi^{2m}\gamma_g(a)\frac{E_{\rm s}(a)}{d_{\rm foc}^2(t)}.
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
3. 场的密度系数、局域场强与宇宙平均背景之间的关系。

## 七、列车体积与参考能量标度

取球形目标体积 $V_{\rm train}$ 及种子体积 $V_0$，对应半径分别为 $R_{\rm train}$ 和 $R_0$。本节先固定场强 $a$ 和密度系数 $K(a)$，再比较不同体积。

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

- 当 $K\to1$ 时，末态储能随体积近似按平方增长，等效储能密度随体积线性增加。
- 当 $K=1/2$ 时，末态储能与体积成正比，等效储能密度保持 $\varepsilon_0$。
- 当 $K<1/2$ 时，末态储能随体积亚线性增长。跨场强对照还须计入 $E_0(a)$ 的变化。

### 3. 两种体积标度的等幂点

在上述相同种子能量的记账中，比较 $E_{\rm lim}\propto V_{\rm train}^{2K(a)}$ 和 $E_{\rm BH}\propto V_{\rm train}^{1/3}$，得到

$$
2K(a_*)=\frac13\implies K(a_*)=\frac16\implies a_*=a_K\,5^{1/n_K}.
$$

对 $V_{\rm train}>V_0$，$K>1/6$ 时储能曲线较高，$K<1/6$ 时球对称几何临界曲线较高。若改用历史拟合的宇宙尺度因子，等幂点分别为 $s\simeq4.497$（DES-Dovekie）或 $s\simeq6.406$（Pantheon+）。

### 4. 两项参考尺度的包络

若把两项参考条件施加到同一个能量预算，可取两项的较大者作为共同的参考下限

$$
E_{\rm ref}(V_{\rm train},a)=
\max\!\big[E_{\rm BH}(V_{\rm train},a),\,E_{\rm lim}(V_{\rm train},a)\big].
$$

实际建造能量还需要明确储能来源、几何及能量收支。

## 八、径向力模型中的平衡半径与紧致度半径

### 1. 两个半径相等时的形式尺度

取给定场强下的径向力模型，令 $k(a)$ 为线性径向系数。对 $k(a)>0$，有

$$
a_r(r) = k(a)\, r - \frac{\gamma_g(a)\, E}{r^2}, \qquad r_* = \left(\frac{\gamma_g(a)\, E}{k(a)}\right)^{1/3}
$$

在所选场强下取球对称紧致度半径 $R_H=2\gamma_g(a)E/c^2$。若在这个径向力模型中另要求 $a_r(R_H)\le0$，则 $R_H\le r_*$。设两半径相等并代入 $\gamma_g(a)E=c^2 R_H/2$，得到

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

采用背景加速方程的对照形式，并取单独守恒时的压强 $p_X=-2K_{\rm bg}\varepsilon_X$。这里以宇宙尺度因子 $s$ 为自变量，$\gamma_{g,\rm bg}$ 为背景场强，$\varepsilon_X$ 沿用恒定 $G$ 的历史储能曲线，其转折尺度及指数记为 $s_K,n_{K,\rm cos}$。

$$
k_X(s)=\frac{4\pi\gamma_{g,\rm bg}(s)}{3}\bigl(6K_{\rm bg}(s)-1\bigr)\varepsilon_X(s),
\qquad
\varepsilon_X(s)=\varepsilon_X(s_K)\left(\frac{s_K}{s}\right)^3
\bigl[2(1-K_{\rm bg}(s))\bigr]^{6/n_{K,\rm cos}}.
$$

若在径向力比较中只取 $k=k_X$ 且 $k_X>0$，形式交点为 $R_{\rm eq}^{(X)}(s)=c/\sqrt{2k_X(s)}$。

- 历史曲线的 $\varepsilon_X$ 在 $s_K$ 达峰；$k_X$ 的极值由整个乘积决定。
- 若场强与储能密度有限，$K_{\rm bg}\to(1/6)^+$ 时这一项的 $k_X$ 趋零。是否有外向力平衡交点还取决于其余背景贡献。
- 按文中采用的今日 $\Lambda$ 参考值 $k_{\Lambda,0}=3.535\times10^{-36}\ \mathrm{s^{-2}}$ 单独代入，$R_{\rm eq}(a_0)\simeq1.1275\times10^{26}\ \mathrm m$，约 $119.2$ 亿光年。

### 3. 内部储能与球对称临界能量的交点

固定场强 $a$。若 $U(R)=U_0(R/R_0)^{6K(a)}$，且 $0<f_0=U_0/E_H(R_0,a)<1$，对 $E_H(R,a)=c^2R/[2\gamma_g(a)]$ 求交，得到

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
R_{\rm q}(a)=\sqrt{\frac{2\hbar\gamma_g(a)}{c}}
=\sqrt{\frac{2\hbar G(a)}{c^3}},\qquad
E_{\rm q}(a)=\sqrt{\frac{\hbar c^3}{2\gamma_g(a)}}.
$$

用今日场强作尺度对照，两个交点量约为 $2.286\times10^{-35}\ \mathrm m$ 和 $1.383\times10^9\ \mathrm J$。


---

## 十、直径 1 米、长 1 光年的形式算例

取列车外半径 $R=0.5\ \mathrm m$，隧道参考长度 $L=9.4607\times10^{15}\ \mathrm m$。球形列车的几何体积为 $V_{\rm train}=4\pi R^3/3\simeq0.5236\ \mathrm{m^3}$。若以圆柱计算隧道参考体积，$V_{\rm tun}=\pi R^2L\simeq7.4304\times10^{15}\ \mathrm{m^3}$，则两者之比为 $q=3L/(4R)\simeq1.4191\times10^{16}$。

### 1. 能量参考尺度

按同场强下的球对称临界关系定标列车参考能量 $E_{\rm train}(a)=c^2R/[2\gamma_g(a)]$。在第七节的储能假设下，取

$$
E_{\rm build}(a)=E_{\rm train}(a)q^{2K(a)},\qquad
\Delta U(a)=E_{\rm build}(a)-E_{\rm train}(a).
$$

若另取每单位长壁面参考能量为 $2K(a)F_z(a)$，则

$$
E_{\rm wall}(a)=2K(a)F_z(a)L,\qquad F_z(a)=\frac{c^2}{8\gamma_g(a)}.
$$

$E_{\rm build}$ 为末态储能，$\Delta U$ 为储能增量。$E_{\rm wall}$ 是另设的线性记账尺度，圆柱形视界的能量需要由对应几何求得。下表把能量系数定标在今日，用来比较改变 $K$ 的作用。一般场强下，两列能量均按 $\gamma_{g,0}/\gamma_g(a)$ 缩放。

### 2. 小黑洞的选型区间与加速度标度

设 $r_{\min}(a)$ 为所选场强下可形成的小黑洞的实际最小半径。对于半径 $R=0.5\ \mathrm m$ 的列车，要装得下并留出偏置距离，选型区间为

$
r_{\min}(a)\le r_{\rm BH}<R.
$

若 $r_{\min}(a)>R$，最小黑洞也放不进列车。若两者恰好相等，偏置距离为零。若还要求列车参考中心位于小黑洞视界外，则选型范围上端进一步收紧为 $R/2$。

本算例取 $K(a_*)=1/6$。满足 $a_*$ 在归一化范围内时，按第四节得到

$$
a_*=a_K\,5^{1/n_K},\qquad G(a_*)=c^2\gamma_g(a_*),
\qquad R_{\rm q}(a_*)=\sqrt{\frac{2\hbar G(a_*)}{c^3}}.
$$

若以量子交点估计最小半径，装入列车并保留偏置要求 $R_{\rm q}(a_*)<R$，即 $G(a_*)<c^3R^2/(2\hbar)$。实际最小半径仍待强场量子动力学确定。


选定小黑洞半径 $r_{\rm BH}$ 后，外缘贴列车边界时取

$$
d_{\rm foc}=R-r_{\rm BH}=0.5\ \mathrm m-r_{\rm BH}.
$$

若采用同一场强下的球对称临界关系作尺度换算，小黑洞的能量及其对参考中心的局部弱场加速度幅值为

$$
E_{\rm s}(a)=\frac{c^2r_{\rm BH}}{2\gamma_g(a)},\qquad
g_{\rm foc}\simeq\frac{\gamma_g(a)E_{\rm s}(a)}{(R-r_{\rm BH})^2}
=\frac{c^2r_{\rm BH}}{2(R-r_{\rm BH})^2}.
$$

$E_{\rm s}$ 与 $E_{\rm train}$ 各有对应尺度。半径越小，小黑洞占用的空间越小，参考中心处的局部加速度也越小。在 $r_{\rm BH}\ll R$ 时，$g_{\rm foc}\simeq c^2r_{\rm BH}/(2R^2)$。测量点处于小黑洞外还要求 $r_{\rm BH}<R/2=0.25\ \mathrm m$；使用弱场近似需要 $r_{\rm BH}/d_{\rm foc}\ll1$，并须考虑列车整体所处的环境。

在第五节的指定运动方程下，取 $\xi=2$、$m=1$、$H_{\rm in}=0$，从静止出发且不设速度上限，形式穿行时间随所选半径变化：

$$
a_{\rm drive}=4g_{\rm foc},\qquad
t_{\rm acc}=\sqrt{\frac{2L}{a_{\rm drive}}}
=(R-r_{\rm BH})\sqrt{\frac{L}{c^2r_{\rm BH}}}.
$$

本算例保留 $r_{\rm BH}$ 为设计参数。若采用单层 $2c$ 的速度上限，$L/(2c)=0.5$ 年是穿行时间的下限。

### 3. 能量数值对照

取今日能量定标 $E_{\rm train}(a_0)\simeq3.0256\times10^{43}\ \mathrm J$，$2F_z(a_0)L\simeq2.8625\times10^{59}\ \mathrm J$。两列对应隧道参考储能和壁面记账能量。历史拟合的 $K$ 仅作为参数示例。

| 对照位置 | $K$ | 末态参考储能 $E_{\rm build}$ | 壁面参考能量 $E_{\rm wall}$ |
| :--- | :--- | :--- | :--- |
| 转折点 | $0.5000$ | $4.294\times10^{59}\ \mathrm J$ | $1.431\times10^{59}\ \mathrm J$ |
| 今日 DES-Dovekie 对照 | $0.4241$ | $1.517\times10^{57}\ \mathrm J$ | $1.214\times10^{59}\ \mathrm J$ |
| 两种体积标度等幂 | $1/6$ | $7.325\times10^{48}\ \mathrm J$ | $4.771\times10^{58}\ \mathrm J$ |
| 晚期参数示例 | $0.0500$ | $1.247\times10^{45}\ \mathrm J$ | $1.431\times10^{58}\ \mathrm J$ |