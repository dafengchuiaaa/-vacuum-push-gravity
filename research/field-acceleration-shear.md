# 场强计算

## 由径向加速度求场强

设 $r>0$ 为能量源到测点的距离，$\Delta E_{\rm 源}\ne0$ 为源的超额能量，径向加速度 $g_r$ 取向外为正。按[弱场点源原式](../README.md#弱场引力与场强换算)，

$$
g_r=-\gamma_g\frac{\Delta E_{\rm 源}}{r^2},
\qquad
\boxed{\gamma_g=-\frac{g_r r^2}{\Delta E_{\rm 源}}},
\qquad G=c^2\gamma_g. \tag{1}
$$

## 由场密度 K 求系数 a

$K$ 是无量纲场密度，取值为 $0\le K\le1$。无量纲黏性系数为 $a$。按[有界 K 原式](../README.md#有界-k-公式)，

$$
\int_{1/2}^{K}\frac{du}{u(1-u)}=\ln\frac{K}{1-K},
\qquad
\ln\frac{1-K}{K}=n_K\ln\frac{a}{a_K}.
$$

其中 $a_K$ 是 $K=1/2$ 时的系数，$n_K$ 是无量纲指数。对 $0<K<1$、$a_K>0$、$n_K>0$ 的正分支，直接反解和求导：

$$
a=a_K\left(\frac{1-K}{K}\right)^{1/n_K},
\qquad
\frac{da}{a}=-\frac{dK}{n_KK(1-K)}. \tag{2a}
$$

这个分支上，$K\to1^-$ 时 $a\to0^+$，$K\to0^+$ 时 $a\to+\infty$。$a$ 的实际取值范围由 $K$ 的允许范围决定。若 $K\ge K_{\min}>0$，则 $a\le a_K[(1-K_{\min})/K_{\min}]^{1/n_K}$。

## 由净场能量变化求 K 和 a

在同一固定体积内，以 $E_*$ 为参考场能量。令 $\Delta E_{\rm 场}$ 为该体积内场能量的净变化，则

$$
K_2=K_1+\frac{\Delta E_{\rm 场}}{E_*},
\qquad
a_2=a_K\left(\frac{1-K_2}{K_2}\right)^{1/n_K}.
$$

$\Delta E_{\rm 场}$ 是这块场的能量变化，式（1）的 $\Delta E_{\rm 源}$ 是点源的超额能量。式（1）直接求有量纲场强 $\gamma_g$，式（2a）根据 $K$ 求无量纲系数 $a$。
