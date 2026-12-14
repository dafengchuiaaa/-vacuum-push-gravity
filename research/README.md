# 研究导航

**[置顶 · 银河三维演化计划与云端交接](galaxy-2026-12-14/PLAN.md)**

原稿、算式、数据和历史版本都留在原位置。这里按问题找入口；公式和结论以链接指向的原文为准。

## 先从这里找

| 要找什么 | 入口 |
|---|---|
| 场强、负载、顺应率、量纲 | [统一符号总表](model-symbols.md) · [场方程与量纲表](unified-field-natural-units.md) |
| 银河演化、空间暗晕与透镜 | [阶段总结与七张数据表](galaxy-2026-12-14/README.md) · [表格复核](galaxy-2026-12-14/check.py) |
| 暗晕几何与外圈转速 | [NGC 7331 三维引力积分](NGC7331-vector-volume.md) · [逐圈数据](NGC7331-vector-volume.csv) |
| NS 的速度、场强、黏度、压力和能量 | [方程总表](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/field-acceleration-shear.md#L7-L68) · [全空间 A](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/field-acceleration-shear.md#L299-L444) · [最新符号续算](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/2026-12-09-ns-symbolic-ledger.md) |
| 储能背景拟合、超新星与 BAO | [有界 K 的拟合](2026-12-06-bounded-k.md) · [载荷弛豫与解冻的比较](2026-12-05-relaxation.md#L113-L170) |
| 观测核对与复算 | [观测与脚本](#观测与脚本) |

## 场论主线

- [统一符号总表](model-symbols.md)管记号与定标，[场方程与量纲表](unified-field-natural-units.md)管作用量、能动张量、方向场及单位换算。只找三维弱场的叠加，读[弱场叠加笔记](../weak-field-superposition.md)。
- 宇宙学里把**变场强方案**和**恒定 G 的观测基线**分开。背景方程和局域读出各自怎么用，见[符号总表的场强换算](model-symbols.md#场强与相对强度的换算)。旧储能拟合里的尺度和 K 按各页原约定读。
- [超高能粒子场](ultrahigh-energy-field.md)与[数值算例](ultrahigh-energy-benchmarks.md)分开存放。[中子星支线](../README.md#基准参数与中子星算例)记录静态算例与观测约束。

## Navier–Stokes

原稿在 [`codex/navier-stokes-proof` 分支](https://github.com/dafengchuiaaa/-vacuum-push-gravity/tree/codex/navier-stokes-proof)。先读[方程总表](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/field-acceleration-shear.md#L7-L68)，再按问题进入：

| 问题 | 原文 | 阅读口径 |
|---|---|---|
| A：全空间全局光滑 | [原方程、初值与能量账](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/field-acceleration-shear.md#L299-L444) · [续算入口](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/field-acceleration-shear.md#L440-L444) | 全空间、无外力、恒定正黏度。原稿在末尾列出光滑延续的条件。 |
| 全空间的八区关系 | [符号账本：空间旋转与代表区](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/2026-12-09-ns-symbolic-ledger.md#L120-L165) | 同一个三维场的空间对应；记录了把其余区域贡献带入代表区的公式。 |
| B：周期全局光滑 | [三轴叠加与八涡旋](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/field-acceleration-shear.md#L450-L476) · [振幅结果](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/field-acceleration-shear.md#L507-L785) · [剪切解](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/field-acceleration-shear.md#L786-L823) | 周期盒上的特定构造，与全空间 A 分开。 |
| C、D：爆破路线 | [C 全空间](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/field-acceleration-shear.md#L824-L836) · [D 周期](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/field-acceleration-shear.md#L837-L1217) | 按原稿分别查阅已有文献与条件推导。 |
| 传递黏性、变黏度与空腔 | [变黏度场模型](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/field-acceleration-shear.md#L1218) | 保留场模型自己的定义；与 A 的常黏度假设分开。 |
| Lean 核对 | [符号账本的已核对范围](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/48016bd33db991d17720a52eab09a9e3dc1ca147/research/2026-12-09-ns-symbolic-ledger.md#L9-L17) | 此分支没有随附 Lean 工程。这里链接的是核对记录，不是可直接构建的工程入口。 |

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

本页初次整理所对照的版本：[主分支 `c5883c6`](https://github.com/dafengchuiaaa/-vacuum-push-gravity/commit/c5883c62aa6db5df56fba06b8f97c4e9915270dd) · [NS 分支 `48016bd`](https://github.com/dafengchuiaaa/-vacuum-push-gravity/commit/48016bd33db991d17720a52eab09a9e3dc1ca147)。
