# 场强、黏性与纳维–斯托克斯方程的推导

## 推导总览

无量纲黏性就是场强系数 $a$。$a$ 的取值由 $K$ 的允许范围和两者的换算关系决定。
运动黏性用正的参考尺度 $\nu_{\rm ref}$ 换算。有量纲场强 $\gamma_g$ 由点源加速度原式确定：

$$
\gamma_g=-\frac{g_r r^2}{\Delta E_{\rm 源}},\qquad
\nu_{\rm 场}=\nu_{\rm ref}a,\qquad G=c^2\gamma_g.
$$

这里 $g_r$ 是以径向向外为正的加速度。下文如将 $\gamma_g$ 与 $a$ 作线性换算，会注明所用的参考定标。首页和符号总表所载的有界 $K$ 对数式，
在 $a_K>0$ 时用于 $a>0$，并按 $n_K>0$ 取 $a\to0^+$ 时的极限 $K\to1$。
本记录直接用 $a$ 计算负场强下的流动，负场强对应的 $K$ 尚无已给定的换算式。

1. **由场强到加速度与黏性。** 对固定点源，式（1）给出向量加速度。式（2a）和式（2c）
   给出正场强下 $K$ 与场强的换算。式（3）给出黏性，无需另作平方根定标。
2. **由能量交换到场强变化。** 在同一固定体积采用 $\Delta K=\Delta E_{\rm 净}/E_*$
   的归一化，式（8）从净能量算出场强及加速度的变化，式（9a）由两次场强读数反算
   净能量。三层对称线性响应下，式（10）产生速度的二阶空间差分。
3. **剪切流的精确解。** 空间均匀的 $a(t)$ 下，式（16a）逐模态给出剪切流的演化。
   对任一时刻，累计黏性 $\nu_{\rm ref}\int_0^t a(s)\,ds$ 的符号决定模式衰减或放大。
   累计黏性为负时，下面给出光滑初值在剪切流类别中无法继续保持平方可积的例子。
4. **封闭能量模型。** 在流动耗散全部进入均匀场的条件下，式（16b）把场强演化与动能
   接通。场强降到零时，剩余动能由初值与场的能量容量之差决定。
5. **三维结果。** 在各向同性线性剪切本构下，式（12）和式（13）给出三维方程，
   式（16c）给出非均匀场强下的速度梯度能量账。式（17）至式（20）说明常正黏性下的
   三维涡量拉伸仍需控制。克雷题面固定取常正黏性，负场强下的剪切反扩散属于本记录的
   带符号模型。

## 弱场加速度

设点源的超额能量为 $\Delta E$，从源指向流层取样点的位移为 $\mathbf r$，距离为 $r=|\mathbf r|$，单位方向为 $\hat{\mathbf r}=\mathbf r/r$。取 [首页的弱场原式](../README.md#弱场引力与场强换算)（基线 1db6b26），用有量纲场强 $\gamma_g$ 表示加速度：

$$
\mathbf g=-\gamma_g\frac{\Delta E}{r^2}\hat{\mathbf r},
\qquad G=c^2\gamma_g. \tag{1}
$$

这里 $a$ 为无量纲带符号场强，$c$ 为光速。对正的超额能量，正场强使加速度朝向源，负场强使加速度背离源。

## 场强变化走有界 K 方程

沿用[有界 K 原式](../README.md#有界-k-公式)。在 $a>0$、$a_K>0$、$0<K<1$、$n_K\ne0$ 的范围内，

$$
\int_{1/2}^{K}\frac{du}{u(1-u)}=\ln\frac{K}{1-K},
\qquad
\ln\frac{1-K}{K}=n_K\ln\frac{a}{a_K}.
$$

解出 $a$，并对 $K$ 求微分：

$$
a(K)=a_K\left(\frac{1-K}{K}\right)^{1/n_K},
\qquad
\frac{da}{a}=-\frac{dK}{n_K K(1-K)}. \tag{2a}
$$

在 $n_K>0$ 的分支，$a(K)$ 随 $K$ 单调递减，两端的极限为

$$
\lim_{K\to1^-}a(K)=0,\qquad
\lim_{K\to0^+}a(K)=+\infty.
$$

因此，允许 $K$ 在整个 $(0,1)$ 内变化时，对应的正场强系数遍及 $(0,+\infty)$。
若具体流动满足 $K\ge K_{\min}>0$，其正场强上界由同一式给出：

$$
a\le a_K\left(\frac{1-K_{\min}}{K_{\min}}\right)^{1/n_K}.
$$

若采用[公式总表的线性归一化](model-symbols.md#场强与相对强度的换算)，则取 $a=\gamma_g/\gamma_{\rm ref}$。令 $\gamma_{g,K}=\gamma_{\rm ref}a_K$ 表示 $K=1/2$ 对应的有量纲场强。消去 $a$ 后，

$$
K=\frac{1}{1+(\gamma_g/\gamma_{g,K})^{n_K}},
\qquad
\gamma_g(K)=\gamma_{g,K}\left(\frac{1-K}{K}\right)^{1/n_K},
\qquad
\frac{d\gamma_g}{dK}=-\frac{\gamma_g}{n_K K(1-K)}. \tag{2c}
$$

在上述线性归一化下，给定两层的局域系数 $K_1,K_2$，先由式（2a）算各层的场强系数 $a_1,a_2$，再代入式（1）。取共同的流动方向 $\hat{\mathbf t}$，同一点源对两层造成的切向加速度差为

$$
\Delta g_\parallel=-\Delta E
\left[
\gamma_g\bigl(a(K_2)\bigr)\frac{\hat{\mathbf r}_2\cdot\hat{\mathbf t}}{r_2^2}
-\gamma_g\bigl(a(K_1)\bigr)\frac{\hat{\mathbf r}_1\cdot\hat{\mathbf t}}{r_1^2}
\right]. \tag{2}
$$

若两层共用同一归一化定标，式（2c）给出有量纲场强之差

$$
\Delta\gamma_g=\gamma_g(K_2)-\gamma_g(K_1)=\gamma_{g,K}
\left[
\left(\frac{1-K_2}{K_2}\right)^{1/n_K}
-\left(\frac{1-K_1}{K_1}\right)^{1/n_K}
\right]. \tag{2b}
$$

## 以场强系数 a 表示黏性

无量纲黏性采用归一化场强 $a$。在有量纲方程中，乘以固定参考运动黏性 $\nu_{\rm ref}$，其单位为 $\mathrm{m^2/s}$：

$$
\nu_{\rm 场}=\nu_{\rm ref}a. \tag{3}
$$

两处使用同一运动黏性定标时，$\Delta\nu_{\rm 场}=\nu_{\rm ref}\Delta a$。若还采用式（2c）的线性场强归一化，则

$$
\Delta\nu_{\rm 场}
=\nu_{\rm ref}\Delta a
=\frac{\nu_{\rm ref}}{\gamma_{\rm ref}}\Delta\gamma_g. \tag{4}
$$

取 $c=\hbar=1$ 时，长度和时间的量纲都是 $\mathrm{GeV}^{-1}$，速度和 $a$ 无量纲，
速度梯度及加速度的量纲为 $\mathrm{GeV}$，运动黏性量纲为 $\mathrm{GeV}^{-1}$。
若 $\nu_{\rm ref}=1/E_\nu$，式（3）直接写成 $\nu_{\rm 场}=a/E_\nu$。

## 与平行剪切流黏性项的对应

设相邻三层等距排列，层间距为 $h$，切向速度依次为 $u_-,u_0,u_+$。假设每对相邻层的速度差以相同的线性系数 $b$ 产生切向场加速度，则中间层受到的加速度为

$$
g_{\rm 黏}=b(u_+-2u_0+u_-),
\qquad
\nu_{\rm 场}=bh^2. \tag{5}
$$

其中 $b$ 的单位为 $\mathrm{s^{-1}}$。对平滑速度场，沿垂直流层的坐标 $y$ 展开，式（5）的首项为 $\nu_{\rm 场}\partial_y^2 u$。若 $h$ 是可细分的间距，有限、非零的连续黏性项要求 $b(h)h^2$ 趋于有限、非零的极限。

在同一线性响应下，相邻两层的比动能变化率之和为 $-b(u_j-u_i)^2$。当 $b>0$ 时，这个符号对应有序运动的能量减少。完整能量账还需由场方程给出这部分能量的去向。

局域 $K$ 确定后，式（2a）和式（2）给出场强系数及切向加速度差。式（3）与式（4）给出黏性与场强的换算，式（5）是在线性响应假设下得到的平行剪切流结果。要导出式（5）的响应，还需用局域能量守恒和场方程确定速度分布怎样改变各层的 $K$，并求出对应的系数。

## 从目标黏性加速度反解 K

在线性场强归一化、源能量和几何位置固定时，记带符号的切向因子为
$B=(\Delta E/r^2)(\hat{\mathbf r}\cdot\hat{\mathbf t})$。式（1）给出
$g_\parallel=-B\gamma_g$。以 $K_0$ 及 $\gamma_{g,0}=\gamma_g(K_0)$
表示该处的参考状态。若需要的切向加速度增量是
$\nu_{\rm 场}\partial_y^2u$，在 $B\ne0$ 时所需的场强和 $K$ 为

$$
\gamma_{g,\rm req}=\gamma_{g,0}-\frac{\nu_{\rm 场}}{B}\partial_y^2u,
\qquad
K_{\rm req}=\frac{1}{1+(\gamma_{g,\rm req}/\gamma_{g,K})^{n_K}}. \tag{6}
$$

式（6）要求反解出的场强处在有界 $K$ 关系的定义域内。场强变化远小于
$\gamma_{g,0}$ 时，由式（2c）得到一阶式

$$
K_{\rm req}-K_0\simeq
\frac{n_K K_0(1-K_0)\nu_{\rm 场}}{B\gamma_{g,0}}\,\partial_y^2u. \tag{7}
$$

式（6）和式（7）给出目标黏性加速度所需的 $K$。其中
$\nu_{\rm 场}\partial_y^2u$ 是反解的输入。局域能量守恒给出的实际
$K$ 演化可以和这一反解结果比较。

## 用净能量交换计算场密度和加速度

取固定体积的流层小块。按此处采用的线性能量归一化，$K$ 是无量纲场密度，
$E_*$ 是同一小块的参考场能量。若能量守恒给出该小块的场能净增量
$\Delta E_{\rm 净}$，则

$$
K_1=K_0+\frac{\Delta E_{\rm 净}}{E_*},
\qquad
\delta g_\parallel=-B\bigl[\gamma_g(K_1)-\gamma_g(K_0)\bigr]. \tag{8}
$$

式（8）使用式（2c）的线性场强归一化，要求 $K_1$ 处在所用场强关系的定义域内。
与式（6）的目标加速度对应的净能量交换为

$$
\Delta E_{\rm 净,req}=E_*(K_{\rm req}-K_0)
\simeq
\frac{E_*n_K K_0(1-K_0)\nu_{\rm 场}}{B\gamma_{g,0}}\,
\partial_y^2u. \tag{9}
$$

式（9）右端的近似取小变化。对等距三层，$\partial_y^2u$ 的中心差分为
$(u_+-2u_0+u_-)/h^2$。用场方程计算实际层间能量交换后，可用式（8）
正向算出加速度，再与式（6）的目标值核对。

在同一固定体积内且采用式（2c）的线性场强归一化时，若实测有量纲场强从 $\gamma_1$ 变为 $\gamma_2$，式（8）的能量交换
也可以直接反算：

$$
\frac{\Delta E_{\rm 净}}{E_*}
=\frac{1}{1+(\gamma_2/\gamma_{g,K})^{n_K}}
-\frac{1}{1+(\gamma_1/\gamma_{g,K})^{n_K}}. \tag{9a}
$$

## 速度、动能与场强的联立

在所用的封闭能量模型内，取流动动能、参考场能量 $E_*$ 和总能量 $E_{\rm 总}$ 为同一体积内、同一归一化下的量。将 $K(a)$ 代入能量式，在正场强分支（$0<E_{\rm 总}-E_{\rm 流}<E_*$）得到

$$
E_{\rm 流}+\frac{E_*}{1+(a/a_K)^{n_K}}=E_{\rm 总},
\qquad
a=a_K\left(\frac{E_*-E_{\rm 总}+E_{\rm 流}}
{E_{\rm 总}-E_{\rm 流}}\right)^{1/n_K}. \tag{9b}
$$

若在一个给定流体微团的能量归一化下使用这条关系，令 $e_{\rm 流}=|\mathbf u|^2/2$，
$e_*$ 和 $e_{\rm 总}$ 用同一归一化，则 $|\mathbf u|=\sqrt{2[e_{\rm 总}-e_*K(a)]}$。
这一步确定速率。求非零速率处的速度梯度时，令 $\hat{\mathbf u}=\mathbf u/|\mathbf u|$，则

$$
\partial_j\mathbf u
=\hat{\mathbf u}\,\partial_j|\mathbf u|
+|\mathbf u|\,\partial_j\hat{\mathbf u}. \tag{9c}
$$

式（9b）提供第一项所需的速率关系。若已给定流动方向，式（9c）也能计算方向变化的贡献。
点源场强由 $\gamma_g=-g_r r^2/\Delta E_{\rm 源}$ 直接反算，
其中 $r$ 是源到测点的半径，$\Delta E_{\rm 源}\ne0$。
若要把这条反算式中的有量纲场强代入式（9b），还需先选定 $a$ 与 $\gamma_g$ 之间的定标。

## 三层能量交换的线性结果

在两侧采用同一交换规律时，记 $F(s)$ 为固定交换时间内，邻层相对于本层的切向速度差为 $s$ 时，本层从该界面得到的净场能量。每个界面两侧的净交换量互为相反数。若响应只取决于速度差且两侧对称，则 $F(-s)=-F(s)$。若 $F$ 在零点可微，记 $L=F'(0)$，中间层的一阶净交换量为

$$
\Delta E_{\rm 净}\simeq L(u_+-2u_0+u_-),
\qquad
\nu_{\rm 场}=\frac{B\gamma_{g,0}Lh^2}{n_KK_0(1-K_0)E_*}. \tag{10}
$$

式（10）由式（8）线性化并使用中心差分得到。能量守恒约束交换的正负对称性，$L$ 的数值和符号由场的交换规律决定。正的扩散系数要求式（10）右端为正。

## 非均匀场密度下的三维黏性项

将式（2a）的 $a(K)$ 代入式（3），得到

$$
\nu(K)=\nu_{\rm ref}a(K)
=\nu_{\rm ref}a_K\left(\frac{1-K}{K}\right)^{1/n_K}. \tag{11}
$$

对三维不可压缩流动，采用各向同性的线性剪切响应。设 $\mathbf u$ 是速度，$D=(\nabla\mathbf u+\nabla\mathbf u^{\mathsf T})/2$。场密度 $K(\mathbf x,t)$ 随位置变化时，黏性加速度的散度形式和展开式为

$$
\mathbf g_{\rm 黏}
=\nabla\cdot[2\nu(K)D]
=\nu(K)\Delta\mathbf u
-\frac{2\nu(K)}{n_KK(1-K)}D\nabla K. \tag{12}
$$

式（12）的展开式使用 $\nabla\cdot\mathbf u=0$ 和固定的参考尺度。当 $K$ 空间均匀时，第二项消失。在此本构下，压强势 $\pi$ 与速度演化满足

$$
\partial_t\mathbf u+(\mathbf u\cdot\nabla)\mathbf u
=-\nabla\pi+\mathbf g_{\rm 黏}+\mathbf g_{\rm 场},
\qquad \nabla\cdot\mathbf u=0, \tag{13}
$$

$$
\Delta\pi
=-\sum_{i,j}(\partial_i u_j)(\partial_j u_i)
+\nabla\cdot(\mathbf g_{\rm 黏}+\mathbf g_{\rm 场}). \tag{14}
$$

$\pi$ 的单位为 $\mathrm{m^2/s^2}$。式（14）由式（13）取散度得到；此处将不可压缩性作为运动条件。

## 直接用场强判定剪切稳定性

用式（3）直接取 $\nu=\nu_{\rm ref}a$。周期或静止无滑移边界下，对式（12）的散度形式分部积分，黏性项对单位质量动能的体积分变化率为

$$
\int \mathbf u\cdot\mathbf g_{\rm 黏}\,dV
=-2\nu_{\rm ref}\int a\,D:D\,dV. \tag{15}
$$

在均匀场强下，只计黏性项，横向剪切扰动的振幅 $A(t)$ 对波数 $k$ 满足

$$
A(t)=A(0)\exp\!\left[-\nu_{\rm ref}a k^2t\right]. \tag{16}
$$

正场强使扰动衰减，零场强使这项衰减消失。按带符号场强设定，负场强使扰动增长，且波长越短增长越快。式（15）与式（16）直接用场强计算。若场强在空间上有正有负，总的动能变化由式（15）的加权积分决定。

## 场强随时间演化的剪切模态

取周期平行流 $\mathbf u=(A(t)\sin(ky),0,0)$，其中 $k$ 为波数，场强系数 $a(t)$
可以随时间变化，并在空间上均匀。此流动的对流项为零。无外力时，式（3）直接给出

$$
\dot A=-k^2\nu_{\rm ref}a(t)A,
\qquad
|A(t)|=|A(0)|\exp\!\left[-k^2\nu_{\rm ref}\int_0^t a(s)\,ds\right]. \tag{16a}
$$

在 $a\ge0$ 的范围内，最大速度梯度 $|kA(t)|$ 不超过初值。若场强归零且保持在零，
剪切剖面保持在归零时的状态。

若取封闭能量模型，且流动损失的动能全部转入同一个均匀场，设 $E(t)$ 为流动动能，
$E_*$ 为同一体积的参考场能量，则

$$
E(t)+E_*K(t)=E(0)+E_*K_0,
\qquad
\dot K=2k^2\nu_{\rm ref}a(K)(K_\infty-K),
\qquad K_\infty=K_0+E(0)/E_*. \tag{16b}
$$

时间方程来自 $E\propto A^2$。取 $n_K>0$，当 $K_\infty<1$，振幅趋于零而场强保持正值；
当 $K_\infty=1$，振幅和场强都渐近趋于零；当 $K_\infty>1$，场强趋于零时仍有动能
$E_*(K_\infty-1)$。最后一种情形下，到达 $K=1$ 所需的时间在边界附近按
$\int^1(1-K)^{-1/n_K}\,dK$ 判定，故 $n_K>1$ 时有限，$0<n_K\le1$ 时无限。

同一封闭能量假设也适用于空间均匀场下的三维周期流。若速度零均值，$\lambda_1$ 是
周期域的第一非零波数平方，则 $\dot K\ge 2\lambda_1\nu_{\rm ref}a(K)(K_\infty-K)$。
因此当 $K_\infty>1$、$n_K>1$ 且三维解在比较时限内保持光滑时，$K$ 在有限时间到达
$1$。黏性归零这一结论只涉及能量与场强，未判定一般三维速度梯度的行为。

### 带符号场强与高波数剪切

对空间周期为 $2\pi$ 的平行流，将初值按整数波数 $m$ 展开。在 $a(t)$ 对时间可积的时段，记累计黏性为
$S(t)=\nu_{\rm ref}\int_0^t a(s)\,ds$，则由式（16a）得到

$$
\widehat u_m(t)=e^{-m^2 S(t)}\,\widehat u_m(0). \tag{16e}
$$

若 $S(t)\ge0$，该时刻所有模态的幅值都不超过初值，各阶空间 Sobolev 范数也不超过初值。
若某时刻 $S(t)<0$，取光滑周期初值
$u(y,0)=\sum_{m\ge1}e^{-m}\sin(my)$。式（16e）迫使正弦系数的绝对值为

$$
e^{-m+m^2|S(t)|}.
$$

该系数随 $m$ 趋于无穷，违反平方可积周期函数的 Fourier 系数必须平方可和这一条件。
因此这个光滑初值在该时刻没有平方可积的剪切解。恒定负场强使 $S(t)<0$ 对每个正时间成立。
若场强只在部分时间为负，则直接检查 $S(t)$，即可判断此前耗散能否抵消该时刻的放大。
这个计算使用带符号的 $a(t)$ 与式（3），不需要为 $a<0$ 另指定 $K$。

## 非均匀场强下的三维速度梯度能量账

记 $Y=\int|\nabla\mathbf u|^2\,dx$。在周期边界下，
对式（13）作空间微分，利用不可压缩性消去压强项，分部积分得到

$$
\begin{aligned}
\tfrac12Y'={}&-\sum_{j=1}^{3}\int(\partial_j\mathbf u)^{\mathsf T}D(\partial_j\mathbf u)\,dx\\
&-2\nu_{\rm ref}\int a|\nabla D|^2\,dx
+\nu_{\rm ref}\int(\Delta a)|D|^2\,dx
+\int\nabla\mathbf g_{\rm 场}:\nabla\mathbf u\,dx.
\end{aligned} \tag{16c}
$$

式（16c）中，$\Delta a$ 项来自对非均匀黏性系数求导。无外力且场强非负时，
令 $(\Delta a)_+=\max(\Delta a,0)$，有

$$
\|\nabla\mathbf u(t)\|_2
\le \|\nabla\mathbf u(0)\|_2
\exp\!\int_0^t
\left[\|D(s)\|_\infty
+\tfrac{\nu_{\rm ref}}{2}\|(\Delta a(s))_+\|_\infty\right]ds. \tag{16d}
$$

这里使用了周期不可压缩流的恒等式 $\|D\|_2^2=\tfrac12\|\nabla\mathbf u\|_2^2$。
指数中的第二项由 $a$ 的空间分布给出，第一项仍取决于三维速度场的演化。

## 与千禧年问题的关系

[正式题目](https://www.claymath.org/wp-content/uploads/2022/06/navierstokes.pdf)对三维常黏度方程提出全局存在与光滑性问题。在无外力的常黏度情形，令 $Y=\|\nabla\mathbf u\|_2^2$，对足够光滑且满足相应边界条件的解，梯度能量估计给出 $Y'\le C\nu^{-3}Y^3$。动能耗散控制有限时间内的 $\int Y\,dt$，这两条估计仍无法排除 $Y$ 在有限时间内发散。本记录得到的是剪切本构下的黏性项和均匀场强下的剪切模态判定。

### 三维涡量拉伸的控制条件

在 $\mathbb R^3$ 上取无外力、常黏度 $\nu>0$ 的光滑解，记
$\boldsymbol\omega=\nabla\times\mathbf u$。对速度方程取旋度，再与涡量做内积并积分，由不可压缩性消去输运项，得到

$$
\frac12\frac{d}{dt}\|\boldsymbol\omega\|_2^2
+\nu\|\nabla\boldsymbol\omega\|_2^2
=\int\boldsymbol\omega\cdot D\boldsymbol\omega\,dx. \tag{17}
$$

令 $q_+$ 为沿涡量方向的正拉伸率，即在 $\boldsymbol\omega\ne0$ 时，
$q_+=\max(0,\boldsymbol\omega\cdot D\boldsymbol\omega/|\boldsymbol\omega|^2)$，
在涡量为零处取 $q_+=0$。由 Hölder 不等式和三维 Sobolev 不等式
$\|\boldsymbol\omega\|_6\le C_S\|\nabla\boldsymbol\omega\|_2$，有

$$
\int\boldsymbol\omega\cdot D\boldsymbol\omega\,dx
\le\|q_+\|_{3/2}\|\boldsymbol\omega\|_6^2
\le C_S^2\|q_+\|_{3/2}\|\nabla\boldsymbol\omega\|_2^2. \tag{18}
$$

因此若在所考察的时段有 $C_S^2\|q_+\|_{3/2}\le\nu/2$，至少一半的涡量耗散可以保留，且 $\|\boldsymbol\omega\|_2^2$ 不增长。$\|q_+\|_{3/2}$ 和 $\nu$ 的单位都是 $\mathrm{m^2/s}$。在常场强的情形，代入 $\nu=\nu_{\rm ref}a$ 即可写出对应的充分条件。

作为逐点比较，平行剪切 $\mathbf u=(u(y,t),0,0)$ 的涡量沿第三轴，且 $D\boldsymbol\omega=0$，拉伸项恒为零。一般三维流动中，换算式给出了黏性一侧的大小，尚未给出 $\|q_+\|_{3/2}$ 的上界。式（18）是有条件的控制结果，适用范围为常黏度。

式（18）的阈值可以用官方题面允许的初值检查。先取散度为零的线性速度场
$\mathbf v=(-x/2-y/2,\,x/2-y/2,\,z)$。它的涡量为 $(0,0,1)$，沿该方向的拉伸率为 $1$。令 $\chi$ 是原点邻域内等于 $1$ 的光滑紧支撑函数，取初值
$\mathbf u_0=\nabla\times[\chi(\mathbf v\times\mathbf x)/3]$。因为
$\nabla\times(\mathbf v\times\mathbf x)=3\mathbf v$，这个初值在原点邻域等于 $\mathbf v$，且整体光滑、紧支撑、散度为零。

将初值乘任意正数 $M$，涡量和 $D$ 都乘 $M$，因此 $\|q_+(0)\|_{3/2}$ 也乘 $M$。在固定正黏度下，单靠限制 $K$ 或参考场强，不能使式（18）的阈值对任意允许的初值成立。这个例子只检验充分条件的适用范围。

### 允许短时强拉伸的积分条件

继续使用式（17）的无外力、常黏度条件。Hölder 不等式与三维 $L^2$、$L^6$ 插值给出

$$
\int q_+|\boldsymbol\omega|^2\,dx
\le\|q_+\|_2\|\boldsymbol\omega\|_4^2
\le C\|q_+\|_2\|\boldsymbol\omega\|_2^{1/2}
       \|\nabla\boldsymbol\omega\|_2^{3/2}.
$$

用 Young 不等式吸收一半耗散，再用 Grönwall 不等式，得到

$$
\|\boldsymbol\omega(t)\|_2^2
\le \|\boldsymbol\omega(0)\|_2^2
\exp\!\left(C\nu^{-3}\int_0^t\|q_+(s)\|_2^4\,ds\right). \tag{19}
$$

式（19）允许 $q_+$ 短时超过式（18）的阈值，只要求拉伸四次方可积。动能估计与 $q_+\le |D|$ 给出时间二次方可积。作为对这一步估计的检验，标量函数 $(T-t)^{-1/3}$ 在有限时间内平方可积，四次方不可积。因此仅凭二次方可积不能推出式（19）所需的条件。

这个差别也可由常黏度方程的缩放检验。对
$\mathbf u_\lambda(\mathbf x,t)=\lambda\mathbf u(\lambda\mathbf x,\lambda^2t)$，
有 $q_{+,\lambda}=\lambda^2 q_+(\lambda\mathbf x,\lambda^2t)$。在对应时段 $[0,T/\lambda^2]$ 上，$\int\|q_{+,\lambda}\|_2^4dt$ 保持不变，而 $\int\|q_{+,\lambda}\|_2^2dt$ 乘 $\lambda^{-1}$。要从式（19）得到全局控制，还需用三维演化方程约束沿涡量方向的正拉伸。

### 沿涡量方向的拉伸如何演化

在 $|\boldsymbol\omega|>0$ 处记 $\boldsymbol\xi=\boldsymbol\omega/|\boldsymbol\omega|$，
$q=\boldsymbol\xi\cdot D\boldsymbol\xi$，以及物质导数
$\mathcal D_t=\partial_t+\mathbf u\cdot\nabla$。将速度梯度分解为对称部分 $D$
和反对称部分 $R$。速度梯度方程给出
$\mathcal D_t D=-D^2-R^2-\nabla^2\pi+\nu\Delta D$，并且
$R\boldsymbol\xi=0$。将涡量方程投影到垂直于 $\boldsymbol\xi$ 的平面，再对 $q$ 求导，得到

$$
\begin{aligned}
\mathcal D_t q
={}&|D\boldsymbol\xi|^2-2q^2
-\boldsymbol\xi\cdot(\nabla^2\pi)\boldsymbol\xi\\
&+\nu\boldsymbol\xi\cdot(\Delta D)\boldsymbol\xi
+\frac{2\nu}{|\boldsymbol\omega|}
   (D\boldsymbol\xi-q\boldsymbol\xi)\cdot\Delta\boldsymbol\omega .
\end{aligned} \tag{20}
$$

式（20）中，压强的二阶导数沿涡量方向作用。压强由
$\Delta\pi=-\operatorname{tr}((\nabla\mathbf u)^2)$ 确定，右端一般无固定符号。即使某处
$D\boldsymbol\xi=q\boldsymbol\xi$，第一行只剩 $-q^2$ 与方向压强项，仍须控制后者才能得到该处拉伸率的上界。
