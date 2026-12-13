# 研究导航

原稿、算式、数据和历史版本都留在原位置。这里按问题找入口；公式和结论以链接指向的原文为准。

## 先从这里找

| 要找什么 | 入口 |
|---|---|
| 第九版论文、公开数据、复算附件 | [论文与复算附件](#论文与复算附件) |
| 场强、负载、顺应率、量纲 | [统一符号总表](model-symbols.md) · [场方程与量纲表](unified-field-natural-units.md) |
| 星系转速、外圈留出与暗晕几何 | [星系转速与静态壳层](#星系转速与静态壳层) |
| NS 的速度、场强、黏度、压力和能量 | [方程总表](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/field-acceleration-shear.md#L7-L68) · [全空间 A](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/field-acceleration-shear.md#L299-L444) · [全空间符号续算](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/2026-12-09-ns-symbolic-ledger.md) |
| 储能背景拟合、超新星与 BAO | [恒定 G 储能背景](#恒定-g-储能背景) |
| 观测核对与复算 | [观测与脚本](#观测与脚本) |

## 论文与复算附件

**《Spatial Repulsion as a Model of Gravity》第九版（2026-12-11）**：[Zenodo 版本记录](https://doi.org/10.5281/zenodo.25092371) · [论文 PDF](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/45afe43745b946c3d7beb00c1dbc21b2914f863b/%E6%8A%95%E7%A8%BF%E7%A8%BF/vacuum-push-theory-revised.pdf) · [同版本 LaTeX](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/45afe43745b946c3d7beb00c1dbc21b2914f863b/%E6%8A%95%E7%A8%BF%E7%A8%BF/vacuum-push-theory-revised.tex) · [复算附件 ZIP](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/45afe43745b946c3d7beb00c1dbc21b2914f863b/%E6%8A%95%E7%A8%BF%E7%A8%BF/research-supplements-v9.zip)。

| 资产 | 入口与口径 |
|---|---|
| 观测输入与复算说明 | [实测数据核对 PDF](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/45afe43745b946c3d7beb00c1dbc21b2914f863b/%E6%8A%95%E7%A8%BF%E7%A8%BF/%E5%8A%9B%E5%9C%BA%E6%96%B9%E7%A8%8B%E5%AE%9E%E6%B5%8B%E6%95%B0%E6%8D%AE%E6%A0%B8%E5%AF%B9.pdf) · [能量量纲校验 PDF](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/45afe43745b946c3d7beb00c1dbc21b2914f863b/%E6%8A%95%E7%A8%BF%E7%A8%BF/%E5%8A%9B%E5%9C%BA%E6%96%B9%E7%A8%8B%E7%9A%84%E8%83%BD%E9%87%8F%E9%87%8F%E7%BA%B2%E6%A0%A1%E9%AA%8C.pdf)；观测输入、预报与回归见各表和附件说明。 |
| 星系复算 | [SPARC 复算脚本](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/45afe43745b946c3d7beb00c1dbc21b2914f863b/%E6%8A%95%E7%A8%BF%E7%A8%BF/SPARC_variable_response.py)；附件另含逐圈数据、径向图与联合拟合复算。见[下节](#星系转速与静态壳层)。 |
| 论文 Lean 附件 | [EqualHeat.lean](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/45afe43745b946c3d7beb00c1dbc21b2914f863b/%E6%8A%95%E7%A8%BF%E7%A8%BF/EqualHeat.lean)：核对固定距离、相等净能量输入下的力增量不等式。与 [Navier–Stokes 核对](#ns-research)不是同一个工程或定理。 |

## 场论主线

- [统一符号总表](model-symbols.md)管记号与定标，[场方程与量纲表](unified-field-natural-units.md)管作用量、能动张量、方向场及单位换算。只找三维弱场的叠加，读[弱场叠加笔记](../weak-field-superposition.md)。
- [普通张量表达](model-symbols.md#空间推力引力的普通张量表达)集中列出两体与连续源、加速度梯度、固定几何的能量输入、以及能量动量张量的两种读出；[共动能量账](model-symbols.md#背景膨胀与共动能量账)单列背景总密度、储能与压强功。
- 宇宙学里把**变场强方案**和**恒定 G 的观测基线**分开。背景方程和局域读出各自怎么用，见[符号总表的场强换算](model-symbols.md#场强与相对强度的换算)。旧储能拟合里的尺度和 K 按各页原约定读。
- [超高能粒子场](ultrahigh-energy-field.md)与[数值算例](ultrahigh-energy-benchmarks.md)分开存放。[中子星支线](../README.md#基准参数与中子星算例)记录静态算例与观测约束。

## 星系转速与静态壳层

| 问题 | 对应资料 | 不要混读 |
|---|---|---|
| 只用内圈定标，外圈能预报到什么程度？ | [第九版 SPARC 章节](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/45afe43745b946c3d7beb00c1dbc21b2914f863b/%E6%8A%95%E7%A8%BF%E7%A8%BF/vacuum-push-theory-revised.tex#L181-L311) · [脚本](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/45afe43745b946c3d7beb00c1dbc21b2914f863b/%E6%8A%95%E7%A8%BF%E7%A8%BF/SPARC_variable_response.py) | 正文同时报告外圈的低估、联合暗晕拟合和简单平坦外推对照。第九版含 DDO 154 的 THINGS 交叉对照，并不只列改善的例子。 |
| 相同外尺度下，压扁壳层会怎样？ | [NGC 7331 三维静态积分](NGC7331-vector-volume.md) · [逐圈数据](NGC7331-vector-volume.csv) | 固定超额能量与固定超额密度是两套对照，结果方向相反；只算壳层分量，不是总旋转曲线，也不是银河系的时间演化。 |

## 恒定 G 储能背景

- [DES 载荷弛豫](2026-12-05-relaxation.md#物质载荷抑制弛豫率的背景检验)与 [Pantheon+ 去 SH0ES 零点复核](2026-12-05-relaxation.md#pantheon-对物质载荷弛豫的交叉检验)都列常数 Λ、常数弛豫、载荷弛豫和单参数解冻的四行分项。两套超新星样本共享 DESI BAO 和 Planck 距离输入；先在单表内比，不把两表合成独立证据。
- [有界 K](2026-12-06-bounded-k.md)、[自由峰位](2026-12-05-storage-peak.md)与[共动体积增长率对照](2026-12-05-background-fit.md)各自保留原样本与定标。历史的储能刻度不替代现行场负载记号；若只找距离与增长公式，可看[观测接口](model-symbols.md#观测接口通用关系)。

<a id="ns-research"></a>

## Navier–Stokes

原稿在 [`codex/navier-stokes-proof` 分支](https://github.com/dafengchuiaaa/-vacuum-push-gravity/tree/codex/navier-stokes-proof)。先读[方程总表](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/field-acceleration-shear.md#L7-L68)，再按问题进入：

| 问题 | 原文 | 阅读口径 |
|---|---|---|
| A：全空间全局光滑 | [原方程、初值与能量账](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/field-acceleration-shear.md#L299-L444) · [续算入口](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/field-acceleration-shear.md#L440-L444) | 全空间、无外力、恒定正黏度。原稿末尾标出本路线所需的累计上界，未把条件写成已证。 |
| 全空间的八区关系 | [符号账本：空间旋转与代表区](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/2026-12-09-ns-symbolic-ledger.md#L142-L165) | 同一个三维场的空间对应；在记录给定的等变与覆盖前提下，把其余区域贡献带入代表区。不是随时间让涡旋旋转，也不是下面的周期构型。 |
| B：周期全局光滑 | [三轴叠加与八涡旋](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/field-acceleration-shear.md#L450-L476) · [振幅结果](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/field-acceleration-shear.md#L507-L785) · [剪切解](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/field-acceleration-shear.md#L786-L823) | 周期盒上的特定构造，与全空间 A 分开。 |
| C、D：爆破路线 | [C 全空间](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/field-acceleration-shear.md#L824-L836) · [D 周期](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/field-acceleration-shear.md#L837-L1217) | 按原稿分别查阅已有文献与条件推导。 |
| 传递黏性、变黏度与空腔 | [变黏度场模型](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/field-acceleration-shear.md#L1218) | 保留场模型自己的定义；与 A 的常黏度假设分开。 |
| Lean 核对 | [符号账本的已核对范围](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/2026-12-09-ns-symbolic-ledger.md#L9-L17) | 此分支没有随附 Lean 工程。这里链接的是条件性核对记录，不是可直接构建的工程入口；不要拿论文附件 EqualHeat.lean 替代。 |

## 观测与脚本

| 要复看什么 | 入口 |
|---|---|
| Pantheon+、DES、DESI DR2、Planck 距离 | [驱动—弛豫换样本及交叉检验](2026-12-05-relaxation.md) |
| 有界 K、星系年龄、平滑储能增长 | [距离与增长记录](2026-12-06-bounded-k.md) · [单颗超新星核对脚本](supernova_check.py) |
| 距离、增长、ISW 的通用写法 | [观测接口](model-symbols.md#观测接口通用关系) · [历史径向 BAO 复算脚本](variable_g_check.py) |
| 近邻体系核对 | [地月测距](2026-12-06-earth-moon-ranging.md) · [三组水脉泽测距](2026-12-06-maser-recalibration.md) |
| 高能数值算例 | [高能数值算例](ultrahigh-energy-benchmarks.md) |

脚本和数据按对应原文的样本、定标与依赖复算；单项核对与联合拟合分开记录。

## 专题与历史

- **热力专题（待验证）：** [热力学与热场](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/codex/thermal-research/research/thermal-research.md) · [玻璃化量热对照](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/codex/thermal-research/research/glass-transition-thermal-response.md) · [有限质量粒子的热学算例](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/c6ae291c43d6ddc795fa78caad896b3d5156d708/research/ultrahigh-energy-benchmarks.md#三跨过电子质量尺度的热能与熵)。
- **专题分支：** [量子研究](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/codex/quantum-research/research/quantum-research.md) · [黑洞套壳与隧道候选模型](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/codex/black-hole-tunnel-formulas/research/black_hole_tunnel_formulas.md)。
- **历史模型和比较：** [12 月 4 日空间场骨架](2026-12-04-space-field.md) · [体积增长幂律](2026-12-05-background-fit.md) · [自由峰位](2026-12-05-storage-peak.md) · [历史公式附录](model-symbols.md#附录历史模型与文献对照) · [双圆盘脚本](../dual_disk.py)及[图](../dual-disk-constraints.svg)。
- **按题查：** [第一至九题](2026-12-06-nine-questions.md) · [第十至十五题](2026-12-06-follow-up-questions.md) · [第十六至三十四题](2026-12-06-boss-questions.md) · [专题随记：宇宙真理](宇宙真理.md)。
- **交接：** [12 月 4 日](2026-12-04-handoff.md) · [12 月 6 日](2026-12-06-handoff.md) · [NS 符号续算](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/2026-12-09-ns-symbolic-ledger.md)。复算时优先用各手记注明的基线；继续研究时沿相应分支看最新版本。

新增记录时，把**公式、数据／脚本、结果与限制**放在同一条研究入口下。跨分支的定稿引用固定提交；旧稿保留原链接，在导航里标明历史、条件结果或待验证。

本轮对照 [主分支 `eb3fba8`](https://github.com/dafengchuiaaa/-vacuum-push-gravity/commit/eb3fba867d14869bd1b6b4a5ae38d5ee3555eed4) 和 [第九版同步提交 `45afe43`](https://github.com/dafengchuiaaa/-vacuum-push-gravity/commit/45afe43745b946c3d7beb00c1dbc21b2914f863b)。

本页初次整理所对照的版本：[主分支 `c5883c6`](https://github.com/dafengchuiaaa/-vacuum-push-gravity/commit/c5883c62aa6db5df56fba06b8f97c4e9915270dd) · [NS 分支 `48016bd`](https://github.com/dafengchuiaaa/-vacuum-push-gravity/commit/48016bd33db991d17720a52eab09a9e3dc1ca147)。
