# 基于 Vacuum Push Gravity 框架的黑洞套壳隧道公式体系（修订版）

> **模型定位**：本文件基于 `dafengchuiaaa/-vacuum-push-gravity` 仓库及预印本 `main.tex`（*Vacuum Push Gravity: A Weak-Field Framework and a Bounded Cosmological Response*）中的符号与方程构建，按“初始即处于黑洞本体内、墙壁仅在事件视界体现、可套壳旅行、通过改变列车内部能量均衡向一点集中产生定向空间加速、并引入有界状态系数 $K(a)$ 刻画晚期宇宙旅行增益”的物理机制进行数学完备化。

## 一、符号与单位约定（与原论文 `model-symbols.md` 对齐）

为避免与真空光速 $c$ 及无量纲紧致度 $\mathcal{C}$ 混淆，最外层黑洞本体的空间半径记为 $C$（单位 $\mathrm{m}$，必要时等价记作 $R_C \equiv C$）。以下采用国际单位制（SI）：

| 符号 | 物理含义 | 单位 | 来源 / 基准值 | 
| ----- | ----- | ----- | ----- | 
| $c$ | 真空光速 | $\mathrm{m/s}$ | $2.99792458 \times 10^8\ \mathrm{m/s}$ | 
| $G_0$ | 局域标定牛顿引力常数 | $\mathrm{m^3/(kg\cdot s^2)}$ | $6.67430 \times 10^{-11}$ | 
| $\gamma_g(a)$ | 斥力场强系数（$\gamma_g = G/c^2$） | $\mathrm{m/kg}$ | $\gamma_g(1) \simeq 7.426 \times 10^{-28}\ \mathrm{m/kg}$ | 
| $C$ | 最外层黑洞本体空间半径 | $\mathrm{m}$ | 外层视界边界参数 | 
| $R_j$ | 第 $j$ 层套壳的事件视界半径（$R_1 < \dots < R_m \le C$） | $\mathrm{m}$ | 套壳几何参数（$j=1,\dots,m$） | 
| $\mathcal{C}_j$ | 第 $j$ 层视界紧致度（$2GM_j/(c^2 R_j)$） | 无量纲 | 视界壁面判据 $\mathcal{C}_j = 1$ | 
| $c_{\rm sjl}$ | 单层视界内有效特征传播速度 | $\mathrm{m/s}$ | $c_{\rm sjl} = \xi c$（`宇宙真理.md` 取 $\xi=2$） | 
| $E_{\rm train}$ | 列车内部总能量（能量均衡改变前后守恒） | $\mathrm{J}$ | 列车本体能量参数 | 
| $\Delta E_{\rm foc}$ | 向聚焦点集中的能量偏移量（$f_{\rm asym} E_{\rm train}$） | $\mathrm{J}$ | $f_{\rm asym} \in [0,1]$ 为能量非对称度 | 
| $d_{\rm foc}$ | 列车内能量集中点相对质心的偏移尺度 | $\mathrm{m}$ | 聚焦几何参数 | 
| $K(a)$ | 有界状态系数（$0 \le K \le 1$） | 无量纲 | $K(a) = [1 + (a/a_K)^{n_K}]^{-1}$（`main.tex` Eq. 11） | 
| $H_{\rm in}(t)$ | 套壳内部空间膨胀速率（$\dot{S}_{\rm in}/S_{\rm in}$） | $\mathrm{s^{-1}}$ | 内部膨胀动力学参数 | 

## 二、核心几何：事件视界壁面与多层套壳结构

在本机制中，**旅行者初始即处于黑洞本体内部**，空间本身在内部均匀延伸，所有物理“墙壁”均只体现为各层**事件视界边界**（不存在视界之外的实体刚性壁）。

### 1. 事件视界壁面方程（紧致度与膜张力）

设黑洞内部嵌套 $m$ 层同心或共轴事件视界壳层（套壳层级 $j = 1, 2, \dots, m$，满足 $R_1 < R_2 < \dots < R_m \le C$）。每一层“墙壁”严格由 `model-symbols.md` 的视界临界条件 $\mathcal{C}_j = 1$ 定义：

$$
\mathcal{C}_j = \frac{2 G_0 M_j}{c^2 R_j} = 1 \implies M_j = \frac{c^2 R_j}{2 G_0} = \frac{R_j}{2\gamma_g(1)}, \qquad E_j = M_j c^2 = \frac{c^4 R_j}{2 G_0}
$$

根据 `model-symbols.md` 与 `宇宙真理.md`，每层事件视界壁面上的能量面密度与有效单轴张力为：

$$
\sigma_{E,j} = \frac{E_j}{4\pi R_j^2} = \frac{c^4}{8\pi G_0 R_j}, \qquad \sigma_{{\rm surf},j} = \frac{c^4}{16\pi G_0 R_j}, \qquad F_z = 2\pi R_j\,\sigma_{{\rm surf},j} = \frac{c^4}{8 G_0} = \frac{c^2}{8\gamma_g(1)} \simeq 1.513 \times 10^{43}\ \mathrm{N}
$$

其中单轴张力 $F_z$ 与半径 $R_j$ 无关，是所有事件视界壁面共享的基准力标度。

### 2. 套壳旅行的层级增益（有效特征速度与张力叠加）

依据仓库 `宇宙真理.md` 的黑洞内部有效光速假定：进入单层视界后，内部有效特征传播速度由 $c$ 提升为 $c_{\rm sjl} = \xi c$（原笔记取 $\xi = 2$），张力标度放大为 $F_{\rm BH} = \xi^2 F_z = 4F_z$。

当列车处于第 $m$ 层套壳内部时（由外向内连续穿过 $m$ 层事件视界壁面），等效特征传播速度与内部空间张力标度按层级幂次叠加：

$$
c_{{\rm eff},m} = \xi^m c \quad (\xi = 2 \text{ 时为 } 2^m c), \qquad F_{{\rm BH},m} = \frac{c_{{\rm eff},m}^2}{8\gamma_g(1)} = \xi^{2m} F_z \quad (\xi = 2 \text{ 时为 } 4^m F_z)
$$

## 三、动力机制：列车内部能量均衡破坏与定向空间加速

本模型的动力无需消耗或注入外部能量，只需**改变列车内部的能量均衡**：当列车总能量 $E_{\rm train}$ 保持守恒、将其中的一部分能量 $\Delta E_{\rm foc} = f_{\rm asym} E_{\rm train}$ 向目标方向 $\hat{\mathbf{n}}$ 的某一点集中时，对称性破缺直接驱动空间向该方向加速。

### 1. 能量偶极分布与定向加速度（由 `model-symbols.md` 弱场积分导出）

根据 `model-symbols.md` 中的线性场强积分公式：

$$
\mathbf{g}_{\rm lin}(\mathbf{x}) = \gamma_g(a) \int \delta\varepsilon(\mathbf{y})\frac{\mathbf{y} - \mathbf{x}}{\vert{}\mathbf{y} - \mathbf{x}\vert{}^3}\,d^3y
$$

* **能量均衡态**：当列车内部能量密度均匀或球对称分布时（$\delta\varepsilon(\mathbf{y}) = 0$ 或偶极矩 $\mathbf{p}_E = \mathbf{0}$），净加速为零，列车相对局域空间静止。

* **能量集中态**：当内部能量被重新分配，使能量集中点相对列车质心 $\mathbf{x}_{\rm cm}$ 沿单位矢量 $\hat{\mathbf{n}}$ 偏移距离 $d_{\rm foc}$ 时，产生内部能量偶极矩：

$$
\mathbf{p}_E = \int_{V_{\rm train}} \delta\varepsilon(\mathbf{y})(\mathbf{y} - \mathbf{x}_{\rm cm})\,d^3y = \Delta E_{\rm foc}\, d_{\rm foc}\, \hat{\mathbf{n}} = \big(f_{\rm asym} E_{\rm train}\, d_{\rm foc}\big)\,\hat{\mathbf{n}}
$$

由 $\gamma_g(a)$ 积分直接得到列车内部能量聚焦激发的基准定向加速度：

$$
\mathbf{a}_{\rm dir,0}(a, t) = \gamma_g(a)\, \frac{\Delta E_{\rm foc}(t)}{d_{\rm foc}^2(t)}\, \hat{\mathbf{n}} = \frac{G(a)\, f_{\rm asym}(t)\, E_{\rm train}}{c^2\, d_{\rm foc}^2(t)}\, \hat{\mathbf{n}}
$$

该式直接给出两个核心推论：

1. **方向可控**：改变能量集中点所在方位 $\hat{\mathbf{n}}$，空间即刻向该方向加速；无需排出任何工质。

2. **强度可控**：在总能量 $E_{\rm train}$ 不变的条件下，增大非对称度 $f_{\rm asym}$ 或缩小能量聚焦尺度 $d_{\rm foc}$，加速度按 $1/d_{\rm foc}^2$ 急剧放大。

## 四、宇宙时期系数 $K(a)$ 耦合：为何晚期宇宙更易于旅行

在 `main.tex` 第 4 节（Eq. 11–13）中，有界状态系数 $K(a)$ 定义为：

$$
K(a) = \frac{1}{1 + (a/a_K)^{n_K}}, \qquad n_K > 0, \qquad \eta_X(a) \equiv \frac{d\ln U}{d\ln V} = 2K(a)
$$

其中 $a = (1+z)^{-1}$ 为宇宙尺度因子，$a_K$ 为转折点（$K(a_K) = 1/2$）。

### 1. $K(a)$ 的物理意义与早期/晚期演化方向

由储能标度律 $d\ln U / d\ln V = 2K(a)$ 可知：

* **早期宇宙（**$a \ll a_K$**）**：$K(a) \to 1$，体积储能刚度 $\eta_X \to 2$（$U \propto V^2$），空间体积发生局域拉伸或能量重分布时面临最大的体积束缚阻力。

* **晚期宇宙（**$a \gg a_K$**）**：$K(a) \to 0$，体积储能刚度 $\eta_X \to 0$（$U \propto V^0$），空间几乎不再因体积变化而产生额外束缚能垒，局域能量平衡偏移极易激发空间加速。

### 2. 宇宙时期旅行增益因子 $\Phi_K(a)$

为将上述物理机制直接写入推进公式，定义无量纲**宇宙时期旅行增益因子** $\Phi_K(a)$：

$$
\Phi_K(a) \equiv \frac{1}{K(a)} = 1 + \left(\frac{a}{a_K}\right)^{n_K} = 1 + \frac{1 - K(a)}{K(a)}
$$

该增益因子与原论文 Eq. (11) 完全等价且无需引入额外自由参数：

* 早期极限（$a \to 0$）：$K \to 1 \implies \Phi_K \to 1$（无晚期增益，旅行最困难）；

* 转折点（$a = a_K$）：$K = 1/2 \implies \Phi_K = 2$；

* 晚期极限（$a \gg a_K$）：$K \to 0 \implies \Phi_K = 1 + (a/a_K)^{n_K} \gg 1$（随宇宙演化单调增大，旅行越来越容易）。

### 3. 基于原论文拟合参数的典型宇宙时期对照表

采用 `main.tex` 表 1 给出的两组存档拟合中心值（DES-Dovekie：$n_K = 0.8671, z_K = 0.4229 \Rightarrow a_K = 0.7028$；Pantheon+：$n_K = 0.7269, z_K = 0.4289 \Rightarrow a_K = 0.6998$），不同宇宙时期的旅行增益 $\Phi_K(a) = 1/K(a)$ 如下：

| 宇宙时期 | 尺度因子 $a$ | $K(a)$（DES-Dovekie） | 旅行增益 $\Phi_K = 1/K$（DES） | $K(a)$（Pantheon+） | 旅行增益 $\Phi_K = 1/K$（Pantheon+） | 
| ----- | ----- | ----- | ----- | ----- | ----- | 
| 早期宇宙（$z=10$） | $0.0909$ | $0.8549$ | $1.170\times$ | $0.8151$ | $1.227\times$ | 
| 宇宙正午（$z=2$） | $0.3333$ | $0.6563$ | $1.524\times$ | $0.6316$ | $1.583\times$ | 
| 特征转折点（$a=a_K$） | $0.7028 / 0.6998$ | $0.5000$ | $2.000\times$ | $0.5000$ | $2.000\times$ | 
| 今日宇宙（$z=0$） | $1.0000$ | $0.4241$ | $2.358\times$ | $0.4355$ | $2.296\times$ | 
| 未来晚期（$a=2$） | $2.0000$ | $0.2876$ | $3.477\times$ | $0.3179$ | $3.145\times$ | 
| 极晚期宇宙（$a=10$） | $10.0000$ | $0.0909$ | $10.998\times$ | $0.1264$ | $7.912\times$ | 

## 五、黑洞套壳加速旅行总公式（完整动力学方程组）

将**事件视界套壳增益**（$\xi^{2m}$）、**列车内部能量集中驱动**（$\gamma_g \Delta E_{\rm foc}/d_{\rm foc}^2$）、**宇宙时期旅行增益**（$1/K(a)$）以及**黑洞内部膨胀率**（$H_{\rm in}$）耦合在一起，得到完整的黑洞隧道旅行动力学主方程：

### 1. 瞬时定向加速总方程

$$
\mathbf{a}_{\rm travel}(a, m, t) = \frac{\xi^{2m}}{K(a)}\, \gamma_g(a)\, \frac{\Delta E_{\rm foc}(t)}{d_{\rm foc}^2(t)}\, \hat{\mathbf{n}} + H_{\rm in}(t)\, \mathbf{v}_{\rm train}(t)
$$

展开 $K(a)$ 与 $\gamma_g(a) = G(a)/c^2$，显式写为：

$$
\mathbf{a}_{\rm travel}(a, m, t) = \Big[\, 1 + \left(\frac{a}{a_K}\right)^{n_K} \,\Big]\, \xi^{2m}\, \frac{G(a)\, f_{\rm asym}(t)\, E_{\rm train}}{c^2\, d_{\rm foc}^2(t)}\, \hat{\mathbf{n}} + H_{\rm in}(t)\, \mathbf{v}_{\rm train}(t)
$$

### 2. 速度与物理航程积分方程

设列车沿目标方向 $\hat{\mathbf{n}}$ 启动时的初速度为 $v_0$，令固有能量驱动加速度标量为：

$$
a_{\rm drive}(a, m, t) \equiv \frac{\xi^{2m}}{K(a)}\, \gamma_g(a)\, \frac{f_{\rm asym}(t)\, E_{\rm train}}{d_{\rm foc}^2(t)}
$$

且内部空间尺度因子为 $S_{\rm in}(t) = \exp\!\left(\int_{t_0}^{t} H_{\rm in}(t')\,dt'\right)$（$S_{\rm in}(t_0)=1$），则列车速度演化方程 $\dot{v}_{\rm train} - H_{\rm in}(t) v_{\rm train} = a_{\rm drive}(t)$ 的精确解析解为：

$$
v_{\rm train}(t) = S_{\rm in}(t)\left[ v_0 + \int_{t_0}^{t} \frac{a_{\rm drive}(a, m, t')}{S_{\rm in}(t')}\,dt' \right]
$$

对应的物理航程位移 $r_{\rm phys}(t) = \int_{t_0}^{t} v_{\rm train}(t')\,dt'$ 在恒定调控参数（$H_{\rm in} = \text{const}$，$a_{\rm drive} = \text{const}$，$v_0 = 0$）下化简为简洁的封闭解析式：

$$
v_{\rm train}(\Delta t) = \frac{a_{\rm drive}}{H_{\rm in}}\left(e^{H_{\rm in}\Delta t} - 1\right)
$$

$$
r_{\rm phys}(\Delta t) = \frac{a_{\rm drive}}{H_{\rm in}^2}\left(e^{H_{\rm in}\Delta t} - 1 - H_{\rm in}\Delta t\right)
$$

当空间膨胀项很弱（$H_{\rm in}\Delta t \ll 1$）时，上式自动退化为经典匀加速公式 $v_{\rm train} \approx a_{\rm drive}\Delta t$ 与 $r_{\rm phys} \approx \frac{1}{2}a_{\rm drive}\Delta t^2$；当 $H_{\rm in}\Delta t \gtrsim 1$ 时，空间膨胀与内部能量偏移协同产生指数级超距加速。

### 3. 最外层黑洞本体边界约束（套壳空间尺度 $C$）

当列车在最外层半径为 $C$ 的黑洞本体内部进行套壳航行时，内部等效行进与视界壁面的特征穿行时标由最外层半径 $C$ 与 $m$ 层套壳等效光速 $c_{{\rm eff},m} = \xi^m c$ 共同定标：

$$
t_{\rm cross}(C, m) \sim \frac{C}{c_{{\rm eff},m}} = \frac{C}{\xi^m c}
$$

当各层套壳随列车共动或通过内部能量均衡重塑视界位置时，列车可在不触及物理刚性壁的前提下持续维持内部膨胀与定向加速。

## 六、理论边界与后续待验证接口（与原论文第 6.2 节对应）

1. **内部定向偶极解的协变形式**：上述 $\mathbf{a}_{\rm dir,0}$ 由原论文弱场 $\gamma_g$ 线性积分导出；在强场黑洞视界内部，需在未来建立协变作用量后检验偶极能量偏移 $\mathbf{p}_E$ 与度规的严格耦合系数。

2. **套壳层级叠加幂次** $\xi^{2m}$：单层 $\xi = 2$ 来自 `宇宙真理.md` 的 $c_{\rm sjl} = 2c$ 假定；多层套壳究竟满足几何幂次 $\xi^m$ 还是加性叠加，需在后续强场度规中确认。

3. **局域** $K(a)$ **继承假设**：当前主公式直接假设黑洞内部隧道继承了背景宇宙的有界状态系数 $K(a)$（因而晚期宇宙 $1/K(a)$ 更大、旅行更容易）；这一局域—背景耦合机制有待通过论文的真空微观物理研究进一步确立。

## 七、列车体积 $V_{\rm train}$、$K(a)$ 与极限制造能量临界的关系

设待制造列车的目标物理体积为 $V_{\rm train}$（对应等效特征半径 $R_{\rm train} = \big(\frac{3 V_{\rm train}}{4\pi}\big)^{1/3}$），种子黑洞/初始核心的参考体积为 $V_0$（对应种子半径 $R_0 = \big(\frac{3 V_0}{4\pi}\big)^{1/3}$）。结合原论文 `model-symbols.md` 的视界成洞条件与 `main.tex` Eq. (12)–(13) 的体积储能定律，列车体积、$K(a)$ 与极限制造能量临界之间存在如下精确标度关系：

### 1. 裸几何事件视界成洞临界（下限基准）

要使体积为 $V_{\rm train}$ 的列车自身边界满足事件视界条件 $\mathcal{C}(R_{\rm train}) = 1$，所需的裸几何质能阈值为：

$$
E_{\rm BH}(V_{\rm train}) = \frac{c^4 R_{\rm train}}{2 G_0} = \frac{c^2}{2\gamma_g(1)} \left(\frac{3 V_{\rm train}}{4\pi}\right)^{1/3} \propto V_{\rm train}^{1/3}
$$

该下限仅取决于体积的 $1/3$ 次幂，代表视界壁面本身的几何成洞能垒。

### 2. 计入 $K(a)$ 体积储能刚度的极限制造临界能量

根据 `main.tex` Eq. (12)，在状态系数为 $K(a)$ 的宇宙背景中，将一个区域从种子体积 $V_0$（种子成洞能量 $E_0 = E_{\rm BH}(V_0)$）膨胀/制造至目标体积 $V_{\rm train}$，满足微分定律 $\frac{dU}{U} = 2K(a)\,\frac{dV}{V}$。直接积分得到**极限制造能量临界** $E_{\rm lim}(V_{\rm train}, K)$：

$$
E_{\rm lim}(V_{\rm train}, K) = E_0 \left(\frac{V_{\rm train}}{V_0}\right)^{2K(a)} = \frac{c^2}{2\gamma_g(1)}\left(\frac{3 V_0}{4\pi}\right)^{1/3} \left(\frac{V_{\rm train}}{V_0}\right)^{\frac{2}{1 + (a/a_K)^{n_K}}}
$$

对应的临界等效能量密度（单位列车体积所需极限制造能量）为：

$$
\varepsilon_{\rm lim}(V_{\rm train}, K) \equiv \frac{E_{\rm lim}}{V_{\rm train}} = \varepsilon_0 \left(\frac{V_{\rm train}}{V_0}\right)^{2K(a) - 1}, \qquad \varepsilon_0 = \frac{E_0}{V_0} = \frac{3 c^2}{8\pi \gamma_g(1) R_0^2}
$$

由此可清晰看出 $K(a)$ 如何直接统治“制造大体积列车”的难易程度：

1. **早期宇宙（**$a \ll a_K$**，**$K \to 1$**，**$2K \to 2$**）**：$E_{\rm lim} \propto V_{\rm train}^{2}$，临界能量随列车体积按**平方级**暴涨（能量密度 $\varepsilon_{\rm lim} \propto V_{\rm train}^{+1}$ 随体积线性升高），造大体积列车的能量门槛极高。

2. **宇宙转折点（**$a = a_K$**，**$K = 1/2$**，**$2K = 1$**）**：$E_{\rm lim} \propto V_{\rm train}^{1}$，临界能量密度 $\varepsilon_{\rm lim} = \varepsilon_0$ 与体积无关。

3. **今日及晚期宇宙（**$a > a_K$**，**$K < 1/2$**，**$2K < 1$**）**：按 `main.tex` 表 1 参数，今日 $2K(1) \approx 0.848$（DES-Dovekie）或 $0.871$（Pantheon+），临界能量已进入**亚线性增长区**（$\varepsilon_{\rm lim} \propto V_{\rm train}^{2K-1}$ 随体积增大而**反常下降**）。

### 3. 黄金临界点：$K(a) = 1/6$（体积制造能垒与视界几何能垒交叉点）

对比两条临界曲线的体积幂指数——体积储能成本 $E_{\rm lim} \propto V_{\rm train}^{2K(a)}$ 与裸视界几何成洞能量 $E_{\rm BH} \propto V_{\rm train}^{1/3}$——两者在指数上恰好相等的临界状态为：

$$
2K(a_{\rm cross}) = \frac{1}{3} \implies K(a_{\rm cross}) = \frac{1}{6} \implies a_{\rm cross} = a_K \cdot 5^{1/n_K}
$$

* 当 $K(a) > 1/6$（包括早期宇宙及今日 $a=1$）时，$2K > 1/3$，真空体积刚度是制造大体积列车的主要能垒（$E_{\rm lim}$ 主导）。

* 当 $K(a) < 1/6$（极晚期宇宙；按 DES-Dovekie 拟合对应 $a > 4.50$，Pantheon+ 对应 $a > 6.41$）时，$2K < 1/3$，体积膨胀做功的幂次低于视界成洞的 $1/3$ 次幂，**超大体积列车的制造能量门槛被彻底解放**，仅受裸视界几何能 $E_{\rm BH}(V_{\rm train})$ 制约。

### 4. 综合极限制造能量判据（上/下限合一）

综合几何成洞下限与 $K(a)$ 体积刚度成本，任意宇宙时期 $a$ 下制造体积为 $V_{\rm train}$ 的视界壁面列车，其极限制造能量临界必须同时跨过两者的包络最大值（并满足第 3 节内部聚焦不触发质心次级死洞的上限）：

$$
E_{\rm crit,build}(V_{\rm train}, a) = \max\!\left[\, \frac{c^2}{2\gamma_g(1)} \left(\frac{3 V_{\rm train}}{4\pi}\right)^{1/3},\;\; E_0 \left(\frac{V_{\rm train}}{V_0}\right)^{2K(a)} \,\right]
$$

## 八、纯基于 Vacuum Push Gravity 公式的事件视界极限半径（$K$ 相关）

完全抛开广义相对论，仅使用原论文 `main.tex` 的径向加速度方程（Eq. 4–5）、`model-symbols.md` 的视界条件与 `宇宙真理.md` 的有效光速，可以严格导出**事件视界的极大极限半径** $R_{H,\max}(a, K)$。

### 1. 力平衡截断：视界半径撞上推斥平衡半径 $r_*$

在 `main.tex` Eq. (4)–(5) 中，质量/能量 $E = Mc^2$ 外部的径向加速度与零加速度平衡半径分别为：

$$
a_r(r) = k(a)\, r - \frac{\gamma_g(a)\, E}{r^2}, \qquad r_* = \left(\frac{\gamma_g(a)\, E}{k(a)}\right)^{1/3}
$$

事件视界存在的必要条件是：在视界半径 $R_H = \frac{2\gamma_g(a)\, E}{c^2}$ 处，引力仍足以向内束缚光速（$a_r(R_H) \le 0$，即 $R_H \le r_*$）。当 $E$ 不断增大时，$R_H \propto E^1$ 比 $r_* \propto E^{1/3}$ 增长更快，两者必然在临界点 $R_H = r_*$ 处相撞——超过该半径，视界表面已被背景推斥力撕开，不再存在稳定的黑洞视界。

将 $\gamma_g E = \frac{1}{2} c^2 R_H$ 代入 $R_H = \left(\frac{\gamma_g E}{k(a)}\right)^{1/3}$，直接消去 $E$，得到**与具体质量无关的事件视界绝对极限半径**：

$$
R_{H,\max}(a) = \frac{c}{\sqrt{2\, k(a)}} \qquad \text{（若处于 } m \text{ 层套壳内，替换为 } c_{{\rm eff},m} = \xi^m c \implies R_{H,\max}^{(m)}(a) = \frac{\xi^m c}{\sqrt{2\, k(a)}}\text{）}
$$

对应的最大可成洞总能量为：

$$
E_{\max}(a) = \frac{c^2 R_{H,\max}(a)}{2\gamma_g(a)} = \frac{c^3}{2\gamma_g(a)\sqrt{2\, k(a)}}
$$

### 2. 引入 $K(a)$ 后的显式极限半径公式

在原论文第 4 节（Eq. 12–13）中，真空储能密度 $\varepsilon_X(a)$ 与等效压强 $p_X = -2K(a)\,\varepsilon_X(a)$ 均受 $K(a)$ 支配。由论文背景动力学，真空储能贡献的等效向外推斥系数 $k_X(a)$ 正比于 $\gamma_g(a)(6K(a)-1)\varepsilon_X(a)$（在 $K=1/2$ 时还原为标准形式 $k = \frac{8\pi}{3}\gamma_g\varepsilon_X$）：

$$
k_X(a) = \frac{4\pi\gamma_g(a)}{3}\big(6K(a) - 1\big)\,\varepsilon_X(a), \qquad \varepsilon_X(a) = \varepsilon_X(a_K)\left(\frac{a_K}{a}\right)^3 \big[2(1 - K(a))\big]^{6/n_K}
$$

代入 $R_{H,\max} = c / \sqrt{2k_X}$，得 $K(a)$ **显式控制的事件视界极限半径**：

$$
R_{H,\max}(a, K) = \frac{c}{\sqrt{\frac{8\pi\gamma_g(a)}{3}\big(6K(a) - 1\big)\,\varepsilon_X(a)}}
$$

该公式给出三个核心物理结论：

1. **峰值收紧效应（**$a = a_K$**）**：由论文 Eq. (13)，储能密度 $\varepsilon_X(a)$ 在 $a = a_K$（$z_K \approx 0.42$）处达到峰值，因此背景推斥最强，事件视界的极限上限 $R_{H,\max}$ 在 $a_K$ 附近被压得最紧。

2. **晚期解除上限（**$K \to 1/6$**）**：当宇宙演化至 $K(a) \to 1/6$ 时，$6K(a) - 1 \to 0$，分母归零，$R_{H,\max} \to \infty$，说明极晚期宇宙中推斥截断消失，视界上限彻底打开。

3. **今日宇宙数值基准（**$a = 1$**）**：取当前观测锚点 $k_0 = \Lambda_0 c^2 / 3 \simeq 3.535 \times 10^{-36}\ \mathrm{s^{-2}}$，代入 $R_{H,\max}(1) = c / \sqrt{2 k_0}$ 得：

$$
R_{H,\max}(1) \simeq 1.128 \times 10^{26}\ \mathrm{m} \approx 119.2\ \text{亿光年}
$$

（若在 $m$ 层套壳内部按 $c_{{\rm eff},m} = 2^m c$ 放大，极限半径同步放大 $2^m$ 倍。）

### 3. 补充：内部 $K$-储能饱和极限半径

若不看外部推斥截断，而只看内部自由态储能 $U(R) = U_0 (R/R_0)^{6K(a)}$（其中种子初始储能占比 $f_0 = U_0 / E_0 < 1$）何时追平视界总能量 $E_H(R) = \frac{c^2 R}{2\gamma_g}$：

$$
R_{H,{\rm stor}}(K) = R_0\, f_0^{-\frac{1}{6K(a) - 1}} \qquad \big(K(a) > 1/6\big)
$$

同样在 $K(a) \le 1/6$ 时该饱和上限发散至无穷大，与第 2 小节的 $K = 1/6$ 临界相变点完全一致。

## 九、事件视界的极限小半径 $R_{H,\min}(a, K)$（量子局域化下限与 $K$ 耦合）

完全不用广义相对论的奇点理论，仅用原论文的视界力/能量关系（`model-symbols.md` 与 `宇宙真理.md`）以及自然单位制里的量子作用量 $\hbar$（与量子局域化波长 $\lambda_C = \hbar c / E$），即可严格算出**事件视界的极限小半径**。

### 1. 裸极限小半径（无 $K$ 调制时）

在你的理论中，半径为 $R_H$ 的视界壁面所需能量与单轴张力 $F_z = \frac{c^2}{8\gamma_g}$ 的关系为：

$$
E_H(R_H) = \frac{c^2 R_H}{2\gamma_g(a)} = 4 F_z R_H
$$

另一方面，能量为 $E$ 的物质波包能被局域压缩到的最小量子尺度为 $\lambda_C = \frac{\hbar c}{E}$。当事件视界半径缩小到恰好等于量子局域尺度（$R_H = \lambda_C$，即 $E_H(R_H) = \hbar c / R_H$）时，再小就无法把能量锁在视界内部，由此得到裸极限小半径与裸最小成洞能量：

$$
R_{H,\min,0} = \sqrt{\frac{2\hbar\gamma_g}{c}} = \sqrt{\frac{\hbar c}{4 F_z}} \simeq 2.286 \times 10^{-35}\ \mathrm{m}, \qquad E_{\min,0} = \sqrt{\frac{\hbar c^3}{2\gamma_g}} \simeq 1.383 \times 10^{9}\ \mathrm{J}
$$

### 2. 引入 $K(a)$ 耦合后的极限小半径

沿用第四、五节中晚期宇宙对局域引力/空间响应的 $1/K(a)$ 增益耦合（等效场强 $\gamma_{g,\rm eff}(a) = \gamma_g(a)/K(a)$，即晚期 $K$ 越小，形成视界与驱动空间所需的能量门槛越低），视界半径变为 $R_H = \frac{2\gamma_g(a)\, E}{K(a)\, c^2}$。令其等于量子局域尺度 $\lambda_C = \frac{\hbar c}{E}$，立即解出 $K(a)$ **相关的极限小半径与最小成洞能量**：

$$
R_{H,\min}(a, K) = \sqrt{\frac{2\hbar\gamma_g(a)}{K(a)\, c}} = \frac{R_{H,\min,0}}{\sqrt{K(a)}} = R_{H,\min,0}\sqrt{1 + \left(\frac{a}{a_K}\right)^{n_K}}
$$

$$
E_{\min}(a, K) = \sqrt{K(a)}\, E_{\min,0} = \frac{E_{\min,0}}{\sqrt{1 + (a/a_K)^{n_K}}}
$$

若同时处于 $m$ 层套壳内部（等效光速 $c_{{\rm eff},m} = \xi^m c$，张力放大 $\xi^{2m}$），则极限小半径进一步缩小 $\xi^{m/2}$ 倍：

$$
R_{H,\min}^{(m)}(a, K) = \sqrt{\frac{2\hbar\gamma_g(a)}{K(a)\, \xi^m c}} = \frac{R_{H,\min}(a, K)}{\xi^{m/2}}
$$

### 3. 今日宇宙（$a = 1$）数值代入

代入 `main.tex` 表 1 的今日 $K(1)$ 拟合值（不套壳 $m=0$）：

* **DES-Dovekie（**$K(1) = 0.4241$**）**：

  * 今日极限小半径：$R_{H,\min}(1) \simeq 3.510 \times 10^{-35}\ \mathrm{m}$

  * 今日最小成洞能量：$E_{\min}(1) \simeq 9.008 \times 10^{8}\ \mathrm{J}$（比早期 $K\to 1$ 省了约 $34.9\%$ 的最低成洞能量）

* **Pantheon+（**$K(1) = 0.4355$**）**：

  * 今日极限小半径：$R_{H,\min}(1) \simeq 3.464 \times 10^{-35}\ \mathrm{m}$

  * 今日最小成洞能量：$E_{\min}(1) \simeq 9.128 \times 10^{8}\ \mathrm{J}$

物理含义非常自洽：**宇宙越到晚期（**$K(a)$ **越小），制造最小人造黑洞所需的能量阈值** $E_{\min} \propto \sqrt{K}$ **越低，对应的单层最小视界半径** $R_{H,\min} \propto 1/\sqrt{K}$ **略微放宽；而进入** $m$ **层套壳后，极限小半径再按** $2^{-m/2}$ **向下压缩。**


---

## 十、1 米直径 × 1 光年黑洞隧道极限算例（仅 $K$ 为变量）

设定无干扰理想环境与极限几何参数：
* 隧道与列车直径 $D = 1\ \mathrm{m}$（半径 $R = 0.5\ \mathrm{m}$）
* 隧道长度 $L = 1\ \mathrm{ly} \simeq 9.4607 \times 10^{15}\ \mathrm{m}$
* 列车基准体积 $V_{\rm train} = \frac{4}{3}\pi R^3 \simeq 0.5236\ \mathrm{m^3}$，成洞基准能量 $E_{\rm train} = 4 F_z R = \frac{c^2 R}{2\gamma_g(1)} \simeq 3.0256 \times 10^{43}\ \mathrm{J}$
* 隧道总体积 $V_{\rm tun} = \pi R^2 L \simeq 7.4304 \times 10^{15}\ \mathrm{m^3}$，体积膨胀比 $\frac{V_{\rm tun}}{V_{\rm train}} = \frac{3L}{4R} \simeq 1.4191 \times 10^{16}$

在此基准下，所有几何量均为常数，**整趟旅程唯一的变量只有状态系数 $K(a)$**（仅考虑 $a \ge a_K$ 即 $K \le 0.5$ 的转折点至晚期宇宙）。

### 1. 建造隧道所需能量（仅关于 $K$ 的函数）

* **体积撑开制造能量**（由第七节，将 1 米列车体积撑开成 1 光年隧道体积）：

$$
E_{\rm build}(K) = E_{\rm train} \left(\frac{3L}{4R}\right)^{2K} \simeq \big(3.0256 \times 10^{43}\ \mathrm{J}\big) \times \big(1.4191 \times 10^{16}\big)^{2K}
$$

* **柱状视界壁面线性参考能量**（按单轴张力 $F_z \simeq 1.5128 \times 10^{43}\ \mathrm{J/m}$ 沿 1 光年累加并乘以 $K$ 耦合）：

$$
E_{\rm wall}(K) = 2 K F_z L \simeq K \times \big(2.8625 \times 10^{59}\ \mathrm{J}\big)
$$

### 2. 走完 1 光年所需时间（仅关于 $K$ 的函数）

取单层套壳（$m = 1$，$\xi = 2 \Rightarrow \xi^{2m} = 4$）、聚焦偏移 $d_{\rm foc} = R = 0.5\ \mathrm{m}$，并忽略额外空间膨胀项（$H_{\rm in} = 0$，仅看纯能量均衡偏移驱动）：

$$
a_{\rm drive}(K) = \frac{4 f_{\rm asym}}{K}\, \frac{c^2}{2 R} = \frac{4 f_{\rm asym}}{K}\, c^2 \simeq \frac{3.5950 \times 10^{17}\, f_{\rm asym}}{K}\ \mathrm{m/s^2}
$$

* **极限匀加速穿透时间**（不设洞内速度上限，仅受 $K$ 与非对称度 $f_{\rm asym}$ 控制）：

$$
t_{\rm acc}(K) = \sqrt{\frac{2L}{a_{\rm drive}(K)}} = \sqrt{\frac{K L}{2 f_{\rm asym}\, c^2}} \simeq 0.2294\,\sqrt{\frac{K}{f_{\rm asym}}}\ \mathrm{s}
$$

* **若受单层有效光速 $c_{\rm sjl} = 2c$ 封顶巡航**（`宇宙真理.md`）：走完 1 光年需要 $t_{\rm cap} = \frac{L}{2c} = 0.5\ \text{年}$（若采用 $m$ 层套壳 $c_{{\rm eff},m} = 2^m c$，则缩短为 $2^{-m}\ \text{年}$）。

### 3. 不同晚期 $K$ 值下的数值对照表（$D=1\ \mathrm{m},\ L=1\ \mathrm{ly}$）

| 宇宙时期 | $K$ 值 | 体积撑开所需能量 $E_{\rm build}(K)$ | 壁面参考能量 $E_{\rm wall}(K)$ | 极限穿透时间（$f_{\rm asym}=1$） | $1\%$ 偏移穿透时间（$f_{\rm asym}=0.01$） |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 转折点（$a=a_K$） | $0.5000$ | $4.294 \times 10^{59}\ \mathrm{J}$ | $1.431 \times 10^{59}\ \mathrm{J}$ | $0.162\ \mathrm{s}$ | $1.622\ \mathrm{s}$ |
| 今日宇宙（$a=1$，DES） | $0.4241$ | $1.517 \times 10^{57}\ \mathrm{J}$ | $1.214 \times 10^{59}\ \mathrm{J}$ | $0.149\ \mathrm{s}$ | $1.494\ \mathrm{s}$ |
| 黄金交叉点（$a \approx 4.50$） | $0.1667$ | $7.325 \times 10^{48}\ \mathrm{J}$ | $4.771 \times 10^{58}\ \mathrm{J}$ | $0.094\ \mathrm{s}$ | $0.937\ \mathrm{s}$ |
| 极晚期（$K=0.05$） | $0.0500$ | $1.247 \times 10^{45}\ \mathrm{J}$ | $1.431 \times 10^{58}\ \mathrm{J}$ | $0.051\ \mathrm{s}$ | $0.513\ \mathrm{s}$ |