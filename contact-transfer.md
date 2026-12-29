# 用一个短素数区间的一次迹检验剩余不可约性

条件性候选证明。采用[原迹表文稿](contact-rank.md)第 2 节列出的 SAC 标量框架、能量公式、局部代价、整系数实现及统一约化损失界，包含其解析输入。下文额外明确使用 SAC I 的双截面总长度公式。没有独立认证这些输入。本文用固定的 $q$ 进表示检验一个可能没有特征零提升的模 $\ell$ 表示。

## 1. 命题

令 $F$ 为数域， $\Gamma=\mathrm{Gal}(\bar{\mathbb Q}/F)$， $S$ 是固定的有限有理素数集。固定一个连续表示
$T:\Gamma\to\mathrm{GL}_ n(\mathbb Z_q)$，在 $S\cup\lbrace q\rbrace$ 外未分歧。令

$$
 t=\mathrm{Tr}\ T,\qquad
 r=\mathrm{rank}_ {\mathbb Q_q}(t(g^{-1}h))_ {h,g\in\Gamma}.
$$

秩取有限子式的最大秩。固定正整数 $N,f$，实数 $B>2$ 和 $A>0$。考虑任意充分大的素数 $\ell$ 及连续表示

$$
 \sigma:\Gamma\to\mathrm{GL}_ {n'}(\kappa),\qquad
 n'\le N,\quad \kappa=\mathbb F_{\ell^{f'}},\quad 1\le f'\le f,
$$

在 $S\cup\lbrace \ell\rbrace$ 外未分歧，允许不半单。写 $d(\sigma)$ 为用 $\mathrm{Tr}\ \sigma$ 定义的 $\kappa$ 上的迹表秩。

**定理 A（条件性）。** 存在与 $\ell,\sigma$ 无关的 $C>0,\ \eta>0$，使得对每个

$$
 C(\log\ell)^2\le Y\le(\log\ell)^B
$$

有如下结论。只检验 $p\in[Y,2Y]$ 之上剩余次数为一的 $F$ 的素位 $v$。当存在整数 $a_v,b_v$ 满足

$$
 0<b_v\le Y^A,\qquad |a_v|\le Y^A,\qquad (b_v,q\ell)=1,\qquad
 t(\mathrm{Frob}_ v)=a_v/b_v,\qquad
 \mathrm{Tr}\ \sigma(\mathrm{Frob}_ v)=a_v/b_v\bmod\ell
$$

时，称 $v$ 匹配，Frobenius 取算术约定。若不匹配的这些素位至多 $\eta Y/\log Y$ 个，则 $d(\sigma)\ge r$。特别地，若 $n'=n$ 且 $T$ 绝对不可约，则 $\sigma$ 绝对不可约。

若 $T$ 强不可约，即在每个开子群上仍绝对不可约，且 $n'=n$，适当增大 $C$、减小 $\eta$ 后，在同一匹配条件下 $\sigma$ 限制到下述域的绝对 Galois 群仍绝对不可约。取所有有限 Galois 扩张 $E/F$ 中， $\mathrm{Gal}(E/F)$ 不含特征 $\ell$ 的非阿贝尔有限 Lie 型单群作为合成因子的那些 $E$ 的合成域。这包括最大可解扩张与所有次数素于 $\ell$ 的有限 Galois 扩张的合成域。特别地，任一 $[E:F]<\ell$ 的扩张也可使用，因为其正规闭包的群阶整除 $[E:F]!$。

常数可依赖 $F,T,q,S,N,f,A,B$ 及所采用的算术输入，未给出显式数值。证明只用一个区间，无须求遍此前的素数，亦无须知道 $\sigma$ 是否属于相容系。固定 $\ell$ 时若一个素位不匹配，不对它的迹施加任何高度条件。区间上的 $q$ 进等式事实上只需模一个固定 $q^k$ 的同余，详见第 2、7 节。

**推论。** 设有一族数域上的连续半单 $n$ 维 $\mathbb Q_\ell$ 表示，各自仅在 $S\cup\lbrace \ell\rbrace$ 上方可能分歧。若在一个固定的自然密度一素位集上，各好处的一次迹是公共有理数，分子及正分母为素位范数的固定多项式量级，则对全部充分大的 $\ell$ 有

$$
 d_\ell=r_\ell=\max_q r_q .
$$

取达到最大秩的 $q$ 为参照即可。公共有理数作为两个整格的迹，在 $q,\ell$ 处自动整。密度一按素位范数计数，故每个充分大区间中的坏素位数为 $o(Y/\log Y)$。对固定次数纯张量直和的迹取多项式仍符合相同类型的假设。因此[整像代数、任意稳定格、固定张量及变动底域的结论](integral-rank.md)适用。这里无须任何高次 Frobenius 幂迹的跨素数相容性。

## 2. 两轴框架与固定层

以下沿用[原稿第 2–5 节](contact-rank.md)的归一化。模 $m$ 实现的长度记为 $|\cdot|_ m$，已经乘 $b_0^2/\log m$，故矩形宽度 $(1,H)$ 时 $V=H^0R(D)$ 的长度为 $H$。主要用到以下三条。

* 互不相交的紧支撑光滑边 $P,Q$ 的双截面 $C_{P,Q}(D)=H^0K_{P,Q}R(D)$ 集中在零次。局部代价给出杀死增加映射的守卫。第二轴不交的单轴增量满足中国剩余规则。固定层受控族给出整投射对象及受控箭头，升层后已有图不变。
* 双截面长度等于各位置的数值局部交数之和，见 [SAC I 双截面推论](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L8825-L8863)。第 4 节将从**总**长度推导单个底素数的像长上界。
* 归一化后，任意同一受控整矩阵族 $\mathcal A$ 的两个实现满足

$$
 |\ker\mathcal A_\ell|_ \ell
 \le |\ker\mathcal A_{q^k}|_ {q^k}
   +\frac{P(u)\ \mathrm{rk}(\mathrm{source})+3b_0^2e^{-u}}{\log\ell}.
$$

这是 [SAC II 统一约化损失](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L28030-L28040) 及其秩上界的直接组合。多项式 $P$ 必须对整个固定层的族统一。

$r=0$ 的秩结论平凡。否则固定可逆子式 $B_0=(t(g_i^{-1}h_j))_ {j,i=1}^r$，取 $\beta=v_q(\det B_0)$ 及整数 $k>4\beta$，必要时可再增大 $k$。取含 $F$ 及 $T\bmod q^k$ 的核域的正规闭包，合成一个不在 $S\cup\lbrace q\rbrace$ 且在该正规闭包中未分歧的辅助素数 $s\ge5$ 的分圆域，记所得层为 $K$， $G=\mathrm{Gal}(K/\mathbb Q)$。因全分歧而线性无交。保留原正规闭包坐标，重选提升使 $g_i$ 的分圆坐标为 $1$， $h_j$ 的为同一个 $c\ne\pm1$。矩阵模 $q^k$ 不变。若若干行列在有限层已相同，行列式将模 $q^k$ 为零，故同侧各标号互异。

置 $L=\log\ell$。取固定小 $\delta>0$ 及 $X\asymp Y$，使 $[e^{-\delta}X,e^\delta X]\subset[Y,2Y]$， $2\delta<\log 2$，且避开 $S\cup\lbrace q\rbrace \cup\mathrm{Ram}(K)$ 中素数的所有正幂。因每个固定素数在这个倍增区间只有有界多个幂，先缩小 $\delta$ 即可。又 $2Y<\ell$。记 $\mathcal P$ 为小窗口中的素数幂的底素数， $a(p)$ 为唯一的幂次。取 $H=\sqrt X$， $u=1+\log X$，固定非负光滑函数 $\phi$，紧支撑于 $(0,\delta)$，积分为一。定义

$$
 P_i(t,g)=|G|\mathbf1_{g=g_i}\phi(t),\qquad
 Q_j(t,g)=|G|\mathbf1_{g=h_j} H e^{-t}\phi(t-\log X).
$$

故 $\mu P_i=1,\ \nu Q_j=H,\ \nu P_i=O(1),\ \mu Q_j=O(H/X)$。固定层两边的能量皆为 $O(1)$，因为平衡函数的平移幅度分别为 $1$ 与 $H/\sqrt X=1$。

写 $C_{ji}=C_{P_i,Q_j}$，限制为 $\pi_{ji}:V\to C_{ji}(D)$。对所有模数

$$
 |\ker\pi_{ji}|_ m\le H\mu Q_j+\mathcal E(P_i+Q_j)=O(1).
 \qquad (1)
$$

具体地在第一轴增加质量 $\mu Q_j$ 的标记到 $D'$。 $D'-P_i-Q_j$ 的第一宽度为零， $H^1$ 长度为 $\mathcal E(P_i+Q_j)$。 $D'-Q_j$ 和 $D-P_i$ 各有一个宽度为零，故 $H^0=0$。在 $H^0R(D')$ 内， $H^0R(D'-P_i)$ 与 $V$ 的交是 $H^0R(D-P_i)=0$，故前者长度至多 $H\mu Q_j$。展开双截面的锥并取长正合列，先在 $D'$ 处得到核上界，再限制到 $V$，即得 (1)。

## 3. 逐素数细分的直接证明

在无穷处，两标号的分圆坐标商排除了同一个局部图。由 [SAC I 局部代价及升层](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L2491-L2570)，仅需在 $\mathcal P$ 中各 $p$ 上的第二轴位置设置守卫。取整组的和 $A_{\ast}=\sum_p A_p$， $A_p$ 在 $p$ 上各处有相同的足够大时长，同时覆盖所有 $i,j$。对某一对边省略 $i,j$，置

$$
 B_p=A_{\ast}-A_p,\qquad
 C_p(D)=\mathrm{im}\left(\alpha_p:C(D)\to C(D+B_p)\right).
$$

同一侧的任意细块组合与对侧细块组合也可用旧守卫。若在 $p$ 处两边不相遇， $B_p$ 已是守卫，故 $C_p(D)=0$。对所有 $p$， $\alpha_p$ 联合单射，而且每个像被继续加 $A_p$ 杀死。这里用到对任意第二轴支撑不交的 $U,W$ 有

$$
 0\to C(T)\to C(T+U)\oplus C(T+W)\to C(T+U+W)\to0 .
 \qquad (2)
$$

这由单轴中国剩余规则在施加双截面后及零次集中得到。对一组增量作二分，递归应用第一个箭头就得到联合单射。若没有增量，零守卫直接给出 $C=0$。

**细分引理。** 在任意更高有限层，只要 $p$ 在该层未分歧，将原边拆为在各个提升标号上的块 $P_g,Q_h$，保持各点厚度。对 $p$ 有自然单射

$$
 C_p(D)\hookrightarrow\bigoplus_{g,h} C_{P_g,Q_h,p}(D).
 \qquad (3)
$$

**证明。** 只需二分 $P=P_1+P_2$。在复形层面有自然三角

$$
 K_{P_1+P_2}R\longrightarrow K_{P_1}R\oplus K_{P_2}R
 \longrightarrow K_{P_1,P_2}R\longrightarrow K_{P_1+P_2}R[1].
$$

第一箭头取两个限制，在末项是对角映射。其锥含有连续两项间的一个恒等直和块，消去该块后恰剩下双截面的三项复形。这是 [SAC I 的槽复形定义](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L5699-L5728) 上的形式运算。再施加 $K_Q$，在 $T=D+B_p$ 取上同调，第一个箭头在零次的核是
$H^{-1}K_QK_{P_1,P_2}R(T)$ 的像。因 $K_{P_1,P_2}$ 集中在零次，此负一次对象自然嵌入 $C_{P_1,P_2}(T-Q)$。

同侧两块在 $p$ 没有相遇。时间跨度小于 $\log 2$，同一时刻的惯性群平凡且标号不同。故有支撑离开 $p$ 的守卫 $U$ 杀死上述负一次对象的增加映射。由自然性，加 $U$ 杀死细分核，加 $A_p$ 杀死 $C_p(D)$。二者支撑不交，(2) 说明细分核与 $C_p(D)$ 的交为零。各限制与 $B_p$ 的增加交换。先二分左侧，再二分右侧，得到 (3)。全程只对两切口使用零次集中。

## 4. 不匹配素数的代价

对每个模数都有一致上界

$$
 |C_{ji,p}(D)|_ m\ll \frac{H}{X}\log p .
 \qquad (4)
$$

仅在当前模数的实现里，另加素数 $s'>2Y$ 的分圆坐标，取 $s'$ 在 $K$ 未分歧。用 (3) 在这个临时层细分。若一个细块的 $p$ 分量可能非零，两个新分圆坐标之商必须是 $p^{a(p)}\bmod s'$。同一细块若在另一个底素数 $p'$ 相遇，同一商也必须是 $(p')^{a(p')}\bmod s'$。两者都是小于 $s'$ 的正整数，故 $p=p'$。无穷处仍已由旧分圆坐标排除。

于是 (3) 右边每个可能贡献的像长至多为该细块的双截面总长度，而其总长度的交数公式只含 $p$ 上方的项。把求和扩到所有细标号对，只取 $p$ 上方的非负交数，再由双线性合并块。Haar 概率、位置质量及未分歧 Frobenius 推回原层，于是该和不变。按 [SAC I 的局部交数](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L2441-L2475) 及[单个 Frobenius 位移](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L2245-L2261)，原层的和是

$$
 (\log p)\sum_{w\mid p}\beta_w
  \int e^t P_i(t,g) Q_j(t+a(p)\log p,g\phi_w^{a(p)})\ dt\ dg .
$$

这里 $\beta_w$ 是位置质量， $\phi_w$ 为算术 Frobenius。代入边的大小得 (4)。临时层只用来估计单个有限实现的长度，未对临时层使用统一约化损失。也没有预设某个局部像长度等于局部交数。

保留 $a(p)=1$ 且所有一次素位都匹配的底素数，记其集合为 $\mathcal P_0$。其余底素数的对数和满足

$$
 \sum_{p\in\mathcal P\setminus\mathcal P_0}\log p
 \le O(\sqrt X\log X)+O(\eta X).
 \qquad (5)
$$

第一项只需 $p\le\sqrt{2Y}$，第二项来自不匹配素位的数目。

## 5. 一个固定层的整矩阵

对保留的 $p$，按 $w\mid p$ 把第二轴增量 $A_p$ 分成 $A_w$，定义 $B_w=A_{\ast}-A_w$ 及 $\alpha_{ji,w}$。对删掉的素数仍保留整个 $A_p$ 作为一组。全部组的箭头联合使用时仍单射。若 $w$ 上有跨边比较，必有 $g_i^{-1}h_j=\phi_w$。因左边固定 $F$， $v=w|_ F$ 的剩余次数为一，且 $\phi_w$ 是 $v$ 的算术 Frobenius 在此层的像。对非正规 $F$ 也成立，因为 $F_v/\mathbb Q_p$ 未分歧，固定 $F_v$ 的子群由剩余次数对应的 Frobenius 幂生成。若 $v$ 次数大于一， $\alpha_{ji,w}=0$，取 $a_w=0,b_w=1$。否则取 $a_w=a_v,b_w=b_v$。

定义一个整箭头，源为 $V^r\oplus V^{r^2}$，输出为

$$
 \mathcal A(x,y)=
 \left(
    \left(\alpha_{ji,w}\pi_{ji}(b_w y_{ji}-a_w x_i)\right)_ {j,i,w},
    \left(\sum_i y_{ji}\right)_ j
 \right).
 \qquad (6)
$$

$w$ 只取保留素数上的位置。目标为 $C_{ji}(D+B_w)$ 和 $V$ 的相应直和。

**族的一致性。** 原 $K$ 固定。 $|t|=O(u)$，边的每阶平衡加权导数为 $\exp(O_j(u))$，时长、底素数、总质量及标记数为 $\exp(O(u))$。对守卫用 [SAC I 局部代价界](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L2559-L2576)，固定层各位置的质量有正常数下界。两条不交边的分离及所有扭转 allowance 可在 $O(u)$ 尺度取得。按 [SAC II 受控族和整投射对象](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L5517-L5578)，用固定数目的 Čech 方向和足够大的两组辅助增量实现各个双截面与限制。每个输出只增加一次 $B_w$，可将 $i,j,w$ 一起当成族的索引。所有加性实现下的零次集中由 [SAC I 振幅判据](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L4731-L4759) 在族范畴中消去其他次数。整矩阵在所有模数一致，见 [SAC II 系数变换](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L5664-L5687)。

行数及各整数绝对值为 $\exp(O(u))$。每个整数倍用复制和带符号求和两次块矩阵乘法实现。按 [SAC I 矩阵规则](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L4601-L4620)，任意删行由坐标投影实现，全体允许的匹配集与数值共用一个多项式。变化的分圆层和剩余表示核域从未进入这族整矩阵。

**上界。** 模 $q^k$ 时 $b_w$ 是单位，非零位置的系数商等于 $(B_0)_ {ji}$。置 $z_{ji}=y_{ji}-(B_0)_ {ji}x_i$。由联合单射，所有保留方程成立时 $\pi_{ji}z_{ji}$ 的可能值单射到被删的各 $C_{ji,p}(D)$ 的直和。由 (1)、(4)、(5)，每个 $z_{ji}$ 的像长至多 $O(1)+O(\eta H)+o(H)$。若所有 $z_{ji}$ 为零，则只余 $B_0 x=0$。用 Smith 分解和第 2 节统一损失得到

$$
 |\ker\mathcal A_\ell|_ \ell
 \le \left(\frac{\beta}{k}+C_1\eta+o(1)\right)H.
 \qquad (7)
$$

这里 $\beta/k$ 来自模 $q^k$ 上 Smith 指数之和除以 $k$。源的归一化秩为 $(r+r^2)H$，而 $u\le 1+B\log L+O(1)$，故 $P(u)/L=o(1)$。误差在允许的窗口及目标中一致。

## 6. 剩余层与秩下界

取含 $K$ 和 $\sigma$ 核域正规闭包的合成层 $K'$，记 $G'=\mathrm{Gal}(K'/\mathbb Q)$， $m'=|G'|$。因只需至多 $[F:\mathbb Q]$ 个共轭且 $|\mathrm{GL}_ {n'}(\kappa)|\le\ell^{fN^2}$，有 $m'\le O(\ell^{O(1)})$。分歧素数均在固定有限集与 $\ell$ 之中。由局部不同指数上界 $e-1+e\ v_p(e)$，

$$
 \log|\mathrm{disc}(K')|/m'\le
 \sum_{p\ \mathrm{ramified}}(1+v_p(e_p))\log p=O(L).
$$

每个 $p\in\mathcal P$ 在该层未分歧。把 $P_i,Q_j$ 按提升标号拆成 $P_{ig},Q_{jh}$，保持原厚度。在模 $\ell$ 实现内记 $Z(U)=H^0R(D-U)$， $V(U)=V/Z(U)$。由同侧块的交公式和整条边消失空间为零，有单射

$$
 a_i:V\to\bigoplus_{g\mapsto g_i}V(P_{ig}),\qquad
 b_j:V\to\bigoplus_{h\mapsto h_j}V(Q_{jh}).
$$

此处 $b_j$ 是限制映射，与 (6) 的整数分母 $b_w$ 不同。对单块 $U$，两宽度非负，故 $H^2=0$。由 Riemann–Roch，

$$
 |V(U)|_ \ell\le H\mu U+(1-\mu U)\nu U+\mathcal E(U).
$$

单一标号的平衡函数 Fourier 变换是 $O((1+|\tau|)^{-2})$，取群 Fourier 变换后的矩阵平方范数另带 $\dim\pi/(m')^2$。用 [SAC I 的统一零点计数与能量定义](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L1853-L1917)，每块能量 $O((1+L)/m')$。各侧求和后减去 $H$，左侧余项 $O(1)$，右侧余项 $O(H^2/X)=O(1)$，故

$$
 \epsilon_i=|\mathrm{coker}\ a_i|_ \ell=O(1+L),\qquad
 \zeta_j=|\mathrm{coker}\ b_j|_ \ell=O(1+L).
$$

假设 $d=d(\sigma)<r$。在 $\mathrm{Gal}(K'/F)$ 上写
$\mathrm{Tr}\ \sigma(g^{-1}h)=\sum_{\alpha=1}^d u_\alpha(h)v_\alpha(g)$。若 $\kappa\ne\mathbb F_\ell$，将模 $\ell$ 实现内所有对象作 $f'$ 份直和，用 $\kappa$ 的正则矩阵作用，并将长度除以 $f'$。所有原箭头的核长不变，不需在变动层选新的整矩阵。

从 $x\in V^r$ 出发，对各 $i,\alpha$ 要求有 $w_{i\alpha}\in V$ 满足
$w_{i\alpha}\equiv v_\alpha(g)x_i\bmod Z(P_{ig})$，对同一 $i$ 的所有 $g$ 同时成立。每次存在性损失至多 $\epsilon_i$，存在则唯一。再取 $\sum_i w_{i\alpha}=0$，损失至多 $dH$。再对每个 $j,i$ 要求存在 $y_{ji}$ 满足
$y_{ji}\equiv\sum_\alpha u_\alpha(h)w_{i\alpha}\bmod Z(Q_{jh})$，每次损失至多 $\zeta_j$。这是把对角乘子后的向量投到相应余核取核，因而无需选择分裂。由 $b_j$ 单射， $\sum_i y_{ji}=0$。

对保留的位置 $w$，(3) 逐位置成立，证明中令守卫避开 $w$ 上方所有位置即可。可贡献的细标号对满足 $g^{-1}h=\phi_{w'}$，其中 $w'\mid w$，在 $F$ 下方仍为 $v$。所以细块上 $b_w y_{ji}-a_w x_i$ 限制为零。由 (3) 得到 (6) 全部方程。构造的子对象以 $x$ 为首坐标，故

$$
 |\ker\mathcal A_\ell|_ \ell
 \ge (r-d)H-d\sum_i\epsilon_i-r\sum_j\zeta_j
 \ge H-C_2(1+L).
 \qquad (8)
$$

先取 $\eta$ 使 $C_1\eta<1/8$，再取 $C$ 足够大使 $C_2(1+L)<H/4$。因 $\beta/k<1/4$，(7) 与 (8) 矛盾。这证明秩断言。若 $r=n^2$ 且 $n'=n$，迹表秩迫使剩余像张成全矩阵代数，故绝对不可约。

## 7. 强不可约时的变动底域

### 7.1. 一个有限群引理

设 $U$ 是有限群 $G$ 在 $\overline{\mathbb F}_ \ell$ 上的绝对不可约表示， $\dim U=n$。设 $N$ 正规， $[G:N]\le b!$， $\ell>\max(n,b!)$。若 $U|_ N$ 可约，则有一个 $N$ 陪集， $U$ 的迹在其上恒为零。

由正规性， $U|_ N$ 半单，等型分量被 $G$ 传递地置换。若有两个以上分量，按轨道计数，平均固定点数为一，恒等元有多于一个固定点，故某元素无固定点。其整个陪集的块对角线都为零。

否则 $U|_ N=W^{\oplus e}$， $e>1$。在 $U=W\otimes\overline{\mathbb F}_ \ell^e$ 上，每个陪集代表的矩阵写成 $A_x\otimes B_x$。这是因为先在 $W$ 上选一个实现共轭的交织算子 $A_x$，剩余因子与 $N$ 交换。由 Schur 引理， $B_x$ 构成 $G/N$ 的不可约射影表示。把它们逐一缩放到行列式一，乘法误差属于 $\mu_e$。因此得到阶至多 $e[G:N]$、阶素于 $\ell$ 的有限中心扩张上的普通不可约表示。

此表示可提升到特征零。选包含矩阵系数的有限剩余域，在其非分歧整数环的群代数上提升正则模中切出该简单模的幂等元。因群阶为单位，模 $\ell$ 的正则模半单。幂等元可按[整系数文稿第 3 节](integral-rank.md)中的迭代提升。提升模的绝对不可约性由模 $\ell$ 时群矩阵张成全矩阵代数及 Nakayama 得到。对这个特征零表示用 [Burnside 零点定理](https://www.mathe2.uni-bayreuth.de/axel/papers/olsson%3Azeros_of_characters_of_finite_groups.pdf#page=1)。简证如下，若所有特征标值都非零，它们都是非零代数整数。每个值的全体 Galois 共轭的绝对平方平均至少为一，由范数及算术几何平均不等式得到。恒等元处严格大于一，这与对全部共轭特征标的正交关系取平均矛盾。故某个 $B_x$ 的迹模 $\ell$ 为零。对应整个陪集的迹都有这一因子，引理得证。

### 7.2. 同时排除所有有界指数子群上的分裂

固定 $b$。令 $\Gamma_{\ast}$ 为 $\Gamma$ 中所有 $(b!)$ 次幂生成的子群。它在 $T$ 下的 Zariski 闭包包含原闭包的单位分支，因为特征零连通代数群上的幂映射在单位元的微分为 $(b!)\ \mathrm{id}$，故占优。原闭包单位分支的原像是开子群，故由强不可约性，可取固定 $z_1,\ldots,z_{n^2}\in\Gamma_{\ast}$，其矩阵张成 $\mathrm{Mat}_ n(\mathbb Q_q)$。对每个 $x\in\Gamma$，至少一个 $t(xz_i)$ 非零。由紧性或迹配对的逆矩阵，有一个统一的 $k$ 使至少一个 $t(xz_i)$ 模 $q^k$ 非零。第 2 节开始时就可取足够大的 $k$。

若 $\sigma$ 在某指数至多 $b$ 的开子群上可约，取正规核，再合并 $\ker\sigma$，得到包含 $\ker\sigma$ 的开正规子群 $N$，指数至多 $b!$，且限制仍可约。记 $\sigma$ 作用空间为 $U$，已经由第 6 节知 $U$ 在原群上绝对不可约。对有限像及其正规子群应用第 7.1 节得到整个 $xN$ 上剩余迹为零。所有 $z_i$ 属于 $N$，故有 $y=xz_i$ 使 $t(y)$ 模 $q^k$ 非零。这两个性质只需在含 $T\bmod q^k$ 核域、 $F$ 及 $N$ 固定域的正规闭包中观察。其次数一致有界，分歧集在固定集与 $\ell$ 内。

补入第 2 节的辅助分圆坐标，令 $y$ 在该坐标等于 $c\ne\pm1$。这是可行的，因为 $s$ 不在固定分歧集且 $\ell\ne s$， $N$ 固定域包含在 $\sigma$ 的核域内。记新层为 $M$。 $\log|\mathrm{disc}(M)|=O_b(1+L)$。在此层只做双截面总长度计算，**不**调用变动层的统一约化估计。在第 2 节的两条边公式中把群替换为 $\mathrm{Gal}(M/\mathbb Q)$，标号分别取 $1,y$。两边能量均为 $O_b(1+L)$，由次数有界、平衡幅度为一及第 6 节的零点计数得到。于是数值总交数为

$$
 \mu P\ \nu Q+\nu P\ \mu Q
 -\mathcal E(P+Q)+\mathcal E(P)+\mathcal E(Q)
 \ge H-O_b(1+L).
$$

将 $C$ 取得足够大后，右边至少为 $H/2$。无穷处贡献为零。按第 4 节的局部交数公式，每个底素数贡献至多 $O_b(H\log p/X)$，高次幂的总贡献为 $o(H)$。所以至少有 $c_bY/\log Y$ 个不同有理素数在一次幂上有贡献，其中 $c_b>0$ 与 $\ell$ 和 $N$ 无关。对每个这样的素数，有一个 $w$ 使 $\phi_w=y$，其下的 $F$ 素位剩余次数为一。剩余迹为零，参照迹却模 $q^k$ 非零。若匹配，则 $\ell\mid a_v$ 且 $|a_v|\le Y^A<\ell$，故 $a_v=0$，与模 $q^k$ 非零矛盾。取 $\eta<c_b$ 即可排除。这同时说明第 1 节的 $q$ 进等式可以放宽为固定精度同余。

### 7.3. 从有界指数到大扩张

取 [Larsen–Pink 定理 0.2](https://people.math.ethz.ch/~pinkri/ftp/LP5.pdf#page=2) 中维数至多 $n^2$ 的常数上界 $J$，在第 7.2 节取 $b=nJ$。按[整系数文稿第 4 节](integral-rank.md)的最后一个纯群论论证，若限制到所述合成域后可约，正规子群的迹零交换子空间内有一个非零简单子模。其有限像的正规 $\ell$ 子群平凡，又无特征 $\ell$ 的非阿贝尔有限 Lie 型单群合成因子，故有指数至多 $J$ 的素于 $\ell$ 的阿贝尔子群。相应的特征线上有一个非零交织算子。由第 7.2 节它可逆，行列式又迫使这个特征的阶整除 $n$。其核指数至多 $nJ$，再用第 7.2 节和 Schur 引理，得到非零迹零标量的矛盾。这个步骤没有对 $\sigma$ 使用提升或假设 $\mathrm{End}(U)$ 半单。

## 8. 可证伪的数论表述及边界

可将定理 A 的绝对不可约情形独立提出为一个猜想。固定 $F,S,q,T,n,f,A,B$ 如第 1 节， $T$ 强不可约，且在所有好的一次素位上的迹都是高度 $\le (Nv)^{A/2}$ 的有理数。则存在 $C,\eta>0$，使对每个充分大的 $\ell$，任意同维、剩余次数至多 $f$、在 $S\cup\lbrace \ell\rbrace$ 外未分歧且在第 1 节合成域上可约的剩余表示，都在**每一个**满足 $C(\log\ell)^2\le Y\le(\log\ell)^B$ 的区间 $[Y,2Y]$ 中，至少有 $\eta Y/\log Y$ 个一次素位的迹与参照迹模 $\ell$ 不同。对这些素位，应取 $Nv\in[Y,2Y]$，不计高次幂。

数学上的增量是允许对手随 $\ell$ 和区间任意变化，它不需要来自另一相容系。区间可以只有对数平方量级，允许删去固定比例的素位，且只检验一次迹。即便全部假设成立，结论也只给出秩下界和不可约性，不保证两个不可约表示同构。它没有给出计算 $C$ 或 $\eta$ 的有效算法。
