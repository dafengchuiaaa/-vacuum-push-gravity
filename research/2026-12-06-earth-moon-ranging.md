# 地月引力与激光测距复算

[第二题：暗能量与宇宙学常数](2026-12-06-nine-questions.md#第二题暗能量与宇宙学常数) · [物理公式与符号](model-symbols.md)

## 今日场强、质量、半径与表面引力

采用 NIST 扭秤的实验室定标 $G_{\rm lab}=(6.67387\pm0.00038)\times10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$，得到 $\gamma_{g,\rm lab}=G_{\rm lab}/c^2=7.42568\times10^{-28}\ \mathrm{m/kg}$。该数值定标扭秤实验的局域场强，与今日宇宙背景场强的关系仍待确定。以 JPL 星历的质量参数 $\mu_i$ 除以 $G_{\rm lab}$，得到这一换算口径下的公斤质量，在球对称近似下代入体积等效半径 $R_i$：

$$
M_i=\frac{\mu_i}{G_{\rm lab}},\qquad
g_i=\frac{\gamma_{g,\rm lab}M_i c^2}{R_i^2}=\frac{\mu_i}{R_i^2}.
$$

| 天体 | $\mu_i$（$\mathrm{km^3/s^2}$） | 换算质量（kg） | $R_i$（km） | 球形表面 $g_i$（$\mathrm{m/s^2}$） |
|---|---:|---:|---:|---:|
| 地球 | 398600.435507 | $5.97255\times10^{24}$ | 6371.0084 | 9.820224 |
| 月球 | 4902.800118 | $7.34626\times10^{22}$ | 1737.4 | 1.62422 |

用同一份 $\mu_i$ 换算质量再算 $g_i$ 时，$G_{\rm lab}$ 约掉。公斤质量是将扭秤读数作为换算输入得到的中心值。[扭秤定标](https://doi.org/10.1088/1681-7575/ae570f) · [JPL 质量参数](https://ssd.jpl.nasa.gov/astro_par.html) · [地球半径](https://ssd.jpl.nasa.gov/planets/phys_par.html) · [月球半径](https://ssd.jpl.nasa.gov/sats/phys_par/)

阿波罗 17 号着陆点的月心距为 $1734.7739\ \mathrm{km}$。用此半径得到球形引力 $1.629140\ \mathrm{m/s^2}$，着陆点重力仪给出 $1.626946\pm0.000050\ \mathrm{m/s^2}$，差值约 $-219$ 毫伽。独立的阿波罗轨道跟踪分析报告该地约 $-205\pm10$ 毫伽的重力异常。[着陆点测绘](https://doi.org/10.1029/2018EA000408) · [月面重力仪数据](https://pds.nasa.gov/ds-view/pds/viewProfile.jsp?dsid=A17L-L-TG-2-TRAVERSE-GRAVITY-V1.0) · [轨道重力异常](https://www.lpi.usra.edu/meetings/lsc1974/pdf/1261.pdf#page=2)

## 地月相对加速度

JPL Horizons 的 DE441 输出在 2026 年 12 月 6 日 12:00 TDB 给出地月中心距 $399244.883600\ \mathrm{km}$。令 $\mathbf r$ 为地球指向月球的向量，$\mathbf s$ 为地球指向太阳的向量。保留地月点质量互引与太阳差分引力：

$$
\mathbf a_{\rm rel}
=-(\mu_\oplus+\mu_{\rm Moon})\frac{\mathbf r}{|\mathbf r|^3}
+\mu_\odot\left[
\frac{\mathbf s-\mathbf r}{|\mathbf s-\mathbf r|^3}
-\frac{\mathbf s}{|\mathbf s|^3}\right].
$$

仅地月互引的加速度大小为 $0.00253144388\ \mathrm{m/s^2}$，加上太阳差分引力的矢量后为 $0.00250975139\ \mathrm{m/s^2}$。对同一星历的相对速度作五点中心差分，分别用 60 秒和 120 秒步长，得到 $0.00250975131\ \mathrm{m/s^2}$，两矢量差的模为 $1.01\times10^{-9}\ \mathrm{m/s^2}$。这是星历参数与星历轨道的同口径核对。[Horizons 接口](https://ssd-api.jpl.nasa.gov/doc/horizons.html) · [DE440/DE441 星历](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de440_and_de441.pdf)

## 激光往返时间的抽查

解析阿帕奇点公开的 CRD 文件，共 4296 条正常点。取首末两条，两条均指向阿波罗 15 号反射器。观测量为发射后激光往返时间 $\tau$，列表中的观测距离为 $c\tau/2$。几何核算使用 DE441、台站经纬高与反射器坐标，分别计算发射端至反射点、反射点至接收端的欧氏距离并取平均。反射时刻近似为发射时刻加 $\tau/2$。[APOLLO 数据](https://doi.org/10.5281/zenodo.7818557) · [CRD 格式](https://ilrs.gsfc.nasa.gov/data_and_products/formats/crd.html) · [台站坐标](https://edc.dgfi.tum.de/en/stations/7045/site_log/) · [JPL 反射器坐标，表 1](https://ssd.jpl.nasa.gov/doc/Park.2021.AJ.DE440.pdf#page=4)

| 发射时刻 UTC | $\tau$（s） | 观测往返时间折算距离（km） | 简化几何距离（km） | 观测减计算（m） |
|---|---:|---:|---:|---:|
| 2006-04-07 06:26:30 | 2.6494326499837 | 397139.963222 | 397139.948969 | +14.25 |
| 2020-12-27 06:58:30 | 2.6324572301982 | 394595.411810 | 394595.400365 | +11.45 |

原试算把接近月球主轴系（PA）的阿波罗 15 号反射器经纬度 $(3.6104039^\circ,26.1551968^\circ)$ 直接传给了 Horizons 的月面站点接口，接口按平均地球／平均转轴系（MER）解释。改用 JPL 表 1 同列的 DE421 MER 笛卡尔坐标 $(1554937.504,98604.886,764412.810)\,\mathrm m$，按 Horizons 的月球参考半径换成东经 $3.6284988708^\circ$、纬度 $26.1334037483^\circ$、高度 $-1.9229736522\,\mathrm{km}$。只替换反射器坐标，旧、新位置相差约 $823.3\,\mathrm m$，两笔原残差分别从 $-331.93$、$-204.29\,\mathrm m$ 降到表中的 $+14.25$、$+11.45\,\mathrm m$。

剩余十余米残差的来源尚未定位。这个计算没有完成月距精度所需的完整传播和站点修正，也没有重拟合长期观测。二体近似下，轨道约束的是 $\mu_{\rm EM}(t)=G_{\rm local}(t)M_{\rm EM}(t)$。若局域有效地月质量也变化，则 $\dot\mu_{\rm EM}/\mu_{\rm EM}=\dot G_{\rm local}/G_{\rm local}+\dot M_{\rm EM}/M_{\rm EM}$。在确定局域场强与宇宙背景的关系、质量演化及观测方程前，这两笔残差不能用来归因于 $G$ 或地月质量。

## 实验室场强定标与地月测距

用中山大学天琴团队的扭秤测力结果反算今日场强。硅片间距为 $0.654\,\mathrm{mm}$ 时，实验测得 $F_{\rm exp}=(471\pm23)\times10^{-18}\,\mathrm N$，按实测质量分布和装置尺寸积分得到几何因子 $\mathcal M=(7.06\pm0.16)\times10^{-6}\,\mathrm{kg^2/m^2}$。取本模型的弱场关系，

$$
F_{\rm exp}=c^2\gamma_{g,\rm lab}\mathcal M
\quad\Longrightarrow\quad
\gamma_{g,\rm lab}=\frac{F_{\rm exp}}{c^2\mathcal M}
=(7.42\pm0.40)\times10^{-28}\,\mathrm{m/kg}.
$$

不确定度按测力与几何因子独立传播，为 $5.4\%$（$1\sigma$）。本次反算使用实验团队校准后的测力值及几何因子。太阳引力与文献发表的 $G$ 均未参与定标。原始电压时间序列未重新处理。[扭秤实验原文，第 3 页](https://www.nature.com/articles/s41467-026-78187-4_reference.pdf#page=3)

在地月复算中，若用这次场强把同一份星历参数换算为质量 $M_i=\mu_i/[c^2\gamma_{g,\rm lab}]$，则仅地月互引项为

$$
\left|\mathbf a_{\rm EM}\right|
=\frac{c^2\gamma_{g,\rm lab}(M_\oplus+M_{\rm Moon})}{|\mathbf r|^2}
=\frac{\mu_\oplus+\mu_{\rm Moon}}{|\mathbf r|^2}.
$$

代入上文同一组地月质量参数和中心距，结果仍为 $0.00253144388\,\mathrm{m/s^2}$。一致性来自场强在同一组输入中代数约消。上文的激光往返时间仍按原观测记录和几何模型比较，实验室定标未用于重拟合激光距离，也未给出其十位小数精度。
