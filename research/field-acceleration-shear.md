# 场强如何表示流层加速度

## 弱场加速度

设点源的超额能量为 $\Delta E$，从源指向流层取样点的位移为 $\mathbf r$，距离为 $r=|\mathbf r|$，单位方向为 $\hat{\mathbf r}=\mathbf r/r$。取 [首页的弱场原式](../README.md#弱场引力与场强换算)（基线 1db6b26），用有量纲场强 $\gamma_g(a)$ 表示加速度：

$$
\mathbf g=-\gamma_g(a)\frac{\Delta E}{r^2}\hat{\mathbf r},
\qquad G(a)=c^2\gamma_g(a). \tag{1}
$$

这里 $a$ 沿用首页的无量纲场强系数，$c$ 为光速。正的超额能量产生朝向源的加速度。

## 场强变化走有界 K 方程

沿用[有界 K 原式](../README.md#有界-k-公式)。在 $0<K<1$、$n_K\ne0$ 的范围内，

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

按[公式总表的线性归一化](model-symbols.md#场强与相对强度的换算)取 $a=\gamma_g/\gamma_{\rm ref}$。令 $\gamma_{g,K}=\gamma_{\rm ref}a_K$ 表示 $K=1/2$ 对应的有量纲场强。消去 $a$ 后，

$$
K=\frac{1}{1+(\gamma_g/\gamma_{g,K})^{n_K}},
\qquad
\gamma_g(K)=\gamma_{g,K}\left(\frac{1-K}{K}\right)^{1/n_K},
\qquad
\frac{d\gamma_g}{dK}=-\frac{\gamma_g}{n_K K(1-K)}. \tag{2c}
$$

给定两层的局域系数 $K_1,K_2$，先由式（2a）算各层的场强系数 $a_1,a_2$，再代入式（1）。取共同的流动方向 $\hat{\mathbf t}$，同一点源对两层造成的切向加速度差为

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

## 场强变化系数的量纲

设 $\ell$ 是实际参与交换的特征距离，$g_*=|\Delta g_\parallel|$ 由式（2）给出。若只用 $g_*$ 和 $\ell$ 构造量纲为 $\mathrm{m^2/s}$ 的黏性系数，候选式为

$$
\nu_{\rm 场}=C\sqrt{g_*\,\ell^3}
=C\sqrt{\ell^3|\Delta g_\parallel|}, \tag{3}
$$

其中 $C$ 无量纲。若两次取样的源能量和几何因子相同，式（3）可写成

$$
\nu_{\rm 场}=C\sqrt{\ell^3|\Delta E|
\frac{|\hat{\mathbf r}\cdot\hat{\mathbf t}|}{r^2}
|\Delta\gamma_g|}. \tag{4}
$$

## 与平行剪切流黏性项的对应

设相邻三层等距排列，层间距为 $h$，切向速度依次为 $u_-,u_0,u_+$。假设每对相邻层的速度差以相同的线性系数 $b$ 产生切向场加速度，则中间层受到的加速度为

$$
g_{\rm 黏}=b(u_+-2u_0+u_-),
\qquad
\nu_{\rm 场}=bh^2. \tag{5}
$$

其中 $b$ 的单位为 $\mathrm{s^{-1}}$。对平滑速度场，沿垂直流层的坐标 $y$ 展开，式（5）的首项为 $\nu_{\rm 场}\partial_y^2 u$。若 $h$ 是可细分的间距，有限、非零的连续黏性项要求 $b(h)h^2$ 趋于有限、非零的极限。

在同一线性响应下，相邻两层的比动能变化率之和为 $-b(u_j-u_i)^2$。当 $b>0$ 时，这个符号对应有序运动的能量减少。完整能量账还需由场方程给出这部分能量的去向。

局域 $K$ 确定后，式（2a）和式（2）给出场强系数及切向加速度差。式（3）与式（4）是量纲结果，式（5）是在线性响应假设下得到的平行剪切流结果。要导出式（5）的响应，还需用局域能量守恒和场方程确定速度分布怎样改变各层的 $K$，并求出对应的系数。

## 从目标黏性加速度反解 K

在源能量和几何位置固定时，记带符号的切向因子为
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

式（8）中的 $\gamma_g(K)$ 由式（2c）给出，要求 $K_1$ 处在所用场强关系的定义域内。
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
