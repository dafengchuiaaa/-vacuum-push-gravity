# NGC 7331 外圈的三维引力积分

2026-12-12 · [逐圈数据，10 个半径 × 3 种形状](NGC7331-vector-volume.csv) · [第九版连续源积分](../投稿稿/vacuum-push-theory-revised.tex#L63-L71) · [弱场定标](model-symbols.md#弱场引力定标)

**保持超额能量不变和保持超额密度不变，压扁壳层得到的趋势相反。** 在赤道面 $R=35.32$ kpc 处，短长轴比从 1 变为 0.25，前者的径向引力贡献变为球壳的 2.19 倍，后者降至 0.55 倍。两者的赤道边界相同。

| 短长轴比 | 相对球壳体积 | 固定超额能量时的 $-Rg_R$ | 固定超额密度时的 $-Rg_R$ |
|---:|---:|---:|---:|
| 1 | 1 | 1140.35 | 1140.35 |
| 0.5 | 0.5 | 1833.94 | 916.97 |
| 0.25 | 0.25 | 2502.95 | 625.74 |

后两列单位均为 $(\mathrm{km/s})^2$，只计壳层贡献。该处目录总圆速为 $241\pm7$ km/s。各分量先按向量相加，赤道圆轨道才可用 $v_c^2=-Rg_{R,\rm tot}$。表内数值不能直接与圆速相加。

## 体积与方向

在同一历元比较三种几何形状，保留 $G(a)=c^2\gamma_g(a)$ 的演化。此例仅把同一历元、同一环境下的耦合近似为空间均匀。测点取 $\mathbf x=(R,0,0)$，源点取 $\mathbf y=(R'\cos\phi,R'\sin\phi,z')$，$d^3y=R'\,dR'\,d\phi\,dz'$。向外为正，$\delta\varepsilon$ 为壳内相对背景的超额能量密度。

$$
\mathbf g(\mathbf x)=\gamma_g(a)\int_{\rm shell}
\delta\varepsilon(\mathbf y)\frac{\mathbf y-\mathbf x}{|\mathbf y-\mathbf x|^3}\,d^3y .
$$

径向投影的分子为 $R'\cos\phi-R$。上下与方位分量由本例的镜像对称性抵消。若恢复两端环境响应，要按论文中物理源与探针的实际环境确定系数；改变积分网格不能改变物理配对。空间超额能量计入一次，不再叠加一份常规暗晕。

设 $s^2=R'^2+z'^2/f^2$，$f$ 为短长轴比。均匀壳层由两个同心、相似的椭球面围成，$A=26.74$ kpc，$B=35.32$ kpc，$A\le s\le B$。体积为 $4\pi f(B^3-A^3)/3$。记 $\mu(a)=\gamma_g(a)E_{\rm ex}=G(a)M_{\rm ex}$。在赤道面，$R>A$ 时的复核积分为

$$
-Rg_R=\frac{3\mu(a)}{B^3-A^3}
\int_A^{\min(R,B)}\frac{s^2\,ds}{\sqrt{R^2-(1-f^2)s^2}} .
$$

$R\le A$ 时本例壳层贡献为零。固定能量时各形状采用相同的 $\mu$，密度按 $1/f$ 增长。固定密度时 $\mu$ 为球形值的 $f$ 倍。两种比较均为静态快照，未假设空间在真实压缩过程中能量恒定。

## 归一化从哪里来

半径和速度取自 [SPARC 原始归档](https://zenodo.org/records/16284118) 的 `Rotmod_LTG.zip` 中 `NGC7331_rotmod.dat` 末十行。原场速度来自本地「宇宙真理」仓库 `30ff0d9` 封存的内圈定标预报，`e1239fc` 揭盲。沿用目录几何和重子归算，盘与核球的质光比系数为 0.5 和 0.7。没有独立完成变 $G$ 条件下的重子定标。

| 半径（kpc） | 目录速度与误差（km/s） | 原场速度（km/s） |
|---:|---:|---:|
| 26.74 | 238 ± 3 | 223.4012757578526 |
| 35.32 | 241 ± 7 | 207.60444087898193 |

先在球对称对照中取两端速度 $244$ 和 $227$ km/s，分别为内端加两倍、外端减两倍目录误差。用原场速度平方贡献的单位倍率得到

$$
\mu_{\rm ref}=B(227^2-207.60444087898193^2)
-A(244^2-223.4012757578526^2)
\simeq40277.03\ \mathrm{kpc}\,(\mathrm{km/s})^2 .
$$

在该球形差分里，统一倍率限于 $[0,1]$ 时，单位倍率给出最小增量。这是两环条件下界，误差区间不代表联合置信度。改变几何后只把它用作共同参考尺度，不能继续当作扁椭球的质量下界。此处没有从速度测得局部 $K$。

## 复核与适用范围

沿测点发出的射线积分时，距离平方与体积元中的距离平方相消。先求每个方向穿过壳层的长度，再按方向投影求和。下列复核使用 Python、NumPy、SciPy，在本页所在目录执行。只读取表中半径，分别用射线法和椭球积分核对两组贡献。球形时另用解析式 $\mu_{\rm ref}(R^3-A^3)/[R(B^3-A^3)]$ 核对壳内结果，壳外用 $\mu_{\rm ref}/R$。

```python
import numpy as np
from scipy.special import roots_legendre
from scipy.integrate import quad

data = np.loadtxt("NGC7331-vector-volume.csv", delimiter=",", skiprows=1)
R = data[:10, 0]
a, b = R[0], R[-2]
gm = 40277.03

def field(q, n):
    u, w = roots_legendre(n)
    u, w = (u[:, None]+1)/2, w[:, None]/2
    t = (np.arange(192)+.5)*np.pi/384
    A = 1+(1/q**2-1)*(1-u*u)*np.sin(t)**2

    def proj(r, s):
        # 同一椭球中，朝向中心一侧和反方向的两条射线所穿过的长度之差
        d = np.sqrt(np.maximum(0, (r*u)**2+A*(s*s-r*r)))
        return (2*r*u if r <= s else 2*d)/A

    return np.array([
        1.5*gm*r/(q*(b**3-a**3))*np.mean(
            np.sum(w*u*(proj(r,b)-proj(r,a)), axis=0)
        ) for r in R
    ])

for q in (1, .5, .25):
    block = data[data[:, 3] == q]
    np.testing.assert_array_equal(block[:, 0], R)
    ray = field(q, 2048)
    y = np.array([3*gm/(b**3-a**3)*quad(
        lambda s: s*s/np.sqrt(r*r-(1-q*q)*s*s), a, min(r,b)
    )[0] for r in R])
    if q == 1:
        exact = gm/R*np.clip((R**3-a**3)/(b**3-a**3), 0, 1)
        np.testing.assert_allclose(y, exact, atol=1e-9)
    np.testing.assert_allclose(ray, y, rtol=0, atol=.02)
    np.testing.assert_allclose(block[:, 4], y, rtol=0, atol=.0051)
    np.testing.assert_allclose(block[:, 5], y*q, rtol=0, atol=.0051)
    np.testing.assert_allclose(block[:, 6], -y/R/3.085677581491367e13,
                               rtol=0, atol=5.1e-17)
    print(q, max(abs(ray-y)))
```

三组射线积分与椭球积分的最大绝对差依次为 0.01234、0.00181、0.00426 以内，单位为 $(\mathrm{km/s})^2$。这是数值一致性检查，不含观测系统误差。

**能检验到哪一步。** 三组曲线在指定外边界处由升转降，边界与幅度均使用了已知外圈数据。该结果只检验几何效应。若要预报真实转折，须先由独立的源分布、负载与压强关系确定边界、厚度和密度，再用留出的外圈速度核对。仅凭本表不能判定暗晕形状、空间黏度或暗物质成因。
