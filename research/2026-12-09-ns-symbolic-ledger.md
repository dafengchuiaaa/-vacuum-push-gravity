# 全空间 NS 符号续算记录：镜像、涡量与延续量

日期：2026-12-09。基线是 [研究分支原稿 d22732a](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/d22732afff7ab1321c4d3fc999407aa153a8169a/research/field-acceleration-shear.md)。本文是独立续算记录，不改原构造或 A、B、C、D 的题设。**这里核对了全空间光滑段上的恒等式与界面条件，没有给出任意初值的全局光滑证明；也没有把原非周期速度场逐点代入，算出它的实际涡量分布。**

## A 项：常黏度、无外力、全空间

取原三维不可压缩 NS，$\nu>0$ 恒定，无外力。下文只在同一个光滑解的存在区间内计算，积分以光滑、衰减或足以分部积分为前提。以单位密度记能量，$P$ 为全空间无散投影，
$A=\nabla u$（$A_{ij}=\partial_j u_i$），$S=\operatorname{sym}A$，$\omega=\nabla\times u$，$\zeta=\nabla\times\omega=-\Delta u$。记

$$
H=\|u\|_2^2,\quad Y=\|\omega\|_2^2,\quad Z=\|\nabla\omega\|_2^2,\quad
\mathcal T=\int\omega\cdot S\omega\,dx,\quad N=\mathcal T-\nu Z.
$$

原账是 $H'=-2\nu Y,\quad Y'=2N$。以下都从这套方程出发。存在无权累计上界是本路线的一条充分延续条件，不额外规定必须按这条路线证明；也没有要求周期或整轮回归。Lean 所验的 endpoint_bound_of_unweighted 是以累计上界 hM 为前提的终点估计，不能作为已得到 hM 的证据。

### 有限镜像、旋转：已核对的动能和涡量通量

对绕共同中心的有限正交对称，若原速度满足 $u(Qx)=Qu(x)$，则

$$
S(Qx)=Q S(x)Q^{\mathsf T},\qquad
\omega(Qx)=\det(Q)\,Q\omega(x).
$$

固定镜面法向为 $n$ 时，镜面上 $u_n=0$、$\partial_n u_\tau=0$、$\nabla_\tau u_n=0$。对流和压强的动能通量为零；常黏度的扩散通量 $-\nu\partial_n(|u|^2/2)$ 为零，采用等价的对称黏应力记账时 $-2\nu\,n\cdot S u$ 也为零。涡量为轴矢量，故镜面上 $\omega_\tau=0$、$\partial_n\omega_n=0$，拟能的黏性法向通量 $-\nu\,\omega\cdot\partial_n\omega$ 也为零。这里没有使用空间周期性。

若只有旋转在完整、无重叠覆盖全空间的分区之间传递，各区动能和耗散相同，配对的共享面在全空间求和时相消；此时推出的是**每区所有界面合计的净动能通量为零**，不是每片界面逐点为零。若只取有限截断区域，要另记其外边界通量。

$\omega^{\mathsf T}S\omega$ 在上述正交变换下不变；镜像给两个涡量因子各带一个 $\det Q$，乘积没有反号。因此界面通量为零并不消去区内拉伸。没有据此否定原构造可能存在的区内抵消。已知有限镜像/旋转本身也不造成半周期平移的无穷重复；不能把对半周期平移的反对理由套在有限镜像上。

对同一个实际解作有限群的正交平均 $U=P_G u$，记 $W=u-U$。这里没有把 $U$ 当作另一个无外力解。令 $B(a,b)=P[(a\cdot\nabla)b]$，则

$$
W_t+B(U,W)+B(W,U)+(I-P_G)B(W,W)=\nu\Delta W,\qquad
\frac12(\|W\|_2^2)'+\nu\|\nabla W\|_2^2=-\int W\cdot S_U W\,dx.
$$

若初值已有该对称性，经典解唯一性保持 $W=0$；一般初值则要保留这笔应变交换。它不是另设一股流，而是对原解的正交分解。设 $\xi=\nabla\times U,\ \eta=\nabla\times W$，按上述同一净拉伸泛函计算有

$$
N[u]-N[U]=
\int\big(\eta^{\mathsf T}S_U\eta+2\xi^{\mathsf T}S_W\eta+\eta^{\mathsf T}S_W\eta\big)\,dx
-\nu\|\nabla\eta\|_2^2 .
$$

一次 $W$ 项因群平均严格消失；单镜反射时三次 $W$ 项也为奇、积分为零。没有把任意初值直接认作镜像对称初值。

### 投影 Lamb 向量：直接压强消项与无权净拉伸

令 $L=P(u\times\omega)$，$S_L=\operatorname{sym}\nabla L$。原净拉伸等式可写成
$Y'=\|L\|_2^2/(2\nu)-2\nu\|\zeta-L/(2\nu)\|_2^2$。
对 $L$ 本身，Bernoulli 压强与 Lamb 向量的纵向分量合并后，留下的 $L\times\omega$ 与 $L$ 点积为零。混黏项由 $\partial_j u\times\operatorname{curl}(\partial_j u)$ 分部积分得到：

$$
\frac12(\|L\|_2^2)'+\nu\|\nabla L\|_2^2
=-\int L\cdot S L\,dx-2\nu\int S_L:(AA^{\mathsf T})\,dx.
$$

令 $M_\parallel$ 为 $AA^{\mathsf T}$ 到无散向量对称梯度闭像的 $L^2$ 正交投影，$\mathcal R=-\int L\cdot SL\,dx+\nu\|(-\Delta)^{-1/2}P\operatorname{div}(AA^{\mathsf T})\|_2^2$。精确配方是

$$
\frac12(\|L\|_2^2)'+2\nu\|S_L+M_\parallel/2\|_2^2=\mathcal R .
$$

据此在 $0<t<T$ 的光滑段上得到

$$
\int_0^t N(s)\,ds
\le \frac{t}{4\nu}\|L(0)\|_2^2+
\frac1{2\nu}\int_0^t(t-s)\mathcal R(s)\,ds.
$$

右边是保留符号的带权累计，左边仍是无权净拉伸。没有得到右边在任意合规初值下的统一上界。还核对了一条不能直接吸收的投影：令 $B_0=P\operatorname{div}(AA^{\mathsf T})$，则 $\langle B_0,u\rangle=\mathcal T$，而 $\langle S_L+M_\parallel/2,S\rangle=0$。因此正余项中的 $\nu\mathcal T^2/Y$ 不在这个负平方的同一投影方向上，不能宣称已被它抵消。

### 拆出整体动能的下降：保留真正的形状变化

在非零解的光滑区间内令 $\alpha=\nu Y/H$，$V=u_t+\alpha u$。有 $V\perp u$，且 $V=\sqrt H\,\partial_t(u/\sqrt H)$，即同一速度场去除整体幅度变化后的导数。由原方程直接得到

$$
\frac12\frac d{dt}\left(\|V\|_2^2+\frac{\alpha^2 H}{2}\right)
+\nu\|\nabla V\|_2^2+\alpha\|V\|_2^2+\frac{\alpha^3H}{2}
=-\int V\cdot S V\,dx .
$$

进一步令 $F=-P[(V\cdot\nabla)u]$，$A_\alpha=\nu(-\Delta)+\alpha$，$X=V-\frac{\alpha'}{4\alpha}u$。由 $\langle F,u\rangle=0$ 与 $\langle\nabla V,\nabla u\rangle=H\alpha'/(2\nu)$，在 $A_\alpha$ 度量内分解、配方：

$$
\frac12\frac d{dt}\left(\|V\|_2^2+\frac34H\alpha^2\right)
+\left\|A_\alpha^{1/2}(X-\tfrac12A_\alpha^{-1}F)\right\|_2^2
+\frac{H}{8\alpha}(\alpha'-\alpha^2)^2+\frac58 H\alpha^3
=\frac14\|A_\alpha^{-1/2}F\|_2^2.
$$

左边的 $H\alpha^2=\nu^2Y^2/H$ 与 $H(t)\le H(0)$ 连接到涡量上界。右边仍需由原方程和初值控制：由 $\alpha=\nu Y/H$ 得核的自然尺度 $\sqrt{H/Y}$，低频被削弱，但对流通量的高频乘子不衰减，不能由现有总动能和积分耗散直接宣称已闭合。

## 另账：原界面交换与场读出，不作为 A 项的体力或变黏性假设

沿[原文相邻等质量流层的动量交换](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/d22732afff7ab1321c4d3fc999407aa153a8169a/research/field-acceleration-shear.md#L1207-L1235)，取边 $i\to j$，令 $T_i=m|u_i|^2/2$，

$$
J_{i\to j}=(\chi_{ij}/\tau)(T_i-T_j),\qquad
D_{ij}=(m\chi_{ij}/\tau)|u_i-u_j|^2 .
$$

同一面的两侧机械功率为 $-J_{i\to j}-D_{ij}/2$ 与 $+J_{i\to j}-D_{ij}/2$。跨界面转移相消，机械损失同号。原卷中把损失平分给热内能的支线没有移到无热场口径。

原正能量分层的 $\chi_{ij}=\min(U_i,U_j)/\max(U_i,U_j)$ 给出同一时刻的一致性检查：按实际能量大小定方向后，沿共享界面闭路的有向 $\ln(U_j/U_i)$ 必须相加为零。这是空间比值约分，不是时间周期。连通区内仅比值回到原样，只能恢复到一个共同倍数；还需要总能量回到原值才能恢复各 $U_i$，也不能由此代替速度回归。

原等距、反向、共同定标的两层中，未调制源比 $r=1-\chi$。若对原参考与合成读数分别采用仓库的局域有界响应，令 $x=a_{\rm 合}/a_1,\ y=(a_1/a_K)^{n_K}$，则
$r=x(1+yx^{n_K})/(1+y)$，且 $r\le x\le r^{1/(1+n_K)}$。这条换算限于所述分支，不能把速度读数 $K_v$、黏性占比与场负载读数的归一化数值写成同一个数。

## 停用项与复算边界

- 周期三轴算例归 B 项；撤下的小立方体八点检验不当作原构造。有限正交镜像／旋转与无限周期平移分开。
- 撤回把场强归一化值、黏性归一化值、速度曲线读数强行连等的图与推导。建立在该等号上的“除以黏度后直接场功相消”也撤回；不能拿它给这套证明加条件。
- 球心 0、轴与球面交点的相对距离 1 只用于坐标；三正交网格的法向对应是 XY→Z、YZ→X、ZX→Y。不能据此把各点场强设成只依赖半径。当前交付的几何底图不是场强分布。
- 下一次若要说已经算到原非周期涡量，须列出实际原速度场的出处，直接求 $\nabla\times u$，再计算区内拉伸与耗散。这里已经核对的符号恒等式、镜面条件与未闭合的累计上界可以复用，不必从周期样例重新做。

### 有限正旋转补记：轴上与共中心小球

对同一非周期原场，若某点固定于非平凡正旋转，记旋转轴为 $e$、轴坐标为 $s$。旋转等变给轴上 $u=Ue$、$\omega=we$，且 $S_{e\tau}=0$，于是轴上的拉伸恰为 $w^2\partial_sU$。若旋转角不是半转，横向应变两轴相同，$S=(\partial_s U)(ee^{\mathsf T}-P_\perp/2)$。纯半转不消去横向各向异性。用同一非半转的对称性约束原速度梯度与二阶导数，在轴上得到

$$
\omega^{\mathsf T}S\omega-\nu|\nabla\omega|^2
=w^2\partial_s U-\nu\left[\tfrac32(\partial_s w)^2+2\kappa^2\right],
\qquad
\kappa=-\tfrac12(\partial_s^2U+\Delta_\perp u_e).
$$

这里 $\Delta_\perp u_e$ 取自原三维速度，不由轴上的速度曲线单独确定。若原群另有把 $e$ 翻成 $-e$ 的正旋转，则 $U,w$ 沿轴为奇函数，$w^2\partial_s U$ 为偶函数，不因翻转自动抵消。

若原场关于同一中心的两条非平行旋转轴等变，则中心的涡量和任一共中心球内的涡量矢量平均都严格为零：后二者都是同时被两旋转固定的向量。这不要求场在球面上处处同值。于是球内的均值零 Poincaré 不等式给出

$$
Y_{B_R}\le C_P R^2 Z_{B_R},\qquad
N_{B_R}\le\left(C_P R^2\|S\|_{L^\infty(B_R)}-\nu\right)Z_{B_R}.
$$

其中 $Y_{B_R}=\int_{B_R}|\omega|^2$，$Z_{B_R}=\int_{B_R}|\nabla\omega|^2$，$N_{B_R}=\int_{B_R}(\omega^{\mathsf T}S\omega-\nu|\nabla\omega|^2)$。故在满足该尺度不等式的光滑时刻，球内拉伸可被耗散压住；如果把它用作该球的局域拟能演化，还必须记球面通量。未得到贯穿候选终点的一致尺度，也不把旧周期支的具体旋转群强加给原非周期构造。

### 八区归一：把邻区作用折回同一代表区

这里的旋转是**同一个空间场的区域对应**，不是令材料点的涡量随时间相对应变旋转。设原八个区域确由 $Q_i\in SO(3)$ 从代表区 $D$ 生成（以共同旋转中心为坐标原点），除边界外互不重叠且覆盖全空间，原速度与涡量按 $Q_i$ 等变。在 $x,y\in D$ 中令 $r_i=x-Q_i y$，$\pi=p/\rho$，则原全空间核可直接折回：

$$
u(x)=\frac1{4\pi}\sum_i\int_D\frac{Q_i\omega(y)\times r_i}{|r_i|^3}\,dy,\qquad
\pi(x)=\frac1{4\pi}\sum_i\int_D\frac{\operatorname{tr}(A(y)^2)}{|r_i|}\,dy .
$$

$\pi$ 采用全空间衰减解口径，$-\Delta\pi=\operatorname{tr}(A^2)$。全场 $Y,Z,\mathcal T$ 各等于代表区相应积分的八倍。不过代表区的 $S$ 与压强已含全部邻区作用；不能换成孤立单区的场。[原双点拉伸核](https://github.com/dafengchuiaaa/-vacuum-push-gravity/blob/848b631844ad8205df35086017850e0c094ace8b/research/field-acceleration-shear.md#L296-L308)给出

$$
\frac{N}{8}=\frac3{4\pi}\operatorname{PV}\sum_i\iint_{D\times D}
\frac{(\omega(x)\cdot r_i)[(Q_i\omega(y)\times\omega(x))\cdot r_i]}{|r_i|^5}\,dx\,dy
-\nu\int_D|\nabla\omega|^2\,dx .
$$

若以逆元成对的有限群求和，可以将 $Q$ 的项和 $Q^{-1}$ 的项在交换积分变量后平均（若区域有稳定子，则用整个群求和并除以重复重数）。记 $a=\omega(x),\ b=Q\omega(y),\ r=x-Qy$，原核在这个有向配对下精确等价于

$$
\frac{[(a-b)\cdot r][(b\times a)\cdot r]}{2|r|^5}.
$$

对于同一个光滑等变场，接近共享面时 $b=\omega(Qy)$，故 $a-b=O(|r|)$，且 $b\times a=b\times(a-b)$。因此配对核在趋近 $x=Qy$ 时是 $O(|r|^{-1})$，在三维局部可积。这是一份代表区里保留邻区贴面作用后的消项，不把邻区作用设成零，也不把区域旋转强加给任意初值。候选终点前的全时统一累计估计仍需从原解取得。

