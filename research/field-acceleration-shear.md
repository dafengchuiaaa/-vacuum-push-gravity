# 场密度与场强系数

$K$ 是无量纲场密度，$a$ 是无量纲场强系数。两处的场强系数差 $\Delta a=a_2-a_1$ 表现为黏性。$a$ 的取值由 $K$ 的允许范围及其换算关系决定。

按[有界 K 原式](../README.md#有界-k-公式)，

$$
\int_{1/2}^{K}\frac{du}{u(1-u)}=\ln\frac{K}{1-K},
\qquad
\ln\frac{1-K}{K}=n_K\ln\frac{a}{a_K}.
$$

其中 $a_K$ 为 $K=1/2$ 时的系数，$n_K$ 为无量纲指数。对 $0<K<1$、$a_K>0$、$n_K>0$ 的正分支，

$$
a=a_K\left(\frac{1-K}{K}\right)^{1/n_K},
\qquad
\frac{da}{a}=-\frac{dK}{n_KK(1-K)}.
$$

在该分支上，$K\to1^-$ 时 $a\to0^+$，$K\to0^+$ 时 $a\to+\infty$。
